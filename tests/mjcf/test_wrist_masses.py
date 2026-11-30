"""Wrist parts, brass inserts and spool servos on the MJCF bodies
(docs/decisions/2026-10-21-wrist-part-masses.md)."""

import json
import pathlib

import mujoco
import pytest

from biogripper.compiler.mjcf.build_mjcf import body_masses, build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Brick, Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def with_wrist(w: str) -> Design:
    raw = json.loads(FIX.read_text())
    raw["wrist"] = Brick(type=w).model_dump()
    raw.pop("design_id", None)
    return Design.model_validate(raw)


def _g(m: dict) -> dict:
    return {k: round(v * 1000, 6) for k, v in m.items()}


BASE = [("mount", 12.0), ("hub", 30.0), ("f0_root", 4.0), ("f1_root", 4.0), ("f0_seg00", 3.0)]


def test_passive_wrist_parts():
    parts = BASE + [("wrist_disk0", 10.0, "petg"), ("wrist_blades0", 2.0, "petg"), ("wrist_disk1", 8.0, "petg"),
                    ("wrist_blades1", 2.0, "petg"), ("wrist_disk2", 8.0, "petg")]
    g = _g(body_masses(parts))
    assert g["mount"] == 12.0 + 10.0 + 1.0           # disk0 and half of the blades across hinge 0
    assert g["w_seg0"] == 1.0 + 8.0 + 2.0 + 8.0
    g = _g(body_masses(BASE + [("wrist_disk0", 13.0), ("wrist_ring", 10.0), ("wrist_disk1", 11.0)]))
    assert g["mount"] == 12.0 + 13.0 + 5.0 and g["w_seg0"] == 5.0 + 11.0 and "_unplaced" not in g


def test_dxl_and_tendon_wrist_parts():
    g = _g(body_masses(BASE + [("wrist_housing", 14.0), ("wrist_output", 8.0)]))
    assert g["mount"] == 26.0 and g["w_seg0"] == 8.0
    g = _g(body_masses(BASE + [("wrist_ring", 7.9), ("wrist_seg00", 2.4), ("wrist_seg01", 2.4), ("wrist_plate", 13.7)]))
    assert g["mount"] == 19.9 and g["w_seg0"] == 2.4 and g["w_seg1"] == pytest.approx(2.4 + 13.7)


def _bom(n_ins, extra=()):
    return [{"part": "heat_set_insert_m3", "brick": "interface", "qty": n_ins, "material": "brass",
             "mass_g": round(0.3 * n_ins, 1)}, *extra]


def test_inserts_and_servos_where_they_sit():
    servos = [{"part": "f0_servo0", "brick": "spool", "qty": 1, "material": "xl330_m288", "mass_g": 18.0},
              {"part": "hub_coupler_servo", "brick": "coupler", "qty": 1, "material": "xl330_m288", "mass_g": 18.0},
              {"part": "f1_seg02_servo", "brick": "dxl_joint", "qty": 1, "material": "xl330_m288", "mass_g": 18.0},
              {"part": "f0_tendon0", "brick": "route", "qty": 1, "material": "nylon_0_7", "mass_g": 0.5}]
    g = _g(body_masses(BASE, _bom(8, servos)))     # palm 4 + 2 per root, 2 roots
    assert g["hub"] == pytest.approx(30.0 + 2.4 + 36.0)   # inserts and the spool and coupler servos
    assert g["mount"] == 12.0 and "f1_seg2" not in g and "_unplaced" not in g   # the builder adds a dxl_joint servo
    # no palm: the root pattern's inserts in each root
    g = _g(body_masses([p for p in BASE if p[0] != "hub"], _bom(4)))
    assert g["f0_root"] == pytest.approx(4.6) and g["f1_root"] == pytest.approx(4.6)
    # cross flexure, PETG blades: 4 mount pattern + 2 feet x 2 per axis
    wrist = [("wrist_disk0", 10.0, "petg"), ("wrist_blades0", 2.0, "petg"), ("wrist_disk1", 8.0, "petg"),
             ("wrist_blades1", 2.0, "petg"), ("wrist_disk2", 8.0, "petg")]
    g = _g(body_masses(BASE + wrist, _bom(8 + 12)))
    assert g["mount"] == pytest.approx(12.0 + 11.0 + 0.3 * 6) and g["w_seg0"] == pytest.approx(19.0 + 0.3 * 6)
    tpu = [(n, m, "tpu95a" if "blades" in n else mat) for n, m, mat in wrist]
    g = _g(body_masses(BASE + tpu, _bom(8 + 4)))
    assert g["mount"] == pytest.approx(12.0 + 11.0 + 1.2) and g["w_seg0"] == pytest.approx(19.0)
    # dxl_wrist: the servo with the housing on the mount
    m = body_masses(BASE + [("wrist_housing", 14.0), ("wrist_output", 8.0)],
                    _bom(12, [{"part": "wrist_servo", "brick": "dxl_wrist", "qty": 1, "material": "xl330_m288",
                               "mass_g": 18.0}]))
    assert _g(m)["mount"] == pytest.approx(12.0 + 14.0 + 18.0 + 1.2) and m["_wrist_servo_on_mount"] == 1.0
    # more inserts than the rule places: the rest is reported, not lost
    assert _g(body_masses(BASE, _bom(10)))["_unplaced"] == pytest.approx(0.6)


@pytest.mark.parametrize("w", ["wrist_cross_flexure", "wrist_waterbomb", "wrist_buckle_ring"])
def test_passive_wrist_body_takes_the_mass(reg, cal, w):
    d = with_wrist(w)
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses={"w_seg0": 0.0213, "mount": 0.025}))
    b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "w_seg0")
    assert m.body_mass[b] == pytest.approx(0.0213)
    assert m.body_mass[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "mount")] == pytest.approx(0.025)


def test_tendon_wrist_segments_take_the_mass(reg, cal):
    d = with_wrist("wrist")
    m0 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses={"w_seg1": 0.016}))
    b0, b1 = (mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f"w_seg{j}") for j in (0, 1))
    assert m.body_mass[b1] == pytest.approx(0.016) and m.body_mass[b0] == m0.body_mass[b0]


def test_dxl_wrist_servo_on_the_mount(reg, cal):
    d = with_wrist("dxl_wrist")
    sv = cal.servo("xl330_m288")
    m0 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    b = mujoco.mj_name2id(m0, mujoco.mjtObj.mjOBJ_BODY, "w_seg0")
    assert m0.body_mass[b] == pytest.approx(sv.mass_kg + 0.01)        # the estimate, unchanged
    m1 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses={"w_seg0": 0.008}))
    assert m1.body_mass[b] == pytest.approx(0.008 + sv.mass_kg)       # no BOM: the servo stays on w_seg0
    m2 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses={
        "w_seg0": 0.008, "mount": 0.045, "_wrist_servo_on_mount": 1.0}))
    assert m2.body_mass[b] == pytest.approx(0.008)
