"""`pad_tread` template (docs/decisions/2026-10-20-pad_tread-template.md).

Builds at the defaults and at range corners (all minima and all maxima per pattern, plus each
numeric range at its ends with the rest at the defaults), watertight STL, the bounding box from
the driving parameters, the land fraction against `contact_frac`, the minimum land and groove
widths, `direction_deg`, the tendon channel clear of the relief, the MJCF friction multiplier.
"""

import math

import pytest
import trimesh
from build123d import Box, Location

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.tips import (
    TREAD_GROOVE_MIN_MM,
    TREAD_LAND_MIN_MM,
    TREAD_ZONE_X0_MM,
    PadTreadCAD,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

NAME = "pad_tread"
REG = load_registry()
SPEC = REG[NAME]
TOL = 0.3
NUM = {k: s for k, s in SPEC.params.items() if s.enum is None}
PATTERNS = SPEC.params["pattern"].enum


def params(**over) -> dict:
    p = with_defaults(Brick(type=NAME), SPEC)
    p.update(over)
    return p


def corners() -> list[dict]:
    out = []
    for pat in PATTERNS:
        out.append({"pattern": pat, **{k: s.min for k, s in NUM.items()}})
        out.append({"pattern": pat, **{k: s.max for k, s in NUM.items()}})
        for k, s in NUM.items():
            out += [{"pattern": pat, k: s.min}, {"pattern": pat, k: s.max}]
    return out


def bbox(part):
    s = part.bounding_box().size
    return s.X, s.Y, s.Z


def measured_land_fraction(cad: PadTreadCAD, p: dict) -> float:
    g = cad.geometry(p)
    xa, xb = g["zone"]
    clip = Box(xb - xa, g["W"], g["d"]).moved(Location(((xa + xb) / 2, 0, g["H"] / 2 - g["d"] / 2)))
    return 1 - (cad.relief(p) & clip).volume / ((xb - xa) * g["W"] * g["d"])


def test_status_cad_and_seven_parameters():
    assert SPEC.status == "template"          # until the friction coupon (curator)
    assert SPEC.cad.endswith(":PadTreadCAD")
    assert len(SPEC.params) == 7
    assert PATTERNS == ["knurl", "hex_channel", "ridge"]
    assert SPEC.ports == {"mech_in": "pin2"}
    assert SPEC.printability["orientation"] == "flat"


@pytest.mark.parametrize("pattern", PATTERNS)
def test_builds_at_the_defaults(pattern):
    cad = load_cad(SPEC)
    p = params(pattern=pattern)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1
    assert cad.check(p) == []
    x, y, z = bbox(part)
    assert abs(x - p["length_mm"]) < TOL and abs(y - 16.0) < TOL and abs(z - 10.0) < TOL
    assert cad.part_materials(p) == {"": "tpu95a"}
    # the grooves remove material: (1 - c) of the zone over relief_mm, within the edge effects
    assert measured_land_fraction(cad, p) == pytest.approx(p["contact_frac"], abs=0.05)


@pytest.mark.parametrize("over", corners(), ids=lambda o: ",".join(f"{k}={v}" for k, v in o.items()))
def test_builds_at_the_range_corners(over):
    cad = load_cad(SPEC)
    p = params(**over)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1, over
    x, y, z = bbox(part)
    assert abs(x - p["length_mm"]) < TOL and abs(y - 16.0) < TOL and abs(z - 10.0) < TOL
    g = cad.geometry(p)
    assert g["land"] >= TREAD_LAND_MIN_MM - 1e-9
    assert g["groove"] >= TREAD_GROOVE_MIN_MM - 1e-9 or g["P"] < TREAD_LAND_MIN_MM + TREAD_GROOVE_MIN_MM
    for m in cad.check(p):                   # every message is a warning the validator accepts
        assert "reduced to fit" in m, m


@pytest.mark.parametrize("over", [{}, {"pattern": "hex_channel"}, {"pattern": "ridge", "direction_deg": 0}])
def test_exported_stl_is_watertight(over, tmp_path):
    part = load_cad(SPEC).build(params(**over))
    stl, _ = export_part(part, "pad_tread", tmp_path)
    assert trimesh.load(stl).is_watertight


@pytest.mark.parametrize("pattern", PATTERNS)
@pytest.mark.parametrize("c", [0.4, 0.8])
def test_land_fraction_follows_contact_frac(pattern, c):
    cad = PadTreadCAD()
    p = params(pattern=pattern, contact_frac=c, pitch_mm=4.0, length_mm=40.0)
    assert cad.check(p) == []
    assert measured_land_fraction(cad, p) == pytest.approx(c, abs=0.05)


def test_contact_frac_is_clamped_to_printable_lands_and_grooves():
    cad = PadTreadCAD()
    g = cad.geometry(params(pattern="ridge", pitch_mm=1.2, contact_frac=0.3))
    assert g["land"] == pytest.approx(TREAD_LAND_MIN_MM)
    g = cad.geometry(params(pattern="ridge", pitch_mm=2.0, contact_frac=0.9))
    assert g["groove"] == pytest.approx(TREAD_GROOVE_MIN_MM)
    msgs = cad.check(params(pattern="knurl", pitch_mm=1.2))
    assert msgs and "reduced to fit" in msgs[0]


def test_direction_rotates_the_ridges():
    cad = PadTreadCAD()
    across = params(pattern="ridge", direction_deg=90, contact_frac=0.5, pitch_mm=4.0)
    along = params(pattern="ridge", direction_deg=0, contact_frac=0.5, pitch_mm=4.0)
    g = cad.geometry(across)
    cx = sum(g["zone"]) / 2
    # direction 90: lands are bands across the width; walking along X alternates land and groove
    xs = [cx + k * 0.5 for k in range(-8, 8)]
    assert len({cad.on_land(across, x, 0.0) for x in xs}) == 2
    assert len({cad.on_land(along, x, 0.0) for x in xs}) == 1
    ys = [k * 0.5 for k in range(-7, 8)]
    assert len({cad.on_land(along, cx, y) for y in ys}) == 2


@pytest.mark.parametrize("pattern", PATTERNS)
def test_on_land_matches_contact_frac(pattern):
    cad = PadTreadCAD()
    p = params(pattern=pattern, length_mm=40.0)
    g = cad.geometry(p)
    xa, xb = g["zone"]
    n = 40
    pts = [(xa + (i + 0.5) * (xb - xa) / n, -8 + (j + 0.5) * 16 / n) for i in range(n) for j in range(n)]
    frac = sum(cad.on_land(p, x, y) for x, y in pts) / len(pts)
    assert frac == pytest.approx(g["contact_frac"], abs=0.06)


def test_tendon_channel_stays_clear_of_the_relief():
    cad = PadTreadCAD()
    p = params(relief_mm=1.6)
    (port,) = cad.channel_ports(p)
    assert port["name"] == "tendon_in" and port["blind_mm"] < TREAD_ZONE_X0_MM
    assert cad.pin_holes(p)["pins"][0][0] < TREAD_ZONE_X0_MM


def test_mjcf_friction_multiplier_per_pattern():
    from biogripper.compiler.mjcf.calibration import CalibParams

    cal = CalibParams.load()
    base = cal.pad_friction("pad_tread")
    for pat in PATTERNS:
        leaf = cal.data["pad_tread_friction_multiplier"][pat]
        assert leaf["source"] == "default"
        assert cal.pad_friction("pad_tread", {"pattern": pat}) == pytest.approx(base * leaf["value"])
    assert math.isclose(cal.pad_friction("pad_plain", {"pattern": "knurl"}), cal.pad_friction("pad_plain"))
