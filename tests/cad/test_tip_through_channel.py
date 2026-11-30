"""`pad_plain` through channel and bead seat (2026-11-11,
docs/decisions/2026-11-11-tip-through-channel.md): the tendon channel leaves the tip's distal
face in a counterbore seat for the bead, clear of the pin hole, when a design sets `tendon_exit:
through`; the default `blind` and the subclasses keep the old blind hole, byte-identical for the
built first finger 13b4990c960c; in a one-piece chain only the tip's distal half changes."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import pathlib

import pytest
from build123d import Vector

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.kit import PIN_R
from biogripper.compiler.cad.tips import (
    PIN_EDGE,
    SEAT_SHOULDER_MM,
    SEAT_WALL_MM,
    PadPlainCAD,
    PadScalesCAD,
    tendon_exit,
)
from biogripper.compiler.cad.vertebra import one_piece
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.grammar.validate import _geometry_is_warning

CAD = PadPlainCAD()
# the first finger v3 tip (13b4990c960c): the last vertebra's 7 x 8 mm section, 1.5 mm channel
FF = {"length_mm": 18.0, "width_mm": 7.0, "height_mm": 8.0, "channel_mm": 1.5,
      "tendon_exit": "through"}
REG = load_registry()
DATA = pathlib.Path(__file__).parent / "data"
# sha256 of f0_chain00.stl of 13b4990c960c compiled at a3b9992, before the through channel
CHAIN_13B_SHA = "1d8b4fba8fe023ed25538e929ba9ba6cdbaabe76ebf8ba08b9118c1257cb73ac"


def _inside(part, x, y, z) -> bool:
    return part.is_inside(Vector(x, y, z))


def test_channel_runs_through_and_exits_the_distal_face():
    part = CAD.build(FF)
    e = CAD.exit_geometry(FF)
    L = FF["length_mm"]
    # open along the whole axis, from the proximal face to the distal face
    for x in [-L / 2 + 0.05, -L / 4, 0.0, L / 4, e["x_floor"] - 0.3, L / 2 - 0.05]:
        assert not _inside(part, x, 0.0, e["z_ch"]), x
    # the channel wall: material just outside the channel radius, ahead of the seat
    assert _inside(part, L / 4, 0.0, e["z_ch"] - FF["channel_mm"] / 2 - 0.2)
    ports = CAD.channel_ports(FF)
    assert [q["name"] for q in ports] == ["tendon_in", "tendon_exit"]
    assert "blind_mm" not in ports[0] and ports[0]["exit"] == "through"
    assert ports[1]["point"][0] == pytest.approx(L)
    assert ports[1]["point"][2] == pytest.approx(ports[0]["point"][2])


def test_blind_default_and_subclasses_keep_the_blind_hole():
    L = FF["length_mm"]
    default = {k: v for k, v in FF.items() if k != "tendon_exit"}
    assert CAD.exit_geometry(default) is None
    assert REG["pad_plain"].params["tendon_exit"].default == "blind"
    blind = CAD.build(default)
    z = FF["height_mm"] / 2 - 1.2 - FF["channel_mm"] / 2
    assert not _inside(blind, -L / 4, 0.0, z)          # the blind hole, half the pad deep
    assert _inside(blind, L / 4, 0.0, z)                # solid beyond it
    assert _inside(blind, L / 2 - 0.3, 0.0, z)
    assert CAD.channel_ports(default)[0]["blind_mm"] == pytest.approx(L / 2)
    assert CAD.channel_ports(default) == CAD.channel_ports({**FF, "tendon_exit": "blind"})
    assert PadScalesCAD.through_exit is False and PadPlainCAD.through_exit is True
    sc = PadScalesCAD().channel_ports(FF)
    assert [q["name"] for q in sc] == ["tendon_in"] and sc[0]["blind_mm"] == pytest.approx(L / 2)


def test_seat_dimensions():
    part = CAD.build(FF)
    e = CAD.exit_geometry(FF)
    L, ch = FF["length_mm"], FF["channel_mm"]
    assert e["seat"] and e["seat_mm"] == pytest.approx(3.0) and e["seat_depth_mm"] == pytest.approx(2.5)
    assert e["x_floor"] == pytest.approx(L / 2 - 2.5)
    # seat open to its radius just inside the floor, solid just outside it
    xs = e["x_floor"] + 0.3
    r = e["seat_mm"] / 2
    for ang in range(0, 360, 45):
        dy, dz = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        assert not _inside(part, xs, (r - 0.15) * dy, e["seat_z"] + (r - 0.15) * dz), ang
        assert _inside(part, xs, (r + 0.15) * dy, e["seat_z"] + (r + 0.15) * dz), ang
    # the floor: solid behind it in the annulus between the channel and the seat (dorsal side,
    # where the shoulder is widest), open on the channel axis
    z_ann = e["z_ch"] - ch / 2 - SEAT_SHOULDER_MM / 2
    assert _inside(part, e["x_floor"] - 0.2, 0.0, z_ann)
    assert not _inside(part, e["x_floor"] + 0.2, 0.0, z_ann)
    # the seat holds the whole channel mouth and keeps the wall to the contact face
    assert e["seat_z"] + r >= e["z_ch"] + ch / 2 - 1e-9
    assert e["seat_z"] - r <= e["z_ch"] - ch / 2 + 1e-9
    assert e["roof_mm"] >= SEAT_WALL_MM - 1e-9
    assert _inside(part, xs - 0.5, 0.0, FF["height_mm"] / 2 - SEAT_WALL_MM / 2)
    p = CAD.channel_ports(FF)[1]
    assert p["seat_mm"] == pytest.approx(3.0) and p["seat_depth_mm"] == pytest.approx(2.5)


# every corner of the length and seat ranges, at the first finger's section and the default one
CORNERS = list(itertools.product((8.0, 30.0), (2.0, 4.0), (1.0, 4.0), ((7.0, 8.0), (16.0, 10.0))))


@pytest.mark.parametrize("L,seat,depth,sec", CORNERS)
def test_seat_clears_the_pin_hole_and_the_walls(L, seat, depth, sec):
    W, H = sec
    p = {"length_mm": L, "width_mm": W, "height_mm": H, "channel_mm": 1.5,
         "seat_mm": seat, "seat_depth_mm": depth, "tendon_exit": "through"}
    e = tendon_exit(L, W, H, p)
    assert e["seat"]
    pin_x, pin_z = -L / 2 + PIN_EDGE, -H / 2 + PIN_EDGE
    # seat floor at least SEAT_WALL_MM distal of the pin hole
    assert e["x_floor"] - (pin_x + PIN_R) >= SEAT_WALL_MM - 1e-9
    # channel at least SEAT_WALL_MM from the pin hole (it passes over it)
    assert math.hypot(0.0, e["z_ch"] - pin_z) - PIN_R - 0.75 >= SEAT_WALL_MM - 1e-9
    # walls round the seat: contact face, dorsal face, side faces
    r = e["seat_mm"] / 2
    assert H / 2 - (e["seat_z"] + r) >= SEAT_WALL_MM - 1e-9
    assert (e["seat_z"] - r) + H / 2 >= SEAT_WALL_MM - 1e-9
    assert W / 2 - r >= SEAT_WALL_MM - 1e-9
    msgs = CAD.check(p)
    assert all(_geometry_is_warning(m) for m in msgs), msgs
    assert (e["seat_depth_mm"] < depth - 1e-6) == any("depth reduced" in m for m in msgs)
    part = CAD.build(p)
    assert part.is_valid and len(part.solids()) == 1
    bb = part.bounding_box().size
    assert (bb.X, bb.Y, bb.Z) == pytest.approx((L, W, H), abs=0.3)


def test_small_section_reduces_the_seat_with_a_warning_only():
    p = {"length_mm": 18.0, "width_mm": 4.0, "height_mm": 4.0, "channel_mm": 1.5,
         "tendon_exit": "through"}
    msgs = CAD.check(p)
    assert msgs and all(_geometry_is_warning(m) for m in msgs)
    assert CAD.exit_geometry(p)["seat_mm"] == pytest.approx(4.0 - 2 * SEAT_WALL_MM)


def test_yaml_parameters_are_not_drawn():
    spec = REG["pad_plain"]
    for k in ("tendon_exit", "seat_mm", "seat_depth_mm"):
        assert spec.params[k].drawn is False
    assert spec.params["tendon_exit"].default == "blind"
    assert (spec.params["seat_mm"].min, spec.params["seat_mm"].max) == (2.0, 4.0)
    assert (spec.params["seat_depth_mm"].min, spec.params["seat_depth_mm"].max) == (1.0, 4.0)


def test_one_piece_chain_changes_only_in_the_tips_distal_half():
    """Two vertebrae and the tip as one part: the through channel removes material only between
    the old blind end (half the tip) and the distal face, on the flexion side; the bridges and
    the pin holes are untouched."""
    seg = {"pitch_mm": 5.0, "height_mm": 8.0, "width_mm": 7.0, "joint": "round", "chain": "one_piece"}
    segs = [{"p": seg, "x0": 0.0}, {"p": seg, "x0": 5.0}]
    L, W, H = FF["length_mm"], FF["width_mm"], FF["height_mm"]

    def chain(tp):
        return one_piece(segs, {"part": CAD.build(tp), "x0": 10.0, "L": L, "W": W, "H": H})

    old, new = chain({**FF, "tendon_exit": "blind"}), chain(FF)
    assert (new - old).volume == pytest.approx(0.0, abs=1e-6)
    gone = old - new
    bb = gone.bounding_box()
    assert gone.volume > 0
    assert bb.min.X >= 10.0 + L / 2 - 1e-3 and bb.max.X <= 10.0 + L + 1e-3
    assert bb.min.Z >= -H + SEAT_WALL_MM - 1e-3      # never reaches the dorsal (pin) side


@pytest.fixture(scope="module")
def first_fingers(tmp_path_factory):
    """13b4990c960c (built and printed, blind) and aa1cd0703174 (the same with `tendon_exit:
    through`), compiled."""
    out = {}
    for d in ("13b4990c960c", "aa1cd0703174"):
        des = Design.model_validate(json.loads((DATA / f"first_finger_v3_{d}.json").read_text()))
        assert des.design_id == d
        res = compile_design(des, REG, root=tmp_path_factory.mktemp(d))
        assert not res.missing and not res.geometry
        out[d] = {p.name: p.stl for p in res.parts}
    return out


def _sha(path) -> str:
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def test_default_blind_keeps_13b4990c960c_byte_identical(first_fingers):
    assert _sha(first_fingers["13b4990c960c"]["f0_chain00"]) == CHAIN_13B_SHA


def test_aa1cd0703174_tip_exits_the_distal_face_and_shares_every_other_part(first_fingers):
    import trimesh

    old, new = first_fingers["13b4990c960c"], first_fingers["aa1cd0703174"]
    assert set(old) == set(new)
    for name in old:
        same = _sha(old[name]) == _sha(new[name])
        assert same == ("chain" not in name), name
    m = trimesh.load(new["f0_chain00"])
    assert m.is_watertight and m.body_count == 1
    from build123d import import_step

    n = import_step(str(pathlib.Path(new["f0_chain00"]).with_suffix(".step")))
    o = import_step(str(pathlib.Path(old["f0_chain00"]).with_suffix(".step")))
    # exported centred on its bounding box: the tip's distal face is the part's +X end, the
    # flexion face its +Z face; the channel axis sits 1.95 mm under it, open at the face
    bb = n.bounding_box()
    x_end, z_top = bb.max.X, bb.max.Z
    z_ch = z_top - 1.95
    for dx in (0.1, 1.0, 3.0, 6.0):
        assert not _inside(n, x_end - dx, 0.0, z_ch), dx
    assert _inside(n, x_end - 1.0, 0.0, z_top - 6.0)                 # solid below the seat
    assert _inside(o, x_end - 1.0, 0.0, z_ch)                        # the blind tip is solid there
