"""The tip takes the last segment's distal section for every segment family (2026-10-26,
docs/decisions/2026-10-26-tip-height-on-flexures.md): `effective.tip_section_mm` is the one
rule of the compiler, the validator's context, the couplings, the readiness critic and the MJCF
tip box. Each compiled case reads the tip's STL bounding box against the last segment's built
geometry."""

from __future__ import annotations

import pathlib
import xml.etree.ElementTree as ET

import pytest
from build123d import import_stl

from biogripper.compiler.cad.assemble import compile_design
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import brick_contexts, tip_section_mm
from biogripper.grammar.rules import _tip_section
from biogripper.grammar.schema import Brick, Design, Finger, Provenance

REG = load_registry()
FIXTURES = pathlib.Path(__file__).resolve().parents[1] / "fixtures"


def _design(family: str, n: int, params: dict | None = None, taper: dict | None = None,
            tip: str = "pad_plain") -> Design:
    f = Finger(root=Brick(type="finger_root"),
               taper=Brick(type="taper", params=taper or {"ratio": 1.0}),
               segments=[Brick(type=family, params=dict(params or {})) for _ in range(n)],
               tip=Brick(type=tip))
    return Design(mount=Brick(type="rq85_finger"), fingers=[f],
                  provenance=Provenance(agent="human", round=0))


def _bbox(stl: str) -> tuple[float, float, float]:
    b = import_stl(stl).bounding_box()
    return b.size.X, b.size.Y, b.size.Z


# family, segments, params, the part of the last segment whose Y x Z is the distal section
CASES = [
    ("vertebra", 2, {}, ""),
    ("flexure", 2, {}, ""),                        # 16 x 16: height = width (was 10 mm)
    ("flexure", 2, {"width_mm": 9.0}, ""),         # 9 x 9 (was 9 x 10)
    ("log_spiral", 2, {}, ""),
    ("jamming_string", 1, {"bead_count": 4}, "_b03"),
    ("rolling_contact", 2, {}, "_dist"),
    ("fin_ray", 1, {}, ""),                        # the ray's bounding section (18 x 25)
    ("dxl_joint", 1, {}, "_fork"),                 # the fork's cross plate (37 x 38.9)
]


@pytest.mark.parametrize("family,n,params,piece", CASES,
                         ids=[f"{c[0]}-{i}" for i, c in enumerate(CASES)])
def test_compiled_tip_takes_the_last_segments_section(tmp_path, family, n, params, piece):
    d = _design(family, n, params)
    res = compile_design(d, REG, root=tmp_path)
    assert not res.missing and not res.geometry
    parts = {p.name: p for p in res.parts}
    _, sw, sh = _bbox(parts[f"f0_seg{n - 1:02d}{piece}"].stl)
    tl, tw, th = _bbox(parts["f0_tip"].stl)
    assert th == pytest.approx(sh, abs=0.3)
    assert tw == pytest.approx(sw, abs=0.3)
    assert tl == pytest.approx(18.0, abs=0.3)
    f = d.fingers[0]
    w, h = tip_section_mm(f, REG)
    assert (tw, th) == pytest.approx((w, h), abs=0.3)
    # one rule: the couplings and the validator's context give the tip the same section
    assert _tip_section(f, REG) == (w, h)
    ctx = brick_contexts(d, REG)[id(f.tip)]
    assert (ctx["width_mm"], ctx["height_mm"]) == (w, h)


def test_flexure_tip_height_is_not_the_default_10_mm():
    w, h = tip_section_mm(_design("flexure", 6).fingers[0], REG)
    assert (w, h) == (16.0, 16.0)


def test_tapered_flexure_tip_follows_the_last_section():
    """The coupon carrier (`corner_scraper_finger.json`, the tip_nail_scoop carrier): six PETG
    flexures with the default sequence taper, so the last one is 16 x 0.9^5 = 9.45 mm square."""
    d = Design.model_validate_json((FIXTURES / "corner_scraper_finger.json").read_text())
    for f in d.fingers:
        w, h = tip_section_mm(f, REG)
        assert w == pytest.approx(16.0 * 0.9 ** 5, abs=1e-6)
        assert h == pytest.approx(w)


def test_log_spiral_tip_is_held_at_the_built_minimum():
    """`LogSpiralCAD` holds the section at 6 mm; the tip takes the built 6 mm, not the raw
    start_mm * ratio ** index."""
    f = _design("log_spiral", 4, {"start_mm": 6.0, "ratio": 0.8}).fingers[0]
    assert tip_section_mm(f, REG) == (6.0, 6.0)


@pytest.mark.parametrize("servo,horn,want", [
    ("xl330_m288", "axial", (37.0, 38.9)), ("xl330_m288", "offset", (48.2, 38.9)),
    ("xm430_w350", "axial", (45.0, 51.4)), ("xm430_w350", "offset", (56.2, 51.4)),
])
def test_dxl_joint_distal_section_is_the_cross_plate(servo, horn, want):
    from biogripper.compiler.cad.base import load_cad
    from biogripper.grammar.bricks import with_defaults

    p = with_defaults(Brick(type="dxl_joint", params={"servo": servo, "horn": horn}), REG["dxl_joint"])
    cad = load_cad(REG["dxl_joint"])
    fork = dict(cad.parts(p))["fork"].bounding_box()
    assert cad.distal_section(p) == pytest.approx(want, abs=0.05)
    assert cad.distal_section(p) == pytest.approx((fork.size.Y, fork.size.Z), abs=0.05)


def test_mjcf_tip_box_follows_the_same_section(tmp_path):
    from biogripper.compiler.mjcf.build_mjcf import build_mjcf
    from biogripper.compiler.mjcf.calibration import CalibParams

    for fam, params in (("flexure", {}), ("fin_ray", {}), ("log_spiral", {"start_mm": 6.0, "ratio": 0.8})):
        d = _design(fam, 4 if fam != "fin_ray" else 1, params)
        root = ET.fromstring(build_mjcf(d, REG, CalibParams.load()))
        g = next(e for e in root.iter("geom") if e.get("name") == "f0_tip_geom")
        hx, hy, _ = (float(v) for v in g.get("size").split())
        w, h = tip_section_mm(d.fingers[0], REG)
        assert (2 * hx * 1000, 2 * hy * 1000) == pytest.approx((h, w), abs=1e-3)
