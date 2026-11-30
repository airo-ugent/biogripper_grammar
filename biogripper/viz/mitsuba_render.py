"""Mitsuba 3 scene assembly and rendering on the CPUs (the optional `render` extra).

Variant `llvm_ad_rgb` when it loads, else `scalar_rgb`; CUDA variants are never selected and
`CUDA_VISIBLE_DEVICES` is cleared before Mitsuba is imported, so nothing touches the GPUs
(the GPUs belong to Qwen, CLAUDE.md). `render_frames` runs one Mitsuba render per process with
`threads` Dr.Jit threads each; processes x threads stays at or below the core budget.

Render choices (not simulated): the material table `MATERIALS`, a constant environment light
plus one rectangular area light above and in front of the subject, the ground plane, and the
camera (a three-quarter view fitted to the subject's bounding sphere).
"""

from __future__ import annotations

import math
import os
import pathlib
import time
from dataclasses import dataclass

import numpy as np

from .geoms import Item, write_ply

VARIANTS = ("llvm_ad_rgb", "scalar_rgb")

# principled BSDF parameters per material key (render choices)
MATERIALS: dict[str, dict] = {
    "tpu95a": {"base_color": (0.025, 0.025, 0.027), "roughness": 0.55, "specular": 0.35},   # black matte
    "pla": {"base_color": (0.85, 0.85, 0.83), "roughness": 0.35, "specular": 0.5},           # white
    "petg": {"base_color": (0.55, 0.56, 0.58), "roughness": 0.12, "spec_trans": 0.7,
             "eta": 1.57},                                                                 # translucent grey
    "arm": {"base_color": (0.62, 0.63, 0.65), "roughness": 0.3, "metallic": 0.4, "specular": 0.5},
    "platform": {"base_color": (0.07, 0.07, 0.08), "roughness": 0.6},
    "floor": {"base_color": (0.42, 0.42, 0.42), "roughness": 0.9},
    "table": {"base_color": (0.55, 0.50, 0.42), "roughness": 0.7},
}
PEI_TEXTURE_PX = 512


def _variant() -> str:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    import mitsuba as mi

    for v in VARIANTS:
        try:
            mi.set_variant(v)
            return v
        except (ImportError, ValueError, RuntimeError, AttributeError):  # pragma: no cover
            pass   # fall back to the scalar variant
    raise RuntimeError("no CPU Mitsuba variant loads")


@dataclass
class Camera:
    origin: tuple[float, float, float]
    target: tuple[float, float, float]
    fov_deg: float = 35.0


def fit_camera(points: np.ndarray, azimuth_deg: float = 45.0, elevation_deg: float = 25.0,
               fov_deg: float = 35.0, aspect: float = 4 / 3, margin: float = 1.1,
               view_axis=None) -> Camera:
    """Three-quarter view: the camera looks at the centre of the points' bounding box from
    `azimuth_deg` (about z, from +x, or from the horizontal part of `view_axis` when given) and
    `elevation_deg` above, at the smallest distance that keeps every point inside both fields
    of view (Mitsuba's `fov` is horizontal), times `margin`."""
    P = np.asarray(points, float)
    lo, hi = P.min(0), P.max(0)
    c = (lo + hi) / 2
    az = math.radians(azimuth_deg)
    if view_axis is not None:
        v = np.asarray(view_axis, float)
        az += math.atan2(v[1], v[0])
    el = math.radians(elevation_deg)
    u = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    right = np.cross(u, [0, 0, 1.0])
    right /= np.linalg.norm(right)
    up = np.cross(right, u)
    th = math.tan(math.radians(fov_deg) / 2)
    tv = th / aspect
    R = P - c
    x, y, z = R @ right, R @ up, R @ u
    dist = float(max(np.max(z + np.abs(x) / th), np.max(z + np.abs(y) / tv), 1e-3))
    dist = margin * dist + 0.002
    return Camera(tuple(float(a) for a in c + dist * u), tuple(float(a) for a in c), fov_deg)


def _T(M: np.ndarray):
    import mitsuba as mi

    return mi.ScalarTransform4f(np.asarray(M, float).tolist())


def _S(sx: float, sy: float, sz: float) -> np.ndarray:
    return np.diag([sx, sy, sz, 1.0])


def _Tr(x: float, y: float, z: float) -> np.ndarray:
    M = np.eye(4)
    M[:3, 3] = (x, y, z)
    return M


RX_PI = np.diag([1.0, -1.0, -1.0, 1.0])


def bsdf(key: str, rgb, pei_texture: str | None = None) -> dict:
    if key == "pei" and pei_texture:
        return {"type": "principled",
                "base_color": {"type": "bitmap", "filename": pei_texture,
                               "to_uv": _uv_scale(250.0)},
                "roughness": 0.75, "specular": 0.3}
    if key in MATERIALS:
        p = dict(MATERIALS[key])
    else:
        p = {"base_color": tuple(float(x) for x in rgb), "roughness": 0.7, "specular": 0.3}
    out = {"type": "principled"}
    for k, v in p.items():
        out[k] = {"type": "rgb", "value": list(v)} if isinstance(v, tuple) else v
    if key not in MATERIALS:
        return {"type": "twosided", "material": out}
    return out


def _uv_scale(s: float):
    import mitsuba as mi

    return mi.ScalarTransform4f().scale([s, s, 1.0])


def pei_texture(path: str | pathlib.Path, seed: int = 15) -> str:
    """Grey noise bitmap that reads as the textured PEI sheet (render choice)."""
    import cv2

    path = pathlib.Path(path)
    if not path.exists():
        rng = np.random.default_rng(seed)
        n = rng.normal(0.0, 1.0, (PEI_TEXTURE_PX, PEI_TEXTURE_PX))
        n = cv2.GaussianBlur(n, (0, 0), 1.2)
        n = (n - n.mean()) / (n.std() + 1e-9)
        img = np.clip(62 + 9 * n, 0, 255).astype(np.uint8)   # dark grey, sRGB
        path.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(path), img)
    return str(path)


def scene_dict(items: list[Item], cam: Camera, width: int, height: int, spp: int, *,
               ground: str | None = "floor", ground_z: float | None = None, pei: str | None = None,
               scale: float = 1.0, tmpdir: str | None = None, max_depth: int = 8,
               env: float = 0.45, light: float = 1.0) -> dict:
    """Mitsuba scene dict. `scale` is the subject size in m (sets the area light);
    `ground` replaces a drawn `floor` item when `ground_z` is given."""
    import mitsuba as mi

    sc: dict = {"type": "scene", "integrator": {"type": "path", "max_depth": max_depth}}
    sc["sensor"] = {
        "type": "perspective", "fov": cam.fov_deg, "fov_axis": "x",
        "to_world": mi.ScalarTransform4f().look_at(origin=list(cam.origin), target=list(cam.target), up=[0, 0, 1]),
        "film": {"type": "hdrfilm", "width": width, "height": height, "rfilter": {"type": "gaussian"},
                 "pixel_format": "rgb"},
        "sampler": {"type": "independent", "sample_count": spp},
    }
    sc["env"] = {"type": "constant", "radiance": {"type": "rgb", "value": [env, env, env * 1.03]}}
    # soft key light: a rectangle 2.5 x the subject size, 3 x the size above the target, towards the camera
    tgt = np.array(cam.target)
    dirc = np.array(cam.origin) - tgt
    dirc[2] = 0
    dirc = dirc / (np.linalg.norm(dirc) + 1e-9)
    side = np.cross([0, 0, 1], dirc)
    lp = tgt + 3 * scale * (0.6 * dirc + 0.5 * side + np.array([0, 0, 1.0]))
    a = 1.25 * scale
    sc["key"] = {"type": "rectangle",
                 "to_world": mi.ScalarTransform4f().look_at(origin=lp.tolist(), target=tgt.tolist(), up=[0, 0, 1])
                 @ mi.ScalarTransform4f().scale([a, a, 1.0]),
                 "emitter": {"type": "area", "radiance": {"type": "rgb", "value": [6.0 * light] * 3}},
                 "flip_normals": False}
    if ground is not None and ground_z is not None:
        g = 50 * scale
        sc["ground"] = {"type": "rectangle", "to_world": _T(_Tr(tgt[0], tgt[1], ground_z) @ _S(g, g, 1)),
                        "bsdf": bsdf(ground, (0.4, 0.4, 0.4), pei)}
    for k, it in enumerate(items):
        if ground_z is not None and it.material == "floor":
            continue
        b = bsdf(it.material, it.rgb)
        M = it.M
        s = it.size
        key = f"s{k:04d}"
        if it.kind == "mesh":
            sc[key] = {"type": "ply", "filename": it.mesh, "to_world": _T(M), "bsdf": b}
        elif it.kind == "box":
            sc[key] = {"type": "cube", "to_world": _T(M @ _S(*s[:3])), "bsdf": b}
        elif it.kind == "sphere":
            sc[key] = {"type": "sphere", "to_world": _T(M @ _S(s[0], s[0], s[0])), "bsdf": b}
        elif it.kind == "ellipsoid":
            sc[key] = {"type": "sphere", "to_world": _T(M @ _S(*s[:3])), "bsdf": b}
        elif it.kind in ("cylinder", "capsule"):
            r, h = s[0], s[1]
            sc[key] = {"type": "cylinder", "to_world": _T(M @ _Tr(0, 0, -h) @ _S(r, r, 2 * h)), "bsdf": b}
            if it.kind == "cylinder":
                sc[key + "a"] = {"type": "disk", "to_world": _T(M @ _Tr(0, 0, h) @ _S(r, r, 1)), "bsdf": b}
                sc[key + "b"] = {"type": "disk", "to_world": _T(M @ _Tr(0, 0, -h) @ RX_PI @ _S(r, r, 1)), "bsdf": b}
            else:
                for sfx, z in (("a", h), ("b", -h)):
                    sc[key + sfx] = {"type": "sphere", "to_world": _T(M @ _Tr(0, 0, z) @ _S(r, r, r)), "bsdf": b}
        elif it.kind == "plane":
            sc[key] = {"type": "rectangle", "to_world": _T(M @ _S(s[0], s[1], 1)), "bsdf": b}
        elif it.kind == "trimesh":
            from .geoms import smooth_mesh

            p = pathlib.Path(tmpdir or ".") / f"{os.getpid()}_{key}.ply"
            V, F, N = smooth_mesh(it.verts, it.faces, angle=1.2)
            write_ply(p, V, F, N)
            sc[key] = {"type": "ply", "filename": str(p), "bsdf": b}
    return sc


def render_png(scene: dict, out: str | pathlib.Path) -> float:
    """Render one scene dict to an 8-bit sRGB PNG; returns the wall seconds."""
    import mitsuba as mi

    t0 = time.perf_counter()
    img = mi.render(mi.load_dict(scene))
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    mi.util.write_bitmap(str(out), img, write_async=False)
    return time.perf_counter() - t0


# ------------------------------------------------------------------ process pool

_WORKER: dict = {}


def _init(threads: int) -> None:
    v = _variant()
    import drjit as dr

    dr.set_thread_count(threads)
    _WORKER["variant"] = v


def _job(args) -> tuple[int, float]:
    idx, items, kw, out = args
    sc = scene_dict(items, **kw)
    return idx, render_png(sc, out)


def render_frames(frames: list[list[Item]], out_dir: str | pathlib.Path, *, processes: int = 8,
                  threads: int = 8, log=print, **kw) -> list[float]:
    """Render every frame to `out_dir/frame_00000.png`; returns seconds per frame (wall time of
    each render inside its process). `kw` goes to `scene_dict`."""
    import multiprocessing as mp

    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    kw = {**kw, "tmpdir": str(out_dir)}
    jobs = [(i, fr, kw, out_dir / f"frame_{i:05d}.png") for i, fr in enumerate(frames)]
    times = [0.0] * len(frames)
    ctx = mp.get_context("spawn")
    with ctx.Pool(processes=processes, initializer=_init, initargs=(threads,)) as pool:
        for n, (i, s) in enumerate(pool.imap_unordered(_job, jobs), 1):
            times[i] = s
            if n % max(1, len(jobs) // 10) == 0 or n == len(jobs):
                log(f"  {n}/{len(jobs)} frames, last {s:.1f} s")
    for p in out_dir.glob("*_s*.ply"):
        p.unlink()
    return times


def render_single(items: list[Item], out: str | pathlib.Path, threads: int = 64, **kw) -> tuple[float, str]:
    """One render in this process with `threads` Dr.Jit threads; returns (seconds, variant)."""
    v = _variant()
    import drjit as dr

    dr.set_thread_count(threads)
    sc = scene_dict(items, tmpdir=str(pathlib.Path(out).parent), **kw)
    return render_png(sc, out), v


def encode_mp4(frame_dir: str | pathlib.Path, out: str | pathlib.Path, fps: int,
               ffmpeg: str = "/usr/bin/ffmpeg") -> None:
    import subprocess

    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", str(fps),
                    "-i", str(pathlib.Path(frame_dir) / "frame_%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", str(out)], check=True)
