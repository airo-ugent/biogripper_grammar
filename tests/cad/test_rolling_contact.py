"""`rolling_contact` template (docs/decisions/2026-10-19-rolling_contact-template.md).

Builds at the defaults and at range corners (all minima and all maxima per band material, plus
each numeric range at both ends; the full 2 x 2^7 grid was built once on 2026-10-19, all valid),
watertight parts, the bounding box, parameter sensitivity, the rolling kinematics (the blocks
roll without interpenetrating up to `range_deg` and collide past it), band lengths, ports and
the chain links with vertebrae.
"""

import math

import pytest
import trimesh
from build123d import Axis

from biogripper.compiler.cad.base import export_part, load_cad
from biogripper.compiler.cad.rolling import KNUCKLE_MM, RollingContactCAD
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

NAME = "rolling_contact"
REG = load_registry()
SPEC = REG[NAME]
TOL = 0.3
NUM = {k: s for k, s in SPEC.params.items() if s.enum is None}


def params(**over) -> dict:
    p = with_defaults(Brick(type=NAME), SPEC)
    p.update(over)
    return p


def corners() -> list[dict]:
    out = []
    for m in SPEC.params["band_material"].enum:
        out.append({"band_material": m, **{k: s.min for k, s in NUM.items()}})
        out.append({"band_material": m, **{k: s.max for k, s in NUM.items()}})
    for k, s in NUM.items():
        out += [{k: s.min}, {k: s.max}]
    return out


def bbox(part):
    s = part.bounding_box().size
    return s.X, s.Y, s.Z


def _vol(shape) -> float:
    if shape is None:
        return 0.0
    return float(sum(s.volume for s in (shape if isinstance(shape, list) else [shape])))


def rolled(cad: RollingContactCAD, p: dict, theta_deg: float):
    """Distal block after rolling theta on the proximal one (part frame, flexion toward +Z)."""
    g = cad.geometry(p)
    R1, R2 = g["R1"], g["R2"]
    th = math.radians(theta_deg)
    a = th * R2 / (R1 + R2)
    _, dist = cad.blocks(p)
    c2 = (R2, 0.0)
    c2n = (-R1 + (R1 + R2) * math.cos(a), (R1 + R2) * math.sin(a))
    out = dist.rotate(Axis((c2[0], 0, c2[1]), (0, -1, 0)), theta_deg)
    return out.translate((c2n[0] - c2[0], 0, c2n[1] - c2[1]))


def test_status_cad_ports_and_eight_parameters():
    assert SPEC.status == "available" and SPEC.cad.endswith(":RollingContactCAD")
    assert len(SPEC.params) == 8 and "range_deg" in SPEC.params
    assert "cam_offset_mm" not in SPEC.params
    assert SPEC.ports == {"mech_in": "pin2", "mech_out": "pin2", "tendon": "passthrough"}


def test_builds_at_the_defaults():
    cad = load_cad(SPEC)
    p = params()
    parts = cad.parts(p)
    assert [n for n, _ in parts] == ["prox", "dist", "bands"]
    for n, part in parts:
        assert part.is_valid and part.volume > 1.0, n
    assert len(parts[0][1].solids()) == len(parts[1][1].solids()) == 1
    assert len(parts[2][1].solids()) == 4                    # four bands on one sheet
    x, y, z = bbox(cad.build(p))
    assert abs(x - 18.0) < TOL and abs(y - 18.0) < TOL and abs(z - 16.0) < TOL
    assert cad.check(p) == []
    assert cad.part_materials(p) == {"prox": "petg", "dist": "petg", "bands": "tpu95a"}
    assert cad.part_materials(params(band_material="petg"))["bands"] == "petg"
    assert set(cad.part_orientations(p).values()) == {"pin_axis_vertical"}


@pytest.mark.parametrize("over", corners(), ids=lambda o: ",".join(f"{k}={v}" for k, v in o.items()))
def test_builds_at_the_range_corners(over):
    cad = load_cad(SPEC)
    p = params(**over)
    for n, part in cad.parts(p):
        assert part.is_valid, (n, over)
        if n != "bands":
            assert len(part.solids()) == 1, (n, over)
    x, y, z = bbox(cad.build(p))
    assert abs(x - p["pitch_mm"]) < TOL and abs(y - p["width_mm"]) < TOL
    assert abs(z - p["cam_d_mm"]) < TOL


@pytest.mark.parametrize("over", [{}, corners()[0], corners()[1]])
def test_parts_are_watertight(over, tmp_path):
    for n, part in load_cad(SPEC).parts(params(**over)):
        stl, _ = export_part(part, f"{NAME}_{n}", tmp_path)
        assert trimesh.load(stl).is_watertight, (n, over)


@pytest.mark.parametrize("over", [{}, {"cam_ratio": 0.75, "range_deg": 45.0}])
def test_cams_roll_to_the_stop(over):
    """Rolled by the no-slip law, the bare cams do not interpenetrate inside the range and the
    flexion flats collide past it."""
    cad = RollingContactCAD()
    p = params(**over)
    prox, _ = cad.blocks(p)
    rng = p["range_deg"]
    for th in (0.0, 0.5 * rng, rng - 1.0):
        v = _vol(prox.intersect(rolled(cad, p, th)))
        assert v < 1.0, th
    past = _vol(prox.intersect(rolled(cad, p, rng + 8.0)))
    assert past > 1.0


def test_parameter_sensitivity():
    cad = RollingContactCAD()
    g0 = cad.geometry(params())
    # range: the flexion flats start later, the bands are longer on the flexion side
    g90 = cad.geometry(params(range_deg=90.0, pitch_mm=20.0))
    assert g90["cams"][0]["fs"] > g0["cams"][0]["fs"]
    # cam ratio: the smaller distal cam takes the larger share of the roll
    g75 = cad.geometry(params(cam_ratio=0.75))
    assert g75["R2"] == pytest.approx(0.75 * g75["R1"])
    assert g75["cams"][1]["fs"] > g75["cams"][0]["fs"]
    assert g75["R1"] * g75["cams"][0]["fs"] == pytest.approx(g75["R2"] * g75["cams"][1]["fs"])
    # band width and thickness
    assert cad.geometry(params(band_w_mm=6.0))["wb"] == pytest.approx(1.5)
    v_thin = cad.bands(params(band_t_mm=0.8)).volume
    assert cad.bands(params(band_t_mm=2.0)).volume > v_thin
    # width and cam diameter set the section
    assert bbox(cad.build(params(width_mm=24.0)))[1] == pytest.approx(24.0, abs=TOL)
    assert bbox(cad.build(params(cam_d_mm=20.0, pitch_mm=20.0)))[2] == pytest.approx(20.0, abs=TOL)


def test_check_reports_short_pitch_and_narrow_width():
    cad = RollingContactCAD()
    msg = cad.check(params(pitch_mm=16.0, cam_d_mm=20.0, range_deg=90.0))
    assert len(msg) >= 1 and "pitch_mm >=" in msg[0]
    msg = cad.check(params(width_mm=12.0, band_w_mm=15.0))
    assert any("do not fit" in m for m in msg)


def test_band_lengths_follow_the_outline():
    cad = RollingContactCAD()
    p = params()
    g = cad.geometry(p)
    # equal cams: both pairs equally long; the strip is the path plus two knuckles
    assert g["band_len"]["A"] == pytest.approx(g["band_len"]["B"])
    strip = cad.band(g, g["band_len"]["A"])
    assert bbox(strip)[0] == pytest.approx(g["band_len"]["A"] + 2 * KNUCKLE_MM, abs=1e-6)
    # a path of two faces, two flats and two arcs is shorter than the module plus the height
    assert g["L"] < g["band_len"]["A"] < g["L"] + 2 * g["H"]


def test_ports_pins_and_joint_model():
    cad = RollingContactCAD()
    p = params(channel_mm=1.5)
    ports = cad.channel_ports(p)
    assert [q["name"] for q in ports] == ["tendon_in", "tendon_out"]
    assert ports[0]["point"][2] == pytest.approx(-(1.2 + 0.75))     # as a vertebra channel
    h = cad.pin_holes(p)
    assert len(h["pins"]) == 2 and h["pins"][1][0] - h["pins"][0][0] == pytest.approx(p["pitch_mm"] - 3.6)
    jm = cad.joint_model(p)
    assert jm["contact"][0] == pytest.approx(p["pitch_mm"] / 2) and jm["coupling"] == pytest.approx(1.0)
    assert 0 < jm["single_hinge_error_mm"] < 0.3 * jm["R1"]
    assert cad.hardware(p)[0]["qty"] == 4


def test_chains_with_vertebrae_through_link_loops():
    """vertebra -> rolling_contact -> vertebra: both joints get two loops (pin2 interface)."""
    from biogripper.compiler.cad.assemble import _link_part
    from biogripper.compiler.cad.links import chain_links

    vcad = load_cad(REG["vertebra"])
    vp = with_defaults(Brick(type="vertebra", params={"pitch_mm": 12.0, "height_mm": 16.0,
                                                     "width_mm": 18.0, "joint": "round"}),
                       REG["vertebra"])
    rp = params()
    chain = [_link_part(vcad, vp, "v0", (0.0, 12.0)), _link_part(RollingContactCAD(), rp, "rc", (12.0, 28.0)),
             _link_part(vcad, vp, "v1", (28.0, 40.0))]
    out = chain_links(chain)
    assert [j["linked"] for j in out["joints"]] == [True, True]
    assert all(j["loops"] == 2 for j in out["joints"])


def test_coupons_are_in_range_and_clean():
    import pathlib

    import yaml

    from biogripper.grammar.bricks import check_params

    entry = yaml.safe_load(pathlib.Path("hardware/calibration/coupons.yaml").read_text())[NAME]
    assert entry["held_out"] in [c["id"] for c in entry["coupons"]]
    for c in entry["coupons"]:
        b = Brick(type=NAME, params=c["params"])
        assert check_params(b, SPEC) == [], c["id"]
        assert RollingContactCAD().check(with_defaults(b, SPEC)) == [], c["id"]


def test_fixture_compiles_with_three_parts_per_module(tmp_path):
    import pathlib

    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.grammar.schema import Design
    from biogripper.grammar.validate import validate

    d = Design.model_validate_json(pathlib.Path("tests/fixtures/rolling_contact_finger.json").read_text())
    assert validate(d, REG).ok
    res = compile_design(d, REG, root=tmp_path, finger=1)
    assert res.missing == []
    names = [p.name for p in res.parts]
    assert {"f1_seg00_prox", "f1_seg00_dist", "f1_seg00_bands"} <= set(names)
    mats = {p.name: p.material for p in res.parts}
    assert mats["f1_seg00_prox"] == "petg" and mats["f1_seg00_bands"] == "tpu95a"
