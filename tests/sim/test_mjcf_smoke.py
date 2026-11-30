"""Stability of the generated models (plan Task 14: the stability assertion of the 2026-10-03
self-review): 2,000 steps at the model timestep with the tendons ramped to 60 % of their range,
no MuJoCo warning, finite state, joints inside their ranges, fingers curled."""

import pathlib
import random

import mujoco
import pytest

from biogripper.compiler.mjcf.build_mjcf import build_mjcf
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.compiler.mjcf.scene import build_scene
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim.mjcf_smoke import curl_run, step_time_ms

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
SEGMENTS = ["vertebra", "flexure", "fin_ray", "log_spiral", "jamming_string"]


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def _design() -> Design:
    return Design.model_validate_json(FIX.read_text())


@pytest.mark.parametrize("arm", ["none", "ur5e", "gen3"])
def test_fixture_2000_steps_at_60_percent(reg, cal, arm):
    m = mujoco.MjModel.from_xml_string(build_scene(_design(), reg, cal, arm=arm))
    assert m.opt.timestep == 0.001
    r = curl_run(m, steps=2000, ctrl_fraction=0.6)
    assert r.stable, r.warnings
    assert r.max_limit_excess_rad < 0.05
    assert r.sum_abs_finger_q_rad > 0.3
    assert min(r.tip_displacement_mm.values()) > 20.0
    assert r.arm_drift_rad < 0.02


def _rand_params(spec, rng):
    out = {}
    for k, ps in spec.params.items():
        if ps.enum is not None:
            out[k] = rng.choice(ps.enum)
        elif ps.min is not None and ps.max is not None:
            v = rng.uniform(ps.min, ps.max)
            out[k] = round(v) if isinstance(ps.default, int) else round(v, 2)
    return out


def random_design(reg, rng) -> Design:
    nf = rng.choice([2, 3])
    fam = rng.choice(SEGMENTS)
    n = rng.randint(3, 12)
    finger = {
        "root": {"type": "finger_root"},
        "taper": {"type": "taper", "params": {"ratio": round(rng.uniform(0.8, 1.0), 2)}},
        "segments": [{"type": fam, "params": _rand_params(reg[fam], rng)} for _ in range(n)],
        "tip": {"type": rng.choice(["pad_plain", "pad_scales", "pad_pocket", "tip_bistable"])},
        "tendons": [{"actuator": {"type": "spool", "params": _rand_params(reg["spool"], rng)},
                     "anchor_segment": n - 1,
                     "route": {"type": "route", "params": _rand_params(reg["route"], rng)}}],
        "antagonist": rng.choice([None, {"type": "return_strip", "params": _rand_params(reg["return_strip"], rng)}]),
    }
    wrist = rng.choice([None, {"type": "wrist", "params": _rand_params(reg["wrist"], rng)},
                        {"type": "dxl_wrist", "params": _rand_params(reg["dxl_wrist"], rng)}])
    return Design.model_validate({"mount": {"type": "iso50"},
                                  "hub": {"type": "palm", "params": _rand_params(reg["palm"], rng) | {"finger_count": nf}},
                                  "wrist": wrist, "fingers": [finger] * nf, "provenance": {"agent": "human"}})


def test_random_designs_are_stable(reg, cal):
    """30 designs over the brick ranges (all three servos, spool radius 5 to 15 mm, so up to
    0.6 x 820 N of tendon pull): none may warn or diverge; joint-limit excess stays under
    0.05 rad in at least 28 (a 200-design sweep on 2026-10-14: 200 without warnings,
    199 within 0.05 rad)."""
    rng = random.Random(1401)
    excess = []
    for _ in range(30):
        m = mujoco.MjModel.from_xml_string(build_mjcf(random_design(reg, rng), reg, cal))
        r = curl_run(m, steps=2000, ctrl_fraction=0.6)
        assert r.stable, r.warnings
        excess.append(r.max_limit_excess_rad)
    assert sum(e < 0.05 for e in excess) >= 28, excess


def test_step_time_with_and_without_the_arm(reg, cal, capsys):
    times = {}
    for arm in ("none", "ur5e"):
        m = mujoco.MjModel.from_xml_string(build_scene(_design(), reg, cal, arm=arm))
        times[arm] = step_time_ms(m, steps=1000)
    with capsys.disabled():
        print(f"\nstep time per 1,000 steps (fixture, held at home): "
              f"without arm {times['none']:.1f} ms, with UR5e {times['ur5e']:.1f} ms")
    assert all(t < 2000 for t in times.values())
