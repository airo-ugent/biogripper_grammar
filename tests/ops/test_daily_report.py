"""scripts/daily_report.py: token continuity with the old reporter, gather, chart, render."""
import importlib.util
import json
import shutil
from datetime import date, datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("daily_report", ROOT / "scripts" / "daily_report.py")
dr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dr)

OLD_CSV = Path.home() / ".cache" / "slack-reporter" / "2026-10-27" / "tokens.csv"
# the old reporter's cron run of 2026-10-27 built its evidence at 17:00:10Z (cron.log)
OLD_RUN = datetime.fromisoformat("2026-10-27T17:00:10+00:00")
SAMPLE = ROOT / "scripts" / "daily_report" / "sample-body"
CHROME = Path(dr.CHROME)


def _write_jsonl(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in records))


def _assistant(mid, ts, cr, inp, cc, out):
    return {"type": "assistant", "timestamp": ts,
            "message": {"id": mid, "usage": {"cache_read_input_tokens": cr, "input_tokens": inp,
                                             "cache_creation_input_tokens": cc, "output_tokens": out}}}


@pytest.fixture
def fake_sources(tmp_path):
    claude = tmp_path / "claude"
    _write_jsonl(claude / "s1.jsonl", [
        _assistant("m1", "2026-10-27T10:00:00Z", 1_000_000, 100, 900, 50),
        _assistant("m1", "2026-10-27T10:00:01Z", 1_000_000, 100, 900, 70),  # same message, second block
        {"type": "user", "timestamp": "2026-10-27T10:01:00Z", "message": {"content": "hi"}},
        _assistant("m2", "2026-10-27T23:30:00Z", 2_000_000, 0, 0, 1000),  # 00:30 CET on 28 Oct
    ])
    _write_jsonl(claude / "s1" / "subagents" / "a.jsonl", [_assistant("m3", "2026-10-28T09:00:00Z", 0, 500_000, 0, 1000)])
    qwen = tmp_path / "qwen"
    _write_jsonl(qwen / "token-usage-2026-10.jsonl", [
        {"localDate": "2026-10-28", "timestamp": "2026-10-28T09:00:00Z", "totalTokens": 3_000_000},
        {"localDate": "2026-10-01", "timestamp": "2026-10-01T09:00:00Z", "totalTokens": 9_000_000},  # before the start
    ])
    activity = tmp_path / "activity.jsonl"
    _write_jsonl(activity, [
        {"time": "2026-10-28T12:57:00Z", "direction": "in", "channel_name": "00--general", "thread_ts": "1793192220.1",
         "user": "Elias Nijs", "text": "x" * 4000},
        {"time": "2026-10-28T13:00:00Z", "direction": "out", "channel_name": "01--requests", "thread_ts": "1793192400.1",
         "user": "orchestrator", "text": "print approval?"},
        {"time": "2026-10-27T13:00:00Z", "direction": "out", "channel_name": "00--general", "thread_ts": "1",
         "user": "orchestrator", "text": "yesterday"},
    ])
    return claude, qwen, activity


def test_token_semantics_dedupe_local_date_and_qwen(fake_sources):
    claude, qwen, _ = fake_sources
    days = dr.token_days(claude, qwen, cache=None)
    assert days["2026-10-27"][:3] == [1_000_000, 1000, 50]  # first record of m1 only; cache creation counts as input
    assert days["2026-10-28"] == [2_000_000, 500_000, 2000, 3_000_000]
    assert "2026-10-01" not in days
    csv = dr.tokens_csv(date(2026, 10, 28), days).splitlines()
    assert csv[0] == dr.CSV_HEADER and csv[1].startswith("2026-10-03,1,") and len(csv) == 1 + 26
    assert csv[-1] == "2026-10-28,26,2.000,0.500,0.002,3.000,3.000,0.501,0.002,3.000"


@pytest.mark.skipif(not OLD_CSV.exists(), reason="old reporter's tokens.csv of 2026-10-27 not on this machine")
def test_tokens_continuous_with_old_reporter():
    old = {r["date"]: r for r in dr.read_tokens_csv(OLD_CSV)}
    new = {r["date"]: r for r in dr.read_tokens_csv_text(dr.tokens_csv(date(2026, 10, 27),
                                                                      dr.token_days(cache=None, until=OLD_RUN)))}
    for d in (date(2026, 10, 25), date(2026, 10, 26), date(2026, 10, 27)):
        for col in ("cr", "inp", "out", "qwen", "cum_cr", "cum_inp", "cum_out", "cum_qwen"):
            a, b = old[d][col], new[d][col]
            assert abs(a - b) <= 0.005 * max(abs(a), 1e-9) + 1e-9, (d, col, a, b)


def test_gather_writes_the_evidence(tmp_path, fake_sources):
    claude, qwen, activity = fake_sources
    out = dr.gather(date(2026, 10, 28), tmp_path / "ev", repo=ROOT, claude_dir=claude, qwen_dir=qwen,
                    activity=activity, cache=None)
    names = {p.name for p in out.iterdir()}
    assert {"facts.md", "facts.json", "decisions.md", "slack.md", "git.md", "plan.md", "tokens.csv",
            "tokens-summary.json", "glossary.md"} <= names
    facts = (out / "facts.md").read_text()
    assert "Wednesday 28 October 2026" in facts and "Project day: 26" in facts
    assert "Days to the IROS 2027 deadline (2027-03-01): 124" in facts and "**G0 (next)**" in facts
    assert "## docs/decisions/2026-10-28-sim-root-box-height.md" in (out / "decisions.md").read_text()
    slack = (out / "slack.md").read_text()
    assert slack.index("## #general") < slack.index("## #requests")
    assert "[HUMAN] Elias Nijs" in slack and "[... cut, 4000 characters in all]" in slack and "yesterday" not in slack
    plan = (out / "plan.md").read_text()
    assert "## Next milestones" in plan and "## Open requests for humans" in plan
    s = json.loads((out / "tokens-summary.json").read_text())
    assert s["today"]["qwen"] == 3.0 and s["next_gate"]["gate"] == "G0"
    assert (out / "glossary.md").read_text() == (ROOT / "docs" / "research" / "daily" / "glossary.md").read_text()


def test_glossary_covers_the_brief():
    text = (ROOT / "docs" / "research" / "daily" / "glossary.md").read_text()
    entries = [line for line in text.splitlines() if line.startswith("- **")]
    assert 28 <= len(entries) <= 45
    for term in ("Brick", "MAP-Elites", "Gate", "Coupon", "Silence rule", "Fin ray", "Qwen", "Robotiq 2F-85"):
        assert term in text


@pytest.fixture
def evidence(tmp_path, fake_sources):
    claude, qwen, activity = fake_sources
    out = dr.gather(date(2026, 10, 28), tmp_path / "ev", repo=ROOT, claude_dir=claude, qwen_dir=qwen,
                    activity=activity, cache=None)
    dr.chart(out, out / "tokens.png")
    return out


def test_chart_writes_png_and_caption(evidence):
    png = evidence / "tokens.png"
    assert png.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    from matplotlib.image import imread
    _h, w = imread(png).shape[:2]
    assert abs(w - round(16 / 2.54 * 200)) <= 2  # 16 cm at 200 dpi
    cap = (evidence / "chart-caption.txt").read_text()
    assert "Qwen 3.0 M" in cap and "Seven-day average" in cap and "gate G0 on 31 Oct" in cap
    assert "On 28 Oct (day 26) Claude used 2.5 M" in cap


def test_render_sample_body_html_and_pdf(evidence, tmp_path):
    out = tmp_path / "out"
    if not CHROME.exists():
        dr.render(evidence, SAMPLE, out, pdf=False)
    else:
        assert dr.render(evidence, SAMPLE, out) <= 2
        assert (out / "report.pdf").read_bytes()[:5] == b"%PDF-"
    html = (out / "report.html").read_text()
    assert "BioBricks &middot; Day 26" in html and "Wednesday 28 October 2026" in html
    assert 'src="data:image/png;base64,' in html and "$" not in html.split("<body>")[1].replace("&#36;", "")
    assert "http" not in html.split("</style>")[0]  # no external stylesheet or font


def test_render_refuses_missing_body(evidence, tmp_path):
    body = tmp_path / "body"
    shutil.copytree(SAMPLE, body)
    (body / "terms.html").unlink()
    with pytest.raises(SystemExit, match="terms.html"):
        dr.render(evidence, body, tmp_path / "out", pdf=False)


def test_page_count_fallback(tmp_path):
    pdf = tmp_path / "x.pdf"
    pdf.write_bytes(b"%PDF-1.4\n1 0 obj <</Type /Pages /Count 3>>\n2 0 obj <</Type /Page>>\n3 0 obj <</Type/Page>>\n")
    saved = dr.shutil.which
    dr.shutil.which = lambda name: None
    try:
        assert dr.pdf_pages(pdf) == 2
    finally:
        dr.shutil.which = saved
