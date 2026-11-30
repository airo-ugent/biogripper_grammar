"""The protocol's state recorder: off by default, results unchanged when on, a re-renderable file."""

import pathlib

import numpy as np
import pytest

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design
from biogripper.sim import protocol as P
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.tasks import fold_dims, load_tasks, pad_grid, with_pad

CONTROL = pathlib.Path("tests/sim/data/rq85_pinch_control.json")


def _strip(r) -> dict:
    d = r.to_dict()
    d.pop("wall_s")
    return d


def test_recording_leaves_the_results_unchanged(tmp_path):
    """S1 (wipe, pad picked from the tray; the cloth folded in eight, which the control holds) and
    I2 (brush pass) on the parallel-pinch control: the trial results with a recorder every 25
    steps equal those without one."""
    reg, cal, be = load_registry(), CalibParams.load(), MujocoBackend()
    d = Design.model_validate_json(CONTROL.read_text())
    calib = P.design_calibration(d, reg, cal, be)
    ts = [with_pad(t, *fold_dims("eight")) if t.id == "S1" else t for t in load_tasks() if t.id in {"S1", "I2"}]
    plain = P.run_protocol(d, reg, cal, ts, be, poses=1, jobs=2, calib=calib)
    rec = P.run_protocol(d, reg, cal, ts, be, poses=1, jobs=2, calib=calib, record_every=25, record_dir=tmp_path)
    assert [_strip(r) for r in plain] == [_strip(r) for r in rec]
    s1 = P.load_recording(tmp_path / P.recording_name("S1", 0))
    assert s1["meta"]["design_id"] == d.design_id and s1["meta"]["result"]["coverage"] == plain[0].coverage
    assert s1["meta"]["protocol"] == P.protocol_settings()
    assert s1["meta"]["pad_dims_m"] == list(fold_dims("eight"))
    n = len(s1["t"])
    nv = int(np.prod(pad_grid(fold_dims("eight"))))
    assert n == round(plain[0].sim_s * 1000) // 25
    assert np.all(np.diff(s1["t"]) > 0) and s1["qpos"].shape[0] == n and s1["flexvert_xpos"].shape[:2] == (n, nv)
    order = list(dict.fromkeys(s1["phase"]))
    for a, b in [("descent", "close"), ("close", "lift"), ("lift", "carry"), ("carry", "descend"),
                 ("descend", "raster"), ("raster", "raise")]:
        assert order.index(a) < order.index(b)
    assert np.nanmax(s1["force_n"]) > 0 and np.isnan(s1["force_n"][0])     # peak pair set after the grasp
    i2 = P.load_recording(tmp_path / P.recording_name("I2", 0))
    assert {"close", "lift", "brush", "shake"} <= set(i2["phase"])
    assert i2["flexvert_xpos"].shape[1] == 0


def test_recorder_off_by_default_and_needs_a_folder():
    reg, cal = load_registry(), CalibParams.load()
    sc = MujocoBackend().build(Design.model_validate_json(CONTROL.read_text()), reg, cal, None, None, scene_xml="")
    assert P._Run(MujocoBackend(), sc).recorder is None
    with pytest.raises(ValueError):
        P.run_protocol(None, reg, cal, [], MujocoBackend(), g_star=0.5, calib={"info": object(), "g_star": 0.5},
                       record_every=10)
    with pytest.raises(ValueError):
        P.Recorder(0)
