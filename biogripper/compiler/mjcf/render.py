"""Offscreen PNG of a model (MuJoCo Renderer; set MUJOCO_GL=egl or osmesa when headless)."""

from __future__ import annotations

import pathlib

import mujoco
import numpy as np


def render_png(m: mujoco.MjModel, data: mujoco.MjData, path: str | pathlib.Path, *,
               look_at_body: str = "mount", distance: float = 1.6, azimuth: float = 135.0,
               elevation: float = -20.0, width: int = 960, height: int = 720,
               toward_floor: float = 0.5) -> pathlib.Path:
    """Write a PNG of the current state of `data`, camera centred between the body
    `look_at_body` (toward_floor = 0) and world height z = 0.5 m (toward_floor = 1)."""
    import matplotlib.image  # local: matplotlib is only needed here

    m.vis.global_.offwidth = max(m.vis.global_.offwidth, width)
    m.vis.global_.offheight = max(m.vis.global_.offheight, height)
    cam = mujoco.MjvCamera()
    b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, look_at_body)
    target = data.xpos[b].copy() if b >= 0 else np.zeros(3)
    target[2] = (1 - toward_floor) * target[2] + toward_floor * 0.5
    cam.lookat[:] = target
    cam.distance, cam.azimuth, cam.elevation = distance, azimuth, elevation
    with mujoco.Renderer(m, height=height, width=width) as r:
        r.update_scene(data, camera=cam)
        img = r.render()
    out = pathlib.Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    matplotlib.image.imsave(out, img)
    return out
