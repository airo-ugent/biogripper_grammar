"""`coupler` with `tpu_strip` inputs (2026-11-04, docs/decisions/2026-11-04-coupler-strip-tendons.md):
the strip's yoke end is a widened tab pinned by a radial 2 mm dowel in a groove under a slot
through the yoke; one tendon kind per coupler."""

import json
import math
import pathlib

import pytest
from build123d import Vector

from biogripper.compiler.cad.actuator import (
    STRIP_TAB_HOLE_MM,
    STRIP_TAB_WALL_MM,
    CouplerCAD,
    strip_tab,
    strip_tab_mm,
)
from biogripper.compiler.cad.assemble import compile_design
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import (
    brick_contexts,
    coupler_context,
    part_count,
    strip_section_mm,
)
from biogripper.grammar.schema import Brick, Design

REG = load_registry()
CAD = CouplerCAD()
TOL = 0.3
FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


def params(n=3, w=3.9, **over) -> dict:
    p = with_defaults(Brick(type="coupler"), REG["coupler"])
    p.update(inputs=n, input_tendons=["tpu_strip"] * n, input_strip_w_mm=[w] * n)
    p.update(over)
    return p


def expected_box(n: int, R: float, w: float) -> tuple[float, float]:
    """(W, L) from the rule in the decision entry, computed here independently."""
    w_tab = max(w, 1.8 + 2 * 1.2)
    slot_r, slot_v = 1.5 + 0.4, w_tab + 0.4
    groove_r, groove_v = math.ceil(slot_r + 4.0) + 0.4, 2.1
    hr, hv = max(slot_r, groove_r) / 2, max(slot_v, groove_v) / 2
    if n >= 3:
        r_out = math.hypot(R + hr, hv) + 2.0
        return 2 * r_out, 2 * r_out
    reach = max(math.hypot(slot_r / 2, slot_v / 2), math.hypot(groove_r / 2, groove_v / 2))
    W = 2 * (reach + 2.0)
    return W, 2 * R + W


@pytest.mark.parametrize("n,R,w,t", [(3, 6.0, 3.3, 4.0), (3, 10.0, 4.4, 6.0), (3, 5.6, 6.0, 3.0),
                                     (2, 4.7, 3.3, 4.0), (2, 8.0, 4.4, 5.0)])
def test_strip_yoke_is_valid_with_its_box(n, R, w, t):
    p = params(n, w, pitch_radius_mm=R, thickness_mm=t)
    y = CAD.yoke(p)
    assert y.is_valid and y.volume > 0
    bb = y.bounding_box().size
    W, L = expected_box(n, R, w)
    assert abs(bb.X - W) < TOL and abs(bb.Y - L) < TOL and abs(bb.Z - t) < TOL
    assert CAD.check(p) == []
    assert CAD.build(p).is_valid


def test_slot_and_dowel_groove_are_cut():
    p = params(3, 3.9, pitch_radius_mm=6.0, thickness_mm=4.0)
    y = CAD.yoke(p)
    g = CAD.dims(p)
    for a in g["angles"]:
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        v = (-u[1], u[0])
        R = g["R"]
        # the slot through the yoke at the pitch point, along the tangent (the tab's width)
        for z in (-1.5, 0.0, 1.5):
            for s in (-2.0, 0.0, 2.0):
                pt = Vector(R * u[0] + s * v[0], R * u[1] + s * v[1], z)
                assert not y.is_inside(pt), (a, s, z)
        # the groove: open 0.5 mm into the -Z face radially out of the slot, solid 1.5 mm in
        r = R + 2.5
        assert not y.is_inside(Vector(r * u[0], r * u[1], -2.0 + 0.5))
        assert y.is_inside(Vector(r * u[0], r * u[1], -2.0 + 1.5))
        # beside the slot, past the groove's width, the yoke is solid
        assert y.is_inside(Vector(r * u[0] + 1.6 * v[0], r * u[1] + 1.6 * v[1], -2.0 + 0.5))


def test_strip_tab_rule():
    for w, w_tab in ((3.3, 4.2), (3.9, 4.2), (4.4, 4.4), (6.0, 6.0)):
        e = strip_tab_mm(w, 1.5, 4.0)
        assert e["w_tab"] == pytest.approx(w_tab)
        assert (e["w_tab"] - STRIP_TAB_HOLE_MM) / 2 >= STRIP_TAB_WALL_MM - 1e-9
        assert e["L_tab"] == pytest.approx(3.0 + 4.0 + 2.0)
        assert e["taper"] == pytest.approx((w_tab - w) / 2)
    part = strip_tab(3.3, 1.5, 4.0, 20.0)
    bb = part.bounding_box().size
    assert part.is_valid and abs(bb.X - 20.0) < TOL and abs(bb.Y - 4.2) < TOL and abs(bb.Z - 1.5) < TOL
    assert not part.is_inside(Vector(3.0, 0.0, 0.0))          # the dowel hole
    assert part.is_inside(Vector(3.0, 1.9, 0.0))              # the ligament beside it


def test_the_tab_passes_its_slot_and_the_dowel_spans_it():
    for w in (3.3, 4.4, 6.0):
        q = CAD.dims(params(3, w, pitch_radius_mm=7.0))["inputs"][0]
        assert q["slot"][1] == pytest.approx(q["tab"]["w_tab"] + 0.4)
        assert q["slot"][0] == pytest.approx(1.5 + 0.4)
        assert q["pin_len"] == 6 and q["groove"][0] - q["slot"][0] >= 2 * 2.0


def test_pitch_floor_and_checks():
    assert CAD.min_pitch_radius_mm(params(2, 3.3)) == pytest.approx(4.7)
    assert CAD.min_pitch_radius_mm(params(3, 3.3)) == pytest.approx(5.0)
    assert CAD.min_pitch_radius_mm(params(3, 4.4)) == pytest.approx(5.1)
    assert CAD.min_pitch_radius_mm(params(3, 6.0)) == pytest.approx(5.6)
    assert CAD.min_pitch_radius_mm(with_defaults(Brick(type="coupler"), REG["coupler"])) == pytest.approx(4.0)
    assert any("reaches the centre hole" in m for m in CAD.check(params(2, 3.3, pitch_radius_mm=4.6)))
    assert any("apart" in m for m in CAD.check(params(3, 4.4, pitch_radius_mm=5.0)))
    assert any("without a strip width" in m
               for m in CAD.check(params(3, 3.3, input_strip_w_mm=[3.3, None, 3.3])))
    with pytest.raises(ValueError):
        CAD.dims(params(3, 3.3, input_tendons=["tpu_strip", "kevlar", "tpu_strip"]))


def test_cord_yoke_unchanged_by_the_strip_code():
    base = with_defaults(Brick(type="coupler"), REG["coupler"])
    for n in (2, 3):
        p0 = {**base, "inputs": n}
        p1 = {**p0, "input_tendons": ["nylon_0_7"] * n}
        assert CAD.dims(p0) == CAD.dims(p1)
        assert CAD.yoke(p0).volume == pytest.approx(CAD.yoke(p1).volume, abs=1e-9)
        assert CAD.hardware(p0) == [] and CAD.strip_ends(p0) == [None] * n
        assert "inputs" not in CAD.dims(p0)


def test_hardware_ports_and_share():
    p = params(3, 3.9)
    assert [h["material"] for h in CAD.hardware(p)] == ["steel_dowel_2x6"] * 3
    ins = [q for q in CAD.channel_ports(p) if q["name"].startswith("tendon_in_")]
    assert all(q["shape"] == "slot" and q["slot_mm"] == [1.9, 4.6] for q in ins)
    out = next(q for q in CAD.channel_ports(p) if q["name"] == "tendon_out")
    assert out["diameter_mm"] == p["hole_mm"] and "shape" not in out
    # the floating yoke shares the pull equally, whatever the tendon kind
    assert CAD.pull_n(p) == pytest.approx(52.0 / 3, abs=0.1)


def _strip_coupled(channels=(4.5, 4.5, 4.5)) -> Design:
    d = Design.model_validate_json(FIX.read_text())
    d.hub.params["diameter_mm"] = 78
    for f, ch in zip(d.fingers, channels, strict=True):
        f.segments = f.segments[:2]
        f.locks = [lk for lk in f.locks if lk.after < 1]
        for t in f.tendons:
            t.route.params.update(tendon="tpu_strip", channel_mm=ch)
            t.actuator = Brick(type="coupler")
    return d


def test_coupler_context_follows_the_routes():
    d = _strip_coupled((4.0, 4.5, 5.0))
    c = coupler_context(d, REG)
    assert c == {"inputs": 3, "input_tendons": ["tpu_strip"] * 3,
                 "input_strip_w_mm": [strip_section_mm(x)[0] for x in (4.0, 4.5, 5.0)]}
    ctx = brick_contexts(d, REG, antagonists=False)
    assert ctx[id(d.fingers[0].tendons[0].actuator)]["input_strip_w_mm"] == [3.3, 3.9, 4.4]
    cord = Design.model_validate_json(FIX.read_text())
    for f in cord.fingers:
        for t in f.tendons:
            t.actuator = Brick(type="coupler")
    assert coupler_context(cord, REG) == {"inputs": 3}


def test_validator_one_kind_per_coupler():
    from biogripper.grammar.validate import validate

    errs = [e for e in validate(_strip_coupled(), REG).errors if "coupler" in e]
    assert errs and all("coupler has status template" in e for e in errs), errs
    d = _strip_coupled()
    d.fingers[1].tendons[0].route.params.update(tendon="nylon_0_7", channel_mm=1.5)
    errs = validate(d, REG).errors
    assert any("mixes tpu_strip and nylon_0_7" in e for e in errs), errs
    assert not any("takes nylon_0_7 tendons only" in e for e in errs)


def test_strip_coupled_design_compiles(tmp_path):
    from biogripper.grammar.validate import validate

    d = _strip_coupled((4.0, 4.5, 5.0))
    res = compile_design(d, REG, root=tmp_path)
    assert res.geometry == [], res.geometry
    names = {p.name for p in res.parts}
    assert {"hub_coupler_yoke", "hub_coupler_spool"} <= names
    assert part_count(d, REG) == len(res.parts) == validate(d, REG).part_count
    bom = {str(b["part"]): b for b in res.bom}
    assert [bom[f"coupler_strip_pin{k}"]["material"] for k in range(3)] == ["steel_dowel_2x6"] * 3
    for i, (w, w_tab) in enumerate(((3.3, 4.2), (3.9, 4.2), (4.4, 4.4))):
        row = bom[f"f{i}_tendon0"]
        assert row["section_mm"] == [w, 1.5]
        assert row["yoke_end"]["input"] == i and row["yoke_end"]["tab_mm"][0] == pytest.approx(w_tab)
    ch = json.loads((tmp_path / d.design_id / "channels.json").read_text())
    for fing in ch["fingers"]:
        (s,) = fing["strip_tendons"]
        assert s["yoke_end"]["dowel_mm"] == [2.0, 6]
    # the coupler's spool stays the round drum for the output cord
    spool = next(p for p in res.parts if p.name == "hub_coupler_spool")
    assert spool.volume_mm3 > 0
    assert not any(b.get("part") == "spool_anchor_pin" for b in res.bom)


def test_readiness_strip_strain_on_the_coupler():
    from biogripper.critics.readiness import rule_strip_strain

    (r,) = rule_strip_strain(_strip_coupled((4.0, 4.0, 4.0)), REG)
    # XL330 0.52 N m over the coupler's 10 mm drum shared by three, on 3.3 x 1.5 mm at 26 MPa
    assert r.value == pytest.approx(0.52 / 0.010 / 3 / (26.0 * 3.3 * 1.5), abs=1e-3)
    assert r.status == "pending" and "coupler r 10 mm shared by 3" in r.detail


def test_render_design_three_strip_fingers_on_one_coupler(tmp_path):
    """The entry's assembled design (tests/cad/data, drawn at seed 8028, not an arm seed): three
    vertebra fingers with 4.0 / 3.4 / 3.6 mm strips on one XL330 coupler."""
    from biogripper.grammar.validate import validate

    d = Design.model_validate_json(
        pathlib.Path("tests/cad/data/coupler_strip_3finger_16a9aed2c916.json").read_text())
    assert d.design_id == "16a9aed2c916"
    errs = validate(d, REG).errors
    assert errs and all("coupler has status template" in e for e in errs), errs
    assert coupler_context(d, REG)["input_strip_w_mm"] == [4.0, 3.4, 3.6]
    res = compile_design(d, REG, root=tmp_path)
    assert res.geometry == [] and len(res.parts) == 41 == part_count(d, REG)
    servos = [b["part"] for b in res.bom if "servo" in str(b.get("part"))]
    assert servos == ["hub_coupler_servo"]


def test_strip_coupon_builds_the_strip_yoke(tmp_path):
    from biogripper.compiler.cad.coupons import build_coupon, expand

    c = next(c for c in expand(reg=REG)[0] if c.id == "cp_n3_r6_strip")
    recs = {r.name: r for r in build_coupon(c, REG, tmp_path)}
    assert sorted(recs) == ["cp_n3_r6_strip__spool", "cp_n3_r6_strip__yoke"]
    ref = CAD.yoke(params(3, 3.3))
    assert recs["cp_n3_r6_strip__yoke"].volume_mm3 == pytest.approx(ref.volume, abs=0.01)
