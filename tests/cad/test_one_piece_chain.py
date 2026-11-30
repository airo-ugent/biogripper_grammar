"""One-piece vertebra chain and the AX-12A spool (docs/decisions/2026-11-03-vertebra-chain-integrity.md).

The v3 first finger (design ac1f4f7a1a4c: cfd08e0de7ef with `chain: one_piece` on every
vertebra and an AX-12A spool of 11.5 mm) compiles its eleven vertebrae and the pad_plain tip
into one TPU part held together only by two side bridges per joint; the search never draws the
new parameters; the AX-12A spool takes the 16 mm horn circle."""

import json
import math
import pathlib

import numpy as np
import pytest
from build123d import Box, Pos

from biogripper.compiler.cad.actuator import CENTRE_HOLE_MM, SpoolCAD
from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.kit import servo
from biogripper.compiler.cad.tips import PadPlainCAD
from biogripper.compiler.cad.vertebra import (
    HINGE_LEN_MM,
    ONE_PIECE_GAP_MM,
    VertebraCAD,
    bridge_stiffness_nmm_per_rad,
    one_piece,
    one_piece_joints,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import (
    joint_kinds,
    linked_joints,
    one_piece_runs,
    part_count,
    segment_context,
    tip_section_mm,
)
from biogripper.grammar.rules import _spool, sample_params
from biogripper.grammar.schema import Design
from biogripper.grammar.validate import validate
from biogripper.search.brick_qd import ParamSpace

V3 = pathlib.Path("tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json")
FIRST = pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def v3():
    return Design.model_validate_json(V3.read_text())


@pytest.fixture(scope="module")
def chain_inputs(reg, v3):
    f = v3.fingers[0]
    x0, segs = 0.0, []
    for p in segment_context(f, reg):
        segs.append({"p": p, "x0": x0})
        x0 += float(p["pitch_mm"])
    w, h = tip_section_mm(f, reg)
    tp = with_defaults(f.tip, reg["pad_plain"])
    tp.update(width_mm=w, height_mm=h, channel_mm=1.5)
    tip = {"part": PadPlainCAD().build(tp), "x0": x0, "L": float(tp["length_mm"]), "W": w, "H": h}
    return segs, tip


@pytest.fixture(scope="module")
def chain(chain_inputs):
    segs, tip = chain_inputs
    return one_piece(segs, tip)


@pytest.fixture(scope="module")
def compiled(reg, v3, tmp_path_factory):
    root = tmp_path_factory.mktemp("v3")
    res = compile_design(v3, reg, root=root, finger=0)
    folder = root / v3.design_id
    return res, json.loads((folder / "joints.json").read_text())["fingers"][0], \
        json.loads((folder / "channels.json").read_text())["fingers"][0]


def test_v3_design_is_the_first_finger_with_the_two_changes(v3):
    first = json.loads(FIRST.read_text())
    d = json.loads(V3.read_text())
    assert v3.design_id == "ac1f4f7a1a4c"
    assert d["provenance"]["parent"] == "cfd08e0de7ef"
    for fa, fb in zip(first["fingers"], d["fingers"], strict=True):
        for sa, sb in zip(fa["segments"], fb["segments"], strict=True):
            assert sb["params"] == {**sa["params"], "chain": "one_piece"}
        assert fb["tendons"][0]["actuator"]["params"] == {"spool_radius_mm": 11.5, "servo": "ax12a"}
        assert {k: v for k, v in fb.items() if k not in ("segments", "tendons")} == \
            {k: v for k, v in fa.items() if k not in ("segments", "tendons")}


def test_chain_is_one_valid_solid_with_the_chain_bounding_box(chain, chain_inputs):
    segs, tip = chain_inputs
    assert chain.is_valid and len(chain.solids()) == 1
    bb = chain.bounding_box()
    L = segs[-1]["x0"] + segs[-1]["p"]["pitch_mm"] + tip["L"]
    assert bb.size.X == pytest.approx(L, abs=0.3)
    assert bb.size.Y == pytest.approx(max(s["p"]["width_mm"] for s in segs), abs=0.3)
    assert bb.size.Z == pytest.approx(max(s["p"]["height_mm"] for s in segs), abs=0.3)
    assert bb.max.Z == pytest.approx(0.0, abs=1e-6)      # flexion faces flush at z = 0


def test_only_the_bridges_hold_the_chain_together(chain, chain_inputs):
    """Cutting the free length of every bridge leaves the twelve members apart."""
    segs, tip = chain_inputs
    joints = one_piece_joints(segs, tip)
    assert len(joints) == len(segs)                       # 10 segment joints and the tip joint
    part = chain
    for j in joints:
        yi, yo = j["y_mm"]
        t = j["thickness_mm"]
        for sy in (1, -1):
            part = part - Box(HINGE_LEN_MM - 0.2, yo - yi + 0.2, t + 0.2).moved(
                Pos(j["x_mm"], sy * (yi + yo) / 2, j["axis_z_mm"] - t / 2))
    assert len(part.solids()) == len(segs) + 1


def test_bridges_sit_on_the_joint_axis_outside_the_contact_band(chain_inputs):
    segs, tip = chain_inputs
    v = VertebraCAD()
    geo = [v.geometry(s["p"]) for s in segs]
    for k, j in enumerate(one_piece_joints(segs, tip)):
        a = geo[k]
        apex_a = a["z_apex"] - a["H"] / 2
        if k + 1 < len(geo):
            b = geo[k + 1]
            assert j["axis_z_mm"] == pytest.approx(min(apex_a, b["z_apex"] - b["H"] / 2), abs=1e-3)
            w_min = min(a["W"], b["W"])
        else:
            assert j["axis_z_mm"] == pytest.approx(apex_a, abs=1e-3)
            w_min = min(a["W"], tip["W"])
        assert j["y_mm"][1] == pytest.approx(w_min / 2, abs=1e-3)
        assert j["y_mm"][0] >= 0.4 * a["W"] / 2 - 1e-6 or j["width_mm"] == pytest.approx(1.2)
        assert j["gap_top_z_mm"] >= j["axis_z_mm"] - 1e-6
        assert j["gap_mm"] == ONE_PIECE_GAP_MM


def test_bridge_strain_and_stiffness(chain_inputs):
    segs, tip = chain_inputs
    js = one_piece_joints(segs, tip)
    j = js[0]
    assert j["thickness_mm"] == 0.8 and j["closure_deg"] == 60.0
    assert j["strain_at_closure"] == pytest.approx(0.8 * math.radians(60) / (2 * HINGE_LEN_MM), abs=1e-4)
    k = bridge_stiffness_nmm_per_rad(j, 26.0)
    assert k == pytest.approx(2 * 26.0 * j["width_mm"] * 0.8 ** 3 / 12 / 2.0)
    # the bridge moment at full closure is a few percent of the tendon's (31 N on 6.3 mm)
    assert k * math.radians(60) < 0.05 * 31 * 6.3
    thick = one_piece_joints(segs, tip, bridge_mm=1.6)[0]
    assert thick["strain_at_closure"] == pytest.approx(2 * j["strain_at_closure"], abs=2e-4)


def test_single_segment_ignores_chain(reg):
    p = with_defaults(Design.model_validate_json(FIRST.read_text()).fingers[0].segments[0],
                      reg["vertebra"])
    v = VertebraCAD()
    a = v.build({**p, "chain": "loops"})
    b = v.build({**p, "chain": "one_piece", "bridge_mm": 1.6})
    assert a.volume == pytest.approx(b.volume, abs=1e-6)
    assert v.check({**p, "chain": "one_piece", "material": "petg"}) == [
        "vertebra: chain one_piece needs tpu95a bridges, not petg"]


def test_v3_compiles_one_chain_part_and_no_loops(reg, v3, compiled):
    res, joints, channels = compiled
    names = [p.name for p in res.parts]
    assert names == ["f0_root", "f0_chain00", "f0_return", "f0_spool0"]
    assert part_count(v3, reg, finger=0) == len(names)
    rec = next(p for p in res.parts if p.name == "f0_chain00")
    assert (rec.material, rec.orientation, rec.brick) == ("tpu95a", "pin_axis_vertical", "vertebra")
    row = next(r for r in res.bom if r["part"] == "f0_chain00")
    assert row["one_piece"] == [f"f0_seg{j:02d}" for j in range(11)] + ["f0_tip"]
    assert not any(r.get("brick") == "link_loop" for r in res.bom)
    pins = sorted((r["part"], r["length_mm"]) for r in res.bom if str(r["part"]).startswith("f0_pin_"))
    assert [p for p, _ in pins] == ["f0_pin_2x11", "f0_pin_2x22"]          # root and tip anchors
    assert [j.get("bridged") for j in joints["joints"]] == [False] + [True] * 11
    assert joint_kinds(v3.fingers[0], reg) == ["strip"] + ["bridge"] * 11
    assert linked_joints(v3.fingers[0], reg) == 0
    piece = joints["one_piece"][0]
    assert piece["part"] == "f0_chain00" and piece["tip"] and len(piece["bridges"]) == 11
    assert all(b["stiffness_nmm_per_rad"] > 0 for b in piece["bridges"])
    assert joints["return_strip"]["anchors"] == ["f0_root", "f0_tip"]
    assert all(s.get("printed_in") == "f0_chain00" for s in channels["segments"])
    assert not res.geometry and not res.missing


def test_v3_validates_with_the_compiler_part_count(reg, v3):
    rep = validate(v3, reg)
    assert rep.ok, rep.errors
    assert rep.part_count == part_count(v3, reg) == 14       # mount, palm, 3 x (root, chain, strip, spool)


def test_first_finger_keeps_its_loops(reg):
    d = Design.model_validate_json(FIRST.read_text())
    f = d.fingers[0]
    assert one_piece_runs(f, reg) == []
    assert joint_kinds(f, reg) == ["loops"] * 12
    assert linked_joints(f, reg) == linked_joints(f) == 12


def test_search_never_draws_the_chain_parameters(reg):
    spec = reg["vertebra"]
    assert not spec.params["chain"].drawn and not spec.params["bridge_mm"].drawn
    rng = np.random.default_rng(6001)
    for _ in range(50):
        p = sample_params(rng, spec)
        assert "chain" not in p and "bridge_mm" not in p
    space = ParamSpace.from_spec(spec)
    assert "chain" not in space.names and "bridge_mm" not in space.names
    assert "chain" not in space.fixed and "bridge_mm" not in space.fixed


def test_derived_spools_never_take_the_ax12a(reg):
    rng = np.random.default_rng(1001)
    drawn = {_spool(rng, reg).params["servo"] for _ in range(200)}
    assert drawn == {"xl330_m288", "xm430_w350"}


# --- AX-12A spool -------------------------------------------------------------------------

def test_ax12a_servo_entry():
    s = servo("ax12a")
    assert s["horn_bolt_circle_mm"] == 16.0 and s["horn_screw_d_mm"] == 2.0
    assert s["horn_od_mm"] == 22.0 and s["horn_from_top_mm"] == 11.5
    assert s["body_mm"] == [32.0, 50.0, 40.0] and s["mass_g"] == 54.6


def test_ax12a_spool_counterbores_on_the_16mm_circle():
    sp = SpoolCAD()
    g = sp.dims({"servo": "ax12a", "spool_radius_mm": 11.5})
    assert g["bc"] == 16.0 and g["counterbore"]
    # counterbore 4.4 mm on the 8 mm radius: outer edge 10.2 mm, 0.8 mm wall to the 11.0 mm drum
    assert g["bc"] / 2 + g["cb"] / 2 + 0.8 == pytest.approx(11.0)
    assert g["Rb"] >= 22.0 / 2                               # the flange covers the horn face
    assert g["centre"] == pytest.approx(5.5)
    part = sp.build({"servo": "ax12a", "spool_radius_mm": 11.5})
    assert part.is_valid and len(part.solids()) == 1
    bb = part.bounding_box()
    assert bb.size.X == pytest.approx(2 * g["Rb"], abs=0.3) and bb.size.Z == pytest.approx(g["H"], abs=0.3)
    assert sp.check({"servo": "ax12a", "spool_radius_mm": 11.5}) == []
    assert sp.check({"servo": "ax12a", "spool_radius_mm": 10.0})[0].startswith(
        "spool: radius 10.0 mm leaves no room for horn screw counterbores")


def test_xl330_spool_unchanged():
    g = SpoolCAD().dims({"servo": "xl330_m288", "spool_radius_mm": 10.0})
    assert g["centre"] == CENTRE_HOLE_MM == 4.5 and g["bc"] == 8.0


def test_v3_bom_carries_the_ax12a(compiled):
    res, _, _ = compiled
    row = next(r for r in res.bom if r["part"] == "f0_servo0")
    assert (row["material"], row["mass_g"]) == ("ax12a", 54.6)
