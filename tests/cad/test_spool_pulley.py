"""`spool` pulley option (2026-10-21, docs/decisions/2026-10-21-spool-flat-pulley.md): `round`
for the nylon cord as before, `flat` for the `tpu_strip` tendon (flanged flat drum of the
strip's width plus clearance, the strip pinned on a radial 2 mm dowel, the same horn pattern).
The compiler and the validator set the pulley from the route's tendon (`effective.spool_context`)."""

import copy
import hashlib
import math
import pathlib

import numpy as np
import pytest
import trimesh
from build123d import Vector, export_stl

from biogripper.compiler.cad.actuator import (
    ANCHOR_AZ_DEG,
    ANCHOR_DEPTH_MIN_MM,
    ANCHOR_WALL_MM,
    BASE_T_MM,
    CENTRE_HOLE_MM,
    FLANGE_MM,
    TOP_T_MM,
    SpoolCAD,
)
from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.base import PIN_D_MM
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import (
    TPU_STRIP_MM,
    brick_contexts,
    spool_context,
    strip_section_mm,
)
from biogripper.grammar.rules import derive
from biogripper.grammar.schema import Brick, Design, Provenance
from biogripper.grammar.validate import brick_geometry, validate

REG = load_registry()
CAD = SpoolCAD()
SERVOS = ("xl330_m288", "xm430_w350")
RADII = (7.0, 7.2, 8.5, 10.0, 12.75, 15.0)     # the YAML range 7 to 15 mm
FIX = pathlib.Path("tests/fixtures/core_finger.json")
TOL = 0.3


def flat(**over) -> dict:
    p = with_defaults(Brick(type="spool"), REG["spool"])
    p.update(spool_context({"tendon": "tpu_strip"}))
    p.update(over)
    return p


def stl_bytes(part, tmp_path, name) -> bytes:
    path = tmp_path / f"{name}.stl"
    export_stl(part, str(path), tolerance=0.02)
    return path.read_bytes()


def test_yaml_pulley_parameters():
    ps = REG["spool"].params
    assert list(ps["pulley"].enum) == ["round", "flat"] and ps["pulley"].default == "round"
    c = ps["belt_clearance_mm"]
    assert (c.min, c.max, c.default) == (0.3, 1.0, 0.5)


def test_spool_context_follows_the_tendon():
    assert spool_context({"tendon": "nylon_0_7"}) == {"tendon": "nylon_0_7", "pulley": "round"}
    assert spool_context({}) == {"tendon": "nylon_0_7", "pulley": "round"}
    assert spool_context({"tendon": "tpu_strip"}) == {
        "tendon": "tpu_strip", "pulley": "flat",
        "strip_w_mm": TPU_STRIP_MM[0], "strip_t_mm": TPU_STRIP_MM[1]}


@pytest.mark.parametrize("sv", SERVOS)
def test_round_drum_ignores_the_context(sv, tmp_path):
    """The round drum is the drum of before 2026-10-21: the context keys change no byte."""
    base = {**with_defaults(Brick(type="spool"), REG["spool"]), "servo": sv}
    base.pop("pulley")
    base.pop("belt_clearance_mm")
    ctx = {**base, **spool_context({"tendon": "nylon_0_7"}), "belt_clearance_mm": 1.0,
           "strip_w_mm": 9.0, "strip_t_mm": 3.0}
    a = stl_bytes(CAD.build(base), tmp_path, "a")
    b = stl_bytes(CAD.build(ctx), tmp_path, "b")
    assert hashlib.sha256(a).digest() == hashlib.sha256(b).digest()
    g = CAD.dims(ctx)
    assert (g["pulley"], g["H"], g["Rt"]) == ("round", 11.5, g["r"] + FLANGE_MM)
    assert CAD.hardware(ctx) == []


@pytest.mark.parametrize("sv", SERVOS)
@pytest.mark.parametrize("r", RADII)
@pytest.mark.parametrize("c", (0.3, 0.5, 1.0))
def test_flat_drum_box_and_solid(sv, r, c):
    p = flat(servo=sv, spool_radius_mm=r, belt_clearance_mm=c)
    part = CAD.build(p)
    assert part.is_valid and len(part.solids()) == 1
    bb = part.bounding_box().size
    w, t = TPU_STRIP_MM
    R = max(r + FLANGE_MM + t, CAD.dims(p)["Rb"])
    for got, want, axis in zip((bb.X, bb.Y, bb.Z), (2 * R, 2 * R, BASE_T_MM + w + 2 * c + TOP_T_MM),
                               "XYZ"):
        assert abs(got - want) < TOL, (axis, got, want)


@pytest.mark.parametrize("sv", SERVOS)
@pytest.mark.parametrize("r", (7.0, 10.0, 15.0))
def test_flat_drum_is_watertight(sv, r, tmp_path):
    path = tmp_path / "s.stl"
    export_stl(CAD.build(flat(servo=sv, spool_radius_mm=r)), str(path), tolerance=0.02)
    assert trimesh.load(path).is_watertight


@pytest.mark.parametrize("sv", SERVOS)
@pytest.mark.parametrize("r", RADII)
def test_anchor_hole_depth_and_walls(sv, r):
    """Over the whole radius range the anchor dowel engages at least one pin diameter and keeps
    0.8 mm to the centre bore and to every horn-screw bore (counterbores stop above it)."""
    p = flat(servo=sv, spool_radius_mm=r)
    g = CAD.dims(p)
    assert g["anchor_depth"] >= ANCHOR_DEPTH_MIN_MM
    assert g["pin_len"] == round(g["anchor_depth"] + g["strip_t"] - 0.2)
    a = math.radians(ANCHOR_AZ_DEG)
    b = g["bc"] / 2
    assert g["r"] - g["anchor_depth"] >= CENTRE_HOLE_MM / 2 + ANCHOR_WALL_MM - 1e-6
    for t in np.linspace(g["r"] - g["anchor_depth"], g["r"], 40):
        x, y = t * math.cos(a), t * math.sin(a)
        for sx, sy in ((b, 0), (0, b), (-b, 0), (0, -b)):
            assert math.hypot(x - sx, y - sy) >= g["hole"] / 2 + PIN_D_MM / 2 + ANCHOR_WALL_MM - 1e-6
    # counterbore floor 0.8 mm above the hole's top
    assert g["cb_floor"] == pytest.approx(g["z_anchor"] + PIN_D_MM / 2 + ANCHOR_WALL_MM)


def test_anchor_hole_is_cut():
    p = flat(spool_radius_mm=10.0)
    g = CAD.dims(p)
    part = CAD.build(p)
    a = math.radians(ANCHOR_AZ_DEG)
    z = -g["H"] / 2 + g["z_anchor"]

    def inside(t: float) -> bool:
        return part.is_inside(Vector(t * math.cos(a), t * math.sin(a), z))

    assert not inside(g["r"] - 0.5) and not inside(g["r"] - g["anchor_depth"] + 0.3)
    assert inside(g["r"] - g["anchor_depth"] - 0.3)
    # beside the hole, off its axis, the drum is solid
    off = math.radians(ANCHOR_AZ_DEG + 20)
    assert part.is_inside(Vector((g["r"] - 1) * math.cos(off), (g["r"] - 1) * math.sin(off), z))


def test_flat_hardware_and_checks():
    assert CAD.hardware(flat(spool_radius_mm=10.0)) == [
        {"part": "spool_anchor_pin", "material": "steel_dowel_2x5", "qty": 1}]
    assert CAD.hardware(flat(spool_radius_mm=7.0)) == [
        {"part": "spool_anchor_pin", "material": "steel_dowel_2x4", "qty": 1}]
    assert CAD.check(flat(spool_radius_mm=10.0)) == []
    msg = CAD.check(flat(spool_radius_mm=5.0))
    assert any("anchor pin" in m for m in msg)
    assert any("flat pulley for a nylon_0_7" in m for m in CAD.check(flat(tendon="nylon_0_7")))
    rnd = {**flat(), "pulley": "round"}
    assert any("round pulley for a tpu_strip" in m for m in CAD.check(rnd))
    with pytest.raises(ValueError):
        CAD.dims(flat(pulley="vee"))


def _strip_design() -> Design:
    d = Design.model_validate_json(FIX.read_text())
    for f in d.fingers:
        for t in f.tendons:
            t.route.params.update({"tendon": "tpu_strip", "channel_mm": 4.5})
    return d


def test_compiler_and_validator_give_a_strip_spool_the_flat_drum(tmp_path):
    d = _strip_design()
    res = compile_design(d, REG, root=tmp_path, finger=0)
    spool = next(p for p in res.parts if p.name == "f0_spool0")
    mesh = trimesh.load(spool.stl)
    assert mesh.is_watertight
    # the strip that passes the 4.5 mm channel (2026-10-21, strip-in-round-channel)
    w = strip_section_mm(4.5)[0]
    assert mesh.extents[2] == pytest.approx(BASE_T_MM + w + 2 * 0.5 + TOP_T_MM, abs=TOL)
    assert any(b["part"] == "spool_anchor_pin" and b["brick"] == "spool" for b in res.bom)
    ctx = brick_contexts(d, REG, antagonists=False)
    for f in d.fingers:
        for t in f.tendons:
            p = ctx[id(t.actuator)]
            assert p["pulley"] == "flat" and p["strip_t_mm"] == TPU_STRIP_MM[1]
            assert brick_geometry(t.actuator, REG["spool"], p) == []
    assert not [e for e in validate(d, REG).errors if "spool" in e]


def test_cord_spool_stays_round_and_an_explicit_mismatch_fails(tmp_path):
    d = Design.model_validate_json(FIX.read_text())
    res = compile_design(d, REG, root=tmp_path, finger=0)
    assert not any(b["part"] == "spool_anchor_pin" for b in res.bom)
    spool = next(p for p in res.parts if p.name == "f0_spool0")
    assert trimesh.load(spool.stl).extents[2] == pytest.approx(11.5, abs=TOL)
    bad = _strip_design()
    bad.fingers[0].tendons[0].actuator.params["pulley"] = "round"
    errs = [e for e in validate(bad, REG).errors if "spool" in e]
    assert errs and "round pulley for a tpu_strip" in errs[0]
    bad2 = copy.deepcopy(d)
    bad2.fingers[0].tendons[0].actuator.params["pulley"] = "flat"
    assert any("flat pulley for a nylon_0_7" in e for e in validate(bad2, REG).errors)


def test_derive_draws_no_pulley_parameter():
    rng = np.random.default_rng(1001)
    seen = 0
    for _ in range(40):
        d = derive(rng, REG, "iso50", Provenance(agent="blind"))
        for f in d.fingers:
            for t in f.tendons:
                if t.actuator.type == "spool":
                    seen += 1
                    assert set(t.actuator.params) == {"spool_radius_mm", "servo"}
    assert seen > 0
