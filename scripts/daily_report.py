"""Daily report pipeline: gather the evidence, draw the token chart, render the writer's text to HTML and PDF.

    uv run --env-file ~/.config/biogripper/env python scripts/daily_report.py gather [--date D] [--out DIR]
    uv run --env-file ~/.config/biogripper/env python scripts/daily_report.py chart --evidence DIR [--out tokens.png]
    uv run --env-file ~/.config/biogripper/env python scripts/daily_report.py render --evidence DIR --body BODY --out-dir OUT

Decision: docs/decisions/2026-10-28-daily-report-opus.md. The Opus writer gets the evidence folder
and scripts/daily_report/WRITER_BRIEF.md and writes the six HTML body fragments that `render`
fills into scripts/daily_report/template.html; the PDF is printed from that page by headless Chrome.
The token table counts the way the old reporter did (~/tools/slack-agents/reporter/report.ts,
`tokenTable`) so the series is continuous across the switch.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "daily_report"
REPO = HERE.parent
HOME = Path.home()

PROJECT_START = date(2026, 10, 3)
DEADLINE = date(2027, 3, 1)
CLAUDE_DIR = HOME / ".claude" / "projects" / "-home-biobricks-projects-biogripper-grammar"
QWEN_DIR = HOME / ".qwen" / "usage"
ACTIVITY = HOME / ".claude" / "channels" / "slack" / "activity.jsonl"
CACHE = HOME / ".cache" / "daily-report"
TOKEN_CACHE = CACHE / "token-cache.json"

CSV_HEADER = ("date,day,claude_cache_read,claude_input,claude_output,qwen,"
              "cum_claude_cache_read,cum_claude_input,cum_claude_output,cum_qwen")
MAX_MSG = 3000
BODY_FILES = ("headline.html", "short.html", "human.html", "changed.html", "tomorrow.html", "terms.html")
CHANNEL_ORDER = ("general", "request", "requests", "show-and-tell", "investigate", "reports")


def long_date(d: date) -> str:
    return f"{d:%A} {d.day} {d:%B %Y}"


def short_date(d: date) -> str:
    return f"{d.day} {d:%b}"


def day_number(d: date) -> int:
    return (d - PROJECT_START).days + 1


def local_day(ts: str) -> date | None:
    """ISO timestamp (Z or offset) to the local calendar date, as JS `new Date(ts)` does."""
    try:
        return datetime.fromisoformat(ts).astimezone().date()
    except (ValueError, AttributeError):
        return None


def local_dt(ts: str) -> datetime | None:
    try:
        return datetime.fromisoformat(ts).astimezone()
    except (ValueError, AttributeError):
        return None


def read_jsonl(path: Path):
    try:
        with path.open(encoding="utf-8", errors="replace") as f:
            for line in f:
                if line.strip():
                    try:
                        yield json.loads(line)
                    except json.JSONDecodeError:
                        continue  # torn final line
    except OSError:
        return


def git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo), *args], check=False, capture_output=True, text=True, timeout=60)
    return r.stdout.strip() if r.returncode == 0 else ""


# --- gates -----------------------------------------------------------------------------

def gate_rows(repo: Path) -> list[tuple[str, str, str]]:
    """The gate table of CLAUDE.md as (gate, date, needs)."""
    text = (repo / "CLAUDE.md").read_text(encoding="utf-8")
    m = re.search(r"^## Gates\n(.*?)(?:\n\n|\nEach gate)", text, re.DOTALL | re.MULTILINE)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and re.fullmatch(r"G\d", cells[0]):
            rows.append((cells[0], cells[1], cells[2]))
    return rows


def gate_reviewed(gate: str, repo: Path = REPO) -> bool:
    """A gate counts as reviewed only once its gate entry exists (docs/decisions/<date>-gate-G<n>.md,
    the name /gate-review writes after Francis's answer; an evidence draft does not count)."""
    return any((repo / "docs" / "decisions").glob(f"*-gate-{gate.upper()}.md"))


def next_gate(rows, d: date) -> tuple[str, date] | None:
    """The first gate without a review entry, even when its date has passed (G0 slipped after the
    2026-10-28 outage), else the first gate dated on or after d."""
    for g, ds, _ in rows:
        gd = date.fromisoformat(ds)
        if gd >= d or not gate_reviewed(g):
            return g, gd
    return None


# --- tokens ----------------------------------------------------------------------------

def _claude_records(path: Path) -> list[list]:
    """[id, local date, cache_read, input + cache_creation, output, epoch s] per assistant record with usage."""
    out = []
    for r in read_jsonl(path):
        if r.get("type") != "assistant" or not r.get("timestamp"):
            continue
        msg = r.get("message") or {}
        u = msg.get("usage") if isinstance(msg, dict) else None
        if not u:
            continue
        dt = local_dt(r["timestamp"])
        if dt is None:
            continue
        out.append([msg.get("id") or "", dt.date().isoformat(), u.get("cache_read_input_tokens") or 0,
                    (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0),
                    u.get("output_tokens") or 0, dt.timestamp()])
    return out


def session_files(root: Path = CLAUDE_DIR) -> list[Path]:
    """Every *.jsonl under the project dir, subagent transcripts included, depth-first.

    Directory order, not sorted: report.ts walks readdir order, and since the first record of a
    message id wins, the order decides which partial usage counts (sorted order moves day 14's
    output by 2.5 %)."""
    out: list[Path] = []
    try:
        names = os.listdir(root)
    except OSError:
        return out
    for name in names:
        p = root / name
        if p.is_dir():
            out.extend(session_files(p))
        elif name.endswith(".jsonl"):
            out.append(p)
    return out


def token_days(claude_dir: Path = CLAUDE_DIR, qwen_dir: Path = QWEN_DIR,
               cache: Path | None = TOKEN_CACHE, until: datetime | None = None) -> dict[str, list[float]]:
    """Per local date: [cache_read, input, output, qwen] in tokens, report.ts semantics.

    One API message is logged once per content block with the same message id; only the first
    record of an id counts. The per-file parse is cached by (size, mtime) to keep reruns fast.
    `until` (timezone-aware) drops records after it, to reproduce a table built at that time."""
    cut = until.timestamp() if until else None
    store: dict = {}
    if cache and cache.exists():
        try:
            store = json.loads(cache.read_text())
        except (OSError, json.JSONDecodeError):
            store = {}
    fresh: dict = {}
    days: dict[str, list[float]] = defaultdict(lambda: [0, 0, 0, 0])
    seen: set[str] = set()
    for path in session_files(claude_dir):
        try:
            st = path.stat()
        except OSError:
            continue
        key = str(path)
        sig = [st.st_size, st.st_mtime_ns]
        hit = store.get(key)
        recs = hit["recs"] if hit and hit.get("sig") == sig and hit.get("v") == 2 else _claude_records(path)
        fresh[key] = {"sig": sig, "v": 2, "recs": recs}
        for mid, d, cr, inp, out, t_s in recs:
            if cut is not None and t_s > cut:
                continue
            if mid:
                if mid in seen:
                    continue
                seen.add(mid)
            t = days[d]
            t[0] += cr
            t[1] += inp
            t[2] += out
    if cache:
        try:
            cache.parent.mkdir(parents=True, exist_ok=True)
            tmp = cache.with_suffix(".tmp")
            tmp.write_text(json.dumps(fresh))
            tmp.replace(cache)
        except OSError:
            pass
    try:
        qfiles = sorted(p for p in qwen_dir.iterdir() if p.name.endswith(".jsonl"))
    except OSError:
        qfiles = []
    for p in qfiles:
        for r in read_jsonl(p):
            ld = r.get("localDate")
            if cut is not None:
                dt = local_dt(str(r.get("timestamp", "")))
                if dt is None or dt.timestamp() > cut:
                    continue
            if ld and ld >= PROJECT_START.isoformat():
                days[ld][3] += r.get("totalTokens") or 0
    return days


def tokens_csv(d: date, days: dict[str, list[float]]) -> str:
    rows = [CSV_HEADER]
    cum = [0.0, 0.0, 0.0, 0.0]
    m = lambda n: f"{n / 1e6:.3f}"
    cur = PROJECT_START
    while cur <= d:
        t = days.get(cur.isoformat(), [0, 0, 0, 0])
        cum = [a + b for a, b in zip(cum, t)]
        rows.append(",".join([cur.isoformat(), str(day_number(cur)), *map(m, t), *map(m, cum)]))
        cur += timedelta(days=1)
    return "\n".join(rows) + "\n"


def read_tokens_csv(path: Path) -> list[dict]:
    return read_tokens_csv_text(path.read_text())


def read_tokens_csv_text(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        if not line or line.startswith(("#", "date,")):
            continue
        c = line.split(",")
        rows.append({"date": date.fromisoformat(c[0]), "day": int(c[1]),
                     "cr": float(c[2]), "inp": float(c[3]), "out": float(c[4]), "qwen": float(c[5]),
                     "cum_cr": float(c[6]), "cum_inp": float(c[7]), "cum_out": float(c[8]),
                     "cum_qwen": float(c[9])})
    return rows


def token_summary(rows: list[dict], gate: tuple[str, date] | None) -> dict:
    """Today's and cumulative numbers (millions), seven-day averages and the 14-day forecast."""
    last = rows[-1]
    week = rows[-7:]
    claude = lambda r: r["cr"] + r["inp"] + r["out"]
    avg_c = sum(claude(r) for r in week) / len(week)
    avg_io = sum(r["inp"] + r["out"] for r in week) / len(week)
    avg_q = sum(r["qwen"] for r in week) / len(week)
    cum_c = last["cum_cr"] + last["cum_inp"] + last["cum_out"]
    cum_io = last["cum_inp"] + last["cum_out"]
    end = last["date"] + timedelta(days=14)
    r3 = lambda x: round(x, 3)
    return {
        "date": last["date"].isoformat(), "day": last["day"],
        "today": {"claude": r3(claude(last)), "claude_cache_read": last["cr"],
                  "claude_input_output": r3(last["inp"] + last["out"]), "qwen": last["qwen"]},
        "cumulative": {"claude": r3(cum_c), "claude_cache_read": last["cum_cr"],
                       "claude_input_output": r3(cum_io), "qwen": last["cum_qwen"]},
        "avg7": {"claude": r3(avg_c), "claude_input_output": r3(avg_io), "qwen": r3(avg_q),
                 "days": len(week), "from": week[0]["date"].isoformat()},
        "forecast14": {"date": end.isoformat(), "claude": r3(cum_c + 14 * avg_c),
                       "claude_input_output": r3(cum_io + 14 * avg_io),
                       "qwen": r3(last["cum_qwen"] + 14 * avg_q)},
        "next_gate": {"gate": gate[0], "date": gate[1].isoformat()} if gate else None,
        "note": "millions of tokens; the report date is partial when gathered before midnight",
    }


# --- slack -----------------------------------------------------------------------------

def _channel(name: str) -> str:
    return re.sub(r"^\d+--", "", name or "?")


def _clean_user(u: str) -> str:
    return (u or "?").replace("\u200b", "")


def _ts_time(ts: str) -> str:
    try:
        return datetime.fromtimestamp(float(ts)).strftime("%H:%M")
    except (TypeError, ValueError):
        return "?"


def slack_markdown(d: date, activity: Path = ACTIVITY) -> str:
    msgs = [r for r in read_jsonl(activity) if local_day(str(r.get("time", ""))) == d]
    if not msgs:
        return f"# Slack on {d.isoformat()}\n\nNo Slack traffic to or from the orchestrator on this day.\n"
    by_chan: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    for r in msgs:
        by_chan[_channel(r.get("channel_name") or r.get("channel"))][str(r.get("thread_ts") or "")].append(r)
    order = sorted(by_chan, key=lambda c: (CHANNEL_ORDER.index(c) if c in CHANNEL_ORDER else 99, c))
    humans = sorted({_clean_user(r.get("user")) for r in msgs if r.get("direction") == "in"})
    out = [f"# Slack on {d.isoformat()}", "",
           (f"{len(msgs)} messages; humans who wrote: {', '.join(humans) or 'none'}. "
           "Times are local (CET). [HUMAN] marks a message from a person, [orchestrator] the "
           "orchestrator's own posts. #general holds the orchestrator's progress posts."), ""]
    for ch in order:
        threads = by_chan[ch]
        out += [f"## #{ch}", ""]
        for ts in sorted(threads, key=lambda t: min(str(r.get("time")) for r in threads[t])):
            rs = sorted(threads[ts], key=lambda r: str(r.get("time")))
            out += [f"### thread started {_ts_time(ts)} (ts {ts}), {len(rs)} message{'s' if len(rs) != 1 else ''} today", ""]
            for r in rs:
                dt = local_dt(str(r.get("time")))
                who = _clean_user(r.get("user"))
                mark = "[HUMAN] " if r.get("direction") == "in" else "[orchestrator] " if who == "orchestrator" else ""
                text = str(r.get("text") or "")
                if len(text) > MAX_MSG:
                    text = text[:MAX_MSG] + f" [... cut, {len(text)} characters in all]"
                out += [f"- {dt:%H:%M} {mark}{who}: " + text.replace("\n", "\n  "), ""]
    return "\n".join(out)


# --- other evidence --------------------------------------------------------------------

def section(text: str, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.DOTALL | re.MULTILINE)
    return f"## {heading}\n{m.group(1).rstrip()}\n" if m else f"## {heading}\n(section not found)\n"


def facts_markdown(d: date, repo: Path, rows, gate) -> tuple[str, dict]:
    head = git(repo, "rev-parse", "--short", "HEAD") or "?"
    dirty = git(repo, "status", "--porcelain")
    clean = "clean" if not dirty else f"not clean ({len(dirty.splitlines())} paths changed or untracked)"
    info = {"date": d.isoformat(), "long_date": long_date(d), "day": day_number(d),
            "days_to_deadline": (DEADLINE - d).days, "deadline": DEADLINE.isoformat(),
            "head": head, "tree": clean,
            "next_gate": {"gate": gate[0], "date": gate[1].isoformat(), "days": (gate[1] - d).days,
                          "long": f"{gate[1].day} {gate[1]:%B}"} if gate else None}
    lines = [f"# Facts for {long_date(d)}", "",
             f"- Date: {long_date(d)} ({d.isoformat()})",
             f"- Project day: {info['day']} (day 1 is {PROJECT_START.isoformat()})",
             f"- Days to the IROS 2027 deadline ({DEADLINE.isoformat()}): {info['days_to_deadline']}",
             (f"- Next gate: {gate[0]} on {gate[1].isoformat()}, in {(gate[1] - d).days} days" if (gate[1] - d).days >= 0
              else f"- Next gate: {gate[0]}, due {gate[1].isoformat()}, {(d - gate[1]).days} days overdue, not yet reviewed") if gate else "- Next gate: none",
             f"- Git HEAD: {head}; working tree {clean}", "",
             "## Gates (from CLAUDE.md; the next gate in bold)", "",
             "| Gate | Date | Needs |", "|---|---|---|"]
    for g, ds, needs in rows:
        if gate and g == gate[0]:
            lines.append(f"| **{g} (next)** | **{ds}** | **{needs}** |")
        else:
            lines.append(f"| {g} | {ds} | {needs} |")
    return "\n".join(lines) + "\n", info


def decisions_markdown(d: date, repo: Path) -> str:
    files = sorted((repo / "docs" / "decisions").glob(f"{d.isoformat()}-*.md"))
    files = [f for f in files if "restricted" not in f.resolve().parts]
    if not files:
        return f"# Decision entries of {d.isoformat()}\n\nNo decision entry is dated {d.isoformat()}.\n"
    parts = [f"# Decision entries of {d.isoformat()} ({len(files)})", ""]
    for f in files:
        parts += [f"## docs/decisions/{f.name}", "", f.read_text(encoding="utf-8").rstrip(), "", "---", ""]
    return "\n".join(parts)


def git_markdown(d: date, repo: Path) -> str:
    day = git(repo, "log", f"--since={d.isoformat()} 00:00", f"--until={d.isoformat()} 23:59:59",
              "--date=format:%H:%M", "--pretty=format:%h %ad %s", "--shortstat")
    last = git(repo, "log", "--oneline", "-n", "15")
    return (f"# Git on {d.isoformat()}\n\n## Commits of the day (hash, time, subject, stat)\n\n```\n"
            f"{day or '(none)'}\n```\n\n## Last 15 commits\n\n```\n{last or '(none)'}\n```\n")


def plan_markdown(repo: Path) -> str:
    text = (repo / "docs" / "research-plan.md").read_text(encoding="utf-8")
    return ("# From docs/research-plan.md (verbatim)\n\n" + section(text, "Next milestones") + "\n"
            + section(text, "Open requests for humans"))


def gather(d: date, out: Path, repo: Path = REPO, claude_dir: Path = CLAUDE_DIR,
           qwen_dir: Path = QWEN_DIR, activity: Path = ACTIVITY, cache: Path | None = TOKEN_CACHE) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    rows = gate_rows(repo)
    gate = next_gate(rows, d)
    facts, info = facts_markdown(d, repo, rows, gate)
    (out / "facts.md").write_text(facts)
    (out / "facts.json").write_text(json.dumps(info, indent=2) + "\n")
    (out / "decisions.md").write_text(decisions_markdown(d, repo))
    (out / "slack.md").write_text(slack_markdown(d, activity))
    (out / "git.md").write_text(git_markdown(d, repo))
    (out / "plan.md").write_text(plan_markdown(repo))
    csv = tokens_csv(d, token_days(claude_dir, qwen_dir, cache))
    (out / "tokens.csv").write_text(csv)
    summary = token_summary(read_tokens_csv(out / "tokens.csv"), gate)
    (out / "tokens-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    glossary = repo / "docs" / "research" / "daily" / "glossary.md"
    if not glossary.exists():
        glossary = REPO / "docs" / "research" / "daily" / "glossary.md"
    shutil.copyfile(glossary, out / "glossary.md")
    return out


# --- chart -----------------------------------------------------------------------------

def caption_text(s: dict) -> str:
    t, c, a, f = s["today"], s["cumulative"], s["avg7"], s["forecast14"]
    fd = date.fromisoformat(f["date"])
    sd = date.fromisoformat(s["date"])
    g = s.get("next_gate")
    gate = ""
    if g:
        gd = date.fromisoformat(g["date"])
        gate = f" The vertical line marks gate {g['gate']} on {short_date(gd)}."
    return (f"Tokens in millions since the project started on 3 Oct. On {short_date(sd)} (day {s['day']}) Claude used "
            f"{t['claude']:.1f} M ({t['claude_cache_read']:.1f} M of them cache reads, {t['claude_input_output']:.1f} M input "
            f"and output) and Qwen {t['qwen']:.1f} M. Cumulative: Claude {c['claude']:,.1f} M "
            f"({c['claude_input_output']:.1f} M input and output), Qwen {c['qwen']:.1f} M. "
            f"Seven-day average: Claude {a['claude']:.1f} M and Qwen {a['qwen']:.1f} M per day. "
            f"At that rate the dashed lines reach Claude {f['claude']:,.0f} M and Qwen {f['qwen']:.0f} M on "
            f"{short_date(fd)}.{gate} Cache reads are re-reads of context already sent and cost about a tenth "
            f"of fresh input.")


def chart(evidence: Path, out: Path) -> Path:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt
    import matplotlib.ticker

    rows = read_tokens_csv(evidence / "tokens.csv")
    s = json.loads((evidence / "tokens-summary.json").read_text())
    dates = [datetime.combine(r["date"], datetime.min.time()) for r in rows]
    cum_c = [r["cum_cr"] + r["cum_inp"] + r["cum_out"] for r in rows]
    cum_io = [r["cum_inp"] + r["cum_out"] for r in rows]
    cum_q = [r["cum_qwen"] for r in rows]
    day_c = [r["cr"] + r["inp"] + r["out"] for r in rows]
    day_q = [r["qwen"] for r in rows]
    today = dates[-1]
    fend = today + timedelta(days=14)
    g = s.get("next_gate")
    gdt = datetime.combine(date.fromisoformat(g["date"]), datetime.min.time()) if g else None
    xmax = fend + timedelta(days=1)
    if gdt and fend < gdt <= fend + timedelta(days=21):
        xmax = gdt + timedelta(days=2)

    c_claude, c_qwen, c_io, ink = "#C9772B", "#4F86B5", "#8A5A2B", "#333333"
    plt.rcParams.update({"font.size": 9, "font.family": "DejaVu Sans", "axes.edgecolor": "#888888",
                         "axes.linewidth": 0.6, "xtick.color": ink, "ytick.color": ink})
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(16 / 2.54, 10.5 / 2.54), dpi=200, sharex=True,
                                 gridspec_kw={"height_ratios": [1.7, 1], "hspace": 0.12})
    ax.plot(dates, cum_c, color=c_claude, lw=2.4, label="Claude, all tokens")
    ax.plot(dates, cum_q, color=c_qwen, lw=2.4, label="Qwen")
    ax.plot(dates, cum_io, color=c_io, lw=1.0, label="Claude, input and output only")
    fc = [today, fend]
    fs = s["forecast14"]
    ax.plot(fc, [cum_c[-1], fs["claude"]], color=c_claude, lw=1.4, ls="--")
    ax.plot(fc, [cum_q[-1], fs["qwen"]], color=c_qwen, lw=1.4, ls="--")
    ax.plot(fc, [cum_io[-1], fs["claude_input_output"]], color=c_io, lw=0.8, ls="--")
    ax.plot([], [], color="#777777", lw=1.4, ls="--", label="14-day forecast, seven-day average")
    ymax = max(fs["claude"], fs["qwen"]) * 1.12
    ax.set_ylim(0, ymax)
    ax.set_ylabel("cumulative, M tokens")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    for a in (ax, bx):
        a.axvline(today, color=ink, lw=0.8, ls=":")
        if gdt and gdt <= xmax:
            a.axvline(gdt, color="#3F7F3A", lw=1.2)
        a.grid(axis="y", color="#E3E3E3", lw=0.6)
        a.spines[["top", "right"]].set_visible(False)
        a.set_axisbelow(True)
    ax.text(today, ymax * 0.985, "today ", ha="right", va="top", fontsize=9, color=ink)
    if gdt and gdt < today:
        ax.text(gdt, ymax * 0.86, f"{g['gate']} due {short_date(gdt.date())}, not yet reviewed ", ha="right",
                va="top", fontsize=9, color="#3F7F3A", fontweight="bold")
    elif gdt and gdt <= xmax:
        ax.text(gdt, ymax * 0.985, f"{g['gate']} {short_date(gdt.date())} ", ha="right", va="top",
                fontsize=9, color="#3F7F3A", fontweight="bold")
    elif g:
        ax.text(xmax, ymax * 0.985, f"next gate {g['gate']} on {short_date(gdt.date())} →", ha="right",
                va="top", fontsize=9, color="#3F7F3A")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.02), ncol=2, frameon=False, fontsize=9,
              borderaxespad=0, handlelength=2.2, columnspacing=1.4)

    w = 0.38
    bx.bar([x - timedelta(days=w / 2) for x in dates], day_c, width=w, color=c_claude, label="Claude")
    bx.bar([x + timedelta(days=w / 2) for x in dates], day_q, width=w, color=c_qwen, label="Qwen")
    bx.set_ylabel("per day, M")
    bx.set_ylim(0, max(day_c + day_q) * 1.3)
    bx.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.95, edgecolor="#CCCCCC", fontsize=9)
    bx.set_xlim(dates[0] - timedelta(days=1), xmax)
    bx.xaxis.set_major_locator(mdates.DayLocator(bymonthday=[1, 8, 15, 22]))
    bx.xaxis.set_minor_locator(mdates.DayLocator())
    bx.xaxis.set_major_formatter(mdates.DateFormatter("%-d %b"))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.88, bottom=0.08)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200)
    plt.close(fig)
    (evidence / "chart-caption.txt").write_text(caption_text(s) + "\n")
    if out.resolve() != (evidence / "tokens.png").resolve():
        shutil.copyfile(out, evidence / "tokens.png")
    return out


# --- render ----------------------------------------------------------------------------

CHROME = os.environ.get("CHROME_BIN", "/usr/bin/google-chrome")


def html_escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def pdf_pages(pdf: Path) -> int:
    """Page count by pdfinfo when present, else by counting /Type /Page objects."""
    if shutil.which("pdfinfo"):
        r = subprocess.run(["pdfinfo", str(pdf)], check=False, capture_output=True, text=True, timeout=60)
        m = re.search(r"^Pages:\s+(\d+)", r.stdout, re.MULTILINE)
        if m:
            return int(m.group(1))
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", pdf.read_bytes()))


def build_html(evidence: Path, body: Path, template: Path = ASSETS / "template.html") -> str:
    import base64
    from string import Template

    missing = [f for f in BODY_FILES if not (body / f).exists()]
    if missing:
        raise SystemExit(f"render: body files missing in {body}: {', '.join(missing)}")
    png = evidence / "tokens.png"
    if not png.exists():
        raise SystemExit(f"render: {png} missing; run `chart --evidence {evidence}` first")
    facts = json.loads((evidence / "facts.json").read_text())
    cap = evidence / "chart-caption.txt"
    g = facts.get("next_gate")
    meta = [f"{facts['days_to_deadline']} days to the IROS 2027 deadline"]
    if g:
        if g["days"] < 0:
            meta.append(f"gate {g['gate']} due {g['long']}, {-g['days']} days overdue, not yet reviewed")
        else:
            meta.append(f"next gate {g['gate']} on {g['long']}, in {g['days']} days")
    meta.append(f"repository at {facts['head']}")
    part = lambda f: (body / f).read_text(encoding="utf-8").strip()
    return Template(template.read_text(encoding="utf-8")).substitute(
        long_date=html_escape(facts["long_date"]),
        day=facts["day"],
        meta=" &middot; ".join(html_escape(m) for m in meta),
        headline=part("headline.html"),
        short=part("short.html"),
        human=part("human.html"),
        changed=part("changed.html"),
        tomorrow=part("tomorrow.html"),
        terms=part("terms.html"),
        chart_src="data:image/png;base64," + base64.b64encode(png.read_bytes()).decode("ascii"),
        caption=html_escape(cap.read_text().strip()) if cap.exists() else "",
    )


def print_pdf(html: Path, pdf: Path) -> None:
    if not Path(CHROME).exists() and not shutil.which(CHROME):
        raise SystemExit(f"render: {CHROME} not found; the HTML is at {html}")
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
           "--run-all-compositor-stages-before-draw", "--virtual-time-budget=5000",
           f"--print-to-pdf={pdf}", html.resolve().as_uri()]
    if pdf.exists():
        pdf.unlink()
    r = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=180)
    if r.returncode != 0 or not pdf.exists():
        raise SystemExit(f"render: chrome failed ({r.returncode}): {r.stderr.strip()[-1500:]}")


def render(evidence: Path, body: Path, out_dir: Path, pdf: bool = True) -> int | None:
    out_dir.mkdir(parents=True, exist_ok=True)
    html = out_dir / "report.html"
    html.write_text(build_html(evidence, body), encoding="utf-8")
    if not pdf:
        print(f"render: {html}")
        return None
    target = out_dir / "report.pdf"
    print_pdf(html, target)
    pages = pdf_pages(target)
    print(f"render: {html} and {target}, {pages} page{'s' if pages != 1 else ''}")
    if pages > 2:
        raise SystemExit(f"render: {pages} pages, more than 2: shorten the body files in {body} "
                         "(limits in scripts/daily_report/WRITER_BRIEF.md)")
    return pages


# --- cli -------------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="daily_report", description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    pg = sub.add_parser("gather", help="collect the day's evidence into a work folder")
    pg.add_argument("--date", default=date.today().isoformat())
    pg.add_argument("--out", type=Path)
    pg.add_argument("--repo", type=Path, default=REPO, help="checkout to read git, decisions and the plan from")
    pc = sub.add_parser("chart", help="draw tokens.png and chart-caption.txt from tokens.csv")
    pc.add_argument("--evidence", type=Path, required=True)
    pc.add_argument("--out", type=Path)
    pr = sub.add_parser("render", help="fill the HTML template with the writer's body files and print the PDF")
    pr.add_argument("--evidence", type=Path, required=True)
    pr.add_argument("--body", type=Path, required=True)
    pr.add_argument("--out-dir", type=Path, required=True)
    pr.add_argument("--no-pdf", action="store_true", help="write report.html only")
    a = p.parse_args(argv)
    if a.cmd == "gather":
        d = date.fromisoformat(a.date)
        out = a.out or CACHE / d.isoformat()
        gather(d, out, repo=a.repo.resolve())
        print(f"gather: evidence for {d.isoformat()} in {out}")
    elif a.cmd == "chart":
        out = a.out or a.evidence / "tokens.png"
        chart(a.evidence, out)
        print(f"chart: {out}; caption in {a.evidence / 'chart-caption.txt'}")
    else:
        render(a.evidence, a.body, a.out_dir, pdf=not a.no_pdf)
    return 0


if __name__ == "__main__":
    sys.exit(main())
