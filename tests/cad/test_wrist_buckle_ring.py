"""`wrist_buckle_ring` template (docs/decisions/2026-10-19-wrist_buckle_ring-template.md).

The generic passive-wrist tests in `tests/cad/test_templates.py` (defaults, range corners,
watertight parts, materials and orientations) include this brick; here the full corner grid,
parameter sensitivity, the printability rule (layer width = beam_w_mm, overhang = tilt), the
apex clamp, the buckling estimates, the pins and the coupons.
"""

import itertools
import math
import pathlib

import pytest
import yaml
from build123d import Plane

from biogripper.compiler.cad.base import load_cad
from biogripper.compiler.cad.buckle_ring import WristBuckleRingCAD
from biogripper.grammar.bricks import (
    check_params,
    load_registry,
    passive_wrist_depth_mm,
    with_defaults,
    wrist_kind,
)
from biogripper.grammar.effective import parts_of, wrist_inserts
from biogripper.grammar.schema import Brick

NAME = "wrist_buckle_ring"
REG = load_registry()
SPEC = REG[NAME]
TOL = 0.3
NUM = {k: (s.min, s.max) for k, s in SPEC.params.items() if s.enum is None}


def params(**over) -> dict:
    p = with_defaults(Brick(type=NAME), SPEC)
    p.update(over)
    return p


def size(part):
    s = part.bounding_box().size
    return s.X, s.Y, s.Z


def test_status_kind_ports_and_counts():
    assert SPEC.status == "available" and SPEC.cad.endswith(":WristBuckleRingCAD")
    assert wrist_kind(SPEC) == "passive"
    assert SPEC.ports == {"mech_in": "m3insert", "mech_out": "m3insert"}
    p = params()
    assert parts_of(NAME, p) == 3 and wrist_inserts(NAME, p) == 4
    assert load_cad(SPEC).hardware(p) == [{"part": "wrist_pin", "material": "steel_dowel_2x7",
                                           "qty": 8}]


@pytest.mark.parametrize("corner", list(itertools.product(*NUM.values())),
                         ids=lambda c: ",".join(f"{v:g}" for v in c))
def test_builds_at_every_range_corner(corner):
    cad = WristBuckleRingCAD()
    p = params(**dict(zip(NUM, corner, strict=True)))
    for n, part in cad.parts(p):
        assert part.is_valid and len(part.solids()) == 1, n
    x, y, z = size(cad.build(p))
    assert abs(x - passive_wrist_depth_mm(p)) < TOL
    assert abs(y - p["outer_d_mm"]) < TOL and abs(z - p["outer_d_mm"]) < TOL


def test_layer_width_is_beam_w_and_slits_separate_the_modules():
    """A print layer through the cells (the ring prints axis vertical): every module is an arc
    of radial width beam_w_mm, `modules` of them."""
    cad = WristBuckleRingCAD()
    for over in ({}, {"modules": 8, "beam_w_mm": 0.8, "tilt_deg": 40}):
        p = params(**over)
        g = cad.geometry(p)
        x = g["xb"] + g["H"] / 4
        sec = cad.ring(g).intersect(Plane.YZ.offset(x))
        faces = sec.faces()
        assert len(faces) == p["modules"]
        r = g["r_t"] - g["a"] / 2                       # mid-surface radius a quarter up
        arc = 2 * math.pi * r / p["modules"] - 1.0
        for fc in faces:
            assert fc.area == pytest.approx(p["beam_w_mm"] * arc, rel=0.05)


def test_parameter_sensitivity():
    cad = WristBuckleRingCAD()
    g0 = cad.geometry(params())
    assert cad.geometry(params(tilt_deg=40))["r_apex"] < g0["r_apex"]
    assert cad.ring(cad.geometry(params(beam_w_mm=1.6))).volume > \
        cad.ring(g0).volume > cad.ring(cad.geometry(params(beam_w_mm=0.8))).volume
    assert size(cad.build(params(height_mm=30.0)))[0] == pytest.approx(47.0 + 7.0, abs=TOL)
    assert size(cad.build(params(outer_d_mm=52.0)))[1] == pytest.approx(52.0, abs=TOL)


def test_apex_clamp_is_reported():
    cad = WristBuckleRingCAD()
    p = params(tilt_deg=50, height_mm=40.0, outer_d_mm=52.0)
    msg = cad.check(p)
    assert len(msg) == 1 and "apex" in msg[0]
    g = cad.geometry(p)
    assert g["tilt_built"] < 50 and g["r_apex"] >= 7.0 - 1e-6
    assert cad.check(params(tilt_deg=40, height_mm=40.0)) == []        # 60 mm ring fits


def test_buckle_model_scales_as_the_card_says():
    cad = WristBuckleRingCAD()
    m0 = cad.buckle_model(params())
    # cubic in the beam width
    m16 = cad.buckle_model(params(beam_w_mm=1.6))
    assert m16["threshold_nmm"] / m0["threshold_nmm"] == pytest.approx((1.6 / 1.2) ** 3, rel=1e-6)
    # tilt: steeper beams soften the stiff branch and lower the switch
    lo, hi = cad.buckle_model(params(tilt_deg=10)), cad.buckle_model(params(tilt_deg=40))
    assert lo["k_tilt_nmm_rad"] > m0["k_tilt_nmm_rad"] > hi["k_tilt_nmm_rad"]
    assert lo["threshold_nmm"] > m0["threshold_nmm"] > hi["threshold_nmm"]
    # the factor the coupon fits is linear
    assert cad.buckle_model(params(), factor=2.0)["threshold_nmm"] == \
        pytest.approx(2 * m0["threshold_nmm"])
    # order of magnitude of the source's 0.96 to 1.38 N m at the defaults (estimate)
    assert 100 < m0["threshold_nmm"] < 3000


def test_pins_sit_between_the_hub_screws():
    from biogripper.compiler.cad.buckle_ring import PIN_ANGLES_DEG
    from biogripper.compiler.cad.kit import HUB_M3_ANGLES_DEG

    for a in PIN_ANGLES_DEG:
        assert min(abs((a - s + 180) % 360 - 180) for s in HUB_M3_ANGLES_DEG) == pytest.approx(45.0)


def test_rejects_other_materials():
    with pytest.raises(ValueError):
        WristBuckleRingCAD().parts(params(material="petg"))


def test_coupons_are_in_range_and_clean():
    entry = yaml.safe_load(pathlib.Path("hardware/calibration/coupons.yaml").read_text())[NAME]
    assert entry["held_out"] in [c["id"] for c in entry["coupons"]]
    for c in entry["coupons"]:
        b = Brick(type=NAME, params=c["params"])
        assert check_params(b, SPEC) == [], c["id"]
        assert WristBuckleRingCAD().check(with_defaults(b, SPEC)) == [], c["id"]
