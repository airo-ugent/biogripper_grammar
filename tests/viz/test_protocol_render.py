"""`biogripper render protocol`: frame sampling, camera points, refusals, a tiny smoke render."""

from __future__ import annotations

import json
import pathlib
import shutil

import numpy as np
import pytest
from typer.testing import CliRunner

from biogripper.cli import app
from biogripper.viz import protocol_render as PR

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/vertebral_3finger.json"
CONTROL = ROOT / "sim/data/rq85_pinch_control.json"


def test_frame_samples_nearest_time():
    t = np.arange(1, 301) * 0.01                       # 3 s sampled every 10 ms
    idx = PR.frame_samples(t, fps=24, speed=2.0)
    assert len(idx) == 37                              # 0 to 3 s at 12 simulated frames per second
    np.testing.assert_allclose(t[idx][1:], np.arange(1, 37) / 12, atol=0.005)
    assert len(PR.frame_samples(t, fps=24, speed=1.0, max_seconds=0.5)) == 13


def test_camera_points_cover_tray_patch_and_carry():
    pts = PR.camera_points("S1", 0, 0.75, 0.12)
    assert pts[:, 1].min() < -0.27 < pts[:, 1].max()     # the pad's tray place
    assert pts[:, 1].max() >= 0.09                       # the patch's far lane end
    assert pts[:, 2].max() == pytest.approx(0.75 + 0.20 + 0.12)
    hold = PR.camera_points("I1", 0, 0.75, 0.12)
    assert hold[:, 2].max() > 0.75 + 0.115 + 0.10


def _short_recording(path: pathlib.Path, design_path: pathlib.Path, steps: int = 200) -> None:
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim.backend import MujocoBackend
    from biogripper.sim.tasks import get_task

    d = Design.model_validate_json(design_path.read_text())
    task = get_task("S1")
    be = MujocoBackend()
    sc = be.build(d, load_registry(), CalibParams.load(), task, task.poses[0])
    run = P._Run(be, sc)
    run.recorder = P.Recorder(10)
    run.go(steps, None)
    run.recorder.save(path, {"design_id": d.design_id, "pair": "S1", "trial": 0, "arm": "ur5e",
                             "platform_height_m": 0.75, "d_max_m": 0.1, "result": {}})


def test_protocol_render_smoke(tmp_path):
    pytest.importorskip("mitsuba")
    if shutil.which("ffmpeg") is None:
        pytest.skip("no ffmpeg")
    rec = tmp_path / "rec.npz"
    _short_recording(rec, CONTROL)
    out = tmp_path / "p.mp4"
    res = CliRunner().invoke(app, ["render", "protocol", str(CONTROL), "--pair", "S1", "--trial", "0",
                                   "--out", str(out), "--recording", str(rec), "--width", "64", "--height", "36",
                                   "--spp", "1", "--processes", "1", "--threads", "2"])
    assert res.exit_code == 0, res.output
    side = json.loads(out.with_suffix(".json").read_text())
    assert side["frames"] == 5 and side["protocol_run"] and side["recording"] == str(rec)
    assert out.stat().st_size > 0 and (tmp_path / "p_first.jpg").stat().st_size > 0
    assert not (tmp_path / "p_frames").exists()


def test_protocol_render_refuses_a_foreign_recording(tmp_path):
    rec = tmp_path / "rec.npz"
    _short_recording(rec, CONTROL, steps=20)
    res = CliRunner().invoke(app, ["render", "protocol", str(FIXTURE), "--pair", "S1", "--out",
                                   str(tmp_path / "x.mp4"), "--recording", str(rec)])
    assert res.exit_code == 2 and not (tmp_path / "x_frames").exists()


def _flag_restricted(monkeypatch, family: str) -> None:
    """Registry in which brick `family` is `restricted: true` (no real brick is restricted)."""
    import biogripper.grammar.bricks as B

    real = B.load_registry

    def load(*a, **k):
        reg = real(*a, **k)
        reg[family] = reg[family].model_copy(update={"restricted": True})
        return reg

    monkeypatch.setattr(B, "load_registry", load)


def test_protocol_render_refuses_restricted_design(tmp_path, monkeypatch):
    _flag_restricted(monkeypatch, "vertebra")
    d = json.loads(FIXTURE.read_text())
    d["wrist"] = {"type": "wrist", "params": {"family": "vertebra"}}   # restricted family
    p = tmp_path / "design.json"
    p.write_text(json.dumps(d))
    res = CliRunner().invoke(app, ["render", "protocol", str(p), "--out", str(tmp_path / "x.mp4")])
    assert res.exit_code == 2
    assert not (tmp_path / "x.npz").exists() and not (tmp_path / "x_frames").exists()


def test_outcome_lists_the_failed_criteria():
    o = PR.outcome("S1", {"success": False, "coverage": 0.4, "peak_force_n": 27.3, "retained": True, "reason": ""})
    assert o["failed"] == ["coverage >= 0.9", "peak force < 20 N"] and o["force_limit_n"] == 20.0
    o = PR.outcome("I1", {"success": True, "retained": True})
    assert o["success"] and o["failed"] == []
    assert PR.outcome("S1", {}) == {}


def test_overlay_writes_text(tmp_path):
    from PIL import Image

    p = tmp_path / "f.png"
    Image.new("RGB", (320, 180), (200, 200, 200)).save(p)
    rec = {"meta": {"pair": "S1", "trial": 0, "design_id": "abc", "platform_height_m": 0.75},
           "phase": ["raster"], "t": np.array([1.25]), "force_n": np.array([4.9]), "grip_n": np.array([np.nan])}
    lines = PR.overlay_lines(rec, 0, 2.0)
    assert lines[1] == "phase: raster" and "2x" in lines[2] and "4.9 N" in lines[3] and len(lines) == 4
    PR.overlay(p, lines)
    px = np.asarray(Image.open(p))
    assert px[:20, :60].mean() < 150 and px[-1, -1].tolist() == [200, 200, 200]


def test_pad_model_in_settings_meta_and_overlay():
    """The pad model travels in the protocol settings, the recording meta and the overlay."""
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T

    assert P.protocol_settings()["PAD_MODEL"] == "block"
    s1 = T.with_pad_model(T.get_task("S1"), "sheet")
    pm = P.task_pad_model(s1)
    assert pm == {"model": "sheet", "sheet_elem_m": T.PAD_SHEET_ELEM_M}
    assert P.task_pad_model(T.get_task("I1")) is None
    meta = {"pair": "S1", "trial": 0, "design_id": "abc", "platform_height_m": 0.75,
            "pad_dims_m": list(T.fold_dims("four")), "pad_model": pm}
    assert T.pad_model(PR.task_of(meta)) == "sheet"
    rec = {"meta": meta, "phase": ["raster"], "t": np.array([1.0]), "force_n": np.array([np.nan]),
           "grip_n": np.array([np.nan])}
    assert PR.overlay_lines(rec, 0, 2.0)[-1].startswith("pad model: sheet")
