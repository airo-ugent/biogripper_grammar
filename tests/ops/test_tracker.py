import shutil
from datetime import date
from pathlib import Path

import openpyxl
import pytest
from typer.testing import CliRunner

from biogripper.ops.tracker import REQUEST_COLUMNS, STATUSES, TASK_COLUMNS, Tracker

ROOT = Path(__file__).resolve().parents[2]
LIVE = ROOT / "docs" / "tasks.xlsx"
PLAN_README = ROOT / "docs" / "plans" / "README.md"


def test_tracker_roundtrip(tmp_path):
    t = Tracker(tmp_path / "tasks.xlsx"); t.create(["4", "4b", "5"])
    t.set_status("4b", "in progress", "Slack templates written")
    rows = {r["task"]: r for r in Tracker(tmp_path / "tasks.xlsx").rows()}
    # the plan's draft said "open"; the tracker's status vocabulary has "not started"
    assert rows["4b"]["status"] == "in progress" and rows["5"]["status"] == "not started"
    assert rows["4b"]["progress_notes"] == "Slack templates written"
    assert rows["4b"]["last_update"] == date.today().isoformat()


def test_create_builds_three_sheets_with_live_headers(tmp_path):
    t = Tracker(tmp_path / "tasks.xlsx"); t.create(["1"])
    wb = openpyxl.load_workbook(tmp_path / "tasks.xlsx")
    assert wb.sheetnames == ["Tasks", "Gates", "Requests"]
    live = openpyxl.load_workbook(LIVE)
    for name in wb.sheetnames:
        assert [c.value for c in wb[name][1]] == [c.value for c in live[name][1]]
    with pytest.raises(FileExistsError):
        t.create(["2"])


def test_rows_reads_live_tasks_sheet():
    rows = Tracker(LIVE).rows()
    assert list(rows[0]) == ["task", "title", "phase", "gate", "due", "owner", "agents_and_jobs",
                             "status", "progress_notes", "blocked_by", "last_update"]
    by_id = {r["task"]: r for r in rows}
    assert "4b" in by_id and by_id["4b"]["gate"] == "G0"
    assert all(r["status"] in STATUSES for r in rows)


def test_set_status_rejects_bad_status_and_unknown_task(tmp_path):
    t = Tracker(tmp_path / "tasks.xlsx"); t.create(["4"])
    with pytest.raises(ValueError, match="status"):
        t.set_status("4", "open")
    with pytest.raises(KeyError):
        t.set_status("99", "done")


def test_set_status_keeps_layout_of_live_copy(tmp_path):
    p = tmp_path / "tasks.xlsx"; shutil.copy(LIVE, p)
    before = openpyxl.load_workbook(p)
    Tracker(p).set_status("5", "blocked", "waiting for Task 4")
    after = openpyxl.load_workbook(p)
    assert after.sheetnames == before.sheetnames
    for name in before.sheetnames:
        assert after[name].max_column == before[name].max_column
        assert after[name].max_row == before[name].max_row
        assert after[name].freeze_panes == before[name].freeze_panes
    row = next(r for r in Tracker(p).rows() if r["task"] == "5")
    assert (row["status"], row["progress_notes"]) == ("blocked", "waiting for Task 4")
    other = {r["task"]: r for r in Tracker(p).rows()}["6"]
    assert other == {r["task"]: r for r in Tracker(LIVE).rows()}["6"]


def test_sync_from_plan_readme_adds_missing_only(tmp_path):
    t = Tracker(tmp_path / "tasks.xlsx"); t.create(["4b"])
    t.set_status("4b", "review", "kept")
    added = t.sync_from_plan_readme(PLAN_README)
    rows = {r["task"]: r for r in t.rows()}
    assert "4b" not in added and "5" in added and "14b" in added and "1 to 3" in added
    assert rows["4b"]["status"] == "review" and rows["4b"]["progress_notes"] == "kept"
    assert rows["5"]["status"] == "not started" and rows["5"]["gate"] == "G0"
    assert rows["5"]["owner"] == "sim-engineer"
    assert rows["5"]["title"].startswith("Sim back-end spike")
    assert rows["3b"]["status"] == "done"
    assert t.sync_from_plan_readme(PLAN_README) == []


def test_sync_on_live_copy_adds_nothing(tmp_path):
    p = tmp_path / "tasks.xlsx"; shutil.copy(LIVE, p)
    n = len(Tracker(p).rows())
    assert Tracker(p).sync_from_plan_readme(PLAN_README) == []
    assert len(Tracker(p).rows()) == n


def test_requests_add_and_close(tmp_path):
    p = tmp_path / "tasks.xlsx"; shutil.copy(LIVE, p)
    t = Tracker(p)
    n = len(t.requests())
    assert list(t.requests()[0]) == ["opened", "channel", "request", "asked_of", "status",
                                     "answer", "closed"]
    k = t.add_request("GPU for the Genesis spike, 40 GB, 3 h", "Raman")
    assert k == n + 1
    reqs = t.requests()
    assert reqs[-1]["status"] == "open" and reqs[-1]["channel"] == "#request"
    assert reqs[-1]["opened"] == date.today().isoformat()
    t.close_request("Genesis spike", "Qwen stopped (Raman, 20:05)")
    last = t.requests()[-1]
    assert last["status"] == "answered" and last["answer"].startswith("Qwen stopped")
    assert last["closed"] == date.today().isoformat()
    t.close_request(1, "yes, 0.75 m", status="answered")
    assert t.requests()[0]["answer"] == "yes, 0.75 m"
    with pytest.raises(KeyError):
        t.close_request("no such request", "x")


def test_column_constants_match_live():
    live = openpyxl.load_workbook(LIVE)
    assert [c.value for c in live["Tasks"][1]] == TASK_COLUMNS
    assert [c.value for c in live["Requests"][1]] == REQUEST_COLUMNS


def test_cli_tracker_set_show_sync(tmp_path):
    from biogripper.cli import app

    p = tmp_path / "tasks.xlsx"; Tracker(p).create(["4b"])
    r = CliRunner()
    res = r.invoke(app, ["ops", "tracker", "set", "4b", "done", "--note", "merged", "--path", str(p)])
    assert res.exit_code == 0, res.output
    res = r.invoke(app, ["ops", "tracker", "sync", "--path", str(p), "--readme", str(PLAN_README)])
    assert res.exit_code == 0 and "added" in res.output
    res = r.invoke(app, ["ops", "tracker", "show", "--path", str(p), "--status", "done"])
    assert res.exit_code == 0 and "4b" in res.output and "merged" in res.output
    res = r.invoke(app, ["ops", "tracker", "set", "4b", "finished", "--path", str(p)])
    assert res.exit_code != 0
