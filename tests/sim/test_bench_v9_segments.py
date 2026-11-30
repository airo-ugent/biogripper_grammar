"""Segment bench version 9 (docs/decisions/2026-11-06-bench-v9-option-b.md,
docs/decisions/2026-11-09-bench-v9-segments.md): elliptic cones, the whole-hold average and
every evaluation the mean of 8 runs from qpos0 + N(0, 1e-9) with a seed from the family and the
parameters."""

import copy

import mujoco
import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.sim import bench as B

FAMILY = "vertebra"
PARAMS: dict = {}   # the family defaults


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


@pytest.fixture(scope="module")
def cfg():
    return B.load_bench_config()


def test_bench_yaml_version_9_segment_options(cfg):
    gc = cfg["groups"]["segments"]
    assert cfg["version"] == 9
    assert gc["cone"] == "elliptic"
    assert gc["average_steps"] == gc["hold_steps"] == 1000
    assert gc["replicates"] == 8
    assert gc["qpos0_jitter"] == pytest.approx(1e-9)
    assert isinstance(gc["replicate_seed"], int)


def test_segment_model_uses_elliptic_cones(reg, cal, cfg):
    m = B.segment_model(FAMILY, PARAMS, reg, cal, cfg)
    assert m.opt.cone == mujoco.mjtCone.mjCONE_ELLIPTIC


def test_tips_and_wrists_options_unchanged(cfg):
    """Version 9 touches the segment group only: no replicate keys elsewhere."""
    for g in ("tips", "wrists"):
        assert not {"replicates", "qpos0_jitter", "replicate_seed", "cone"} & set(cfg["groups"][g])


def test_segment_evaluation_is_reproducible(reg, cal, cfg):
    a = B.bench(FAMILY, PARAMS, cal, reg=reg, cfg=cfg)
    b = B.bench(FAMILY, PARAMS, cal, reg=reg, cfg=cfg)
    assert a.valid and b.valid
    assert (a.fitness, a.d1, a.d2) == (b.fitness, b.d1, b.d2)
    assert a.metrics["replicates"] == 8
    assert a.metrics["fitness_sd"] == b.metrics["fitness_sd"] >= 0.0


def test_replicate_seed_depends_on_family_and_params(cfg):
    gc = cfg["groups"]["segments"]
    x = B.replicate_rng(FAMILY, {"a": 1.0, "b": 2}, gc).normal(size=4)
    assert np.array_equal(x, B.replicate_rng(FAMILY, {"b": 2, "a": 1.0}, gc).normal(size=4))   # key order free
    assert not np.array_equal(x, B.replicate_rng(FAMILY, {"a": 1.001, "b": 2}, gc).normal(size=4))
    assert not np.array_equal(x, B.replicate_rng("fin_ray", {"a": 1.0, "b": 2}, gc).normal(size=4))


def test_segment_evaluation_is_the_mean_of_8_seeded_runs(reg, cal, cfg, monkeypatch):
    """The 8-run score equals the mean of 8 single runs, run i jittered by the i-th draw of the
    evaluation's generator; d1 is the unjittered rest stiffness, d2 the mean curl."""
    gc = cfg["groups"]["segments"]
    full = B.bench(FAMILY, PARAMS, cal, reg=reg, cfg=cfg)
    m = B.segment_model(FAMILY, PARAMS, reg, cal, cfg)
    n_j = len(B._jitter_joints(m))
    assert n_j > 0

    one = copy.deepcopy(cfg)
    one["groups"]["segments"]["replicates"] = 1
    orig = B.replicate_rng
    fits, curls, sds = [], [], []
    for i in range(int(gc["replicates"])):
        def advanced(family, params, g, i=i):
            rng = orig(family, params, gc)
            if i:
                rng.normal(0.0, 1.0, size=i * n_j)   # the draws of runs 0 .. i-1
            return rng
        monkeypatch.setattr(B, "replicate_rng", advanced)
        r = B.bench(FAMILY, PARAMS, cal, reg=reg, cfg=one)
        assert r.valid and r.d1 == full.d1
        assert "fitness_sd" not in r.metrics
        fits.append(r.metrics["force_norm"] * gc["fitness"]["force"] + r.metrics["conformity"] * gc["fitness"]["conformity"]
                    + (1 - r.metrics["cost_norm"]) * gc["fitness"]["cost"])
        curls.append(r.d2)
    monkeypatch.setattr(B, "replicate_rng", orig)
    assert full.fitness == pytest.approx(float(np.mean(fits)), abs=1e-6)
    assert full.d2 == pytest.approx(float(np.mean(curls)), abs=1e-9)
    assert full.metrics["fitness_sd"] == pytest.approx(float(np.std(fits)), abs=1e-6)


def test_version_8_settings_reproduce_one_unjittered_run(reg, cal, cfg):
    """Without the version-9 keys the bench is one run, no jitter, the compiled cone."""
    v8 = copy.deepcopy(cfg)
    g = v8["groups"]["segments"]
    for k in ("cone", "replicates", "qpos0_jitter", "replicate_seed"):
        g.pop(k)
    g["average_steps"] = 200
    m = B.segment_model(FAMILY, PARAMS, reg, cal, v8)
    assert m.opt.cone == mujoco.mjtCone.mjCONE_PYRAMIDAL
    a = B.bench(FAMILY, PARAMS, cal, reg=reg, cfg=v8)
    b = B.bench(FAMILY, PARAMS, cal, reg=reg, cfg=v8)
    assert a.valid and a.fitness == b.fitness
    assert "fitness_sd" not in a.metrics
