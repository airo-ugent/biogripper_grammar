import csv

from biogripper.agents.usage import HEADER, log_qwen_task, log_usage, parse_footer

FOOTER = ("some output\n[qwen-task: files changed by qwen (git status):]\n"
          "[qwen-task: model=qwen3.8-flash-next mode=yolo session=abc-123 exit=0 full=/tmp/x.md]\n")


def test_parse_footer():
    f = parse_footer(FOOTER)
    assert f == {"model": "qwen3.8-flash-next", "mode": "yolo", "session": "abc-123", "exit": "0", "full": "/tmp/x.md"}
    assert parse_footer("no footer here") == {}


def test_log_qwen_task_row(usage_file):
    log_qwen_task(FOOTER, "G0", "task-15-codegen", wall_s=12.34)
    (row,) = csv.DictReader(usage_file.open())
    assert list(row) == HEADER
    assert row["model"] == "qwen3.8-flash-next" and row["calls"] == "1" and row["wall_s"] == "12.3"
    assert row["prompt_tokens"] == "" and "tokens_unreported" in row["note"] and "session=abc-123" in row["note"]


def test_log_qwen_task_reads_footer_file(tmp_path, usage_file):
    p = tmp_path / "out.txt"
    p.write_text(FOOTER)
    assert log_qwen_task(p, "G0", "r")["session"] == "abc-123"


def test_migrates_task4_header(usage_file):
    usage_file.write_text(",".join(HEADER[:-1]) + "\n2026-10-14T13:00:00+02:00,G0,x,m,1,2,3.0,n\n")
    log_usage("G0", "r", "m", 5, 6, 1)
    rows = list(csv.reader(usage_file.open()))
    assert rows[0] == HEADER and rows[1][-1] == "" and rows[2][-1] == "1" and len(rows[1]) == len(HEADER)
