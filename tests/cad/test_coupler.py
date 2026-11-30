"""`coupler` (docs/decisions/2026-10-20-palm-fit.md, section 3): one servo, one spool and a
floating yoke joining two or three finger tendons, in the palm's one XL330 bay."""

import json
import math
import pathlib

import pytest

from biogripper.compiler.cad.actuator import CouplerCAD, SpoolCAD
from biogripper.compiler.cad.assemble import compile_design
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import part_count
from biogripper.grammar.schema import Brick, Design

REG = load_registry()
CAD = CouplerCAD()
FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
TOL = 0.3


def params(**over) -> dict:
    p = with_defaults(Brick(type="coupler"), REG["coupler"])
    p.update(over)
    return p


@pytest.mark.parametrize("over", [{}, {"inputs": 2}, {"pitch_radius_mm": 10.0, "thickness_mm": 6.0},
                                  {"inputs": 2, "pitch_radius_mm": 4.0, "hole_mm": 2.0},
                                  {"spool_radius_mm": 15.0, "servo": "xm430_w350"}])
def test_parts_are_valid_with_their_boxes(over):
    p = params(**over)
    R, t, h = p["pitch_radius_mm"], p["thickness_mm"], p["hole_mm"]
    L = 2 * (R + (h + 1.2) / 2 + 2.0)
    W = L if p["inputs"] == 3 else h + 1.2 + 2 * 2.0
    parts = dict(CAD.parts(p))
    assert set(parts) == {"yoke", "spool"}
    for part in parts.values():
        assert part.is_valid and part.volume > 0
    bb = parts["yoke"].bounding_box().size
    assert abs(bb.X - W) < TOL and abs(bb.Y - L) < TOL and abs(bb.Z - t) < TOL
    sb, ref = parts["spool"].bounding_box().size, SpoolCAD().build(p).bounding_box().size
    assert (sb.X, sb.Y, sb.Z) == pytest.approx((ref.X, ref.Y, ref.Z), abs=1e-6)
    assert CAD.build(p).is_valid


def test_ports_one_per_input_at_the_finger_angles():
    for n in (2, 3):
        ports = CAD.channel_ports(params(inputs=n))
        ins = [q for q in ports if q["name"].startswith("tendon_in_")]
        assert len(ins) == n and [q["name"] for q in ports][-1] == "tendon_out"
        for k, q in enumerate(ins):
            a = math.radians(90 + 360 * k / n)
            assert q["point"][:2] == pytest.approx([6.0 * math.cos(a), 6.0 * math.sin(a)])
            assert q["dir"] == [0.0, 0.0, -1.0]


def test_pull_and_equalising_travel():
    # XL330 stall torque 0.52 N m at 5 V (hardware/servos.yaml) over a 10 mm spool
    assert CAD.pull_n(params(inputs=3)) == pytest.approx(52.0 / 3, abs=0.1)
    assert CAD.pull_n(params(inputs=2)) == pytest.approx(26.0, abs=0.1)
    assert CAD.equalise_mm(params(inputs=2)) == pytest.approx(6.0)
    assert CAD.equalise_mm(params(inputs=3)) == pytest.approx(4.5)


def test_check():
    assert CAD.check(params()) == []
    assert any("tendon hole" in m for m in CAD.check(params(hole_mm=0.9)))
    assert any("centre one" in m for m in CAD.check(params(pitch_radius_mm=3.0)))
    assert any("coupler spool" in m for m in CAD.check(params(spool_radius_mm=5.0)))


def _coupled(n_seg: int | None = 2) -> Design:
    d = Design.model_validate_json(FIX.read_text())
    d.hub.params["diameter_mm"] = 78
    for f in d.fingers:
        if n_seg is not None:
            f.segments = f.segments[:n_seg]
            f.locks = [lk for lk in f.locks if lk.after < n_seg - 1]
        for t in f.tendons:
            t.actuator = Brick(type="coupler")
    return d


def test_coupled_design_compiles_with_one_servo_and_no_bay_warning(tmp_path):
    from biogripper.critics.dfm import dfm_raw
    from biogripper.grammar.validate import validate

    d = _coupled()
    res = compile_design(d, REG, root=tmp_path)
    names = {p.name for p in res.parts}
    assert {"hub_coupler_yoke", "hub_coupler_spool"} <= names
    assert not any("_spool" in n and n.startswith("f") for n in names)
    servos = [b for b in res.bom if str(b.get("part", "")).endswith("servo") or "_servo" in str(b.get("part", ""))]
    assert [b["part"] for b in servos] == ["hub_coupler_servo"]
    assert res.geometry == [] and not any("XL330 bay" in w for w in res.geometry_warnings)
    assert part_count(d, REG) == len(res.parts)
    r = validate(d, REG)
    assert r.part_count == len(res.parts) and r.insert_count == res.inserts
    # the whole fixture: the only errors are the brick's status (a template, not in the library)
    r = validate(_coupled(None), REG)
    assert r.errors and all("coupler has status template" in e for e in r.errors), r.errors
    data = json.loads((tmp_path / d.design_id / "compile.json").read_text())
    raw = dfm_raw(data, {"status": "unavailable", "reason": "not sliced in this test"}, REG,
                  samples=50)
    rows = {row["part"]: row for row in raw["parts"]}
    for n in ("hub_coupler_yoke", "hub_coupler_spool"):
        assert "error" not in rows[n] and rows[n]["watertight"], n
        assert rows[n]["overhang_fraction"] < 0.25, (n, rows[n]["overhang_fraction"])


def test_coupler_rules_in_the_validator():
    from biogripper.grammar.validate import validate

    d = _coupled(None)
    d.fingers[0].tendons[0].actuator = Brick(type="coupler", params={"inputs": 2})
    errs = validate(d, REG).errors
    assert any("different coupler parameters" in e for e in errs), errs
    assert any("inputs 2 but 3 coupled tendons" in e for e in errs), errs
    d = _coupled(None)
    for f in d.fingers[1:]:  # one coupled tendon and two spools
        f.tendons[0].actuator = Brick(type="spool")
    errs = validate(d, REG).errors
    assert any("joins one tendon" in e for e in errs), errs


def test_coupons_expand_and_build(tmp_path):
    from biogripper.compiler.cad.coupons import build_coupon, expand

    cs = [c for c in expand(reg=REG)[0] if c.family == "coupler"]
    assert sorted(c.id for c in cs) == ["cp_n2_r6", "cp_n3_r10", "cp_n3_r6", "cp_n3_r6_pla",
                                        "cp_n3_r6_strip"]   # strip yoke, 2026-11-04
    assert [c.id for c in cs if c.held_out] == ["cp_n3_r6"]
    c = next(c for c in cs if c.id == "cp_n2_r6")
    recs = build_coupon(c, REG, tmp_path)
    assert sorted(r.name for r in recs) == ["cp_n2_r6__spool", "cp_n2_r6__yoke"]
    assert {r.material for r in recs} == {"petg"}
