"""Readiness critic (plan Task 22): stand-in results for pass and for each failing rule, and the
real vertebral fixture compiled to a finger build."""
import copy
import json
import pathlib
from types import SimpleNamespace

import pytest
from typer.testing import CliRunner

from biogripper.critics.readiness import (
    guide_markdown,
    guide_template,
    load_servo_specs,
    readiness,
    write_guide,
)
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design

FIXTURE = pathlib.Path("tests/fixtures/vertebral_3finger.json")
GUIDE_OK = "# Guide\n\n### 01 Press inserts\n\nPress them flush.\n"


def _part(name, brick, material="tpu95a", mass=2.0):
    return SimpleNamespace(name=name, brick=brick, material=material, mass_g=mass, stl="", orientation="flat")


def _port(name, kind, x):
    return {"name": name, "kind": kind, "point": [x, 0.0, -2.0], "dir": [1.0, 0.0, 0.0]}


@pytest.fixture
def fx():
    """A whole two-segment, one-finger gripper whose every rule passes."""
    parts = [_part("mount", "iso50", "pla", 15), _part("hub", "palm", "pla", 40),
             _part("f0_root", "finger_root", "petg", 5), _part("f0_seg00", "vertebra"),
             _part("f0_seg01", "vertebra"), _part("f0_tip", "pad_plain"), _part("f0_spool0", "spool", "pla", 2)]
    bom = [{"part": p.name, "brick": p.brick, "qty": 1, "material": p.material, "mass_g": p.mass_g} for p in parts]
    bom += [{"part": "f0_tendon0", "brick": "route", "qty": 1, "material": "nylon_0_7", "mass_g": 0.5},
            {"part": "f0_servo0", "brick": "spool", "qty": 1, "material": "xl330_m288", "mass_g": 18.0},
            {"part": "heat_set_insert_m3", "brick": "interface", "qty": 6, "material": "brass", "mass_g": 1.8}]
    compile_res = SimpleNamespace(design_id="abc123", parts=parts, bom=bom, inserts=6, mass_g=0.0, missing=[])
    per_part = [{"part": p.name, "material": p.material, "grams": p.mass_g + 0.2, "support_g": 0.1} for p in parts]
    slice_res = SimpleNamespace(status="ok", time_s=6 * 3600, grams=80.0, support_g=0.7, per_part=per_part, reason="")
    channels = {"fingers": [{"finger": 0, "segments": [
        {"part": "f0_seg00", "brick": "vertebra", "ports": [_port("tendon_in", "tendon", 0), _port("tendon_out", "tendon", 10)]},
        {"part": "f0_seg01", "brick": "vertebra", "ports": [_port("tendon_in", "tendon", 10), _port("tendon_out", "tendon", 20)]},
    ]}]}
    reg = load_registry()
    library = {"iso50", "palm", "finger_root", "vertebra", "pad_plain", "spool", "route"}
    for b in library:
        reg[b] = reg[b].model_copy(update={"status": "printed_ok"})
    return {"compile_res": compile_res, "slice_res": slice_res, "dfm": {"status": "pass", "reasons": []},
            "sim_row": {"score": 0.7, "b3": 0.4, "tendon_force_n": 20.0, "dxl_peak_torque_nm": {}, "reach_failures": []},
            "library": library, "guide_text": GUIDE_OK, "reg": reg, "servo_specs": load_servo_specs(),
            "channels": channels, "fits": {m: {"pin": 0.2, "insert": 0.1} for m in ("pla", "petg", "tpu95a")},
            "prints_dir": "hardware/prints"}


def _rules(rep, name):
    return [r for r in rep.rules if r.rule == name]


def test_stand_in_passes(fx):
    rep = readiness(**fx)
    assert rep.status == "pass" and rep.ok, [r for r in rep.rules if r.status != "pass"]
    assert rep.print_time_h == 6.0 and rep.summary["printed_mass_g"] == 68.0
    assert rep.summary["total_mass_g"] == pytest.approx(68.0 + 0.5 + 18.0 + 1.8) and rep.summary["sim"] == {"score": 0.7, "b3": 0.4}


def test_printed_mass_over_400_fails(fx):
    fx["compile_res"].parts[1].mass_g = 400.0
    rep = readiness(**fx)
    (r,) = _rules(rep, "printed_mass")
    assert rep.status == "fail" and r.status == "fail" and "printed mass" in r.detail and r.value > 400


def test_total_mass_with_servos_over_1kg_fails(fx):
    fx["compile_res"].bom += [{"part": f"f0_seg{j:02d}_servo", "brick": "dxl_joint", "qty": 1,
                               "material": "xm430_w350", "mass_g": 82.0} for j in range(12)]
    rep = readiness(**fx)
    assert _rules(rep, "total_mass")[0].status == "fail" and _rules(rep, "printed_mass")[0].status == "pass"


def test_tendon_force_over_servo_margin_fails(fx):
    fx["sim_row"]["tendon_force_n"] = 40.0   # limit 0.6 x 0.52 N m / 10 mm = 31.2 N
    rep = readiness(**fx)
    (r,) = _rules(rep, "servo")
    assert rep.status == "fail" and r.status == "fail" and r.limit == pytest.approx(31.2) and "f0_servo0" in r.detail


def test_dxl_joint_torque_over_margin_fails(fx):
    fx["compile_res"].bom.append({"part": "f0_seg00_servo", "brick": "dxl_joint", "qty": 1,
                                  "material": "xl330_m288", "mass_g": 18.0})
    fx["sim_row"]["dxl_peak_torque_nm"] = {"f0_dxl0": 0.5}
    rep = readiness(**fx)
    bad = [r for r in _rules(rep, "servo") if r.status == "fail"]
    assert len(bad) == 1 and "f0_dxl0" in bad[0].detail and bad[0].limit == pytest.approx(0.312)


def test_servo_without_sim_is_pending_never_pass(fx):
    fx["sim_row"] = None
    rep = readiness(**fx, run_ik=False)
    assert all(r.status == "pending" for r in _rules(rep, "servo") + _rules(rep, "reach")) and rep.status == "warn"


def test_brick_outside_library_fails_with_name(fx):
    fx["library"] = {"iso50", "palm"}
    rep = readiness(**fx)
    (r,) = _rules(rep, "library")
    assert r.status == "fail" and "vertebra" in r.detail


def test_support_fraction_limit_per_material(fx):
    fx["slice_res"].per_part[3]["support_g"] = 0.3 * fx["slice_res"].per_part[3]["grams"]
    rep = readiness(**fx)
    assert any(r.status == "fail" and "tpu95a" in r.detail and "f0_seg00" in r.detail for r in _rules(rep, "support"))


def test_channel_gap_fails(fx):
    fx["channels"]["fingers"][0]["segments"][1]["ports"][0]["point"][0] += 0.5
    rep = readiness(**fx)
    (r,) = _rules(rep, "channels")
    assert r.status == "fail" and "f0_seg01" in r.detail and "0.50 mm" in r.detail


def test_cable_route_must_continue(fx):
    segs = fx["channels"]["fingers"][0]["segments"]
    segs[1]["ports"] += [_port("cable_in", "dxl3", 10), _port("cable_out", "dxl3", 20)]
    rep = readiness(**copy.deepcopy(fx))
    assert _rules(rep, "cables")[0].status == "fail" and "without cable_out" in _rules(rep, "cables")[0].detail
    segs[0]["ports"].append(_port("cable_out", "dxl3", 10))
    assert _rules(readiness(**fx), "cables")[0].status == "pass"


def test_unreachable_pose_from_sim_fails(fx):
    fx["sim_row"]["reach_failures"] = ["S4 pose 3"]
    rep = readiness(**fx)
    assert _rules(rep, "reach")[0].status == "fail" and "S4 pose 3" in _rules(rep, "reach")[0].detail


def test_unknown_guide_step_fails(fx):
    fx["guide_text"] = "1. Insert pins\n2. unknown"
    rep = readiness(**fx)
    assert _rules(rep, "guide")[0].status == "fail"


def test_missing_slice_warns(fx):
    fx["slice_res"] = None
    rep = readiness(**fx)
    assert rep.status == "warn" and not rep.ok and _rules(rep, "print_time")[0].status == "pending"


def test_guide_number_guard(fx):
    tmpl = guide_template(fx["compile_res"])
    k0, k1 = tmpl["sections"][:2]
    text, notes = guide_markdown(tmpl, {k0: "Press each insert flush with the iron.", k1: "Use 37 pins."})
    assert "Press each insert" in text and notes and "37" not in text
    assert any("unknown" in r.detail for r in readiness(**{**fx, "guide_text": text}).rules if r.rule == "guide")


class FakeQwen:
    model = "fake-qwen"

    def __init__(self):
        self.last_usage = {"prompt_tokens": 1, "completion_tokens": 1, "calls": 1}

    def json(self, system, user, schema):
        return {"sections": {k: "Seat it and check it moves freely." for k in json.loads(user)["sections"]}}


def test_write_guide_through_job(fx, tmp_path, monkeypatch):
    monkeypatch.setenv("BIOGRIPPER_USAGE", str(tmp_path / "usage.csv"))
    path, text, note = write_guide(fx["compile_res"], tmp_path, FakeQwen())
    assert path.exists() and "f0_spool0" in text and "unknown" not in text and note == "guide written by fake-qwen"
    assert "job:assembly-guide" in (tmp_path / "usage.csv").read_text()


@pytest.fixture(scope="module")
def finger_build(tmp_path_factory):
    from biogripper.compiler.cad.assemble import compile_design

    d = Design.model_validate_json(FIXTURE.read_text())
    reg = load_registry()
    root = tmp_path_factory.mktemp("t22")
    compile_design(d, reg, root=root, finger=0)
    return root / d.design_id / "compile.json", d, reg


def test_real_fixture_finger_build(finger_build):
    cj, d, reg = finger_build
    data = json.loads(cj.read_text())
    res = SimpleNamespace(**{**data, "parts": [SimpleNamespace(**p) for p in data["parts"]]})
    ch = json.loads((cj.parent / "channels.json").read_text())
    rep = readiness(res, None, None, None, None, None, reg, load_servo_specs(), channels=ch, design=d)
    assert rep.status == "warn" and rep.scope == "finger build" and not rep.failing()
    assert rep.summary["parts"] <= 60 and rep.summary["printed_mass_g"] < 400
    assert _rules(rep, "channels")[0].status == "pass" and _rules(rep, "cables")[0].status == "pass"
    (servo,) = _rules(rep, "servo")
    assert servo.status == "pending" and "static estimate" in servo.detail
    (reach,) = _rules(rep, "reach")
    assert reach.status == "pending" and "PLACEHOLDER" in reach.detail


def test_cli_on_fixture_without_qwen(finger_build, monkeypatch):
    from biogripper.cli import app

    cj, _, _ = finger_build
    monkeypatch.delenv("QWEN_BASE_URL", raising=False)
    r = CliRunner().invoke(app, ["readiness", str(cj), "--design", str(FIXTURE), "--guide", "--no-ik"])
    assert r.exit_code == 0, r.output
    assert "readiness: warn" in r.output and "QWEN_BASE_URL unset" in r.output
    assert json.loads((cj.parent / "readiness.json").read_text())["status"] == "warn"
