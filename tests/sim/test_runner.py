import json
import pathlib

import numpy as np
import pandas as pd
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.search.archive import CompositionArchive
from biogripper.search.descriptors import cell_index, load_config
from biogripper.sim.analysis import (
    archive_heatmap,
    pareto_front,
    qd_metrics,
    results_table,
)
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.runner import SimEvaluator, evaluate_design
from biogripper.sim.tasks import load_tasks

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
WIDE = pathlib.Path("tests/sim/data/vertebral_3finger_wide.json")   # the fixture at 70 mm finger spacing


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def test_evaluate_design_inserts_into_archive(tmp_path, reg, cal):
    d = Design.model_validate_json(FIX.read_text())
    arc = CompositionArchive(tmp_path, reg=reg)
    row = evaluate_design(d, reg, cal, [t for t in load_tasks() if t.id == "I1"], MujocoBackend(arm="ur5e"),
                          archive=arc, jobs=5, cad=False)
    assert {"b1", "b2", "b3", "archive_status"} <= row.keys() and arc.coverage() == 1 / 150
    assert row["archive_status"] == "new" and row["trials"] == 5
    for k in ("score", "tendon_force_n", "dxl_peak_torque_nm", "reach_failures", "readiness"):
        assert k in row
    assert set(row["tendon_force_n"]) == {"f0", "f1", "f2"} and row["dxl_peak_torque_nm"] == {}


def test_runner_on_two_designs_with_a_task_subset(tmp_path, reg, cal):
    """Two designs on I1 and M3, one pose each, through the arms' evaluator."""
    ev = SimEvaluator(reg, cal, load_tasks("I1,M3"), poses=1, jobs=2, cad=False)
    arc = CompositionArchive(tmp_path / "arc", reg=reg)
    for path in (FIX, WIDE):
        d = Design.model_validate_json(path.read_text())
        score, b3 = ev(d)
        assert 0.0 <= score <= 1.0 and b3 > 0
        arc.try_insert(d, score, b3)
    assert len(ev.rows) == 2 and all(r["trials"] == 2 and r["tasks"] == "I1,M3" for r in ev.rows)
    assert all(r["reach_failures"] == [] for r in ev.rows)
    table = results_table(ev.rows)
    assert list(table["score"]) == sorted(table["score"], reverse=True)
    m = qd_metrics(arc)
    assert m["coverage"] == len(arc) / 150 and m["best"] == pytest.approx(table["score"].max())
    assert archive_heatmap(arc, tmp_path / "h.png") == [] and (tmp_path / "h.png").stat().st_size > 0


def test_measured_b3_lands_in_the_descriptor_range(reg, cal):
    ev = SimEvaluator(reg, cal, [], poses=1, cad=False)
    d = Design.model_validate_json(FIX.read_text())
    _, b3 = ev(d)
    cfg = load_config()["b3"]
    lo, _ = cfg["range"]
    assert lo <= b3 and 0 <= cell_index(b3, cfg["edges"]) < cfg["bins"]   # values above 10 N/mm fall in the top bin
    assert isinstance(ev.rows[0]["probe_held"], bool) and len(ev.rows[0]["probe_disp_mm"]) == 2


def test_pareto_front_non_dominated():
    rows = [{"cost": 0.2, "success": 0.5}, {"cost": 0.3, "success": 0.9}, {"cost": 0.4, "success": 0.8},
            {"cost": 0.1, "success": 0.1}, {"cost": 0.2, "success": 0.4}]
    f = pareto_front(rows, "cost", "success")
    assert list(zip(f["cost"], f["success"], strict=True)) == [(0.1, 0.1), (0.2, 0.5), (0.3, 0.9)]
    assert pareto_front(pd.DataFrame(rows), "cost", "success").shape[0] == 3


def test_sim_cli_writes_row(tmp_path):
    from typer.testing import CliRunner

    from biogripper.cli import app

    res = CliRunner().invoke(app, ["sim", str(FIX), "--tasks", "I2", "--poses", "1", "--jobs", "1", "--no-cad"])
    assert res.exit_code == 0, res.output
    row = json.loads(res.stdout)
    assert row["tasks"] == "I2" and np.isfinite(row["score"]) and row["dfm_status"] == "pending"
