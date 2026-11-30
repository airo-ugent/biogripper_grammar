"""`pad_plain` split (docs/decisions/2026-10-20-pad_plain-split.md): the new `pad_core` template
and the slicer-side variants left on `pad_plain` (`infill_pct`, `skin`).

`pad_core` builds at the defaults and at range corners per core (one valid solid, bounding box,
watertight STL), its cells are open (less volume than the plain pad) and never under the
0.8 mm gap; `pad_plain` at its defaults is the pre-split geometry, its new keys change only the
BOM and the mass, and the existing fixtures stay valid.
"""

import json
import math
import pathlib

import pytest
import trimesh

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.tips import (
    CORE_GAP_MIN_MM,
    CORE_LAMELLA_MAX_MM,
    CORE_RIB_LEAN_DEG,
    CORE_RIB_LEAN_MIN_DEG,
    PadCoreCAD,
    PadPlainCAD,
)
from biogripper.grammar.bricks import check_params, load_registry, with_defaults
from biogripper.grammar.schema import Brick, Design

REG = load_registry()
CORE = REG["pad_core"]
PLAIN = REG["pad_plain"]
TOL = 0.3
NUM = {k: s for k, s in CORE.params.items() if s.enum is None}
CORES = CORE.params["core"].enum


def params(spec, **over) -> dict:
    p = with_defaults(Brick(type=spec.name), spec)
    p.update(over)
    return p


def corners() -> list[dict]:
    out = []
    for c in CORES:
        out.append({"core": c, **{k: s.min for k, s in NUM.items()}})
        out.append({"core": c, **{k: s.max for k, s in NUM.items()}})
        for k, s in NUM.items():
            out += [{"core": c, k: s.min}, {"core": c, k: s.max}]
    return out


def bbox(part):
    s = part.bounding_box().size
    return s.X, s.Y, s.Z


def test_split_keeps_every_card_and_stays_within_eight():
    assert len(PLAIN.params) <= 8 and len(CORE.params) <= 8
    # + tendon_exit, seat_mm, seat_depth_mm (2026-11-11, docs/decisions/2026-11-11-tip-through-channel.md)
    assert set(PLAIN.params) == {"length_mm", "material", "infill_pct", "skin",
                                 "tendon_exit", "seat_mm", "seat_depth_mm"}
    assert CORE.status == "template" and CORES == ["lamella", "auxetic_rib", "buckling_post"]
    assert not set(PLAIN.sources) & set(CORE.sources)
    # the 25 of the split, plus the batch-4 merges (docs/decisions/2026-10-21-promotions-batch-04.md)
    batch4 = {"pad_plain": {"blk_infill_density_tuned_tpu_friction_face",
                            "blk_infill_tuned_compliance_tpu_friction"},
              "pad_core": {"blk_fff_tpu_cellular_lamella_fatigue_array",
                           "blk_tpu_re_entrant_auxetic_lattice_backing",
                           "blk_bonded_tpu_skin_on_rigid_brick"}}
    assert batch4["pad_plain"] <= set(PLAIN.sources) and batch4["pad_core"] <= set(CORE.sources)
    assert len(PLAIN.sources) + len(CORE.sources) == 25 + 5


@pytest.mark.parametrize("core", CORES)
def test_pad_core_builds_at_the_defaults(core):
    cad = load_cad(CORE)
    p = params(CORE, core=core)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1
    assert cad.check(p) == []
    x, y, z = bbox(part)
    assert abs(x - p["length_mm"]) < TOL and abs(y - 16.0) < TOL and abs(z - 10.0) < TOL
    g = cad.geometry(p)
    assert g["n"] >= 3 and not g["solid"]
    plain = PadPlainCAD().build(params(PLAIN, length_mm=p["length_mm"]))
    assert part.volume < 0.9 * plain.volume           # the cells are open
    assert cad.channel_ports(p) == [] and cad.part_materials(p) == {"": "tpu95a"}
    assert CORE.printability["orientation"] == "edge_flat"


@pytest.mark.parametrize("over", corners(), ids=lambda o: ",".join(f"{k}={v}" for k, v in o.items()))
def test_pad_core_builds_at_the_range_corners(over):
    cad = load_cad(CORE)
    p = params(CORE, **over)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1, over
    x, y, z = bbox(part)
    assert abs(x - p["length_mm"]) < TOL and abs(y - 16.0) < TOL and abs(z - 10.0) < TOL
    g = cad.geometry(p)
    assert g["cell"] - g["t"] >= CORE_GAP_MIN_MM - 1e-9
    for m in cad.check(p):
        assert "reduced to fit" in m, m


@pytest.mark.parametrize("core", CORES)
def test_pad_core_stl_is_watertight(core, tmp_path):
    part = load_cad(CORE).build(params(CORE, core=core))
    stl, _ = export_part(part, f"pad_core_{core}", tmp_path)
    assert trimesh.load(stl).is_watertight


def test_pad_core_low_segment_builds_solid_with_a_warning():
    cad = PadCoreCAD()
    p = params(CORE, height_mm=6.0)
    assert cad.geometry(p)["solid"]
    assert "built solid" in cad.check(p)[0]
    assert cad.build(p).is_valid


def test_pad_plain_defaults_are_the_pre_split_geometry():
    p = params(PLAIN)
    assert p["infill_pct"] == 15 and p["skin"] == "none"
    part = PadPlainCAD().build(p)
    assert part.volume == pytest.approx(PadPlainCAD().build({"length_mm": 18.0}).volume)
    assert PadPlainCAD().hardware(p) == []


def test_pad_plain_tape_skin_is_a_bom_item():
    p = params(PLAIN, skin="tape", length_mm=22.0)
    (tape,) = PadPlainCAD().hardware(p)
    assert tape["part"] == "skin_tape" and tape["length_mm"] == 22.0 and tape["width_mm"] == 16.0
    assert PadPlainCAD().build(p).volume == pytest.approx(PadPlainCAD().build(params(PLAIN, length_mm=22.0)).volume)


@pytest.mark.parametrize("fixture", sorted(pathlib.Path("tests/fixtures").glob("*.json")), ids=lambda q: q.stem)
def test_existing_fixture_tips_stay_valid(fixture):
    d = Design.model_validate(json.loads(fixture.read_text()))
    for f in d.fingers:
        assert check_params(f.tip, REG[f.tip.type]) == [], (fixture.name, f.tip.type)


# ---- 2026-10-20 redraw (docs/decisions/2026-10-20-tip-template-fixes.md): bending cores


def _upright_columns(part, g, step=0.2, nz=15):
    """x positions where a vertical line through the core runs in material from base to skin."""
    from build123d import Vector

    xs = [-g["L"] / 2 + 0.05 + k * step for k in range(int((g["L"] - 0.1) / step) + 1)]
    zs = [g["zb"] + (j + 0.5) * g["hc"] / nz for j in range(nz)]
    return [x for x in xs if all(part.is_inside(Vector(x, 0, z)) for z in zs)]


@pytest.mark.parametrize("over", [
    {"core": "lamella"},
    {"core": "auxetic_rib", "cell_mm": 4.0, "length_mm": 22.0},
    {"core": "lamella", "height_mm": 20.0, "width_mm": 18.0},
    {"core": "auxetic_rib", "cell_mm": 6.0, "height_mm": 20.0, "width_mm": 18.0},
])
def test_bending_cores_have_no_upright_column(over):
    cad = PadCoreCAD()
    p = params(CORE, **over)
    g = cad.geometry(p)
    assert not g["solid"] and cad.check(p) == []
    assert _upright_columns(cad.build(p), g) == []
    # the outermost member is the end wall: it touches the pad end (no solid end block)
    assert g["members"][0] - g["w"] / 2 == pytest.approx(-g["L"] / 2)


def test_buckling_posts_are_upright_columns():
    cad = PadCoreCAD()
    p = params(CORE, core="buckling_post")
    assert len(_upright_columns(cad.build(p), cad.geometry(p))) >= 4 * 3   # posts and end walls


def test_lamella_sheets_lean_and_keep_their_gap():
    g = PadCoreCAD().geometry(params(CORE))
    a = math.radians(g["lean_deg"])
    assert g["lean_deg"] == pytest.approx(45.0) and g["n"] >= 3
    assert g["pitch"] >= g["cell"] - 1e-9
    assert g["pitch"] * math.cos(a) - g["t"] >= CORE_GAP_MIN_MM - 1e-9      # perpendicular gap
    last_top = g["members"][-1] + g["w"] / 2 + g["hc"] * math.tan(a)
    assert last_top == pytest.approx(g["L"] / 2)                          # ends at the skin's end
    tall = PadCoreCAD().geometry(params(CORE, height_mm=20.0, width_mm=18.0))
    assert tall["hc"] == pytest.approx(CORE_LAMELLA_MAX_MM)                # base takes the rest


def test_auxetic_ribs_zigzag_with_alternating_kinks():
    cad = PadCoreCAD()
    g = cad.geometry(params(CORE, core="auxetic_rib"))
    assert g["n"] % 2 == 1 and len(g["members"]) == g["n"] + 1             # end ribs kink inward
    assert g["lean_deg"] >= CORE_RIB_LEAN_MIN_DEG and g["kink_mm"] > g["w"]  # no straight path
    assert g["w"] == pytest.approx(g["t"] / math.cos(math.radians(g["lean_deg"])))
    assert g["pitch"] - g["w"] - 2 * g["kink_mm"] >= CORE_GAP_MIN_MM - 1e-6  # bow-tie waist
    big = cad.geometry(params(CORE, core="auxetic_rib", cell_mm=6.0))
    assert big["lean_deg"] == pytest.approx(CORE_RIB_LEAN_DEG)
    tall = cad.geometry(params(CORE, core="auxetic_rib", height_mm=20.0, width_mm=18.0))
    assert tall["segments"] > 2 and tall["hc"] / tall["segments"] >= 1.5
    tiny = cad.check(params(CORE, core="auxetic_rib", cell_mm=2.0, length_mm=8.0))
    assert any("nearly posts" in m and "reduced to fit" in m for m in tiny)
