"""Ratchet strip crest land (docs/decisions/2026-10-20-parameter-ranges.md): the sharp saw-tooth
crest measured 0.28 mm in the DfM critic at the default pitch, below the 0.8 mm minimum wall of
every material; the strip now keeps a 0.8 mm crest land and the pawl tooth fills the gap."""

import pytest
import trimesh

from biogripper.compiler.cad.base import export_part
from biogripper.compiler.cad.locks import TIP_LAND_MM, RatchetCAD
from biogripper.critics.dfm import min_thickness
from biogripper.grammar.bricks import load_registry

REG = load_registry()


@pytest.mark.parametrize("pitch", [REG["ratchet"].params["pitch_mm"].min, 2.0, REG["ratchet"].params["pitch_mm"].max])
@pytest.mark.parametrize("release", ["none", "cable_pawl"])
def test_ratchet_parts_meet_the_minimum_wall(tmp_path, pitch, release):
    cad = RatchetCAD()
    p = {"pitch_mm": pitch, "teeth": 12, "release": release}
    floor = max(REG["ratchet"].printability["min_wall_mm"].values())
    for name, part in cad.parts(p):
        stl, _ = export_part(part, f"{name}_{pitch}_{release}", tmp_path)
        mesh = trimesh.load(stl)
        assert mesh.is_watertight
        assert min_thickness(mesh, 400) >= floor, (name, pitch, release)


def test_strip_box_keeps_its_driving_dimensions():
    cad = RatchetCAD()
    p = {"pitch_mm": 2.0, "teeth": 12}
    g = cad.dims(p)
    size = cad.strip(p).bounding_box().size
    assert (size.X, size.Y, size.Z) == pytest.approx((g["Ls"], 4.0, g["Zs"]), abs=1e-3)
    assert g["land"] == TIP_LAND_MM
