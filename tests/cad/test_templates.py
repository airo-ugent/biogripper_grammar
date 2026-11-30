"""Every brick template builds a valid solid whose bounding box follows its driving parameters.

A restricted brick (`restricted: true`) is built in memory only: nothing restricted is exported
to a test folder or kept as a fixture.
"""

import itertools
import math

import pytest
import trimesh

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.kit import servo
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

REG = load_registry()
CASES = [n for n, s in REG.items() if s.cad and s.status == "available"]
SERVOS = ["xl330_m288", "xc330_m288", "xm430_w350"]
TOL = 0.3


def params(name: str, **over) -> dict:
    p = with_defaults(Brick(type=name), REG[name])
    if name in ("hub", "palm"):
        p["finger_count"] = 3
    p.update(over)
    return p


def size(part):
    bb = part.bounding_box().size
    return bb.X, bb.Y, bb.Z


def expected(name: str, p: dict):
    """Bounding box (X, Y, Z) from the driving parameters; None where a feature may protrude."""
    g = p.get
    if name == "vertebra":            # the half-round lock boss protrudes in X
        return None, g("width_mm"), g("height_mm")
    if name == "fin_ray":
        return g("length_mm"), 18.0, g("base_mm")
    if name == "flexure":
        return g("pitch_mm"), g("width_mm"), g("width_mm")
    if name == "log_spiral":
        return g("pitch_mm"), g("start_mm"), g("start_mm")
    if name == "jamming_string":
        d, pitch, n = g("bead_mm"), g("pitch_mm"), g("bead_count")
        return (n - 1) * pitch + min(0.85 * d, pitch), d, d
    if name == "intervertebral":
        r = g("boss_r_mm")
        return 2 * r, 2 * r, g("chamfer_mm") + 0.6 * r
    if name == "ratchet":
        return g("teeth") * g("pitch_mm") + 10.0, 7.0, 1.5 + 0.5 * g("pitch_mm") + 3.0
    if name in ("pad_plain", "pad_scales", "tip_bistable", "pad_tread", "pad_core"):
        return g("length_mm", 18.0), 16.0, 10.0
    if name == "pad_pocket":
        return g("length_mm"), 16.0, 10.0
    if name == "pad_bristle":
        return g("length_mm"), 16.0, max(10.0 - g("bristle_h_mm"), 4.0) + g("bristle_h_mm")
    if name == "wrist_buckle_ring":    # mount disk, two tabs, cells, hub disk; disks outer_d
        from biogripper.grammar.bricks import passive_wrist_depth_mm
        return passive_wrist_depth_mm(p), g("outer_d_mm"), g("outer_d_mm")
    if name == "rolling_contact":      # the two cam blocks at rest; bands are print-pose parts
        return g("pitch_mm"), g("width_mm"), g("cam_d_mm")
    if name == "pad_microspine":       # spines stand protrusion_mm over the pad (TPU hooks)
        lift = g("protrusion_mm") - (1.0 if g("hook") == "steel_insert" else 0.0)
        return g("length_mm"), 16.0, 10.0 + max(lift, 0.5)
    if name == "tip_nail_scoop":       # pad 1.2 mm TPU walls beside the nail slot
        return g("length_mm"), max(g("width_mm", 16.0), g("nail_width_mm") + 2.4), \
            g("height_mm", 10.0)
    if name == "route":
        return 5.0, g("channel_mm") + 1.6, g("channel_mm") + 1.6
    if name == "return_strip":       # yoke ends at the defaults: 21.2 mm gap, 2.2 mm rise
        return 80.0, 21.2 + 2 * 1.2, g("thickness_mm") + 2.2 + 0.9 + 0.8
    if name == "link_loop":
        e = 2.0 + g("eye_clearance_mm")
        return g("centre_mm") + e + 2 * g("band_mm"), g("thickness_mm"), e + 2 * g("band_mm")
    if name == "spool":
        r = g("spool_radius_mm") + 2.0
        return 2 * r, 2 * r, 11.5
    if name == "host_jaw":
        return 2.0, 2.0, 2.0
    if name == "palm":
        return g("diameter_mm"), g("diameter_mm"), 14.0
    if name == "finger_root":
        return g("base_h_mm"), max(g("base_w_mm"), 17.6), 20.0
    if name == "wrist":
        return 8.0 + g("segments") * g("pitch_mm") + 6.0, 74.0, 74.0
    if name == "iso50":
        return 63.0, 63.0, 10.0
    if name == "rm49":
        return 63.0, 63.0, 8.0
    if name == "rq85_finger":
        return 24.0, 24.0, 8.0
    raise KeyError(name)


def check_bbox(name, part, p):
    for got, want, axis in zip(size(part), expected(name, p), "XYZ"):
        if want is not None:
            assert abs(got - want) < TOL, f"{name} {axis}: {got:.2f} vs {want:.2f}"


def assert_orients_every_part(cad, p: dict, want: dict[str, str]):
    """`part_orientations` names every part of `parts(p)` (suffix "" for a one-part brick),
    each key resolves through `orient_up`, and each part has the key `want` gives it
    (docs/decisions/2026-10-14-per-part-orientations.md)."""
    from biogripper.critics.dfm import orient_up

    names = [n for n, _ in cad.parts(p)] if hasattr(cad, "parts") else [""]
    got = cad.part_orientations(p)
    assert set(got) == set(names)
    for n, key in got.items():
        assert orient_up(key).shape == (3,)
        assert key == want[n.rstrip("0123456789") if n.startswith("seg") else n], (n, key)


@pytest.mark.parametrize("name,over,want", [
    ("wrist", {}, {"ring": "wrist_axis_vertical", "seg": "pin_axis_vertical",
                   "plate": "wrist_axis_vertical"}),
    ("wrist", {"segments": 3, "pitch_mm": 4.0}, {"ring": "wrist_axis_vertical",
                                                 "seg": "pin_axis_vertical",
                                                 "plate": "wrist_axis_vertical"}),
    ("palm", {}, {"": "flange_down"}),
    ("palm", {"spool_count": 1}, {"": "flange_up"}),
    ("palm", {"spool_count": 3, "diameter_mm": 90}, {"": "flange_up"}),
])
def test_wrist_and_palm_orient_every_part(name, over, want):
    assert_orients_every_part(load_cad(REG[name]), params(name, **over), want)


@pytest.mark.parametrize("name", CASES)
def test_every_brick_builds_a_valid_solid(name):
    spec = REG[name]
    p = params(name)
    part = load_cad(spec).build(p)
    assert part.is_valid and part.volume > 1.0
    check_bbox(name, part, p)


@pytest.mark.parametrize("name", CASES + ["pad_bristle"])
def test_template_check_is_clean_at_the_yaml_defaults(name):
    cad = load_cad(REG[name])
    if hasattr(cad, "check"):
        assert cad.check(params(name)) == []


def test_template_list_covers_the_library():
    from biogripper.grammar.bricks import is_rule

    have = {n for n, s in REG.items() if s.cad}
    rules = {n for n, s in REG.items() if is_rule(s)}     # taper: a compiler rule, no part
    stubs = {n for n, s in REG.items() if not s.cad and not is_rule(s)}
    assert rules == {"taper"}
    assert stubs == set(), stubs   # pad_tread template 2026-10-20 (docs/decisions/2026-10-20-pad_tread-template.md)
    assert have == set(REG) - rules - stubs   # stubs: promoted, template pending
    assert {"pad_bristle", "dxl_joint", "dxl_wrist", "dg2f_tip", "tip_nail_scoop",
            "pad_microspine", "rolling_contact", "wrist_buckle_ring", "pad_tread"} <= have


def test_pad_bristle_builds_while_template():
    assert REG["pad_bristle"].status == "template"
    p = params("pad_bristle")
    part = load_cad(REG["pad_bristle"]).build(p)
    assert part.is_valid and len(part.solids()) == 1
    check_bbox("pad_bristle", part, p)


def test_dg2f_tip_waits_for_the_drawing():
    with pytest.raises(NotImplementedError, match="Tesollo"):
        load_cad(REG["dg2f_tip"]).build({})


@pytest.mark.parametrize("model", SERVOS)
@pytest.mark.parametrize("horn", ["axial", "offset"])
def test_dxl_joint_builds_for_every_servo(model, horn):
    cad = load_cad(REG["dxl_joint"])
    p = params("dxl_joint", servo=model, horn=horn, pitch_mm=50.0)
    parts = cad.parts(p)
    assert [n for n, _ in parts][:2] == ["housing", "fork"]
    assert len(parts) == (4 if horn == "offset" else 2)
    assert_orients_every_part(cad, p, {"housing": "flat", "fork": "distal_down",
                                       "crank": "pin_axis_vertical",
                                       "link": "pin_axis_vertical"})
    for _, part in parts:
        assert part.is_valid and len(part.solids()) == 1
    s = servo(model)
    _W, H, D = s["body_mm"]
    x, y, z = size(cad.build(p))
    assert abs(z - (4.6 + H + 0.3)) < TOL                 # floor with cable channel + pocket
    assert y > D + 2 * s["horn_proud_mm"]                  # fork plates outside the horn
    assert x >= 50.0 - TOL
    ports = {q["name"] for q in cad.channel_ports(p)}
    assert ports == {"cable_in", "cable_out"}


@pytest.mark.parametrize("model", SERVOS)
@pytest.mark.parametrize("axis", ["flex", "roll"])
def test_dxl_wrist_builds_for_every_servo(model, axis):
    cad = load_cad(REG["dxl_wrist"])
    p = params("dxl_wrist", servo=model, axis=axis)
    parts = cad.parts(p)
    assert [n for n, _ in parts] == ["housing", "output"]
    assert_orients_every_part(cad, p, {"housing": "wrist_axis_vertical",
                                       "output": "wrist_axis_reversed"})
    for _, part in parts:
        assert part.is_valid and len(part.solids()) == 1
    _W, H, D = servo(model)["body_mm"]
    x, y, z = size(cad.build(p))
    assert y >= 50.0 - TOL and z >= 50.0 - TOL            # kit rings
    assert x > (D if axis == "roll" else H)                # the servo fits between the rings


def test_dxl_joint_reports_a_pitch_too_short_for_the_servo():
    cad = load_cad(REG["dxl_joint"])
    assert cad.check(params("dxl_joint", servo="xl330_m288")) == []
    msg = cad.check(params("dxl_joint", servo="xm430_w350", pitch_mm=35.0))
    assert msg and "xm430_w350" in msg[0]


def test_xm430_offset_horn_fits_the_pitch_range():
    # pitch_mm max 50 -> 55 (2026-10-14): the XM430 with the offset horn needs 53.5 mm
    from biogripper.grammar.bricks import check_params

    cad = load_cad(REG["dxl_joint"])
    floor = cad.geometry(params("dxl_joint", servo="xm430_w350", horn="offset"))["need"]
    assert floor == pytest.approx(53.5, abs=0.1)
    b = Brick(type="dxl_joint", params={"servo": "xm430_w350", "horn": "offset", "pitch_mm": 54.0})
    assert check_params(b, REG["dxl_joint"]) == []
    assert cad.check(with_defaults(b, REG["dxl_joint"])) == []
    assert REG["dxl_joint"].params["pitch_mm"].max >= floor


def test_dxl_rejects_tpu():
    with pytest.raises(ValueError):
        load_cad(REG["dxl_joint"]).build(params("dxl_joint", material="tpu95a"))


def test_spool_horn_pattern_follows_the_servo():
    cad = load_cad(REG["spool"])
    xl = cad.dims(params("spool", servo="xl330_m288"))
    xm = cad.dims(params("spool", servo="xm430_w350"))
    assert xl["bc"] == 8.0 and xm["bc"] == 16.0
    assert xm["hole"] > xl["hole"]


def test_log_spiral_section_scales_by_index():
    cad = load_cad(REG["log_spiral"])
    s0 = cad.section(params("log_spiral", index=0))
    s3 = cad.section(params("log_spiral", index=3))
    assert math.isclose(s3, s0 * 0.88 ** 3)


def test_jamming_string_emits_bead_count_parts():
    cad = load_cad(REG["jamming_string"])
    p = params("jamming_string")
    assert len(cad.parts(p)) == p["bead_count"]
    assert math.isclose(cad.chain_length(p), p["bead_count"] * p["pitch_mm"])


# templates whose STL the DfM critic must find watertight; restricted ones are not exported
EXPORT = [n for n in CASES + ["pad_bristle"] if not REG[n].restricted and n != "host_jaw"]


@pytest.mark.parametrize("name", EXPORT)
def test_exported_stl_is_watertight(name, tmp_path):
    cad = load_cad(REG[name])
    p = params(name)
    pieces = cad.parts(p) if hasattr(cad, "parts") else [("", cad.build(p))]
    for suffix, part in pieces:
        stl, _ = export_part(part, f"{name}{suffix}", tmp_path)
        mesh = trimesh.load(stl)
        assert mesh.is_watertight, f"{name}{suffix}"


# ---- tip_nail_scoop (batch-1 promotion; docs/decisions/2026-10-14-tip-nail-scoop-template.md)

NAIL = "tip_nail_scoop"
NAIL_RANGES = {k: (s.min, s.max) for k, s in REG[NAIL].params.items() if s.min is not None}
NAIL_CORNERS = [dict(zip(NAIL_RANGES, c, strict=True))
                for c in itertools.product(*NAIL_RANGES.values())]


def _nail_ok(p):
    cad = load_cad(REG[NAIL])
    parts = cad.parts(p)
    assert [n for n, _ in parts] == ["", "nail"]       # pad is f<i>_tip, nail f<i>_tip_nail
    for _, part in parts:
        assert part.is_valid and len(part.solids()) == 1 and part.volume > 1.0
    check_bbox(NAIL, cad.build(p), p)
    return cad, parts


def test_tip_nail_scoop_builds_at_the_defaults():
    p = params(NAIL)
    assert REG[NAIL].status == "template"            # the brick-curator decides status
    cad, parts = _nail_ok(p)
    assert cad.check(p) == []
    assert cad.part_materials(p) == {"": "tpu95a", "nail": "petg"}
    assert cad.part_materials(params(NAIL, material="pla"))["nail"] == "pla"
    g = cad.geometry(p)
    assert g["hinge"] is None                         # yield_deg 0: rigid nail
    # the edge projects protrusion_mm past the pad, on the nail's flat top, which meets the
    # pad's 45 degree ramp at the pad face (no step)
    nail_bb = parts[1][1].bounding_box()
    pad_bb = parts[0][1].bounding_box()
    assert nail_bb.max.X - pad_bb.max.X == pytest.approx(p["protrusion_mm"], abs=1e-6)
    assert nail_bb.max.Z == pytest.approx(g["z_t"], abs=1e-6)
    assert pad_bb.max.Z - g["z_t"] == pytest.approx(p["pad_mm"], abs=1e-6)
    assert [q["name"] for q in cad.channel_ports(p)] == ["tendon_in"]


@pytest.mark.parametrize("corner", range(len(NAIL_CORNERS)))
def test_tip_nail_scoop_builds_at_every_range_corner(corner):
    assert len(NAIL_CORNERS) == 2 ** 7               # seven numeric ranges
    _nail_ok(params(NAIL, **NAIL_CORNERS[corner]))


def test_tip_nail_scoop_check_names_the_combination_limits():
    cad = load_cad(REG[NAIL])
    short = cad.check(params(NAIL, length_mm=12.0, protrusion_mm=6.0))
    assert short and "tang" in short[0]
    rigid = cad.check(params(NAIL, length_mm=12.0, yield_deg=30))     # 10 mm of pad
    assert any("built rigid" in m for m in rigid)
    assert cad.geometry(params(NAIL, length_mm=12.0, yield_deg=30))["hinge"] is None
    thin = cad.check(params(NAIL, pad_mm=1.5, yield_deg=30))
    assert any("raise pad_mm" in m for m in thin)
    low = cad.check(params(NAIL, height_mm=6.0, pad_mm=4.5))   # a low last segment
    assert any("TPU under" in m for m in low)
    assert cad.check(params(NAIL, yield_deg=30)) == []


def test_tip_nail_scoop_one_way_hinge():
    cad = load_cad(REG[NAIL])
    p = params(NAIL, yield_deg=20)
    _nail_ok(p)
    g = cad.geometry(p)
    h = g["hinge"]
    assert h is not None and h["stop_deg"] == pytest.approx(20.0)
    # stop: the tail's top corner, 3 mm behind the hinge and half the nail above it, rises by
    # the pocket roof clearance at the stop angle
    th = math.radians(20)
    assert h["roof"] == pytest.approx(3.0 * math.sin(th) - g["T"] / 2 * (1 - math.cos(th)))
    # the slit cuts the pad except the two side webs
    assert cad.pad(p).volume < cad.pad(params(NAIL)).volume


def test_tip_nail_scoop_rejects_a_tpu_nail():
    with pytest.raises(ValueError):
        load_cad(REG[NAIL]).parts(params(NAIL, material="tpu95a"))


@pytest.mark.parametrize("over", [{}, {"yield_deg": 30}, {"wedge_deg": 45, "protrusion_mm": 6.0}])
def test_tip_nail_scoop_parts_are_watertight(over, tmp_path):
    cad = load_cad(REG[NAIL])
    for suffix, part in cad.parts(params(NAIL, **over)):
        stl, _ = export_part(part, f"{NAIL}_{suffix or 'pad'}", tmp_path)
        mesh = trimesh.load(stl)
        assert mesh.is_watertight, suffix
# ---------------------------------------------------------------- passive wrists (batch 1)
# docs/decisions/2026-10-14-passive-wrist-templates.md; both stay `template` until the curator
# changes their status, so they are not in CASES.
PASSIVE = ["wrist_cross_flexure", "wrist_waterbomb", "wrist_buckle_ring"]   # buckle ring: 2026-10-19


def _corners(name: str) -> list[dict]:
    """All-minimum and all-maximum corners for each enum value, plus one-at-a-time extremes."""
    spec = REG[name]
    cont = {k: ps for k, ps in spec.params.items() if ps.enum is None}
    enums = {k: ps.enum for k, ps in spec.params.items() if ps.enum is not None}
    out = []
    for k, vals in enums.items():
        for v in vals:
            out.append({k: v, **{c: ps.min for c, ps in cont.items()}})
            out.append({k: v, **{c: ps.max for c, ps in cont.items()}})
    for c, ps in cont.items():
        out += [{c: ps.min}, {c: ps.max}]
    return out


def _disk_d(name: str, p: dict) -> float:
    return p["outer_d_mm"] if name in ("wrist_cross_flexure", "wrist_buckle_ring") else 63.0


@pytest.mark.parametrize("name", PASSIVE)
def test_passive_wrist_builds_at_the_defaults(name):
    from biogripper.grammar.bricks import passive_wrist_depth_mm

    cad = load_cad(REG[name])
    p = params(name)
    for part_name, part in cad.parts(p):
        assert part.is_valid and len(part.solids()) == 1 and part.volume > 1.0, part_name
    x, y, z = size(cad.build(p))
    d = _disk_d(name, p)
    assert abs(x - passive_wrist_depth_mm(p)) < TOL       # the MJCF body and TCP use this depth
    assert abs(y - d) < TOL and abs(z - d) < TOL
    assert cad.check(p) == []


@pytest.mark.parametrize("name,over", [(n, o) for n in PASSIVE for o in _corners(n)])
def test_passive_wrist_builds_at_the_range_corners(name, over):
    from biogripper.grammar.bricks import passive_wrist_depth_mm

    cad = load_cad(REG[name])
    p = params(name, **over)
    for part_name, part in cad.parts(p):
        assert part.is_valid and len(part.solids()) == 1, (part_name, over)
    x, y, z = size(cad.build(p))
    assert abs(x - passive_wrist_depth_mm(p)) < TOL, over
    if not cad.check(p):                                   # parts inside the disks
        d = _disk_d(name, p)
        assert abs(y - d) < TOL and abs(z - d) < TOL, over


@pytest.mark.parametrize("name", PASSIVE)
def test_passive_wrist_parts_are_watertight(name, tmp_path):
    cad = load_cad(REG[name])
    for over in ({}, *_corners(name)[:2]):
        for part_name, part in cad.parts(params(name, **over)):
            stl, _ = export_part(part, f"{name}_{part_name}", tmp_path)
            assert trimesh.load(stl).is_watertight, (part_name, over)


@pytest.mark.parametrize("name", PASSIVE)
def test_passive_wrist_names_material_and_orientation_per_part(name):
    from biogripper.critics.dfm import ORIENT_UP
    from biogripper.grammar.effective import parts_of

    cad = load_cad(REG[name])
    alt = {"wrist_cross_flexure": {"axes": 1}, "wrist_waterbomb": {"panels": 3},
           "wrist_buckle_ring": {"modules": 8}}[name]
    for over in ({}, alt):
        p = params(name, **over)
        names = [n for n, _ in cad.parts(p)]
        assert len(names) == parts_of(name, p)
        mats, orients = cad.part_materials(p), cad.part_orientations(p)
        assert set(mats) == set(orients) == set(names)
        assert all(o in ORIENT_UP for o in orients.values())
        assert {mats[n] for n in names if n.startswith("disk")} == {"petg"}
        assert {orients[n] for n in names if n.startswith("disk")} <= {"wrist_axis_vertical",
                                                                     "wrist_axis_reversed"}
    p = params("wrist_waterbomb")
    assert load_cad(REG["wrist_waterbomb"]).part_materials(p)["ring"] == "tpu95a"


def test_cross_flexure_counts_and_messages():
    from biogripper.grammar.effective import wrist_inserts

    cad = load_cad(REG["wrist_cross_flexure"])
    assert wrist_inserts("wrist_cross_flexure", params("wrist_cross_flexure")) == 4 + 8
    assert wrist_inserts("wrist_cross_flexure", params("wrist_cross_flexure", axes=1)) == 4 + 4
    assert wrist_inserts("wrist_cross_flexure",
                         params("wrist_cross_flexure", material="tpu95a")) == 4
    # crossing under the 0.8 mm minimum feature
    msg = cad.check(params("wrist_cross_flexure", blade_t_mm=0.8, taper=0.4))
    assert len(msg) == 1 and "crossing" in msg[0]
    # a short pivot cannot turn 45 deg before its feet touch
    msg = cad.check(params("wrist_cross_flexure", blade_len_mm=10.0, range_deg=45))
    assert len(msg) == 1 and "range_deg" in msg[0]
    # the stop leaves a gap that closes at range_deg
    g = cad.geometry(params("wrist_cross_flexure"))
    assert 0.5 < g["gap"] < g["a"]
    # blade sets of the two axes are the same part turned 90 deg
    parts = dict(cad.parts(params("wrist_cross_flexure")))
    assert parts["blades0"].volume == pytest.approx(parts["blades1"].volume, rel=1e-6)


def test_waterbomb_crease_and_footprint_messages():
    cad = load_cad(REG["wrist_waterbomb"])
    assert REG["wrist_waterbomb"].params["panels"].max == 4    # narrowed 2026-10-14
    assert REG["wrist_waterbomb"].params["crease_mm"].min == 0.4
    assert any("one 0.4 mm line" in m for m in cad.check(params("wrist_waterbomb", crease_mm=0.35)))
    assert any("of facet_mm" in m for m in
               cad.check(params("wrist_waterbomb", crease_mm=1.1, facet_mm=1.2)))
    assert cad.check(params("wrist_waterbomb", crease_mm=1.1, facet_mm=2.0)) == []
    msg = cad.check(params("wrist_waterbomb", base_mm=50.0))
    assert len(msg) == 1 and "base_mm <= 42.3" in msg[0]          # facet_mm 1.5
    assert "base_mm <= 41.8" in cad.check(params("wrist_waterbomb", base_mm=50.0,
                                                 facet_mm=2.0))[0]
    assert cad.check(params("wrist_waterbomb", base_mm=41.8, facet_mm=2.0)) == []
    assert cad.check(params("wrist_waterbomb", panels=3, base_mm=50.0)) == []
    # one pin per panel and end
    hw = cad.hardware(params("wrist_waterbomb"))
    assert hw[0]["qty"] == 8


def test_waterbomb_crease_is_one_line_in_a_print_layer():
    """A horizontal section of the ring (a print layer, the ring prints axis vertical) through
    the horizontal creases: the wall is crease_mm thick there and nowhere thinner."""
    import numpy as np
    from build123d import Compound, Edge, Plane, Vector

    cad = load_cad(REG["wrist_waterbomb"])
    p = params("wrist_waterbomb", crease_mm=0.4)
    g = cad.geometry(p)
    x = g["xb"] + g["H"] / 2
    sec = Compound(list(cad.ring(g).intersect(Plane.YZ.offset(x))))
    widths = []
    for ang in np.arange(0.0, 360.0, 0.5):
        d = Vector(0, math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        hit = sec.intersect(Edge.make_line(Vector(x, 0, 0), Vector(x, 0, 0) + d * 60))
        if hit is not None:
            widths.append(sum(e.length for e in hit.edges()))
    w = np.array(widths)
    assert w.min() >= 0.4 - 0.01                 # never under one line, corners included
    assert np.median(w) < 0.6                    # mid-height layer is mostly crease
