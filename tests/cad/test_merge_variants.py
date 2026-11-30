"""Batch-3 merge variants (docs/decisions/2026-10-20-batch-03-merge-variants.md):
`jamming_string.collar` and `ratchet.release`; the source-only bricks keep their parameters.
"""

import itertools

import pytest
import trimesh

from biogripper.compiler.cad.base import export_part
from biogripper.compiler.cad.jamming_string import COLLAR_MIN_T_MM, JammingStringCAD
from biogripper.compiler.cad.locks import RatchetCAD
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

REG = load_registry()


def params(name, **over) -> dict:
    p = with_defaults(Brick(type=name), REG[name])
    p.update(over)
    return p


def test_parameter_counts_stay_within_eight():
    for name in ("jamming_string", "ratchet", "pad_bristle", "route", "tip_bistable", "flexure",
                 "pad_microspine", "log_spiral", "wrist", "pad_scales", "pad_plain", "pad_core",
                 "pad_tread"):
        assert len(REG[name].params) <= 8, name
    assert REG["jamming_string"].params["collar"].enum == ["none", "tpu"]
    assert REG["ratchet"].params["release"].enum == ["none", "cable_pawl"]


def test_unchanged_bricks_keep_their_parameters():
    # pad_bristle (rake_deg) and tip_bistable (frame) changed on 2026-10-21:
    # tests/cad/test_merge_variants_b4.py
    want = {"route": {"channel_mm", "offset_mm", "tendon"},
            "flexure": {"pitch_mm", "hinge_mm", "hinge_len_mm", "width_mm", "material"},
            "log_spiral": {"pitch_mm", "ratio", "start_mm", "count", "material"},
            "wrist": {"segments", "family", "pitch_mm", "servo"},   # servo 2026-10-21 (wrist-servo)
            "pad_scales": {"length_mm", "scale_pitch_mm", "material"}}
    for name, keys in want.items():
        assert set(REG[name].params) == keys, name


def test_jamming_string_defaults_unchanged():
    cad = JammingStringCAD()
    p = params("jamming_string")
    assert p["collar"] == "none"
    assert [n for n, _ in cad.parts(p)] == [f"b{k:02d}" for k in range(8)]
    assert cad.part_materials(p) == {} and cad.check(p) == []


@pytest.mark.parametrize("material", ["tpu95a", "pla", "petg"])
def test_jamming_string_collars(material, tmp_path):
    cad = JammingStringCAD()
    p = params("jamming_string", collar="tpu", material=material)
    parts = dict(cad.parts(p))
    assert len(parts) == 8 + 7
    g = cad.dims(p)
    c = parts["c00"]
    assert c.is_valid and len(c.solids()) == 1
    bb = c.bounding_box().size
    assert bb.X == pytest.approx(g["pitch"] - g["lx"] - 0.2, abs=1e-3)      # thinner than the gap
    assert bb.Y == pytest.approx(g["collar_od"], abs=0.05)                 # as wide as the flat
    mats = cad.part_materials(p)
    assert set(mats.values()) == {"tpu95a"} and len(mats) == 7
    assert cad.part_orientations(p)["c00"] == "proximal_down"
    whole = cad.build(p)
    assert len(whole.solids()) == 15
    assert whole.bounding_box().size.X == pytest.approx((8 - 1) * g["pitch"] + g["lx"], abs=0.3)
    stl, _ = export_part(c, "collar", tmp_path)
    assert trimesh.load(stl).is_watertight


def test_jamming_string_collar_corners():
    cad = JammingStringCAD()
    spec = REG["jamming_string"]
    ranges = {k: (spec.params[k].min, spec.params[k].max) for k in ("pitch_mm", "bead_mm", "string_mm")}
    for combo in itertools.product(*ranges.values()):
        p = params("jamming_string", collar="tpu", **dict(zip(ranges, combo, strict=True)))
        g = cad.dims(p)
        msgs = cad.check(p)
        if g["collar"]:
            assert msgs == [] and g["collar_t"] >= COLLAR_MIN_T_MM
            assert cad.collar(p).is_valid
        else:
            assert msgs and "reduced to fit" in msgs[0]


def test_ratchet_release_pawl(tmp_path):
    cad = RatchetCAD()
    p0, p1 = params("ratchet"), params("ratchet", release="cable_pawl")
    assert p0["release"] == "none" and cad.hardware(p0) == []
    a, b = cad.pawl(p0), cad.pawl(p1)
    assert b.is_valid and len(b.solids()) == 1
    # slits cut, eyelet added: the box keeps X and Y, gains the eyelet in Z
    sa, sb = a.bounding_box().size, b.bounding_box().size
    assert (sb.X, sb.Y) == pytest.approx((sa.X, sa.Y)) and sb.Z == pytest.approx(sa.Z + 2.0, abs=1e-3)
    (cable,) = cad.hardware(p1)
    assert cable["part"] == "ratchet_release_cable"
    stl, _ = export_part(b, "pawl_release", tmp_path)
    assert trimesh.load(stl).is_watertight
    for pitch in (1.0, 3.0):
        assert cad.pawl(params("ratchet", release="cable_pawl", pitch_mm=pitch)).is_valid
    with pytest.raises(ValueError):
        cad.pawl(params("ratchet", release="spring"))


def test_ratchet_release_tongue_is_free_at_the_distal_end():
    """The slits run through the distal face: a section just inside it cuts the roof into a
    tongue separate from the side walls."""
    from build123d import Box, Location

    cad = RatchetCAD()
    g = cad.dims(params("ratchet"))
    b = cad.pawl(params("ratchet", release="cable_pawl"))
    sl = b & Box(0.4, 20, 20).moved(Location((3.0, 0, 0)))
    assert len(sl.solids()) >= 2                       # tongue (with tooth or eyelet) and the U of walls
    assert g["Zb"] > 0
