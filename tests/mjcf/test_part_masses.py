"""Compiled part masses on the MJCF bodies (docs/research/2026-10-20-mjcf-masses.md)."""

import json
import pathlib

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.build_mjcf import body_masses, build_mjcf, compile_masses
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
ROLL = pathlib.Path("tests/fixtures/rolling_contact_finger.json")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def _body(m, name):
    return mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, name)


def test_body_masses_maps_part_names():
    parts = [("mount", 12.0), ("hub", 30.0), ("f0_root", 4.0), ("f0_seg00", 3.0), ("f0_seg10", 0.2),
             ("f1_seg03_prox", 1.0), ("f1_seg03_dist", 2.0), ("f1_seg03_bands", 0.5),
             ("f0_seg01_housing", 5.0), ("f0_seg01_fork", 4.0), ("f2_seg00_b00", 0.1), ("f2_seg00_b01", 0.1),
             ("f0_tip", 0.8), ("f1_tip_nail", 0.6), ("f0_spool0", 2.0), ("f1_spool0_yoke", 1.0),
             ("f0_return", 3.0), ("f0_loops", 0.7), ("f1_ratchet_strip", 0.4), ("wrist_housing", 12.0)]
    m = body_masses(parts)
    g = {k: round(v * 1000, 6) for k, v in m.items()}
    assert g["mount"] == 24.0 and g["f0_root"] == 4.0                # the dxl_wrist housing on the mount (2026-10-21) and g["f0_seg0"] == 3.0 and g["f0_seg10"] == 0.2
    assert g["f1_seg3"] == 1.25 and g["f1_seg3_dist"] == 2.25        # the bands halved
    assert g["f0_seg1"] == 9.0 and g["f2_seg0"] == 0.2                # all pieces of one segment
    assert g["f0_tip"] == 0.8 and g["f1_tip_nail"] == 0.6
    assert g["hub"] == 33.0                                          # the spools sit on the palm
    assert g["f0_spread"] == 3.7 and g["f1_spread"] == 0.4
    assert "_unplaced" not in g
    # compile.json dicts work the same
    assert body_masses([{"name": "f0_seg02", "mass_g": 1.5}]) == {"f0_seg2": 0.0015}


def test_compiled_masses_on_the_bodies_and_box_inertia_scaled(reg, cal, tmp_path):
    d = Design.model_validate_json(FIX.read_text())
    parts = [{"name": "f0_root", "mass_g": 4.5}, {"name": "f0_tip", "mass_g": 0.9},
             {"name": "hub", "mass_g": 30.0}, {"name": "mount", "mass_g": 12.0},
             {"name": "f0_return", "mass_g": 3.3}]
    parts += [{"name": f"f0_seg{j:02d}", "mass_g": 3.0 - 0.25 * j} for j in range(11)]
    (tmp_path / "compile.json").write_text(json.dumps({"parts": parts}))
    pm = compile_masses(tmp_path)
    m0 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    m1 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses=pm))
    pitches = []
    for j in range(11):
        b = _body(m1, f"f0_seg{j}")
        pitches.append(2 * m1.geom_size[mujoco.mj_name2id(m1, mujoco.mjtObj.mjOBJ_GEOM, f"f0_seg{j}_geom"), 2] / 0.96)
    share = np.array(pitches) / sum(pitches) * 3.3
    for j in range(11):
        b = _body(m1, f"f0_seg{j}")
        assert m1.body_mass[b] == pytest.approx((3.0 - 0.25 * j + share[j]) / 1000, rel=1e-6)
        # same box, so the inertia scales with the mass
        np.testing.assert_allclose(m1.body_inertia[b] / m0.body_inertia[b], m1.body_mass[b] / m0.body_mass[b], rtol=1e-6)
    for name, g in (("f0_root", 4.5), ("f0_tip", 0.9), ("hub", 30.0), ("mount", 12.0)):
        assert m1.body_mass[_body(m1, name)] == pytest.approx(g / 1000, rel=1e-6)
    # fingers 1 and 2 are not in the map: box estimate
    assert m1.body_mass[_body(m1, "f1_seg0")] == m0.body_mass[_body(m0, "f1_seg0")]
    # no map: the model is unchanged
    assert build_mjcf(d, reg, cal, part_masses=None) == build_mjcf(d, reg, cal)


def test_rolling_contact_blocks_take_prox_and_dist(reg, cal):
    d = Design.model_validate_json(ROLL.read_text())
    m0 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal))
    names = [mujoco.mj_id2name(m0, mujoco.mjtObj.mjOBJ_BODY, b) for b in range(m0.nbody)]
    dists = [n for n in names if n and n.endswith("_dist")]
    assert dists
    j = int(dists[0].split("_seg")[1].split("_")[0])
    parts = [(f"f0_seg{j:02d}_prox", 2.0), (f"f0_seg{j:02d}_dist", 3.0), (f"f0_seg{j:02d}_bands", 1.0)]
    m1 = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses=body_masses(parts)))
    assert m1.body_mass[_body(m1, f"f0_seg{j}")] == pytest.approx(0.0025)
    assert m1.body_mass[_body(m1, f"f0_seg{j}_dist")] == pytest.approx(0.0035)
