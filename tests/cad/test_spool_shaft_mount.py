"""Spool `mount: shaft` for the AX-12A (docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md).

The lab's AX-12A has no horn; the spool copies the bare-shaft interface of the orange pulley
Raman measured on 2026-11-09 (`hardware/servo-mounts.yaml` `mounts.ax12a.shaft_mount`). Every
horn-mount spool keeps its geometry, and first finger v3 with the shaft mount (13b4990c960c, parent
ac1f4f7a1a4c) compiles with the printed TPU parts unchanged."""

import pathlib

import pytest
import yaml
from build123d import Vector

from biogripper.compiler.cad.actuator import (
    BASE_T_MM,
    DRUM_H_MM,
    KNOT_ROOM_MM,
    SHAFT_HEAD_H_MM,
    TENDON_HOLE_MM,
    TOP_T_MM,
    SpoolCAD,
)
from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.kit import _SERVO_FALLBACK, servo
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.grammar.validate import validate

V3 = pathlib.Path("tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json")
V3_SHAFT = pathlib.Path("tests/cad/data/first_finger_v3_13b4990c960c.json")
P = {"servo": "ax12a", "spool_radius_mm": 11.5, "mount": "shaft"}
MEASURED = {"bore_d_mm": 6.22, "bore_depth_mm": 4.08, "floor_mm": 1.71, "key_hole_d_mm": 2.55,
            "key_slot_w_mm": 1.75, "head_recess_d_mm": 5.6, "hub_ring_od_mm": 9.28}
EPS = 0.005      # probes either side of a measured surface, inside the 0.01 mm tolerance


@pytest.fixture(scope="module")
def built():
    sp = SpoolCAD()
    return sp.dims(P), sp.build(P)


def solid_at(part, x, y, z) -> bool:
    return part.is_inside(Vector(x, y, z))


def test_measured_numbers_live_in_the_servo_entry():
    entry = yaml.safe_load(pathlib.Path("hardware/servo-mounts.yaml").read_text())["mounts"]["ax12a"]
    m = entry["shaft_mount"]
    assert m["source"] == "measured on the lab's orange pulley, Raman 2026-11-09"
    assert {k: m[k] for k in MEASURED} == MEASURED
    # the floor is derived from the pulley's height, recess depth and bore depth
    assert m["floor_mm"] == pytest.approx(m["pulley_height_mm"] - m["head_recess_depth_mm"]
                                          - m["bore_depth_mm"], abs=0.005)
    assert servo("ax12a")["shaft_mount"] == m == _SERVO_FALLBACK["ax12a"]["shaft_mount"]
    assert all("shaft_mount" not in servo(s) for s in ("xl330_m288", "xc330_m288", "xm430_w350"))


def test_shaft_spool_is_one_valid_watertight_solid(built):
    g, part = built
    assert part.is_valid and len(part.solids()) == 1
    assert part.is_manifold
    bb = part.bounding_box()
    assert bb.size.X == pytest.approx(2 * g["Rb"], abs=0.3)
    assert bb.size.Y == pytest.approx(2 * g["Rb"], abs=0.3)
    assert bb.size.Z == pytest.approx(g["H"], abs=0.3)


def test_drum_flanges_and_tendon_hole_unchanged(built):
    g, _ = built
    horn = SpoolCAD().dims({"servo": "ax12a", "spool_radius_mm": 11.5})
    assert (g["r"], g["Rt"], g["drum_h"]) == (horn["r"], horn["Rt"], horn["drum_h"]) == (11.5, 13.5, 8.0)
    assert g["Rb"] == 13.5 and g["pulley"] == "round"
    # the body over the hub ring is the horn spool's 11.5 mm; only the ring is added
    assert g["H"] - g["hub_h"] == pytest.approx(BASE_T_MM + DRUM_H_MM + TOP_T_MM) == horn["H"]
    assert g["z_drum"] - g["hub_h"] == pytest.approx(horn["z_drum"])


def test_interface_dimensions_match_the_measurements(built):
    g, part = built
    z0 = -g["H"] / 2                       # servo face
    rb, rr, rk = MEASURED["bore_d_mm"] / 2, MEASURED["head_recess_d_mm"] / 2, MEASURED["key_hole_d_mm"] / 2
    depth, floor = MEASURED["bore_depth_mm"], MEASURED["floor_mm"]
    # shaft bore: radius 3.11 from the servo face to 4.08 deep (probe along -Y, away from the slot)
    for z in (z0 + 0.5, z0 + depth / 2, z0 + depth - 0.1):
        assert not solid_at(part, 0, -(rb - EPS), z) and solid_at(part, 0, -(rb + EPS), z)
    # floor from 4.08 to 4.08 + 1.71
    zm = z0 + depth + floor / 2
    assert not solid_at(part, 0, -(rb - 0.3), z0 + depth - EPS)
    assert solid_at(part, 0, -(rb - 0.3), z0 + depth + EPS)
    assert solid_at(part, 0, -(rr - 0.3), z0 + depth + floor - EPS)
    assert not solid_at(part, 0, -(rr - 0.3), z0 + depth + floor + EPS)
    # keyhole: the 2.55 mm hole, and the 1.75 mm slot from the centre to the bore circle on +X
    assert not solid_at(part, 0, -(rk - EPS), zm) and solid_at(part, 0, -(rk + EPS), zm)
    w = MEASURED["key_slot_w_mm"] / 2
    assert not solid_at(part, 2.0, w - EPS, zm) and solid_at(part, 2.0, w + EPS, zm)
    assert not solid_at(part, rb - 0.05, 0, zm) and solid_at(part, rb + EPS + 0.01, 0, zm)
    assert solid_at(part, -2.0, 0, zm)                      # one side only
    assert rk + rb == pytest.approx(4.4, abs=0.05)          # keyhole length about 4.4 mm
    # head recess: radius 2.8 from the floor to the far face
    for z in (z0 + depth + floor + 0.5, g["H"] / 2 - 0.5):
        assert not solid_at(part, 0, -(rr - EPS), z) and solid_at(part, 0, -(rr + EPS), z)
    # hub ring: outer radius 4.64 on the servo face, `hub_h` high
    ro = MEASURED["hub_ring_od_mm"] / 2
    assert solid_at(part, 0, -(ro - EPS), z0 + 0.5) and not solid_at(part, 0, -(ro + EPS), z0 + 0.5)
    assert solid_at(part, 0, -(ro + 1.0), z0 + g["hub_h"] + 0.5)      # the flange above it
    assert not solid_at(part, 0, -(ro + 1.0), z0 + g["hub_h"] - 0.5)


def test_tendon_hole_clears_the_screw_head(built):
    g, _ = built
    hole_low = g["z_drum"] - TENDON_HOLE_MM / 2
    assert hole_low - g["floor_top"] == pytest.approx(SHAFT_HEAD_H_MM + KNOT_ROOM_MM)
    assert g["hub_h"] == pytest.approx(3.39) and g["H"] == pytest.approx(14.89)
    assert g["recess_depth"] == pytest.approx(g["H"] - 4.08 - 1.71)


def test_shaft_mount_hardware_orientation_and_limits():
    sp = SpoolCAD()
    assert sp.check(P) == []
    hw = sp.hardware(P)
    assert [(h["part"], h["qty"]) for h in hw] == [("spool_centre_screw", 1)]
    assert sp.part_orientations(P) == {"": "flange_up"}
    assert sp.part_orientations({"servo": "ax12a", "spool_radius_mm": 11.5}) == {}
    with pytest.raises(ValueError, match="only the ax12a"):
        sp.dims({"servo": "xl330_m288", "spool_radius_mm": 10.0, "mount": "shaft"})
    with pytest.raises(ValueError, match="round pulley only"):
        sp.dims({**P, "pulley": "flat"})
    with pytest.raises(ValueError, match="mount 'bayonet'"):
        sp.dims({**P, "mount": "bayonet"})


# volume and bounding box of every horn-mount spool before the shaft mount (main 75eeeaf);
# the STLs were also bit-identical (sha256) before and after on 2026-11-09
BEFORE = [
    (("xl330_m288", 10.0, "round"), 3313.554949, (24.0, 24.0, 11.5)),
    (("xl330_m288", 10.0, "flat"), 3705.311679, (27.0, 27.0, 10.5)),
    (("xl330_m288", 7.0, "round"), 1345.864855, (18.0, 18.0, 11.5)),
    (("xl330_m288", 7.0, "flat"), 1795.246625, (21.0, 21.0, 10.5)),
    (("xm430_w350", 11.5, "round"), 4212.876621, (27.0, 27.0, 11.5)),
    (("xm430_w350", 11.5, "flat"), 4717.72013, (30.0, 30.0, 10.5)),
    (("xm430_w350", 15.0, "round"), 7709.777274, (34.0, 34.0, 11.5)),
    (("xm430_w350", 15.0, "flat"), 8046.624291, (37.0, 37.0, 10.5)),
    (("ax12a", 11.5, "round"), 4430.548372, (27.0, 27.0, 11.5)),
    (("ax12a", 11.5, "flat"), 4794.547552, (30.0, 30.0, 10.5)),
    (("ax12a", 10.0, "round"), 3604.122585, (24.0, 24.0, 11.5)),
    (("ax12a", 10.0, "flat"), 3752.003089, (27.0, 27.0, 10.5)),
]


@pytest.mark.parametrize("case,volume,size", BEFORE)
def test_horn_mount_spools_unchanged(case, volume, size):
    s, r, pulley = case
    for p in ({"servo": s, "spool_radius_mm": r, "pulley": pulley},
              {"servo": s, "spool_radius_mm": r, "pulley": pulley, "mount": "horn"}):
        part = SpoolCAD().build(p)
        bb = part.bounding_box().size
        assert part.volume == pytest.approx(volume, abs=1e-4)
        assert (bb.X, bb.Y, bb.Z) == pytest.approx(size, abs=1e-6)


def test_derive_never_draws_the_mount():
    spec = load_registry()["spool"]
    assert spec.params["mount"].enum == ["horn", "shaft"]
    assert spec.params["mount"].default == "horn" and not spec.params["mount"].drawn


def test_v3_shaft_design_compiles(tmp_path):
    reg = load_registry()
    old = Design.model_validate_json(V3.read_text())
    d = Design.model_validate_json(V3_SHAFT.read_text())
    assert d.design_id == "13b4990c960c" and d.provenance.parent == old.design_id == "ac1f4f7a1a4c"
    for f in d.fingers:
        assert f.tendons[0].actuator.params == {"spool_radius_mm": 11.5, "servo": "ax12a",
                                                "mount": "shaft"}
    assert validate(d, reg).ok
    res = compile_design(d, reg, root=tmp_path, finger=0)
    assert not res.geometry and not res.missing
    assert [p.name for p in res.parts] == ["f0_root", "f0_chain00", "f0_return", "f0_spool0"]
    spool = next(p for p in res.parts if p.name == "f0_spool0")
    assert (spool.material, spool.orientation) == ("pla", "flange_up")
    assert any(b.get("part") == "spool_centre_screw" for b in res.bom)
    # the TPU parts (printed on the P1S from ac1f4f7a1a4c) and the root are the same STLs
    ref = compile_design(old, reg, root=tmp_path / "old", finger=0)
    for name in ("f0_root", "f0_chain00", "f0_return"):
        a = pathlib.Path(next(p.stl for p in res.parts if p.name == name)).read_bytes()
        b = pathlib.Path(next(p.stl for p in ref.parts if p.name == name)).read_bytes()
        assert a == b, name
