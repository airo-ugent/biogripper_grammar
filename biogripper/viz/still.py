"""Still of a compiled design: its STL parts, posed by the MuJoCo model at rest.

`compile.json` carries no assembly transforms (each STL sits in its own part frame of
`compiler/cad/base.py`), so the parts that the MJCF builder hangs on a body (`mount`, `hub`,
`w_seg0`, `f<i>_root`, `f<i>_seg<j>`, `f<i>_tip`) take that body's pose in the model at
qpos0 (straight fingers), built standing up (mount on the plate, fingers pointing +z) and
shifted so the lowest point touches the plate. The builder places these meshes for display
only (centred on the body's primitive geom, `build_mjcf._Builder.visual`). Parts without a body
(return strip, spool, ratchet strips) are laid flat on the plate beside the assembly, each with
its smallest extent vertical, in a row: a layout choice, not an assembly pose.
"""

from __future__ import annotations

import json
import pathlib
import re

import mujoco
import numpy as np

from .geoms import Item, MeshCache, body_name_of_part, extract, smooth_mesh, write_ply

LOOSE_GAP_M = 0.012


class RestrictedContent(RuntimeError):
    pass


def check_unrestricted(compile_json: pathlib.Path, data: dict) -> None:
    parts = pathlib.Path(compile_json).resolve().parts
    if data.get("restricted") or any(p.get("restricted") for p in data["parts"]) or (
            "restricted" in parts and "assets" in parts):
        raise RestrictedContent(f"{compile_json}: restricted design, no render (CLAUDE.md)")


def load_design_for(compile_json: pathlib.Path, design_json: pathlib.Path | None):
    from biogripper.grammar.schema import Design

    data = json.loads(compile_json.read_text())
    cand = [design_json] if design_json else [compile_json.parent.parent / "design.json",
                                               compile_json.parent / "design.json"]
    for p in cand:
        if p is not None and p.exists():
            d = Design.model_validate_json(p.read_text())
            if d.design_id == data["design_id"]:
                return d, p
    raise FileNotFoundError(f"no design.json with design_id {data['design_id']} next to {compile_json}; "
                            "pass --design")


def still_items(compile_json: str | pathlib.Path, cache: MeshCache, design_json=None) -> tuple[list[Item], dict]:
    from biogripper.compiler.mjcf.build_mjcf import build_mjcf
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry

    from .rollout import select_fingers

    compile_json = pathlib.Path(compile_json)
    data = json.loads(compile_json.read_text())
    check_unrestricted(compile_json, data)
    d, dpath = load_design_for(compile_json, pathlib.Path(design_json) if design_json else None)
    reg = load_registry()
    folder = compile_json.parent
    parts = {p["name"]: p for p in data["parts"]}
    present = sorted({int(m.group(1)) for n in parts if (m := re.match(r"f(\d+)_", n))})
    keep = present if present else list(range(len(d.fingers)))
    d_sub = select_fingers(d, keep) if keep != list(range(len(d.fingers))) else d
    remap = {old: new for new, old in enumerate(keep)}

    def body_of(part: str) -> str:
        b = body_name_of_part(part)
        m = re.match(r"f(\d+)_(.*)", b)
        return f"f{remap[int(m.group(1))]}_{m.group(2)}" if m and int(m.group(1)) in remap else b

    def stl_path(p: dict) -> pathlib.Path:
        s = pathlib.Path(p["stl"])
        return s if s.is_absolute() and s.exists() else folder / s.name

    meshes = {body_of(n): str(stl_path(p)) for n, p in parts.items()}
    materials = {body_of(n): str(p["material"]) for n, p in parts.items()}
    xml = build_mjcf(d_sub, reg, CalibParams.load(), meshes=meshes, mount_pos=(0.0, 0.0, 0.0),
                     mount_quat=(1.0, 0.0, 0.0, 0.0))
    m = mujoco.MjModel.from_xml_string(xml)
    dd = mujoco.MjData(m)
    mujoco.mj_forward(m, dd)
    items = [it for it in extract(m, dd, cache, materials) if it.kind == "mesh" and it.name.endswith("_vis")]
    placed = {it.name[: -len("_vis")] for it in items}
    for it in items:
        it.subject = True
    zmin = min(float(it.pts[:, 2].min()) for it in items) if items else 0.0
    xmax = max(float(it.pts[:, 0].max()) for it in items) if items else 0.0
    for it in items:
        it.M = it.M.copy()
        it.M[2, 3] -= zmin
        it.pts = it.pts - np.array([0, 0, zmin])
    # loose parts: laid flat in a row along y beside the assembly
    import trimesh

    loose = [n for n in parts if body_of(n) not in placed]
    x0 = xmax + LOOSE_GAP_M
    y = None
    row: list[Item] = []
    for n in loose:
        tm = trimesh.load_mesh(stl_path(parts[n]))
        V = np.asarray(tm.vertices) * 1e-3
        ext = np.ptp(V, 0)
        order = np.argsort(ext)[::-1]           # longest -> x, middle -> y, smallest -> z
        Rm = np.zeros((3, 3))
        for k, ax in enumerate(order):
            Rm[k, ax] = 1.0
        if np.linalg.det(Rm) < 0:
            Rm[1] *= -1
        V = (V - V.mean(0)) @ Rm.T
        lo, hi = V.min(0), V.max(0)
        if y is None:
            y = float(-0.5 * (hi[1] - lo[1]))
        T = np.eye(4)
        T[:3, 3] = (x0 - lo[0], y - lo[1], -lo[2])
        V2, F2, N = smooth_mesh(V, np.asarray(tm.faces))
        p = cache.folder / f"loose_{n}.ply"
        write_ply(p, V2, F2, N)
        it = Item(kind="mesh", material=str(parts[n]["material"]), rgb=(0.5, 0.5, 0.5), M=T, mesh=str(p),
                  name=n, subject=True, pts=V2 @ T[:3, :3].T + T[:3, 3])
        row.append(it)
        y += float(hi[1] - lo[1]) + LOOSE_GAP_M
    info = {"design_id": data["design_id"], "design_json": str(dpath), "fingers_rendered": keep,
            "posed_parts": sorted(placed), "loose_parts": loose}
    return items + row, info
