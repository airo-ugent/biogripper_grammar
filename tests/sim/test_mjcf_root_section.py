"""The MJCF root box takes the CAD root's section (2026-10-28,
docs/decisions/2026-10-28-sim-root-box-height.md): `build_mjcf.root_section` reads
`FingerRootCAD.dims` on the compiler's root context, so the box's height (local x, ventral +x
to dorsal -x) is the first segment's built proximal height (`first_segment_height_mm`, 20 mm
without one, raised to `ROOT_MIN_H_MM` 12 mm) and its width (local y, the hinge axis) is
`base_w_mm`; the length along the finger axis (local z) stays `base_h_mm`. Before 2026-10-28 the
box was `base_w_mm` x `base_w_mm` (18 x 18 mm at the defaults). The root's flexor site stays on
segment 0's tendon line, `route.offset_mm` under the root's ventral face unless the root is
raised to the floor. The box mass (density x fill) follows the section; the CAD root mass
(`assemble._mass` on the built solid) is 15 to 18 % above it at every height."""

from __future__ import annotations

import pathlib

import mujoco
import pytest

from biogripper.compiler.cad.assemble import _mass
from biogripper.compiler.cad.hub import ROOT_MIN_H_MM, FingerRootCAD
from biogripper.compiler.mjcf.build_mjcf import build_mjcf, root_section
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import brick_contexts, first_segment_height_mm
from biogripper.grammar.schema import Brick, Design, Finger, Provenance, Tendon

REG = load_registry()
CAL = CalibParams.load()
FIXTURES = pathlib.Path(__file__).resolve().parents[1] / "fixtures"


def _finger(family: str, n: int, params: dict | None = None, root: dict | None = None,
            tendon: bool = True) -> Finger:
    tendons = [Tendon(actuator=Brick(type="spool"), anchor_segment=n - 1, route=Brick(type="route"))] \
        if tendon else []
    return Finger(root=Brick(type="finger_root", params=dict(root or {})),
                  taper=Brick(type="taper", params={"ratio": 1.0}),
                  segments=[Brick(type=family, params=dict(params or {})) for _ in range(n)],
                  tip=Brick(type="pad_plain"), tendons=tendons)


def _design(f: Finger) -> Design:
    return Design(mount=Brick(type="iso50"), fingers=[f], provenance=Provenance(agent="human", round=0))


def _model(d: Design, **kw) -> mujoco.MjModel:
    return mujoco.MjModel.from_xml_string(build_mjcf(d, REG, CAL, **kw))


def _id(m, kind, name: str) -> int:
    i = mujoco.mj_name2id(m, kind, name)
    assert i >= 0, name
    return i


def _root_mm(m, i: int = 0) -> tuple[float, float, float]:
    """(height x, width y, length z) of finger i's root box in mm."""
    s = m.geom_size[_id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f{i}_root_geom")]
    return 2000 * float(s[0]), 2000 * float(s[1]), 2000 * float(s[2])


def _cad_root_g(d: Design, i: int = 0) -> float:
    """The compiled root's mass in g: the root template on the compiler's context."""
    f = d.fingers[i]
    p = brick_contexts(d, REG, antagonists=False)[id(f.root)]
    part = FingerRootCAD().build(p)
    return _mass(part.volume, p, str(p.get("material", "petg")), f.root.params, area_mm2=part.area)


# family, first-segment params, tendon, the root height in mm (the CAD root's: 2026-10-27 table)
CASES = [
    ("flexure", {}, True, 16.0),                                     # was 18 (base_w)
    ("flexure", {"width_mm": 9.45}, True, ROOT_MIN_H_MM),            # 9.45 raised to 12
    ("jamming_string", {"bead_count": 4}, True, ROOT_MIN_H_MM),      # 8 raised to 12
    ("dxl_joint", {}, False, 38.9),                                  # XL330 axial
    ("dxl_joint", {"servo": "xm430_w350", "pitch_mm": 45}, False, 51.4),
    ("vertebra", {}, True, 20.0),
    ("fin_ray", {}, True, 25.0),
]
IDS = [f"{c[0]}-{i}" for i, c in enumerate(CASES)]


@pytest.mark.parametrize("family,params,tendon,want", CASES, ids=IDS)
def test_root_box_section_per_family(family, params, tendon, want):
    f = _finger(family, 2 if family != "dxl_joint" else 1, params, tendon=tendon)
    m = _model(_design(f))
    h, w, length = _root_mm(m)
    assert h == pytest.approx(want, abs=1e-3)
    assert w == pytest.approx(18.0, abs=1e-6)            # base_w_mm default, not the square
    assert length == pytest.approx(20.0, abs=1e-6)       # base_h_mm default
    assert root_section(f, REG) == pytest.approx((0.018, want / 1000), abs=1e-9)
    seg_h = first_segment_height_mm(f, REG)
    assert h == pytest.approx(max(seg_h, ROOT_MIN_H_MM), abs=1e-3)


def test_root_box_length_and_width_from_the_root_params():
    """`base_h_mm` stays the length along the finger axis, `base_w_mm` the width; the height
    reads the first segment whatever the root's own size."""
    f = _finger("flexure", 2, root={"base_h_mm": 26.0, "base_w_mm": 22.0})
    h, w, length = _root_mm(_model(_design(f)))
    assert (h, w, length) == pytest.approx((16.0, 22.0, 26.0), abs=1e-3)


def test_root_floor_is_the_template_floor():
    """A 6 mm flexure: the root box is 12 mm high, as the printed root (`FingerRootCAD.dims`)."""
    f = _finger("flexure", 2, {"width_mm": 6.0})
    assert first_segment_height_mm(f, REG) == pytest.approx(6.0)
    h, _, _ = _root_mm(_model(_design(f)))
    assert h == pytest.approx(ROOT_MIN_H_MM)


def test_ventral_site_on_the_root_face():
    """The flexor's root site sits `offset_mm` (3) under the root's ventral face (+x), on
    segment 0's tendon line: 16 / 2 - 3 = 5 mm for the default flexure. At the 12 mm floor it
    stays on segment 0's line (9.45 / 2 - 3 = 1.725 mm), inside the root box."""
    m = _model(_design(_finger("flexure", 2)))
    s = m.site_pos[_id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_s_root")]
    h, _, length = _root_mm(m)
    assert 1000 * s[0] == pytest.approx(h / 2 - 3.0, abs=1e-6)
    assert 1000 * s[2] == pytest.approx(0.8 * length, abs=1e-6)
    m = _model(_design(_finger("flexure", 2, {"width_mm": 9.45})))
    s = m.site_pos[_id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_s_root")]
    s0 = m.site_pos[_id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_s0p")]
    h, _, _ = _root_mm(m)
    assert 1000 * s[0] == pytest.approx(1.725, abs=1e-6)
    assert s[0] == pytest.approx(s0[0], abs=1e-9)
    assert 0 < 1000 * s[0] < h / 2


@pytest.mark.parametrize("name,design", [
    ("corner_scraper flexure", lambda: Design.model_validate_json(
        (FIXTURES / "corner_scraper_finger.json").read_text())),
    ("dxl_joint XL330", lambda: _design(_finger("dxl_joint", 1, tendon=False))),
    ("dxl_joint XM430", lambda: _design(_finger("dxl_joint", 1, {"servo": "xm430_w350", "pitch_mm": 45},
                                                tendon=False))),
])
def test_root_box_mass_against_the_cad_root(name, design):
    """The box estimate (density x fill of the section) against the compiled root's mass: within
    20 %, under it by the walls of the holes the box does not have (15 to 18 %). Pinned CAD
    masses (PETG, 2026-10-27 table): 3.17 g at 16 mm, 6.80 g at 38.9, 8.78 g at 51.4. With
    `part_masses` the body takes the compiled mass and keeps the new section."""
    d = design()
    m = _model(d)
    box_g = 1000 * float(m.body_mass[_id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_root")])
    cad_g = _cad_root_g(d)
    want = {"corner_scraper flexure": 3.17, "dxl_joint XL330": 6.80, "dxl_joint XM430": 8.78}[name]
    assert cad_g == pytest.approx(want, abs=0.01)
    assert 0.80 < box_g / cad_g < 0.90
    m = _model(d, part_masses={"f0_root": cad_g / 1000})
    assert 1000 * float(m.body_mass[_id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_root")]) == pytest.approx(cad_g, abs=1e-3)
    assert _root_mm(m)[0] == pytest.approx(1000 * root_section(d.fingers[0], REG)[1], abs=1e-3)


@pytest.mark.parametrize("fixture", sorted(p.name for p in FIXTURES.glob("*.json")))
def test_fixture_root_boxes_match_the_cad_root_dims(fixture):
    """Every finger of the 9 fixtures: the root box is the CAD root's (L, W, H)."""
    d = Design.model_validate_json((FIXTURES / fixture).read_text())
    m = _model(d)
    ctx = brick_contexts(d, REG, antagonists=False)
    for i, f in enumerate(d.fingers):
        g = FingerRootCAD().dims(ctx[id(f.root)])
        assert _root_mm(m, i) == pytest.approx((g["H"], g["W"], g["L"]), abs=1e-3)
