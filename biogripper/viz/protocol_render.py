"""Protocol trials as videos: record one (pair, trial) of the protocol, replay its states.

`record_trial` runs the design's calibration (g*, rest geometry) and one protocol trial
(`sim.protocol.run_trial`) with a `Recorder`; the trial result is the one `biogripper sim`
writes for that pair and pose (the recorder only reads the state). `replay_frames` rebuilds the
same scene (optionally with the compiled STL meshes as visual geoms, which add no degrees of
freedom), sets the recorded qpos and mocap pose per video frame, runs the kinematics, puts back
the recorded flex vertex positions (the pad, cloth or sponge surface) and extracts the shapes
for Mitsuba. `camera_points` frames the trial from the task geometry: for a wipe the pad's tray
place, the patch and the carry height plus the gripper length; for a hold the object and the lift
height. `overlay` writes the pair, phase, time and forces on each rendered frame.
"""

from __future__ import annotations

import math
import pathlib

import mujoco
import numpy as np

from biogripper.sim import protocol as P
from biogripper.sim import tasks as T
from biogripper.sim.backend import MujocoBackend

from .geoms import Item, MeshCache, extract


def wipe_task(pair: str, platform_height_m: float = 0.75, pad_dims_m=None, pad_model=None):
    """The pair's task with a recorded or requested pad: `pad_dims_m` (x, y, thickness) and
    `pad_model` ({"model", "sheet_elem_m"} or a model name) override the protocol defaults."""
    task = T.get_task(pair, platform_height_m)
    if task.obj.get("kind") != "pad":
        return task
    if pad_dims_m is not None:
        task = T.with_pad(task, *pad_dims_m)
    if pad_model is not None:
        pm = pad_model if isinstance(pad_model, dict) else {"model": pad_model, "sheet_elem_m": None}
        task = T.with_pad_model(task, pm["model"], pm.get("sheet_elem_m"))
    return task


def task_of(meta: dict):
    """The task a recording was made on (pad size and model from its meta)."""
    return wipe_task(meta["pair"], meta["platform_height_m"], meta.get("pad_dims_m"), meta.get("pad_model"))


def record_trial(design, reg, cal, pair: str, trial: int, *, every: int = 10, arm: str = "ur5e",
                 platform_height_m: float = 0.75, out: str | pathlib.Path | None = None,
                 pad_fold: str | None = None, pad_model: str | None = None) -> dict:
    """Calibrate the design, run one protocol trial with a recorder, save it to `out` (.npz) when
    given; returns the recording as `protocol.load_recording` does. `pad_fold` and `pad_model`
    choose the wipe pad (default: the protocol's `PAD_FOLD` and `PAD_MODEL`)."""
    be = MujocoBackend(arm)
    task = wipe_task(pair, platform_height_m, T.fold_dims(pad_fold) if pad_fold else None, pad_model)
    if not 0 <= trial < len(task.poses):
        raise ValueError(f"trial must be 0 to {len(task.poses) - 1}")
    calib = P.design_calibration(design, reg, cal, be, platform_height_m)
    rec = P.Recorder(every)
    res = P.run_trial(design, reg, cal, task, task.poses[trial], be, calib["g_star"], calib["info"], recorder=rec)
    meta = {"design_id": design.design_id, "pair": pair, "trial": trial, "arm": arm,
            "platform_height_m": platform_height_m, "g_star": calib["g_star"],
            "force_at_g_star_n": calib["force_at_g_star_n"], "d_max_m": calib["info"].d_max,
            "protocol": P.protocol_settings(), "pad_dims_m": P.task_pad_dims(task),
            "pad_model": P.task_pad_model(task), "result": res.to_dict()}
    if out is not None:
        rec.save(out, meta)
    arr = rec.arrays()
    arr["meta"] = meta
    arr["phase"] = list(rec.phase)
    return arr


def frame_samples(t: np.ndarray, fps: float, speed: float, max_seconds: float | None = None) -> np.ndarray:
    """Sample index per video frame: frame k shows simulated time k x speed / fps (nearest sample)."""
    t_end = float(t[-1]) if max_seconds is None else min(float(t[-1]), max_seconds)
    n = math.floor(t_end * fps / speed + 1e-9) + 1
    tk = np.arange(n) * speed / fps
    i = np.clip(np.searchsorted(t, tk), 0, len(t) - 1)
    prev = np.clip(i - 1, 0, len(t) - 1)
    return np.where(np.abs(t[prev] - tk) <= np.abs(t[i] - tk), prev, i)


def replay_frames(design, reg, cal, rec: dict, idx: np.ndarray, *, cache: MeshCache, meshes=None,
                  materials=None, hide_arm: bool = False) -> list[list[Item]]:
    meta = rec["meta"]
    task = task_of(meta)
    pose = task.poses[meta["trial"]]
    sc = MujocoBackend(meta["arm"]).build(design, reg, cal, task, pose, meshes=meshes)
    m, d = sc.model, sc.data
    if rec["qpos"].shape[1] != m.nq or rec["flexvert_xpos"].shape[1] != m.nflexvert:
        raise ValueError(f"recording ({rec['qpos'].shape[1]} qpos, {rec['flexvert_xpos'].shape[1]} flex vertices) "
                         f"does not match the scene ({m.nq}, {m.nflexvert})")
    hide = ("ur5e/",) if hide_arm else ()
    frames = []
    for i in idx:
        d.qpos[:] = rec["qpos"][i]
        if m.nmocap:
            d.mocap_pos[:] = rec["mocap_pos"][i]
            d.mocap_quat[:] = rec["mocap_quat"][i]
        mujoco.mj_kinematics(m, d)
        d.flexvert_xpos[:] = rec["flexvert_xpos"][i]
        frames.append(extract(m, d, cache, materials or {}, subject_bodies=("mount",), hide_bodies=hide))
    return frames


def camera_points(pair: str, trial: int, platform_height_m: float, d_max: float,
                  meta: dict | None = None) -> np.ndarray:
    """World points the camera keeps in view for the whole trial, from the task geometry (the
    recording's pad from `meta` when given)."""
    task = task_of(meta) if meta else T.get_task(pair, platform_height_m)
    pose = task.poses[trial]
    tt = task.table_top
    pts = []
    if task.primitive == "wipe":
        shift = T.fixture_shift(task, pose)
        vmax = T.PIPE_V if task.obj["surface"] == "pipe" else 0.10
        for u in (-0.10, 0.10):
            for v in (-vmax, vmax):
                pts.append(T.surface_frame(task, u, v, shift)[0])
        sx, sy, _ = T.pad_dims(task)
        c = T.pad_tray_point(task)
        pts += [c + np.array([kx * sx, ky * sy, 0.0]) for kx in (-1, 1) for ky in (-1, 1)]
        top = tt + P.SAFE_Z_M + d_max            # the flange over the carry height
        xy = np.array(pts)[:, :2]
        pts += [np.r_[p, top] for p in xy]
    else:
        fp = task.obj.get("footprint") or ("rect", 0.10, 0.10)
        hx, hy = (fp[1], fp[1]) if fp[0] == "circle" else (fp[1], fp[2])
        h = T.object_top(task) if task.obj.get("top") is not None else 0.05
        for sx in (-1, 1):
            for sy in (-1, 1):
                pts.append([T.X0 + sx * hx, sy * hy, tt])
                pts.append([T.X0 + sx * hx, sy * hy, tt + h + P.LIFT_M + d_max])
    return np.asarray(pts, float)


def outcome(pair: str, res: dict) -> dict:
    """The trial's success criteria (protocol docstring) with the value each one saw."""
    task = T.get_task(pair)
    if not res:
        return {}
    if task.primitive == "wipe":
        crit = {"coverage >= 0.9": (res.get("coverage") or 0.0) >= P.COVERAGE_OK,
                f"peak force < {task.force_limit_n:g} N": res.get("peak_force_n", math.inf) < task.force_limit_n,
                "pad within 2 cm of its grasp frame after the lift": bool(res.get("retained"))}
    else:
        crit = {"object within 2 cm of its grasp frame": bool(res.get("retained"))}
    failed = [k for k, ok in crit.items() if not ok]
    return {"success": bool(res.get("success")), "criteria_met": crit, "failed": failed,
            "reason": res.get("reason", ""), "force_limit_n": task.force_limit_n}


def overlay_lines(rec: dict, i: int, speed: float) -> list[str]:
    meta = rec["meta"]
    task = T.get_task(meta["pair"], meta["platform_height_m"])
    obj = {"pad": "pad", "cloth": "cloth", "sponge": "sponge"}.get(task.obj["kind"], "object")
    lines = [f"{meta['pair']} {task.primitive.replace('_', ' ')}, trial {meta['trial']}, design {meta['design_id']}",
             f"phase: {rec['phase'][i]}",
             f"t = {float(rec['t'][i]):5.2f} s" + (f"  ({speed:g}x)" if speed != 1 else "  (real time)")]
    f = float(rec["force_n"][i])
    if math.isfinite(f):
        where = "pad and gripper on fixture" if task.primitive == "wipe" else f"gripper on {obj}"
        lines.append(f"contact force ({where}, 5 ms filter): {f:5.1f} N")
    g = float(rec["grip_n"][i])
    if math.isfinite(g):
        lines.append(f"gripper on {obj}: {g:5.1f} N")
    pm = meta.get("pad_model")
    if task.primitive == "wipe" and pm:
        dims = meta.get("pad_dims_m") or list(T.fold_dims())
        what = "cloth as a 2D flex sheet" if pm["model"] == "sheet" else "compliant block, not a cloth"
        lines.append(f"pad model: {pm['model']} ({what}, {dims[0] * 1e3:.0f} x {dims[1] * 1e3:.0f} x "
                     f"{dims[2] * 1e3:.1f} mm)")
    return lines


def overlay(png: str | pathlib.Path, lines: list[str]) -> None:
    """Text block in the top-left corner on a translucent dark box (PIL), written in place."""
    from PIL import Image, ImageDraw, ImageFont

    img = Image.open(png).convert("RGB")
    size = max(8, img.height // 36)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size)
    except OSError:  # pragma: no cover - font missing
        font = ImageFont.load_default()
    pad = max(2, size // 2)
    draw = ImageDraw.Draw(img, "RGBA")
    widths = [draw.textlength(s, font=font) for s in lines]
    lh = int(size * 1.3)
    draw.rectangle([0, 0, int(max(widths)) + 2 * pad, lh * len(lines) + 2 * pad], fill=(0, 0, 0, 150))
    for k, s in enumerate(lines):
        draw.text((pad, pad + k * lh), s, fill=(255, 255, 255, 255), font=font)
    img.save(png)
