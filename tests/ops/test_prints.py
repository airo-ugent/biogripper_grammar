import re
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from biogripper.ops.prints import PrintLog, load_print_log

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "hardware" / "prints" / "README.md"


def _readme_example() -> str:
    m = re.search(r"```yaml\n(.*?)```", README.read_text(), re.DOTALL)
    assert m, "no yaml block in hardware/prints/README.md"
    return m.group(1)


def test_confirmed_requires_human():
    with pytest.raises(ValueError, match="confirmed_by"):
        PrintLog(job="2026-10-28-a", design_id="abc", print_class="first_print", printer="h2d",
                 file="plate-pla.gcode.3mf", approved_by="Raman", status="confirmed_ok")


def test_trial_needs_design_id():
    with pytest.raises(ValueError, match="design_id"):
        PrintLog(job="2026-12-21-a", design_id="", print_class="trial", printer="h2d",
                 file="p.gcode.3mf", approved_by="Francis", status="printing")


def test_unknown_printer_rejected():
    with pytest.raises(ValueError):
        PrintLog(job="j", design_id="d", print_class="calibration", printer="p1s",
                 file="p.gcode.3mf", approved_by="Raman")


def test_readme_example_validates(tmp_path):
    p = tmp_path / "2026-10-28-a.yaml"
    p.write_text(_readme_example())
    log = load_print_log(p)
    assert log.status == "confirmed_ok" and log.confirmed_by == "Raman"
    assert log.design_id == "3f9c2a1b7e" and len(log.inspection) == 3
    assert log.inspection[0].measured_mm == 2.9


def test_load_rejects_unknown_key(tmp_path):
    d = yaml.safe_load(_readme_example()); d["colour"] = "red"
    p = tmp_path / "x.yaml"; p.write_text(yaml.safe_dump(d))
    with pytest.raises(ValueError):
        load_print_log(p)


def test_cli_print_log_check(tmp_path):
    from biogripper.cli import app

    good = tmp_path / "good.yaml"; good.write_text(_readme_example())
    d = yaml.safe_load(_readme_example()); d["confirmed_by"] = None
    bad = tmp_path / "bad.yaml"; bad.write_text(yaml.safe_dump(d))
    r = CliRunner()
    res = r.invoke(app, ["ops", "print-log", "check", str(good)])
    assert res.exit_code == 0 and "ok" in res.output
    res = r.invoke(app, ["ops", "print-log", "check", str(good), str(bad)])
    assert res.exit_code == 1 and "confirmed_by" in res.output


def test_confirmed_requires_a_named_approver():
    with pytest.raises(ValueError, match="approvers"):
        PrintLog(job="2026-10-28-a", design_id="abc", print_class="first_print", printer="h2d",
                 file="plate-pla.gcode.3mf", approved_by="Raman", status="confirmed_ok", confirmed_by="orchestrator")
    log = PrintLog(job="2026-10-28-a", design_id="abc", print_class="first_print", printer="h2d",
                   file="plate-pla.gcode.3mf", approved_by="Raman", status="confirmed_ok", confirmed_by="Raman Talwar",
                   snapshots=["s/plate-clear.jpg", "s/layer-3.jpg", "s/final.jpg"])
    assert "inspection: no calliper measurement yet" in log.pending()


SNAPS = ["state/prints/j/plate-clear.jpg", "state/prints/j/layer-3.jpg", "state/prints/j/final.jpg"]


@pytest.mark.parametrize("drop,role", [(0, "plate_clear"), (1, "layer_3"), (2, "final")])
def test_finished_needs_each_snapshot_role(drop, role):
    snaps = [s for i, s in enumerate(SNAPS) if i != drop]
    with pytest.raises(ValueError, match=role):
        PrintLog(job="j", design_id="d", print_class="first_print", printer="h2d", file="p.gcode.3mf",
                 approved_by="Raman", status="finished", snapshots=snaps)


def test_layer_below_three_does_not_count():
    with pytest.raises(ValueError, match="layer_3"):
        PrintLog(job="j", design_id="d", print_class="first_print", printer="h2d", file="p.gcode.3mf",
                 approved_by="Raman", status="finished",
                 snapshots=[SNAPS[0], "state/prints/j/layer-2.jpg", SNAPS[2]])


def test_printing_needs_no_snapshots_yet():
    PrintLog(job="j", design_id="d", print_class="first_print", printer="h2d", file="p.gcode.3mf",
             approved_by="Raman", status="printing", snapshots=[SNAPS[0]])


@pytest.mark.parametrize("log", sorted((ROOT / "hardware" / "prints").glob("20*.yaml")))
def test_committed_logs_validate(log):
    load_print_log(log)
