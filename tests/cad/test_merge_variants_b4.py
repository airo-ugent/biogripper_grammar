"""Batch-4 merge variants: `tip_bistable.frame` and the `material` range without pla
(docs/decisions/2026-10-21-tip_bistable-frame.md), `pad_bristle.rake_deg`
(docs/decisions/2026-10-21-pad_bristle-rake.md), `palm.layout` with four fingers
(docs/decisions/2026-10-21-palm-layout.md). Defaults build the parts of before; the byte check
of the reference parts is in the decision entries (STL hashes before and after)."""

import math

import numpy as np
import pytest
import trimesh
from build123d import Axis

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.hub import (
    LAYOUT_ANGLES,
    PalmCAD,
    finger_angles,
    min_spacing,
)
from biogripper.compiler.cad.tips import (
    BISTABLE_TAB_MIN_MM,
    PadBristleCAD,
    TipBistableCAD,
)
from biogripper.grammar.bricks import check_params, load_registry, with_defaults
from biogripper.grammar.effective import parts_of
from biogripper.grammar.schema import Brick

REG = load_registry()
TOL = 0.3


def params(name, **over) -> dict:
    p = with_defaults(Brick(type=name), REG[name])
    p.update(over)
    return p


def test_parameter_counts_and_ranges():
    for name in ("tip_bistable", "pad_bristle", "palm", "pad_miura"):
        assert len(REG[name].params) <= 8, name
    tb = REG["tip_bistable"].params
    assert tb["material"].enum == ["tpu95a", "petg"] and tb["frame"].enum == ["none", "pla", "petg"]
    assert tb["frame"].default == "none"
    errs = check_params(Brick(type="tip_bistable", params={"material": "pla"}), REG["tip_bistable"])
    assert errs and "material" in errs[0]
    rk = REG["pad_bristle"].params["rake_deg"]
    assert (rk.min, rk.max, rk.default) == (0, 40, 0)
    pl = REG["palm"].params
    assert pl["layout"].enum == ["radial", "anisodactyl", "zygodactyl"] and pl["layout"].default == "radial"
    assert pl["finger_count"].enum == [2, 3, 4] and pl["finger_count"].default == 3


# ---------------------------------------------------------------- tip_bistable

def test_bistable_default_is_one_part_as_before():
    cad = TipBistableCAD()
    p = params("tip_bistable")
    assert [n for n, _ in cad.parts(p)] == [""] and parts_of("tip_bistable", p) == 1
    assert cad.part_materials(p) == {"": "tpu95a"} and cad.part_orientations(p) == {"": "flat"}
    assert cad.check(p) == []
    a, b = cad.build(p), cad.parts(p)[0][1]
    assert a.volume == pytest.approx(b.volume) and len(a.faces()) == len(b.faces())
    # pla still builds for old genomes and archives, the YAML range rejects it
    assert cad.build(params("tip_bistable", material="pla")).is_valid


@pytest.mark.parametrize("frame", ["pla", "petg"])
@pytest.mark.parametrize("material", ["tpu95a", "petg"])
@pytest.mark.parametrize("snap_n", [1, 4, 10])
def test_bistable_frame_parts(frame, material, snap_n):
    cad = TipBistableCAD()
    p = params("tip_bistable", frame=frame, material=material, snap_n=snap_n)
    parts = dict(cad.parts(p))
    assert list(parts) == ["", "leaf"] and parts_of("tip_bistable", p) == 2
    assert cad.part_materials(p) == {"": frame, "leaf": material}
    assert cad.part_orientations(p) == {"": "flat", "leaf": "edge_flat"}
    for n, part in parts.items():
        assert part.is_valid and len(part.solids()) == 1, n
    bb = cad.build(p).bounding_box().size
    for got, want in zip((bb.X, bb.Y, bb.Z), (18.0, 16.0, 10.0), strict=True):
        assert abs(got - want) < TOL
    # leaf and frame meet line to line: no overlap; the tabs fill the slots
    assert (parts[""] & parts["leaf"]).volume == pytest.approx(0.0, abs=1e-3)
    g = cad.geometry(p)
    assert g["slot_depth"] >= BISTABLE_TAB_MIN_MM and cad.check(p) == []
    # printed in the rest state: the crown pad is the leaf's highest face, proud of its lands
    leaf = parts["leaf"]
    tops = sorted({round(f.center().Z, 3) for f in leaf.faces().filter_by(Axis.Z)})
    assert leaf.bounding_box().max.Z == pytest.approx(5.0)
    assert g["z_leaf"] + g["t"] == pytest.approx(5.0 - 1.5 - g["rise"])
    assert round(g["z_leaf"] + g["t"], 3) in tops


def test_bistable_frame_parts_are_watertight(tmp_path):
    cad = TipBistableCAD()
    for over in ({"frame": "pla"}, {"frame": "petg", "material": "petg", "snap_n": 10}):
        for n, part in cad.parts(params("tip_bistable", **over)):
            stl, _ = export_part(part, f"bs_{n or 'frame'}", tmp_path)
            assert trimesh.load(stl).is_watertight, (over, n)


def test_bistable_slot_clause_and_snap_restraint():
    cad = TipBistableCAD()
    low = params("tip_bistable", frame="pla", height_mm=8.0)
    assert any("frame slot" in m for m in cad.check(low))
    assert cad.check(params("tip_bistable", height_mm=8.0)) == []      # no frame, no slot
    r = cad.snap_restraint(params("tip_bistable"))
    assert r["restraint"] == "self" and not r["snap_verified"] and "bs_tpu_none" in r["needs"]
    assert cad.snap_restraint(params("tip_bistable", frame="petg"))["snap_verified"]
    assert cad.snap_restraint(params("tip_bistable", material="petg"))["snap_verified"]
    assert {cad.snap_restraint(params("tip_bistable", frame=f))["printed_state"]
            for f in ("none", "pla")} == {"rest"}
    with pytest.raises(ValueError):
        cad.parts(params("tip_bistable", frame="steel"))


# ---------------------------------------------------------------- pad_bristle

def _faces_up(part, z):
    return [f for f in part.faces().filter_by(Axis.Z) if abs(f.center().Z - z) < 1e-3]


def test_bristle_rake_zero_is_the_upright_field():
    cad = PadBristleCAD()
    p = params("pad_bristle")
    assert p["rake_deg"] == 0
    a = cad.build(p)
    b = cad.build({k: v for k, v in p.items() if k != "rake_deg"})
    assert a.volume == pytest.approx(b.volume) and len(a.faces()) == len(b.faces())
    assert cad.check(p) == []


@pytest.mark.parametrize("rake", [10, 20, 40])
@pytest.mark.parametrize("length", [8.0, 16.0, 30.0])
def test_bristle_rake_leans_the_tips_proximally(rake, length):
    cad = PadBristleCAD()
    p = params("pad_bristle", rake_deg=rake, length_mm=length, bristle_h_mm=3)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1
    L, W, base, bh = cad.dims(p)
    bb = part.bounding_box()
    assert abs(bb.size.X - L) < TOL and abs(bb.size.Y - W) < TOL
    assert abs(bb.size.Z - (base + bh)) < TOL
    want, built = cad.rake(p)
    assert built == pytest.approx(want)            # 3 mm bristles lean fully on every length
    # each tip is the root circle moved bh tan(rake) toward -X: the tips sit flat at the top
    top = bb.max.Z
    tips = _faces_up(part, top)
    assert tips
    off = bh * math.tan(math.radians(built))
    x_root_max = L / 2 - 0.5 - p["bristle_d_mm"] / 2
    assert max(t.center().X for t in tips) == pytest.approx(x_root_max - off, abs=1e-3)
    assert min(t.center().X for t in tips) >= -L / 2 + 0.5 + p["bristle_d_mm"] / 2 - 1e-3


def test_bristle_rake_reduced_to_fit_and_slenderness():
    cad = PadBristleCAD()
    p = params("pad_bristle", rake_deg=40, length_mm=8.0, bristle_h_mm=8, bristle_d_mm=1.2)
    want, built = cad.rake(p)
    assert built < want
    msgs = cad.check(p)
    assert any("reduced to fit" in m for m in msgs)
    part = cad.build(p)
    assert part.is_valid and abs(part.bounding_box().size.X - 8.0) < TOL
    # a leaning bristle is thinner across the lean: 5 / (0.8 cos^2 40) = 10.6 > 8
    assert any("slenderness" in m for m in cad.check(params("pad_bristle", rake_deg=40)))
    assert not any("slenderness" in m for m in cad.check(params("pad_bristle", rake_deg=20)))


def test_bristle_rake_is_watertight(tmp_path):
    stl, _ = export_part(PadBristleCAD().build(params("pad_bristle", rake_deg=40, bristle_h_mm=3)),
                         "bristle_rake40", tmp_path)
    assert trimesh.load(stl).is_watertight


# ---------------------------------------------------------------- palm

def test_palm_radial_angles_unchanged():
    for n in (2, 3, 4):
        assert finger_angles(n) == [90.0 + 360.0 * k / n for k in range(n)]
    assert sorted(finger_angles(4, "zygodactyl")) == sorted((a + 45.0) % 360 for a in finger_angles(4))
    a = LAYOUT_ANGLES["anisodactyl"]
    assert np.diff(a).tolist() == [45.0, 45.0, 135.0] and 360 - a[-1] + a[0] == 135.0
    with pytest.raises(ValueError):
        finger_angles(3, "anisodactyl")


@pytest.mark.parametrize("layout", ["radial", "anisodactyl", "zygodactyl"])
def test_palm_four_fingers_build_on_the_disc(layout):
    cad = PalmCAD()
    spacing = min_spacing(4, 20.0, 18.0, 22.0, layout=layout) + 0.2
    p = params("palm", finger_count=4, layout=layout, angle_deg=22, spacing_mm=spacing,
               diameter_mm=90)
    assert cad.check(p) == [], cad.check(p)
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1
    bb = part.bounding_box().size
    assert abs(bb.X - 90) < TOL and abs(bb.Y - 90) < TOL and abs(bb.Z - 14.0) < TOL
    # four root pockets: eight root inserts plus the four mount inserts
    # four root pockets: four 3 mm tendon holes through the plate at the layout's angles
    tendon = [f for f in part.faces() if str(f.geom_type).endswith("CYLINDER")
              and abs(f.radius - 1.5) < 1e-3]
    assert len(tendon) == 4
    axes = [f.bounding_box().center() for f in tendon]        # a full cylinder: its axis
    got = sorted((round(c.X, 2), round(c.Y, 2)) for c in axes)
    g = cad.dims(p)
    off = g["rd"] / 2 - g["ch_depth"]          # inward of the pocket centre along its yawed axis
    want = sorted((round(g["rc"] * math.cos(math.radians(a)) - off * math.cos(math.radians(a + 22)), 2),
                   round(g["rc"] * math.sin(math.radians(a)) - off * math.sin(math.radians(a + 22)), 2))
                  for a in finger_angles(4, layout))
    assert got == pytest.approx(want, abs=0.02)


def test_palm_layout_clauses():
    cad = PalmCAD()
    msg = cad.check(params("palm", finger_count=3, layout="anisodactyl"))
    assert any("needs finger_count 4" in m for m in msg)
    # anisodactyl with 20 x 18 mm roots needs about an 88 mm disc; 24 mm roots do not fit 90 mm
    for yaw in range(31):
        s = min_spacing(4, 24.0, 18.0, float(yaw), layout="anisodactyl")
        p = params("palm", finger_count=4, layout="anisodactyl", angle_deg=yaw, spacing_mm=s,
                   diameter_mm=90, root_depth_mm=24.0)
        assert any("past the" in m for m in cad.check(p)), yaw
    # zygodactyl is the radial four turned 45 degrees: same spacing floor at yaw 0 and 45
    assert min_spacing(4, 20.0, 18.0, 0.0, layout="zygodactyl") == pytest.approx(
        min_spacing(4, 20.0, 18.0, 0.0), abs=0.02)


def test_palm_default_is_radial_and_orients_as_before():
    cad = load_cad(REG["palm"])
    p = params("palm")
    assert cad.layout(p) == "radial" and cad.angles(p) == finger_angles(3)
    assert cad.part_orientations(p) == {"": "flat_down".replace("flat", "flange")}
