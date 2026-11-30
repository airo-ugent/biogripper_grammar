"""Chain-joint links (docs/decisions/2026-10-16-chain-joint-links.md): every joint of a tapered
vertebral chain gets two link loops sized from the real pin spacing, every pin protrudes past
its loops (and the strip cheeks), the loops on a pin never overlap, and the return strip's
holes land on the root's and the tip's pins."""

import itertools
import json
import math
import pathlib

import pytest
from build123d import Cylinder, Location

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.links import (
    LOOP_GAP_MM,
    PIN_PROUD_MM,
    LinkLoopCAD,
    chain_links,
)
from biogripper.compiler.cad.tendon import (
    STRIP_CHEEK_T_MM,
    STRIP_END_MM,
    ReturnStripCAD,
)
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import PIN_LINKED, linked_joints
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
# design cfd08e0de7ef, the first printed finger (build/first-finger-v2/design.json)
FIRST = pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module", params=[FIX, FIRST], ids=["fixture", "first_finger"])
def compiled(request, tmp_path_factory, reg):
    d = Design.model_validate_json(request.param.read_text())
    root = tmp_path_factory.mktemp("links")
    res = compile_design(d, reg, root=root, finger=0)
    joints = json.loads((root / d.design_id / "joints.json").read_text())
    return d, res, joints["fingers"][0]


def _point_at(line: list[list[float]], s: float) -> tuple[float, float]:
    """The point at arc length `s` along a polyline."""
    acc = 0.0
    for a, b in itertools.pairwise(line):
        L = math.dist(a, b)
        if acc + L >= s - 1e-9:
            u = (s - acc) / L
            return a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1])
        acc += L
    return tuple(line[-1])


def test_every_joint_is_linked_with_two_loops(compiled):
    d, _, fj = compiled
    f = d.fingers[0]
    assert len(fj["joints"]) == len(f.segments) + 1 == linked_joints(f)
    for j in fj["joints"]:
        assert j["linked"] and j["loops"] == 2
        a, b = (fj["pins"][k] for k in j["pins"])
        s = math.hypot(b["x_mm"] - a["x_mm"], b["z_mm"] - a["z_mm"])
        assert abs(j["pin_spacing_mm"] - s) < 1e-3 and s >= 4.4 - 1e-6
        assert abs(j["loop_centre_mm"] - (s - 0.3)) <= 0.05 + 1e-9


def test_every_loop_builds_and_matches_its_pins(compiled):
    _, _, fj = compiled
    cad = LinkLoopCAD()
    for j in fj["joints"]:
        p = {"centre_mm": j["loop_centre_mm"]}
        part = cad.build(p)
        assert part.is_valid and len(part.solids()) == 1
        bb = part.bounding_box().size
        assert abs(bb.X - (j["loop_centre_mm"] + 2.3 + 2.0)) < 0.3
        assert abs(bb.Y - 1.2) < 0.05 and abs(bb.Z - 4.3) < 0.3
        assert not cad.check(p)
        # the slot is open where the two pins sit (eye centres +-centre/2)
        for x in (-j["loop_centre_mm"] / 2, j["loop_centre_mm"] / 2):
            probe = Cylinder(1.0, 3.0, rotation=(90, 0, 0)).moved(Location((x, 0, 0)))
            assert (part & probe).volume < 1e-6


def test_pins_protrude_past_every_loop_and_cheek(compiled):
    _, _, fj = compiled
    t = fj["loop_thickness_mm"]
    for P in fj["pins"]:
        assert P["loops_per_side"] >= 1
        half = P["length_mm"] / 2
        assert half >= P["part_width_mm"] / 2 + LOOP_GAP_MM + t + PIN_PROUD_MM - 1e-6
        assert half >= P["outer_mm"] + PIN_PROUD_MM - 1e-6
        planes = sorted(P["planes"])
        assert len(planes) == P["loops_per_side"] + int(P["strip_cheek"])
        assert planes[0][0] >= P["part_width_mm"] / 2 + LOOP_GAP_MM - 1e-6
        for (_, a1), (b0, _) in itertools.pairwise(planes):
            assert b0 >= a1 + LOOP_GAP_MM - 1e-6       # stacked loops do not overlap
        # a run of one-pin segments does not ratchet the stack outward: at most two loops
        # and a cheek per side
        assert len(planes) <= 3


def test_bom_lists_loops_and_pins(compiled):
    _, res, fj = compiled
    loops = [b for b in res.bom if b["brick"] == "link_loop"]
    assert sum(b["qty"] for b in loops) == 2 * len(fj["joints"])
    pins = [b for b in res.bom if b["part"].startswith("f0_pin_2x")]
    assert sum(b["qty"] for b in pins) == len(fj["pins"])
    assert all(b["length_mm"] > 0 and b["material"] == "steel" for b in pins)
    sheet = next(p for p in res.parts if p.name == "f0_loops")
    assert sheet.orientation == "pin_axis_vertical" and sheet.material == "tpu95a"
    assert all(b["printed_on"] == "f0_loops" for b in loops)


def test_strip_holes_land_on_the_anchor_pins(compiled):
    """Lay the compiled strip on its contact line and check both holes against the pins."""
    _, res, fj = compiled
    rs = fj["return_strip"]
    assert rs["anchors"] == ["f0_root", "f0_tip"]
    ret = next(p for p in res.parts if p.name == "f0_return")
    import trimesh

    mesh = trimesh.load(ret.stl)
    L = rs["hole_span_mm"] + 2 * STRIP_END_MM
    assert abs(mesh.extents[0] - L) < 0.05            # the exported strip has the rule's length
    cad = ReturnStripCAD()
    p = {"thickness_mm": 3.5, "length_mm": L, "rise_mm": rs["rise_mm"],
         "yoke_in_mm": rs["yoke_in_mm"]}
    hx = cad.hole_x(p)
    for k, (pin_i, s) in enumerate(zip(rs["pins"], (0.0, hx[1] - hx[0]), strict=True)):
        P = fj["pins"][pin_i]
        x, z = _point_at(rs["contact_line"], s)
        assert abs(x - P["x_mm"]) < 0.1, (k, x, P)
        assert abs(z + rs["rise_mm"][k] - P["z_mm"]) < 0.1, (k, z, P)
    # cheeks sit outside the loops of the anchor pins
    for pin_i, yi in zip(rs["pins"], rs["yoke_in_mm"], strict=True):
        P = fj["pins"][pin_i]
        loops = [q for q in P["planes"] if q[1] < yi / 2]
        assert loops and yi / 2 >= max(q[1] for q in loops) + LOOP_GAP_MM - 1e-6
        assert P["length_mm"] / 2 >= yi / 2 + STRIP_CHEEK_T_MM + PIN_PROUD_MM - 1e-6


def test_first_finger_anchor_pins_are_the_render_pins():
    """On cfd08e0de7ef the anchors are the root pin (-2.2, -22.3) and the tip pin (92.1, -5.8)
    of scratchpad/render/assembled_cfd08e0de7ef.json (finding of 2026-10-16)."""
    reg = load_registry()
    d = Design.model_validate_json(FIRST.read_text())
    assert d.design_id == "cfd08e0de7ef"
    from biogripper.compiler.cad.base import load_cad
    from biogripper.grammar.effective import segment_context

    f = d.fingers[0]
    seg = segment_context(f, reg)
    root = load_cad(reg["finger_root"]).pin_holes({"seg_height_mm": 24.5})
    assert root["pins"][0] == pytest.approx([-2.2, -22.3], abs=1e-3)
    v = load_cad(reg["vertebra"])
    x0, parts = 0.0, []
    for p in seg:
        h = v.pin_holes(p)
        parts.append([[x + x0, z] for x, z in h["pins"]])
        x0 += h["L"]
    assert parts[0][0] == pytest.approx([2.2, -22.3], abs=1e-3)
    assert parts[10][0] == pytest.approx([87.4, -5.8], abs=1e-3)
    assert x0 == pytest.approx(89.9, abs=1e-3)


def test_strip_hole_is_open_at_rise():
    """The 1.8 mm hole crosses both cheeks rise_mm above the contact face, 3 mm from the end."""
    cad = ReturnStripCAD()
    p = {"length_mm": 60.0, "thickness_mm": 3.5, "rise_mm": [2.2, 3.0], "yoke_in_mm": [20.0, 10.0]}
    part = cad.build(p)
    assert part.is_valid and len(part.solids()) == 1
    for x, r, yi in zip(cad.hole_x(p), p["rise_mm"], p["yoke_in_mm"], strict=True):
        at = Location((x, 0, cad.contact_z(p) + r))
        probe = Cylinder(0.85, yi + 2 * STRIP_CHEEK_T_MM + 1, rotation=(90, 0, 0)).moved(at)
        assert (part & probe).volume < 1e-3          # the pin passes through both cheeks
        ring = Cylinder(1.6, yi + 2 * STRIP_CHEEK_T_MM - 0.1, rotation=(90, 0, 0)).moved(at)
        assert (part & ring).volume > 0.5            # and the cheeks are around it
        gap = Cylinder(1.6, yi - 0.2, rotation=(90, 0, 0)).moved(at)
        assert (part & gap).volume < 1e-3            # nothing between the cheeks at pin height


def test_pin_linked_set_matches_the_templates(reg):
    from biogripper.compiler.cad.base import MissingTemplate, load_cad

    have = set()
    for n, s in reg.items():
        if s.family not in {"root", "segment", "tip"} or not s.cad:
            continue
        try:
            if hasattr(load_cad(s), "pin_holes"):
                have.add(n)
        except MissingTemplate:
            pass
    assert have == PIN_LINKED


def test_chain_links_without_pins_breaks_the_link():
    parts = [{"part": "r", "x0": -20, "x1": 0, "W": 18, "H": 20, "pins": [[-2.2, -17.8]]},
             {"part": "s", "x0": 0, "x1": 10, "W": 18, "H": 20, "pins": []},
             {"part": "t", "x0": 10, "x1": 28, "W": 16, "H": 10, "pins": [[12.2, -7.8]]}]
    out = chain_links(parts)
    assert [j["linked"] for j in out["joints"]] == [False, False]


def test_joints_report_the_flexion_stretch(compiled):
    """Pins below the notch apex move apart as the joint closes; joints.json says by how much."""
    _, _, fj = compiled
    for j in fj["joints"]:
        assert j["closure_deg"] > 0
        assert j["pin_spacing_closed_mm"] >= j["pin_spacing_mm"] - 1e-6
        assert abs(j["loop_stretch_closed_mm"]
                   - (j["pin_spacing_closed_mm"] - j["pin_spacing_mm"])) < 1e-2
