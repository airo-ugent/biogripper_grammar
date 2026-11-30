"""`biogripper render still|sim`: ray-traced stills and simulation videos (Mitsuba 3, CPU only).

    biogripper render still <compile.json> --out still.png [--spp 128 --width 1280 --height 960]
    biogripper render sim <design.json> --out curl.mp4 [--scene none|ur5e] [--task curl|grasp]
        [--fps 24 --seconds 6 --spp 32 --width 1280 --height 720] [--mesh-dir <compile folder>]
        [--finger 0] [--grip 0.5] [--processes 8 --threads 8]
    biogripper render protocol <design.json> --pair S1 --trial 0 --out x.mp4 [--scene ur5e|none]
        [--fps 24 --speed 1 --spp 32 --width 1280 --height 720] [--mesh-dir <compile folder>]
        [--recording rec.npz] [--record-every 10] [--processes 4 --threads 8]

Restricted designs (any brick with `restricted: true`, anything under `assets/restricted/`)
are refused: nothing restricted is rendered. A JSON sidecar next to every output records the
design, the script, the render settings and the timings.
"""

from __future__ import annotations

import json
import pathlib
import shutil
import time

import typer

app = typer.Typer(no_args_is_help=True, help="ray-traced stills and simulation videos (CPU)")
MAX_CORES = 64


def _refuse_restricted_path(p: pathlib.Path | None) -> None:
    if p is None:
        return
    parts = p.resolve().parts
    if "assets" in parts and "restricted" in parts:
        typer.echo(f"{p}: restricted content, no render", err=True)
        raise typer.Exit(2)


@app.command("still")
def still_cmd(
    compile_json: pathlib.Path,
    out: pathlib.Path = typer.Option(..., "--out", help="PNG to write"),
    design: pathlib.Path = typer.Option(None, "--design", help="design.json (default: next to the compile folder)"),
    width: int = typer.Option(1280, "--width"),
    height: int = typer.Option(960, "--height"),
    spp: int = typer.Option(128, "--spp", help="samples per pixel"),
    threads: int = typer.Option(MAX_CORES, "--threads", help="Dr.Jit threads (CPU cores)"),
    azimuth: float = typer.Option(-50.0, "--azimuth"),
    elevation: float = typer.Option(22.0, "--elevation"),
):
    """Ray-traced still of a compiled design on a textured PEI plate."""
    from . import mitsuba_render as MR
    from .geoms import MeshCache
    from .still import RestrictedContent, still_items

    _refuse_restricted_path(compile_json)
    work = out.parent / f".{out.stem}_work"
    cache = MeshCache(work / "meshes")
    try:
        items, info = still_items(compile_json, cache, design)
    except RestrictedContent as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    import numpy as np

    pts = np.vstack([it.pts for it in items])
    cam = MR.fit_camera(pts, azimuth_deg=azimuth, elevation_deg=elevation, aspect=width / height, margin=1.12)
    size = float(np.ptp(pts, 0).max())
    pei = MR.pei_texture(work / "pei.png")
    secs, variant = MR.render_single(items, out, threads=min(threads, MAX_CORES), cam=cam, width=width,
                                     height=height, spp=spp, ground="pei", ground_z=0.0, pei=pei, scale=size,
                                     env=0.5, light=1.2)
    meta = {**info, "out": str(out), "renderer": f"Mitsuba 3 {variant}, path tracer", "spp": spp,
            "width": width, "height": height, "threads": threads, "render_s": round(secs, 1)}
    out.with_suffix(".json").write_text(json.dumps(meta, indent=1))
    shutil.rmtree(work, ignore_errors=True)
    typer.echo(f"{out}: {secs:.1f} s, {variant}, {spp} spp, posed {len(info['posed_parts'])} parts, "
               f"loose {info['loose_parts']}")


@app.command("sim")
def sim_cmd(
    design: pathlib.Path,
    out: pathlib.Path = typer.Option(..., "--out", help="MP4 to write"),
    scene: str = typer.Option("none", "--scene", help="none | ur5e"),
    task: str = typer.Option("curl", "--task", help="curl | grasp"),
    fps: int = typer.Option(24, "--fps"),
    seconds: float = typer.Option(6.0, "--seconds"),
    spp: int = typer.Option(32, "--spp"),
    width: int = typer.Option(1280, "--width"),
    height: int = typer.Option(720, "--height"),
    mesh_dir: pathlib.Path = typer.Option(None, "--mesh-dir", help="compile folder with the STL parts"),
    finger: list[int] = typer.Option(None, "--finger", help="keep only these fingers (repeatable)"),
    grip: float = typer.Option(None, "--grip", help="grip level g in [0, 1] (curl default 1, grasp default g*)"),
    press_mm: float = typer.Option(None, "--press-mm", help="grasp: lowest finger point this far below the "
                                   "sponge top, no contact guard (default: the protocol's placement)"),
    frame: str = typer.Option("gripper", "--frame", help="camera framing: gripper | scene"),
    processes: int = typer.Option(8, "--processes"),
    threads: int = typer.Option(8, "--threads", help="Dr.Jit threads per process"),
    keep_frames: bool = typer.Option(True, "--keep-frames/--no-keep-frames"),
):
    """MuJoCo rollout (curl or grasp) rendered frame by frame with Mitsuba and encoded to MP4."""
    import numpy as np

    from biogripper.compiler.mjcf.build_mjcf import meshes_from_dir
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.compiler.mjcf.cli import restricted_bricks
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    from . import mitsuba_render as MR
    from . import rollout
    from .geoms import (
        MeshCache,
        gripper_materials,
        materials_from_compile,
        subject_points,
    )

    if scene not in ("none", "ur5e"):
        raise typer.BadParameter("--scene must be none or ur5e")
    if task not in ("curl", "grasp"):
        raise typer.BadParameter("--task must be curl or grasp")
    if processes * threads > MAX_CORES:
        raise typer.BadParameter(f"--processes x --threads must stay at or below {MAX_CORES}")
    _refuse_restricted_path(design)
    _refuse_restricted_path(mesh_dir)
    reg = load_registry()
    d = Design.model_validate_json(design.read_text())
    if restricted_bricks(d, reg):
        typer.echo(f"restricted bricks {restricted_bricks(d, reg)}: no render", err=True)
        raise typer.Exit(2)
    source_id = d.design_id
    keep = sorted(set(finger)) if finger else list(range(len(d.fingers)))
    dm = rollout.select_fingers(d, keep) if keep != list(range(len(d.fingers))) else d
    materials = gripper_materials(dm, reg)
    meshes = None
    if mesh_dir is not None:
        cj = json.loads((mesh_dir / "compile.json").read_text())
        if cj.get("restricted"):
            typer.echo("restricted compile output: no render", err=True)
            raise typer.Exit(2)
        if cj["design_id"] != source_id:
            typer.echo(f"warning: mesh dir design {cj['design_id']} != design {source_id}", err=True)
        raw = meshes_from_dir(mesh_dir)
        mats = materials_from_compile(mesh_dir / "compile.json")
        remap = {old: new for new, old in enumerate(keep)}
        meshes = {}
        for name, path in raw.items():
            new = name
            if name.startswith("f") and "_" in name and name[1:name.index("_")].isdigit():
                i = int(name[1:name.index("_")])
                if i not in remap:
                    continue
                new = f"f{remap[i]}{name[name.index('_'):]}"
            meshes[new] = path
            if name in mats:
                materials[new] = mats[name]
    work = out.parent / f"{out.stem}_frames"
    if work.exists():
        shutil.rmtree(work)
    cache = MeshCache(work / "meshes")
    cal = CalibParams.load()
    subject = ("mount",) if frame == "gripper" else ("mount", "ur5e/base", "platform")
    t0 = time.perf_counter()
    if task == "curl":
        frames, meta = rollout.curl(dm, reg, cal, arm=scene, meshes=meshes, materials=materials, cache=cache,
                                    fps=fps, seconds=seconds, g_max=1.0 if grip is None else grip,
                                    subject=subject)
        view_axis, az, el = meta["hinge_axis_world"], -30.0, 10.0
    else:
        frames, meta = rollout.grasp(dm, reg, cal, arm=scene, meshes=meshes, materials=materials, cache=cache,
                                     fps=fps, seconds=seconds, g=grip, subject=subject,
                                     press_mm=press_mm)
        view_axis, az, el = None, -60.0, 25.0
    t_sim = time.perf_counter() - t0
    typer.echo(f"rollout: {len(frames)} frames, {t_sim:.1f} s wall")
    pts = subject_points(frames)
    cam = MR.fit_camera(pts, azimuth_deg=az, elevation_deg=el, aspect=width / height, view_axis=view_axis)
    size = float(np.ptp(pts, 0).max())
    # curl, no arm: a ground just under the platform top (the hand hangs 0.40 m above it);
    # otherwise the model's floor and table are drawn as they are
    ground_z = 0.749 if (scene == "none" and task == "curl") else None
    t1 = time.perf_counter()
    times = MR.render_frames(frames, work, processes=processes, threads=threads, log=typer.echo, cam=cam,
                             width=width, height=height, spp=spp, scale=size, ground="floor",
                             ground_z=ground_z)
    t_render = time.perf_counter() - t1
    MR.encode_mp4(work, out, fps)
    total = time.perf_counter() - t0
    side = {"out": str(out), "design_id": source_id, "fingers_rendered": keep,
            "model_design_id": dm.design_id, "scene": scene, "mesh_dir": str(mesh_dir) if mesh_dir else None,
            **meta, "fps": fps, "spp": spp, "width": width, "height": height, "processes": processes,
            "threads_per_process": threads, "renderer": "Mitsuba 3 path tracer (CPU)",
            "s_per_frame_mean": round(float(np.mean(times)), 2), "s_per_frame_max": round(float(np.max(times)), 2),
            "rollout_s": round(t_sim, 1), "render_wall_s": round(t_render, 1), "total_s": round(total, 1)}
    out.with_suffix(".json").write_text(json.dumps(side, indent=1, default=float))
    if not keep_frames:
        shutil.rmtree(work, ignore_errors=True)
    else:
        shutil.rmtree(work / "meshes", ignore_errors=True)
    typer.echo(f"{out}: {len(frames)} frames, {np.mean(times):.2f} s per frame in each process, "
               f"render {t_render:.0f} s, total {total:.0f} s")


def _meshes_and_materials(mesh_dir: pathlib.Path, design_id: str, materials: dict) -> dict[str, str]:
    from biogripper.compiler.mjcf.build_mjcf import meshes_from_dir

    from .geoms import materials_from_compile

    cj = json.loads((mesh_dir / "compile.json").read_text())
    if cj.get("restricted"):
        typer.echo("restricted compile output: no render", err=True)
        raise typer.Exit(2)
    if cj["design_id"] != design_id:
        typer.echo(f"mesh dir design {cj['design_id']} != design {design_id}", err=True)
        raise typer.Exit(2)
    materials.update(materials_from_compile(mesh_dir / "compile.json"))
    return meshes_from_dir(mesh_dir)


@app.command("protocol")
def protocol_cmd(
    design: pathlib.Path,
    pair: str = typer.Option("S1", "--pair", help="task-target pair (S1 to S4, I1 to I4, M1 to M4)"),
    trial: int = typer.Option(0, "--trial", help="approach pose index (0 to 4)"),
    out: pathlib.Path = typer.Option(..., "--out", help="MP4 to write"),
    scene: str = typer.Option("ur5e", "--scene", help="ur5e (arm drawn) | none (arm hidden; the run is on the UR5e)"),
    fps: int = typer.Option(24, "--fps"),
    speed: float = typer.Option(1.0, "--speed", help="simulated seconds per video second"),
    spp: int = typer.Option(32, "--spp"),
    width: int = typer.Option(1280, "--width"),
    height: int = typer.Option(720, "--height"),
    mesh_dir: pathlib.Path = typer.Option(None, "--mesh-dir", help="compile folder with the STL parts (visual only)"),
    recording: pathlib.Path = typer.Option(None, "--recording", help="existing rec .npz (default: run the trial)"),
    record_every: int = typer.Option(10, "--record-every", help="steps between state samples when running"),
    max_seconds: float = typer.Option(None, "--max-seconds", help="render only the first simulated seconds"),
    processes: int = typer.Option(4, "--processes"),
    threads: int = typer.Option(8, "--threads", help="Dr.Jit threads per process"),
    azimuth: float = typer.Option(-40.0, "--azimuth", help="camera azimuth from +x, deg"),
    elevation: float = typer.Option(28.0, "--elevation", help="camera elevation, deg"),
    keep_frames: bool = typer.Option(False, "--keep-frames/--no-keep-frames"),
    pad_fold: str = typer.Option(None, "--pad-fold", help="wipe pad size: four | eight | spike (default tasks.PAD_FOLD)"),
    pad_model: str = typer.Option(None, "--pad-model", help="wipe pad model: block | sheet (default tasks.PAD_MODEL)"),
):
    """One protocol trial (pick the pad up and wipe, brush pass, pick and place) rendered with Mitsuba.

    Without `--recording` the design is calibrated (g*) and the trial runs with a state recorder;
    the recording goes to `<out>.npz`, the trial result into the sidecar `<out>.json`, the first
    frame to `<out>_first.jpg`. Camera: a fixed three-quarter view of the task geometry."""
    import numpy as np
    from PIL import Image

    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.compiler.mjcf.cli import restricted_bricks
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.sim import protocol as P
    from biogripper.sim import tasks as T

    from . import mitsuba_render as MR
    from . import protocol_render as PR
    from .geoms import MeshCache, gripper_materials

    if scene not in ("none", "ur5e"):
        raise typer.BadParameter("--scene must be none or ur5e")
    if processes * threads > MAX_CORES:
        raise typer.BadParameter(f"--processes x --threads must stay at or below {MAX_CORES}")
    if speed <= 0:
        raise typer.BadParameter("--speed must be positive")
    for p in (design, mesh_dir, recording, out):
        _refuse_restricted_path(p)
    reg = load_registry()
    d = Design.model_validate_json(design.read_text())
    if restricted_bricks(d, reg):
        typer.echo(f"restricted bricks {restricted_bricks(d, reg)}: no render", err=True)
        raise typer.Exit(2)
    task = T.get_task(pair)          # an unknown pair fails here, before any work
    cal = CalibParams.load()
    t0 = time.perf_counter()
    if recording is not None:
        rec = P.load_recording(recording)
        m = rec["meta"]
        if (m["design_id"], m["pair"], m["trial"]) != (d.design_id, pair, trial):
            typer.echo(f"recording is {m['design_id']} {m['pair']} trial {m['trial']}, not "
                       f"{d.design_id} {pair} trial {trial}", err=True)
            raise typer.Exit(2)
        rec_path = recording
    else:
        rec_path = out.with_suffix(".npz")
        if pad_fold is not None and pad_fold not in T.PAD_FOLDS:
            raise typer.BadParameter(f"--pad-fold must be one of {sorted(T.PAD_FOLDS)}")
        if pad_model is not None and pad_model not in T.PAD_MODELS:
            raise typer.BadParameter(f"--pad-model must be one of {list(T.PAD_MODELS)}")
        rec = PR.record_trial(d, reg, cal, pair, trial, every=record_every, out=rec_path,
                              pad_fold=pad_fold, pad_model=pad_model)
    t_sim = time.perf_counter() - t0
    meta = rec["meta"]
    res = meta.get("result", {})
    typer.echo(f"trial: {len(rec['t'])} samples, {float(rec['t'][-1]):.2f} s simulated, {t_sim:.1f} s wall; "
               f"success {res.get('success')}, retained {res.get('retained')}, coverage {res.get('coverage')}, "
               f"peak {res.get('peak_force_n')}")
    materials = gripper_materials(d, reg)
    meshes = _meshes_and_materials(mesh_dir, d.design_id, materials) if mesh_dir is not None else None
    work = out.parent / f"{out.stem}_frames"
    if work.exists():
        shutil.rmtree(work)
    cache = MeshCache(work / "meshes")
    idx = PR.frame_samples(rec["t"], fps, speed, max_seconds)
    frames = PR.replay_frames(d, reg, cal, rec, idx, cache=cache, meshes=meshes, materials=materials,
                              hide_arm=scene == "none")
    pts = PR.camera_points(meta["pair"], meta["trial"], meta["platform_height_m"],
                           float(meta.get("d_max_m") or 0.15), meta=meta)
    cam = MR.fit_camera(pts, azimuth_deg=azimuth, elevation_deg=elevation, aspect=width / height, margin=1.12)
    size = float(np.ptp(pts, 0).max())
    t1 = time.perf_counter()
    times = MR.render_frames(frames, work, processes=processes, threads=threads, log=typer.echo, cam=cam,
                             width=width, height=height, spp=spp, scale=size, ground="floor", ground_z=None)
    t_render = time.perf_counter() - t1
    for k, i in enumerate(idx):
        PR.overlay(work / f"frame_{k:05d}.png", PR.overlay_lines(rec, int(i), speed))
    MR.encode_mp4(work, out, fps)
    first = out.with_name(f"{out.stem}_first.jpg")
    Image.open(work / "frame_00000.png").convert("RGB").save(first, quality=92)
    total = time.perf_counter() - t0
    side = {"out": str(out), "first_frame": str(first), "recording": str(rec_path),
            "recording_loaded": recording is not None,
            "design_id": d.design_id, "design_file": str(design), "pair": pair, "trial": trial,
            "arm": meta["arm"], "scene_drawn": scene, "mesh_dir": str(mesh_dir) if mesh_dir else None,
            "protocol_run": True, "protocol": meta.get("protocol"), "g_star": meta.get("g_star"),
            "pad_dims_m": meta.get("pad_dims_m"), "pad_model": meta.get("pad_model"),
            "force_at_g_star_n": meta.get("force_at_g_star_n"), "result": res,
            "outcome": PR.outcome(pair, res),
            "pad_held": res.get("retained") if task.primitive == "wipe" else None,
            "phases": list(dict.fromkeys(rec["phase"])), "sim_s": float(rec["t"][-1]),
            "frames": len(frames), "fps": fps, "speed": speed, "video_s": round(len(frames) / fps, 2),
            "spp": spp, "width": width, "height": height, "processes": processes,
            "threads_per_process": threads, "renderer": "Mitsuba 3 path tracer (CPU)",
            "camera": {"origin": cam.origin, "target": cam.target, "fov_deg": cam.fov_deg,
                       "azimuth_deg": azimuth, "elevation_deg": elevation},
            "s_per_frame_mean": round(float(np.mean(times)), 2), "trial_wall_s": round(t_sim, 1),
            "render_wall_s": round(t_render, 1), "total_s": round(total, 1)}
    out.with_suffix(".json").write_text(json.dumps(side, indent=1, default=float))
    if not keep_frames:
        shutil.rmtree(work, ignore_errors=True)
    else:
        shutil.rmtree(work / "meshes", ignore_errors=True)
    typer.echo(f"{out}: {len(frames)} frames, {np.mean(times):.2f} s per frame in each process, "
               f"render {t_render:.0f} s, total {total:.0f} s")
