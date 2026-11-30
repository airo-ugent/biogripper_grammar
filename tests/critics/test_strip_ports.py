"""Readiness `strip_ports` (docs/decisions/2026-10-21-strip-port-readiness.md): the strip's
diagonal plus 2 x 0.15 mm play fits every tendon port on its route, the failing port named; the
spool's port read as the horn interface; the spool moment arm r + t / 2 in the servo rule."""

import copy
import json
import math
import pathlib
from types import SimpleNamespace

import pytest

from biogripper.critics.readiness import (
    interface_of,
    load_servo_specs,
    readiness,
    rule_servo,
    rule_strip_ports,
)
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import STRIP_PLAY_MM, strip_section_mm
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def strip_design(ch: float, spool_params: dict | None = None) -> Design:
    raw = json.loads(FIX.read_text())
    for f in raw["fingers"]:
        for t in f.get("tendons", []):
            t["route"]["params"]["tendon"] = "tpu_strip"
            t["route"]["params"]["channel_mm"] = ch
            t["actuator"]["params"].update(spool_params or {})
    raw.pop("design_id", None)
    return Design.model_validate(raw)


def _channels(section, diameters):
    ports = [{"name": f"tendon_{io}", "kind": "tendon", "point": [0.0, 0.0, 0.0], "diameter_mm": dia}
             for dia in diameters for io in ("in", "out")]
    return {"fingers": [{"finger": 0, "segments": [{"part": "f0_seg00", "brick": "vertebra", "ports": ports}],
                         "strip_tendons": [{"tendon": 0, "channel_mm": 4.5, "section_mm": list(section)}]}]}


def test_no_strip_passes():
    (r,) = rule_strip_ports({"fingers": [{"finger": 0, "segments": []}]})
    assert r.status == "pass" and "no tpu_strip" in r.detail
    (r,) = rule_strip_ports(None)
    assert r.status == "pending"


def test_segment_ports_without_design_pending_and_failing_port_named():
    w, t = strip_section_mm(4.5)
    need = math.hypot(w, t) + 2 * STRIP_PLAY_MM
    (r,) = rule_strip_ports(_channels((w, t), [4.5]))
    assert r.status == "pending" and "no design" in r.detail and r.value == pytest.approx(4.5 - need, abs=1e-3)
    (r,) = rule_strip_ports(_channels((w, t), [4.5, 4.0]))
    assert r.status == "fail" and "f0_seg00 tendon_in 4.00 mm" in r.detail and f"{need:.2f} mm" in r.detail


@pytest.fixture(scope="module")
def strip_build(reg, tmp_path_factory):
    from biogripper.compiler.cad.assemble import compile_design

    d = strip_design(4.5)
    root = tmp_path_factory.mktemp("strip")
    res = compile_design(d, reg, root=root, finger=0)
    return res, json.loads((root / d.design_id / "channels.json").read_text()), d


def test_compiled_strip_passes_at_the_widened_palm_hole(strip_build, reg):
    # until 2026-10-21 the palm's 3 mm hole failed every strip design; the palm now cuts the
    # strip's diagonal plus 2 x 0.15 mm, 4.48 mm at a 4.5 mm channel
    # (docs/decisions/2026-10-21-palm-strip-hole.md)
    res, ch, d = strip_build
    (r,) = rule_strip_ports(ch, d, reg)
    n_seg = sum(len(s["ports"]) for s in ch["fingers"][0]["segments"])
    assert r.status == "pass" and f"through {n_seg + 5} ports" in r.detail, r.detail  # + root in and out, tip in, palm hole, drum
    need = math.hypot(*strip_section_mm(4.5)) + 2 * STRIP_PLAY_MM
    assert r.value == pytest.approx(4.48 - need, abs=1e-3)          # the palm hole is the tightest
    rep = readiness(res, None, None, None, None, None, reg, load_servo_specs(), channels=ch, design=d, run_ik=False)
    assert "strip_ports" not in rep.failing()


def test_a_cord_palm_hole_still_fails_a_strip(strip_build, reg):
    _, ch, d = strip_build
    d = d.model_copy(deep=True)
    for f in d.fingers:                       # the palm sized for cord routes, the strip in the channels
        for tn in f.tendons:
            tn.route.params["tendon"] = "nylon_0_7"
    (r,) = rule_strip_ports(ch, d, reg)
    assert r.status == "fail" and "hub tendon hole of f0_root 3.00 mm" in r.detail and "4.48 mm" in r.detail


def test_round_drum_with_strip_fails_named_as_horn_interface(reg):
    d = strip_design(4.5, {"pulley": "round"})
    ch = {"fingers": [{"finger": 0, "segments": [],
                       "strip_tendons": [{"tendon": 0, "channel_mm": 4.5, "section_mm": list(strip_section_mm(4.5))}]}]}
    (r,) = rule_strip_ports(ch, d, reg)
    assert r.status == "fail" and "f0_spool0 drum (round pulley, on the dxl_horn interface)" in r.detail


def test_spool_port_read_as_horn_interface(reg):
    assert reg["spool"].ports["mech_in"] == "m3insert"        # the YAML name stays until Task 22
    assert interface_of("spool", "mech_in", reg) == "dxl_horn"
    assert interface_of("palm", "mech_out", reg) == reg["palm"].ports.get("mech_out")


def test_servo_limit_uses_the_strip_moment_arm(reg):
    d = strip_design(4.5)
    res = SimpleNamespace(bom=[{"part": "f0_servo0", "brick": "spool", "qty": 1, "material": "xl330_m288"}])
    (r,) = rule_servo(res, {"tendon_force_n": 20.0}, load_servo_specs(), d, reg)
    t = strip_section_mm(4.5)[1]
    assert r.limit == pytest.approx(round(0.6 * 0.52 / ((10.0 + t / 2) / 1000), 2))
    assert "10.75 mm moment arm (flat drum)" in r.detail
    cord = Design.model_validate_json(FIX.read_text())
    (r,) = rule_servo(copy.deepcopy(res), {"tendon_force_n": 20.0}, load_servo_specs(), cord, reg)
    assert r.limit == pytest.approx(31.2)
