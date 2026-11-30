"""The root's height and the palm's pocket depth take the built proximal face of the first
segment (2026-10-27, docs/decisions/2026-10-27-root-height-built-section.md):
`effective.first_segment_height_mm` (through `proximal_section_mm`) feeds
`finger_context["seg_h"]`, so the compiled root, the validator's root and hub context, the palm
coupling in `rules.derive` and the readiness route arm read one value. A first flexure reads its
built 16 mm (was 20), a first dxl_joint its housing (38.9 mm for an XL330, was 20); fin_ray,
log_spiral, vertebra, rolling_contact and jamming_string are unchanged. The root template's
12 mm floor (`ROOT_MIN_H_MM`) stays."""

from __future__ import annotations

import copy
import json
import pathlib

import pytest
from build123d import import_stl

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.base import load_cad
from biogripper.compiler.cad.hub import (
    POCKET_DEPTH_MM,
    ROOT_MIN_H_MM,
    FingerRootCAD,
    PalmCAD,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import (
    brick_contexts,
    finger_context,
    first_segment_height_mm,
    hub_context,
    proximal_section_mm,
    section_mm,
    segment_params,
)
from biogripper.grammar.schema import Brick, Design, Finger, Provenance

REG = load_registry()
FIXTURES = pathlib.Path(__file__).resolve().parents[1] / "fixtures"


def _finger(family: str, n: int, params: dict | None = None) -> Finger:
    return Finger(root=Brick(type="finger_root"),
                  taper=Brick(type="taper", params={"ratio": 1.0}),
                  segments=[Brick(type=family, params=dict(params or {})) for _ in range(n)],
                  tip=Brick(type="pad_plain"))


def _design(family: str, n: int, params: dict | None = None) -> Design:
    return Design(mount=Brick(type="rq85_finger"), fingers=[_finger(family, n, params)],
                  provenance=Provenance(agent="human", round=0))


def _bbox(stl: str) -> tuple[float, float, float]:
    b = import_stl(stl).bounding_box()
    return b.size.X, b.size.Y, b.size.Z


# family, params of the first segment, the root height it gives, the old `section_mm` reading
# (None: the 20 mm default)
CASES = [
    ("flexure", {}, 16.0, None),                                  # was 20
    ("flexure", {"width_mm": 9.45}, 9.45, None),                  # was 20
    ("dxl_joint", {}, 38.9, None),                                # XL330 axial, was 20
    ("dxl_joint", {"horn": "offset", "pitch_mm": 45}, 38.9, None),
    ("dxl_joint", {"servo": "xm430_w350", "pitch_mm": 45}, 51.4, None),
    ("fin_ray", {}, 25.0, 25.0),                                  # unchanged: base_mm
    ("fin_ray", {"base_mm": 40.0}, 40.0, 40.0),
    ("log_spiral", {}, 18.0, 18.0),                               # unchanged: index 0
    ("vertebra", {}, 20.0, 20.0),                                 # unchanged
    ("vertebra", {"height_mm": 24.5}, 24.5, 24.5),
    ("rolling_contact", {}, 16.0, 16.0),                          # unchanged: cam_d_mm
    ("jamming_string", {"bead_count": 4}, 8.0, 8.0),              # unchanged: bead_mm
]
IDS = [f"{c[0]}-{i}" for i, c in enumerate(CASES)]


@pytest.mark.parametrize("family,params,want,old", CASES, ids=IDS)
def test_first_segment_height_per_family(family, params, want, old):
    f = _finger(family, 2, params)
    sp = segment_params(f, REG)
    assert first_segment_height_mm(f, REG) == pytest.approx(want, abs=1e-6)
    assert finger_context(f, REG)["seg_h"] == pytest.approx(want, abs=1e-6)
    assert section_mm(sp[0])[1] == (None if old is None else pytest.approx(old))


@pytest.mark.parametrize("family,params,piece", [
    ("flexure", {}, None), ("flexure", {"width_mm": 9.45}, None),
    ("fin_ray", {}, None), ("fin_ray", {"base_mm": 40.0}, None),
    ("log_spiral", {}, None),
    ("dxl_joint", {}, "housing"), ("dxl_joint", {"servo": "xm430_w350", "pitch_mm": 45}, "housing"),
])
def test_proximal_height_is_the_built_first_segment(family, params, piece):
    """The height is measured on the built part (the dxl_joint housing, the part the root meets)."""
    p = with_defaults(Brick(type=family, params=params), REG[family])
    cad = load_cad(REG[family])
    part = dict(cad.parts(p))[piece] if piece else cad.build(p)
    assert proximal_section_mm(family, p, REG)[1] == pytest.approx(part.bounding_box().size.Z, abs=0.05)


def test_dxl_joint_proximal_face_is_the_housing_not_the_fork():
    """XL330 axial: the housing's proximal face is 29.8 x 38.9 mm (the fork, distal, 37 x 38.9)."""
    from build123d import Box, Location

    p = with_defaults(Brick(type="dxl_joint"), REG["dxl_joint"])
    cad = load_cad(REG["dxl_joint"])
    housing = dict(cad.parts(p))["housing"]
    x0 = housing.bounding_box().min.X
    face = (housing & Box(0.6, 200, 200).moved(Location((x0 + 0.3, 0, 0)))).bounding_box().size
    assert proximal_section_mm("dxl_joint", p, REG) == pytest.approx((face.Y, face.Z), abs=0.05)
    assert proximal_section_mm("dxl_joint", p, REG) == pytest.approx((29.8, 38.9), abs=0.05)
    assert cad.distal_section(p) == pytest.approx((37.0, 38.9), abs=0.05)


@pytest.mark.parametrize("family,n,params,want", [
    ("flexure", 2, {}, 16.0),
    ("dxl_joint", 1, {}, 38.9),
    ("vertebra", 2, {}, 20.0),
    ("fin_ray", 1, {}, 25.0),
    ("flexure", 2, {"width_mm": 9.0}, ROOT_MIN_H_MM),        # 9 mm raised to the 12 mm floor
])
def test_compiled_root_follows_the_first_segment(tmp_path, family, n, params, want):
    d = _design(family, n, params)
    res = compile_design(d, REG, root=tmp_path)
    assert not res.missing and not res.geometry
    parts = {p.name: p for p in res.parts}
    L, W, H = _bbox(parts["f0_root"].stl)
    assert (L, W, H) == pytest.approx((20.0, 18.0, want), abs=0.3)
    f = d.fingers[0]
    # one value for the compiler and the validator's context
    assert brick_contexts(d, REG)[id(f.root)]["seg_height_mm"] == finger_context(f, REG)["seg_h"]
    floor_msg = [m for m in res.geometry_warnings if "finger_root: raised to" in m]
    assert bool(floor_msg) == (finger_context(f, REG)["seg_h"] < ROOT_MIN_H_MM)


def test_root_floor_is_a_check_message_not_an_exception():
    cad = FingerRootCAD()
    p = {"seg_height_mm": 6.0}
    assert cad.build(p).bounding_box().size.Z == pytest.approx(ROOT_MIN_H_MM, abs=0.3)
    assert cad.check(p) == [f"finger_root: raised to {ROOT_MIN_H_MM} mm for the M3 screws"]
    assert cad.check({"seg_height_mm": 38.9}) == []


def _palm_design(first: list[tuple[str, dict]]) -> Design:
    """The vertebral three-finger fixture with each finger's first segment replaced."""
    dj = json.loads((FIXTURES / "vertebral_3finger.json").read_text())
    for fj, (fam, params) in zip(dj["fingers"], first, strict=True):
        if fam is not None:
            fj["segments"][0] = {"type": fam, "params": params}
    return Design.model_validate(dj)


def test_hub_pocket_depth_follows_the_deepest_first_segment():
    d = _palm_design([("flexure", {}), ("flexure", {}), ("flexure", {})])
    assert hub_context(d, REG)["root_depth_mm"] == pytest.approx(16.0)
    d = _palm_design([("flexure", {}), (None, {}), ("flexure", {})])   # vertebra 24.5 deepest
    assert hub_context(d, REG)["root_depth_mm"] == pytest.approx(24.5)
    d = _palm_design([("flexure", {"width_mm": 9.0})] * 3)
    ctx = hub_context(d, REG)
    assert ctx["root_depth_mm"] == pytest.approx(9.0)
    assert PalmCAD().dims({**ctx, "spacing_mm": 40.0})["rd"] == ROOT_MIN_H_MM   # the floor


@pytest.mark.parametrize("rd_a,rd_b", [(16.0, 20.0), (20.0, 38.9)])
def test_palm_pocket_grows_with_root_depth(rd_a, rd_b):
    """Each root pocket is (root_depth + 0.6) x (root_width + 0.6) x POCKET_DEPTH_MM: the palm
    loses exactly that much more volume per finger."""
    base = {"finger_count": 2, "spacing_mm": 41.0, "diameter_mm": 90.0, "root_width_mm": 18.0}
    assert not PalmCAD().check({**base, "root_depth_mm": rd_b})   # inside the disc, no overlap
    va = PalmCAD().build({**base, "root_depth_mm": rd_a}).volume
    vb = PalmCAD().build({**base, "root_depth_mm": rd_b}).volume
    assert va - vb == pytest.approx(2 * (rd_b - rd_a) * 18.6 * POCKET_DEPTH_MM, abs=0.05)


def test_readiness_route_arm_reads_the_built_first_segment():
    from biogripper.critics.readiness import MIN_ARM_MM, _finger_static

    d = _palm_design([("flexure", {}), (None, {}), (None, {})])
    rp = with_defaults(d.fingers[0].tendons[0].route, REG[d.fingers[0].tendons[0].route.type])
    st = _finger_static(d, REG, 0)
    assert st["arm_mm"] == pytest.approx(max(16.0 / 2 - float(rp.get("offset_mm", 3.0)), MIN_ARM_MM))


def test_corner_fixture_roots_are_16_mm():
    """The coupon carrier's six untapered-at-root PETG flexures: the roots are 16 mm tall."""
    d = Design.model_validate_json((FIXTURES / "corner_scraper_finger.json").read_text())
    for f in d.fingers:
        assert finger_context(f, REG)["seg_h"] == pytest.approx(16.0)


def test_unchanged_when_the_first_segment_has_no_template_section():
    """No segments: the 20 mm default (ROOT_DEFAULT_H) for the root and the palm."""
    f = copy.deepcopy(_finger("vertebra", 1))
    f.segments = []
    assert first_segment_height_mm(f, REG) is None
    assert finger_context(f, REG)["seg_h"] == 20.0
