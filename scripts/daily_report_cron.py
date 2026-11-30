"""Cron fallback for the daily report: runs at 18:45 and does nothing if today's report is already posted.

    crontab: 45 18 * * * cd ~/projects/biogripper_grammar && ~/.local/bin/uv run --env-file ~/.config/biogripper/env python scripts/daily_report_cron.py >> ~/.cache/daily-report/cron.log 2>&1

Why: from 2026-10-28 the report depended on the orchestrator session being alive; the session was
down from 2026-10-28 evening to 2026-11-03 and five reports were missed (Elias, #general
2026-10-30). Decision: docs/decisions/2026-10-28-daily-report-opus.md, update of 2026-11-03.

Steps, when ~/reports/<date>-biobricks-report.pdf does not exist yet:
1. `daily_report.py gather` and `chart` into ~/.cache/daily-report/<date>/.
2. A headless Opus writer (`claude -p`, tools Read and Write only) writes the six body fragments
   from scripts/daily_report/WRITER_BRIEF.md.
3. `daily_report.py render`; if it refuses (more than two pages) the writer gets one retry with
   the instruction to cut changed.html.
4. The HTML and the PDF are posted to #reports with the headline, using the orchestrator's own
   Slack bot token (read from ~/.claude/channels/slack/.env, never printed), and archived to
   ~/reports/. A usage row is logged.
If any step fails, a short plain warning goes to #reports instead, so a missing report is visible.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
HOME = Path.home()
REPORTS = HOME / "reports"
CACHE = HOME / ".cache" / "daily-report"
SLACK_ENV = HOME / ".claude" / "channels" / "slack" / ".env"
CHANNEL = "C0C8BHSLL7R"  # #reports
CLAUDE = str(HOME / ".local" / "bin" / "claude")
MODEL = "claude-opus-5-5"
PY = [sys.executable, str(HERE / "daily_report.py")]


def log(msg: str) -> None:
    print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}", flush=True)


def slack_token() -> str:
    for line in SLACK_ENV.read_text().splitlines():
        if line.startswith("SLACK_BOT_TOKEN="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("no SLACK_BOT_TOKEN in the orchestrator's Slack config")


def slack_call(method: str, token: str, data: dict | None = None, form: bool = False) -> dict:
    url = f"https://slack.com/api/{method}"
    if form:
        body = urllib.parse.urlencode(data or {}).encode()
        ctype = "application/x-www-form-urlencoded"
    else:
        body = json.dumps(data or {}).encode()
        ctype = "application/json; charset=utf-8"
    req = urllib.request.Request(url, data=body, headers={"Authorization": f"Bearer {token}",
                                                          "Content-Type": ctype})
    with urllib.request.urlopen(req, timeout=60) as r:
        out = json.loads(r.read())
    if not out.get("ok"):
        raise RuntimeError(f"slack {method}: {out.get('error')}")
    return out


def slack_post(token: str, text: str) -> str:
    return slack_call("chat.postMessage", token, {"channel": CHANNEL, "text": text})["ts"]


def slack_upload(token: str, path: Path, thread_ts: str) -> None:
    size = path.stat().st_size
    up = slack_call("files.getUploadURLExternal", token, {"filename": path.name, "length": size}, form=True)
    req = urllib.request.Request(up["upload_url"], data=path.read_bytes(), method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        r.read()
    slack_call("files.completeUploadExternal", token,
               {"files": [{"id": up["file_id"], "title": path.name}], "channel_id": CHANNEL,
                "thread_ts": thread_ts})


def writer(evidence: Path, body: Path, extra: str = "") -> float:
    brief = (HERE / "daily_report" / "WRITER_BRIEF.md").read_text()
    prompt = (f"{brief}\n\n## Tonight's run\n\nEvidence folder: {evidence}\nBody folder (write the six "
              f"files here): {body}\nYou have Read and Write only; do not try to run render, the cron "
              f"does it. The orchestrator session did not produce today's report, so this is the cron "
              f"fallback: write only from the evidence.{extra}\nReply with the headline and any glossary gaps.")
    body.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    res = subprocess.run([CLAUDE, "-p", prompt, "--model", MODEL, "--allowedTools", "Read", "Write",
                          "--permission-mode", "acceptEdits", "--add-dir", str(evidence), str(body)],
                         cwd=str(REPO), capture_output=True, text=True, timeout=1800)
    log(f"writer exit {res.returncode}; reply: {res.stdout.strip()[:800]}")
    if res.returncode != 0:
        raise RuntimeError(f"writer failed: {res.stderr.strip()[:400]}")
    return time.time() - t0


def main() -> int:
    import os
    today = os.environ.get("DR_DATE") or date.today().isoformat()
    dry = bool(os.environ.get("DR_DRY"))  # test run: gather, write, render; no post, no archive
    pdf_final = REPORTS / f"{today}-biobricks-report.pdf"
    if pdf_final.exists():
        log(f"{pdf_final} exists: the orchestrator posted today's report, nothing to do")
        return 0
    token = slack_token()
    evidence = CACHE / today
    body = evidence / "body-cron"
    out = evidence / "out-cron"
    try:
        subprocess.run(PY + ["gather", "--date", today, "--out", str(evidence)], check=True, cwd=REPO)
        subprocess.run(PY + ["chart", "--evidence", str(evidence), "--out", str(evidence / "tokens.png")],
                       check=True, cwd=REPO)
        wall = writer(evidence, body)
        r = subprocess.run(PY + ["render", "--evidence", str(evidence), "--body", str(body), "--out-dir", str(out)],
                           cwd=REPO, capture_output=True, text=True)
        log(r.stdout.strip() + r.stderr.strip())
        if r.returncode != 0:
            wall += writer(evidence, body, extra=f"\nThe first render refused: {r.stderr.strip()[-300:]} "
                                                 "Cut changed.html and short.html until it fits two pages.")
            subprocess.run(PY + ["render", "--evidence", str(evidence), "--body", str(body), "--out-dir", str(out)],
                           check=True, cwd=REPO)
        if dry:
            log(f"dry run: rendered {out}, nothing posted")
            return 0
        headline = re.sub(r"<[^>]+>", "", (body / "headline.html").read_text()).strip()
        facts = json.loads((evidence / "facts.json").read_text())
        day = facts.get("day", "")
        ts = slack_post(token, f"*Daily report, day {day}, {today}* (written by the cron fallback: the "
                               f"orchestrator session did not post one)\n{headline}")
        for name in ("report.html", "report.pdf"):
            slack_upload(token, out / name, ts)
        REPORTS.mkdir(exist_ok=True)
        (REPORTS / f"{today}-biobricks-report.html").write_bytes((out / "report.html").read_bytes())
        pdf_final.write_bytes((out / "report.pdf").read_bytes())
        subprocess.run(["cp", "-r", str(body), str(REPORTS / f"{today}-biobricks-report-body")], check=True)
        from biogripper.agents.usage import log_usage  # noqa: E402  (repo package, uv env)
        log_usage("daily-report", "writer", MODEL, calls=1, wall_s=round(wall),
                  note="cron fallback writer (claude -p), report posted to #reports")
        log(f"posted {today} report, ts {ts}")
        return 0
    except Exception as exc:  # a visible warning beats a silent gap
        log(f"FAILED: {exc!r}")
        try:
            slack_post(token, f"*No daily report for {today}.* The orchestrator session did not post it and "
                              f"the cron fallback failed ({type(exc).__name__}). Log: "
                              f"`~/.cache/daily-report/cron.log` on Mammoet.")
        except Exception as exc2:
            log(f"warning post failed too: {exc2!r}")
        return 1


if __name__ == "__main__":
    sys.path.insert(0, str(REPO))
    raise SystemExit(main())
