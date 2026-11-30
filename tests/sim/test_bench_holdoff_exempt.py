"""`bench: {pitch_holdoff: exempt}` in a brick YAML (cad-engineer, 2026-10-20,
docs/decisions/2026-10-20-tip-template-fixes.md): the tips bench's pitch hold-off does not
apply to that brick (tip_bistable); every other tip keeps it."""

import copy

import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.sim import bench as B


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def test_only_tip_bistable_is_exempt(reg):
    tips = [f for f in reg if reg[f].family == "tip"]
    assert [f for f in tips if B.pitch_holdoff_exempt(f, reg)] == ["tip_bistable"]


def test_holdoff_leaves_the_bistable_fitness_unchanged(reg):
    cal = CalibParams.load()
    # on the pitch hinge (version 6 drags tip_bistable locked; the exemption is about the hinge bench)
    cfg = copy.deepcopy(B.load_bench_config())
    op = cfg["groups"]["tips"].setdefault("options", {})
    op["pitch_lock_exempt"], op["bistable_leaf_travel"] = {"enabled": False}, "pad_plus_rise"
    op["pitch_hold_off"] = {"enabled": False, "stop_margin_deg": 2.0}
    on = copy.deepcopy(cfg)
    on["groups"]["tips"]["options"]["pitch_hold_off"] = {"enabled": True, "stop_margin_deg": 2.0}
    p = {"snap_n": 4.0, "material": "tpu95a"}
    a = B.bench("tip_bistable", p, cal, reg=reg, cfg=cfg)
    b = B.bench("tip_bistable", p, cal, reg=reg, cfg=on)
    assert a.valid and b.valid
    assert b.metrics["on_stop_fraction"] > 0.5            # it does sit on the stop
    assert b.fitness == pytest.approx(a.fitness)
