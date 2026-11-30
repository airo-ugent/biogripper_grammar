"""`pad_microspine` template (docs/decisions/2026-10-19-pad_microspine-template.md).

Builds at the defaults and at range corners (all minima and all maxima per hook, plus each
numeric range at its ends with the rest at the defaults; the full 2 x 2^7 corner grid was built
once on 2026-10-19, all valid single solids), watertight STL, the bounding box from the driving
parameters, parameter sensitivity, the printability rule (throat face at most 45 degrees from
vertical) and the BOM for the steel hooks.
"""

import math
import pathlib

import pytest
import trimesh

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.tips import PadMicrospineCAD
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

NAME = "pad_microspine"
REG = load_registry()
SPEC = REG[NAME]
TOL = 0.3
NUM = {k: s for k, s in SPEC.params.items() if s.enum is None}


def params(**over) -> dict:
    p = with_defaults(Brick(type=NAME), SPEC)
    p.update(over)
    return p


def corners() -> list[dict]:
    out = []
    for hook in SPEC.params["hook"].enum:
        out.append({"hook": hook, **{k: s.min for k, s in NUM.items()}})
        out.append({"hook": hook, **{k: s.max for k, s in NUM.items()}})
    for k, s in NUM.items():
        out += [{k: s.min}, {k: s.max}]
    return out


def bbox(part):
    s = part.bounding_box().size
    return s.X, s.Y, s.Z


def test_status_cad_and_eight_parameters():
    assert SPEC.status == "available" and SPEC.cad.endswith(":PadMicrospineCAD")
    assert len(SPEC.params) == 8
    assert SPEC.params["hook"].enum == ["tpu95a", "steel_insert"]
    assert SPEC.ports == {"mech_in": "pin2"}


def test_builds_at_the_defaults():
    cad = load_cad(SPEC)
    p = params()
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1
    assert cad.check(p) == []
    x, y, z = bbox(part)
    assert abs(x - p["length_mm"]) < TOL and abs(y - 16.0) < TOL
    assert abs(z - (10.0 + p["protrusion_mm"])) < TOL
    g = cad.geometry(p)
    assert len(g["rows"]) == p["rows"] and len(g["ys"]) == p["spines_per_row"]
    assert cad.hardware(p) == []


@pytest.mark.parametrize("over", corners(), ids=lambda o: ",".join(f"{k}={v}" for k, v in o.items()))
def test_builds_at_the_range_corners(over):
    cad = load_cad(SPEC)
    p = params(**over)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1, over
    x, y, _ = bbox(part)
    assert abs(x - p["length_mm"]) < TOL and abs(y - 16.0) < TOL
    g = cad.geometry(p)
    # printable spines up: the throat face never overhangs more than 45 degrees, and the
    # axis keeps rake_deg
    assert g["throat_deg"] <= 45.0 + 1e-6
    axis = (g["b"] - g["land"]) / 2 + g["lean"]
    assert math.degrees(math.atan(axis / g["hp"])) == pytest.approx(p["rake_deg"], abs=1e-6)


@pytest.mark.parametrize("over", [{}, {"hook": "steel_insert"}, corners()[1]])
def test_exported_stl_is_watertight(over, tmp_path):
    stl, _ = export_part(load_cad(SPEC).build(params(**over)), NAME, tmp_path)
    assert trimesh.load(stl).is_watertight


def test_parameter_sensitivity():
    cad = PadMicrospineCAD()
    base = cad.geometry(params())
    v0 = cad.build(params()).volume
    # height: the bounding box grows with protrusion_mm
    assert bbox(cad.build(params(protrusion_mm=5.0)))[2] == pytest.approx(15.0, abs=TOL)
    # rake: the tips lean further back
    assert cad.geometry(params(rake_deg=60))["lean"] > base["lean"] > \
        cad.geometry(params(rake_deg=30))["lean"]
    # blade thickness and count: more material
    assert cad.build(params(hinge_mm=2.0)).volume > v0
    assert cad.build(params(spines_per_row=3)).volume < v0
    assert cad.build(params(rows=1)).volume < v0
    # pitch moves the second row proximally
    assert cad.geometry(params(pitch_mm=8.0))["rows"][1][0] == pytest.approx(
        base["rows"][1][0] - 3.0)


def test_check_names_what_was_dropped():
    cad = PadMicrospineCAD()
    msg = cad.check(params(spines_per_row=8, hinge_mm=2.5))
    assert len(msg) == 1 and "do not fit across" in msg[0]
    assert len(cad.geometry(params(spines_per_row=8, hinge_mm=2.5))["ys"]) < 8
    msg = cad.check(params(length_mm=15.0, rows=3, protrusion_mm=6.0, rake_deg=60))
    assert any("runs off the proximal end" in m for m in msg)
    msg = cad.check(params(rows=3, pitch_mm=4.0, rake_deg=60))
    assert any("fuse" in m for m in msg)


def test_steel_hooks_are_bom_items_in_pilots():
    cad = PadMicrospineCAD()
    p = params(hook="steel_insert", spines_per_row=3)
    assert cad.check(p) == []
    hw = cad.hardware(p)
    assert hw[0]["part"] == "spine_wire" and hw[0]["qty"] == 2 * 3
    g = cad.geometry(p)
    assert g["t"] >= 3.0 and g["hp"] == pytest.approx(p["protrusion_mm"] - 1.0)
    # each pilot removes about its own cylinder from the post (closed but for the tip)
    solid = PadMicrospineCAD()
    solid._pilots = lambda *a, **k: []
    removed = (solid.build(p).volume - cad.build(p).volume) / 6
    full = math.pi * 0.5 ** 2 * ((g["hp"] + 2.0) / math.cos(g["rake"]) + 0.5)
    assert 0.8 * full < removed < full
    with pytest.raises(ValueError):
        cad.build(params(hook="printed_petg"))


def test_coupon_variants_are_in_range_and_build():
    import yaml

    from biogripper.grammar.bricks import check_params

    text = pathlib.Path("hardware/calibration/coupons.yaml").read_text()
    entry = yaml.safe_load(text)["coupons"][NAME]
    ids = [v["id"] for v in entry["variants"]]
    assert entry["held_out"] in ids
    for v in entry["variants"]:
        b = Brick(**v["tip"])
        assert check_params(b, REG[b.type]) == [], v["id"]
        p = with_defaults(b, REG[b.type])
        cad = load_cad(REG[b.type])
        assert cad.build(p).is_valid
        if hasattr(cad, "check"):
            assert cad.check(p) == [], v["id"]


def test_pin_hole_and_channel_follow_the_pad_body():
    cad = PadMicrospineCAD()
    p = params(width_mm=12.0, height_mm=8.0)
    h = cad.pin_holes(p)
    assert h["H"] == 8.0 and h["pins"] == [[pytest.approx(2.2), pytest.approx(-8.0 + 2.2)]]
    assert [q["name"] for q in cad.channel_ports(p)] == ["tendon_in"]
