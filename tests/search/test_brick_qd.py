"""Per-brick MAP-Elites (plan Task 14b)."""

import json

import numpy as np
import pytest
import yaml
from typer.testing import CliRunner

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.search.brick_qd import (
    BrickArchive,
    ParamSpace,
    app,
    pick_calibration_elites,
    run_brick_qd,
)
from biogripper.sim.bench import BenchResult, families


def test_small_run_fills_cells_and_picks_three_spread_elites(tmp_path):
    # seed 6001, the project seed: with seed 0 only two of 15 elites reach 0.7 of the best after
    # 60 evaluations and pick_calibration_elites returns two (fewer qualify, fewer are returned)
    arc = run_brick_qd("vertebra", evals=60, seed=6001, cal=CalibParams.load(), out_dir=tmp_path, processes=1)
    assert arc.coverage() > 0 and arc.n_evals == 60
    el = pick_calibration_elites(arc, k=3)
    assert len(el) == 3 and len({tuple(e["cell"]) for e in el}) == 3
    assert all(e["fitness"] >= 0.7 * arc.best_fitness() for e in el)
    for name in ("archive.parquet", "elites.yaml", "evals.csv", "heatmap.png"):
        assert (tmp_path / name).exists()
    doc = yaml.safe_load((tmp_path / "elites.yaml").read_text())
    assert doc["evals"] == 60 and len(doc["calibration_elites"]) == 3
    assert len(doc["elites"]) == len(arc)
    back = BrickArchive.load(tmp_path)
    assert len(back) == len(arc) and abs(back.qd_score() - arc.qd_score()) < 1e-6


@pytest.mark.parametrize("family", families())
def test_twenty_evaluations_insert_an_elite(family, tmp_path):
    # the media runs of pad_miura (bench.yaml tips.pick, tips.wipe_hold; metrics while options.media_fitness is
    # off) take about 20 s per evaluation; tests/sim/test_bench_batch04.py covers them, the loop runs without
    import copy

    from biogripper.sim.bench import load_bench_config

    cfg = copy.deepcopy(load_bench_config())
    tips = cfg["groups"]["tips"]
    media_off = not (tips.get("options") or {}).get("media_fitness", {}).get("enabled", False)
    if media_off and family in (tips.get("pick") or {}).get("families", []) + (tips.get("wipe_hold") or {}).get("families", []):
        tips["pick"]["families"], tips["wipe_hold"]["families"] = [], []
    arc = run_brick_qd(family, evals=20, seed=6001, out_dir=tmp_path / family, processes=1, cfg=cfg)
    assert arc.n_evals == 20
    assert len(arc) >= 1, f"{family}: no elite in 20 evaluations"
    assert sum(1 for h in arc.history if not h["valid"]) == arc.n_invalid
    assert all(h["reason"] for h in arc.history if not h["valid"])


@pytest.mark.parametrize("family", ["tip_nail_scoop", "wrist_cross_flexure", "wrist_waterbomb"])
def test_qd_loop_over_the_batch1_bricks(family, tmp_path):
    """Smoke of the MAP-Elites loop over the three batch-1 bricks: the template status is
    benched, elites carry the brick's own metrics, the archive saves and reloads."""
    reg = load_registry()
    from biogripper.search.brick_qd import qd_families

    # wrist_waterbomb retired 2026-11-14 (status unavailable, docs/decisions/2026-11-14-retire-waterbomb-miura.md):
    # `--all` skips it, a run by name still benches it
    assert (family in qd_families(reg)) == (family != "wrist_waterbomb")
    arc = run_brick_qd(family, evals=24, seed=6001, out_dir=tmp_path, processes=1)
    assert arc.n_evals == 24 and len(arc) >= 1 and arc.coverage() > 0
    key = "scoop_lift_fraction" if family == "tip_nail_scoop" else "load_margin"
    assert all(key in r["metrics"] for r in arc.elite_rows())
    if family == "wrist_waterbomb":
        assert all(r["metrics"]["axial_plateau_n"] > 0 for r in arc.elite_rows())
    back = BrickArchive.load(tmp_path)
    assert len(back) == len(arc)


def test_same_seed_same_archive_for_any_process_count(tmp_path):
    a = run_brick_qd("flexure", evals=40, seed=3, out_dir=tmp_path / "a", processes=1)
    b = run_brick_qd("flexure", evals=40, seed=3, out_dir=tmp_path / "b", processes=2)
    ra = [(r["cell"], round(r["fitness"], 6)) for r in a.elite_rows()]
    rb = [(r["cell"], round(r["fitness"], 6)) for r in b.elite_rows()]
    assert ra == rb


def test_param_space_round_trip_and_enums():
    reg = load_registry()
    sp = ParamSpace.from_spec(reg["vertebra"])
    assert set(sp.names) == {"pitch_mm", "height_mm", "width_mm", "wedge_deg", "joint", "wall_mm", "infill_pct",
                             "material"}
    p = sp.decode(np.full(sp.dim, 0.999))
    assert p["material"] == "pla" and p["joint"] == "half_round_lock" and isinstance(p["infill_pct"], int)
    assert sp.decode(sp.encode(p)) == p
    pocket = ParamSpace.from_spec(reg["pad_pocket"])
    assert "pocket_x_mm" not in pocket.names and pocket.decode(np.zeros(pocket.dim))["pocket_x_mm"] == 12


def test_coupons_spread_over_the_grid():
    arc = BrickArchive("vertebra")
    pts = [((0, 0), 1.0), ((0, 1), 0.95), ((7, 7), 0.8), ((3, 3), 0.9), ((7, 0), 0.5)]
    for k, (cell, fit) in enumerate(pts):
        arc.grid.add(np.zeros((1, arc.space.dim)), objective=np.array([fit]),
                     measures=np.array([[cell[0] + 0.5, cell[1] + 0.5]]))
        arc._meta[cell] = {"params": {}, "d1": 0.0, "d2": 0.0, "fitness": fit, "eval": k, "metrics": {}}
    el = pick_calibration_elites(arc, k=3)
    assert [tuple(e["cell"]) for e in el] == [(0, 0), (7, 7), (3, 3)]   # (7, 0) is under 0.7 of the best


def test_restricted_family_never_writes_under_experiments(tmp_path):
    from biogripper.grammar.bricks import load_registry

    reg = load_registry()
    reg["fin_ray"] = reg["fin_ray"].model_copy(update={"restricted": True})
    arc = BrickArchive("fin_ray", reg=reg)
    assert arc.restricted
    with pytest.raises(ValueError, match="restricted"):
        arc.save("experiments/bricks/fin_ray")
    arc.add(np.zeros(arc.space.dim), {}, BenchResult(0.5, 0.01, 90.0, {}, True, ""), 0, 0)
    arc.save(tmp_path / "ok")
    assert yaml.safe_load((tmp_path / "ok" / "elites.yaml").read_text())["restricted"] is True


def test_cli_qd_and_show(tmp_path):
    r = CliRunner().invoke(app, ["qd", "pad_plain", "--evals", "8", "--seed", "1", "--procs", "1",
                                 "--out", str(tmp_path)])
    assert r.exit_code == 0, r.output
    assert json.loads(r.stdout.strip().splitlines()[-1])["evals"] == 8
    r = CliRunner().invoke(app, ["show", "pad_plain", "--out", str(tmp_path)])
    assert r.exit_code == 0 and json.loads(r.stdout.splitlines()[0])["family"] == "pad_plain"
    r = CliRunner().invoke(app, ["qd", "spool", "--evals", "4"])
    assert r.exit_code != 0


def test_wrist_archive_searches_the_drive_servo():
    """2026-10-23 (docs/decisions/2026-10-23-wrist-archive-drive.md): the `wrist` servo is a
    searched enum, not in bench.yaml search.frozen, because the margin and d2 tell the servos
    apart; the seed-6001 archive on disk carries a servo in every elite and the XL330 elites are
    the ones that sag under the D5 load (margin under 1, d2 0)."""
    import pathlib

    from biogripper.search.brick_qd import frozen_params
    from biogripper.sim.bench import load_bench_config

    cfg = load_bench_config()
    assert "servo" not in frozen_params("wrist", cfg)
    sp = ParamSpace.from_spec(load_registry()["wrist"], frozen_params("wrist", cfg))
    i = sp.names.index("servo")
    assert sp.kinds[i] == "enum"
    doc = yaml.safe_load(pathlib.Path("experiments/bricks/wrist/elites.yaml").read_text())
    assert doc["seed"] == 6001 and doc["evals"] == 2000
    for e in doc["elites"]:
        servo = e["params"]["servo"]
        assert servo == e["metrics"]["drive_servo"]
        holds = e["metrics"]["load_margin"] >= 1.0
        assert holds == (e["d2"] > 0) and (servo != "xl330_m288" or not holds)   # the XL330 never holds
