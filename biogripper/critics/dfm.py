"""DfM critic (plan Task 15): mesh checks per part and a rule-based status; Qwen only phrases
the summary and never changes the status.

`dfm_raw` consumes Task 11's `CompileResult` and Task 13's `SliceResult`. Those classes are not
in main yet (2026-10-14), so this module codes against their documented field names through
the Protocols below and works with any object that has them.
"""
from __future__ import annotations

import json
from typing import Any, Protocol

import numpy as np
import trimesh

DEFAULT_MIN_WALL_MM = 0.8
DEFAULT_MAX_OVERHANG_DEG = 50.0
MAX_OVERHANG_FRACTION = 0.25
BED_TOL_MM = 0.05
MIN_LAYERS = 2

# Print orientation key -> the part-frame vector that points up on the bed. Every key a brick
# YAML (`printability.orientation`) or a template (`part_orientations`) declares must be here:
# `orient_up` raises on an unknown key, the DfM critic fails the part, the slicer wrapper
# refuses it and the validator rejects the design (decision
# docs/decisions/2026-10-14-print-orientation-keys.md, which also gives the choice per brick).
ORIENT_UP = {"flat": np.array([0, 0, 1.0]),
             # the joint's pin or bending axis (part-frame Y) up: segments, the `wrist`
             # vertebra segments on their side (bend axis Y, notch profiles in the bed plane),
             # the dxl_joint crank and link plates flat on the bed
             "pin_axis_vertical": np.array([0, 1.0, 0]),
             "hinge_in_plane": np.array([0, 0, 1.0]),
             # tip_nail_scoop: the wedge profile (XZ) on the bed, +Y up
             "edge_flat": np.array([0, 1.0, 0]),
             # passive wrist disks and waterbomb ring: the wrist axis (part-frame X) up, or
             # down for a hub-side disk whose boss is on its proximal face; also `wrist` and
             # `dxl_wrist` (+X along the flange normal, x = 0 on the mount face)
             "wrist_axis_vertical": np.array([1.0, 0, 0]),
             "wrist_axis_reversed": np.array([-1.0, 0, 0]),
             # mounts (mounts.py) and palm (hub.py): robot or mount side -Z on the bed
             "flange_down": np.array([0, 0, 1.0]),
             # iso50: gripper side (+Z) on the bed, the robot-side centring boss up; palm with
             # the actuator bay: finger side on the bed, the bay drum up
             "flange_up": np.array([0, 0, -1.0]),
             # base.py part frame: the proximal face (-X) on the bed (finger_root on the palm)
             "proximal_down": np.array([1.0, 0, 0]),
             # base.py part frame: the distal face (+X) on the bed (dxl_joint fork: the cross
             # plate on the bed, the fork plates standing on it)
             "distal_down": np.array([-1.0, 0, 0]),
             # tips (base.py frame, contact side +Z): contact face on the bed, or up
             "pad_down": np.array([0, 0, -1.0]),
             "bristles_up": np.array([0, 0, 1.0]),
             "spines_up": np.array([0, 0, 1.0]),
             # spool: horn axis Z, horn-side flange (-Z) on the bed
             "axis_vertical": np.array([0, 0, 1.0]),
             # rolling_contact (no template yet): bands in the XY plane, toolpaths along them
             "bands_flat": np.array([0, 0, 1.0])}


class UnknownOrientation(ValueError):
    """A print orientation key that `ORIENT_UP` does not define."""


def orient_up(orientation: str) -> np.ndarray:
    """The up vector of a print orientation key; raises `UnknownOrientation` for a key that is
    not in `ORIENT_UP` (never a silent fallback to `flat`)."""
    try:
        return ORIENT_UP[orientation]
    except (KeyError, TypeError):
        raise UnknownOrientation(f"unknown print orientation {orientation!r} "
                                 f"(known: {', '.join(sorted(ORIENT_UP))})") from None


class PartLike(Protocol):  # Task 11 PartRecord
    name: str
    stl: str
    material: str
    mass_g: float
    orientation: str


class CompileLike(Protocol):  # Task 11 CompileResult
    design_id: str
    parts: list


class SliceLike(Protocol):  # Task 13 SliceResult (time_s, grams, per_part optional here)
    status: str
    reason: str


def _get(obj: Any, key: str, default=None):
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def overhang_fraction(mesh: trimesh.Trimesh, up: np.ndarray, max_deg: float) -> float:
    """Area fraction of faces that point down more steeply than `max_deg` from vertical,
    excluding faces lying on the bed."""
    if mesh.area <= 0:
        return 1.0
    up = up / np.linalg.norm(up)
    down_facing = mesh.face_normals @ (-up) > np.cos(np.radians(90 - max_deg))
    h = mesh.vertices @ up
    on_bed = h[mesh.faces].max(axis=1) <= h.min() + BED_TOL_MM
    return float(mesh.area_faces[down_facing & ~on_bed].sum() / mesh.area)


def _ray_hits(origins: np.ndarray, dirs: np.ndarray, tri: np.ndarray, eps: float = 1e-9) -> np.ndarray:
    """Distance to the nearest triangle hit along each ray (inf when none); Moller-Trumbore in
    numpy, chunked over rays. Written here because trimesh's ray and proximity code needs rtree,
    which the environment does not have."""
    v0, e1, e2 = tri[:, 0], tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]
    out = np.full(len(origins), np.inf)
    chunk = max(1, 2_000_000 // max(1, len(tri)))
    for s in range(0, len(origins), chunk):
        o, d = origins[s:s + chunk, None, :], dirs[s:s + chunk, None, :]
        p = np.cross(d, e2[None])
        det = np.einsum("rtk,tk->rt", p, e1)
        ok = np.abs(det) > eps
        inv = np.where(ok, 1.0 / np.where(ok, det, 1.0), 0.0)
        tv = o - v0[None]
        u = np.einsum("rtk,rtk->rt", tv, p) * inv
        q = np.cross(tv, e1[None])
        v = np.einsum("rtk,rtk->rt", np.broadcast_to(d, q.shape), q) * inv
        t = np.einsum("rtk,tk->rt", q, e2) * inv
        hit = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-6)
        out[s:s + chunk] = np.where(hit, t, np.inf).min(axis=1)
    return out


def min_thickness(mesh: trimesh.Trimesh, samples: int = 400, seed: int = 0) -> float:
    """5th-percentile wall thickness: distance along the inward normal from sampled surface
    points to the next surface. Rays that escape (open meshes) are ignored."""
    pts, idx = trimesh.sample.sample_surface(mesh, samples, seed=seed)
    inward = -mesh.face_normals[idx]
    th = _ray_hits(pts + inward * 1e-4, inward, mesh.triangles)
    th = th[np.isfinite(th)]
    return float(np.percentile(th, 5)) if len(th) else 0.0


def _spec_for(part, reg):
    if not reg:
        return None
    brick = _get(part, "brick")
    if brick and hasattr(reg, "get") and reg.get(brick) is not None:
        return reg.get(brick)
    if "seg" in _get(part, "name", ""):
        for s in reg.values():
            if _get(s, "family") == "segment":
                return s
    return None


def limits(part, reg) -> tuple[float, float]:
    """(minimum wall in mm for the part's material, maximum overhang in degrees) from the
    brick registry's `printability`, else the defaults."""
    pr = _get(_spec_for(part, reg), "printability") or {}
    mw = _get(pr, "min_wall_mm", DEFAULT_MIN_WALL_MM)
    if isinstance(mw, dict):
        mw = mw.get(_get(part, "material"), DEFAULT_MIN_WALL_MM)
    return float(mw), float(_get(pr, "max_overhang_deg", DEFAULT_MAX_OVERHANG_DEG))


def fits_area(w: float, d: float, area: tuple[float, float], steps: int = 180) -> bool:
    """Whether a `w` x `d` footprint fits the `area` rectangle at some turn about Z. The slicer
    arranges a long part on the diagonal (a 355 mm strip slices on the 325 x 320 mm area)."""
    a, b = area
    for t in np.linspace(0.0, np.pi / 2, steps + 1):
        c, s = np.cos(t), np.sin(t)
        if w * c + d * s <= a + 1e-6 and w * s + d * c <= b + 1e-6:
            return True
    return False


def print_fit_problem(extents, area: tuple[float, float], z_max: float, layer_mm: float) -> str | None:
    """Why a part, with `extents` (x, y, z in mm) as oriented for printing, cannot be sliced on
    one nozzle's `area` up to `z_max`, or None. A part lower than `MIN_LAYERS` layers of
    `layer_mm` is refused too: the slicer leaves it an empty plate."""
    x, y, z = (float(v) for v in extents)
    if not fits_area(x, y, area) or z > z_max:
        return (f"{x:.1f} x {y:.1f} x {z:.1f} mm as oriented does not fit the "
                f"{area[0]:g} x {area[1]:g} x {z_max:g} mm nozzle area, not even on the diagonal")
    if z < MIN_LAYERS * layer_mm:
        return f"height {z:.2f} mm as oriented is under {MIN_LAYERS} layers of {layer_mm:g} mm"
    return None


def oriented_extents(mesh: trimesh.Trimesh, orientation: str) -> np.ndarray:
    up = orient_up(orientation)
    m = mesh.copy()
    m.apply_transform(trimesh.geometry.align_vectors(up, [0, 0, 1.0]))
    return m.extents


def _slice_part(slice_res, name: str) -> dict:
    for row in _get(slice_res, "per_part") or []:
        if _get(row, "part") == name or _get(row, "name") == name:
            out = {"slicer_time_s": _get(row, "time_s"), "slicer_grams": _get(row, "grams")}
            if _get(row, "status", "ok") != "ok":
                out.update(slicer_status=_get(row, "status"), slicer_reason=_get(row, "reason", ""))
            return out
    return {}


def _bed_limits(material: str, materials: str | None):
    """(area, z_max, layer_mm) for `material` from the material mapping, or None when the
    mapping cannot be read (the print-fit rule is then skipped)."""
    from biogripper.compiler.slice.slice_sh import DEFAULT_MATERIALS, bed_limits

    try:
        return bed_limits(material, materials or DEFAULT_MATERIALS)
    except (OSError, KeyError, TypeError, ValueError):
        return None


def dfm_raw(res: CompileLike, slice_res: SliceLike, reg, samples: int = 400,
            materials: str | None = None) -> dict:
    out = {"design_id": _get(res, "design_id"), "slicer": _get(slice_res, "status"),
           "slicer_reason": _get(slice_res, "reason", ""), "time_s": _get(slice_res, "time_s"),
           "grams": _get(slice_res, "grams"), "parts": []}
    for p in _get(res, "parts") or []:
        name, material = _get(p, "name"), _get(p, "material")
        min_wall, max_ov = limits(p, reg)
        row = {"part": name, "material": material, "min_wall_mm": min_wall, "max_overhang_deg": max_ov,
               "orientation": _get(p, "orientation", "flat"), "mass_g": round(float(_get(p, "mass_g", 0) or 0), 1)}
        try:
            up = orient_up(row["orientation"])
        except UnknownOrientation as e:  # a brick or template declares a key ORIENT_UP lacks
            row["orientation_error"] = str(e)
            row.update(_slice_part(slice_res, name))
            out["parts"].append(row)
            continue
        try:
            mesh = trimesh.load(_get(p, "stl"), force="mesh")
            row.update(watertight=bool(mesh.is_watertight),
                       min_thickness_mm=round(min_thickness(mesh, samples), 2),
                       overhang_fraction=round(overhang_fraction(mesh, up, max_ov), 3))
            lim = _bed_limits(material, materials)
            if lim is not None:
                row["print_fit"] = print_fit_problem(oriented_extents(mesh, row["orientation"]), *lim)
        except Exception as e:  # noqa: BLE001  unreadable mesh: status error, not a crash
            row["error"] = f"{e.__class__.__name__}: {str(e)[:200]}"
        row.update(_slice_part(slice_res, name))
        out["parts"].append(row)
    return out


def dfm_report(raw: dict, qwen=None) -> dict:
    reasons, errors = [], []
    for p in raw["parts"]:
        if "orientation_error" in p:
            reasons.append(f"{p['part']}: {p['orientation_error']}")
            continue
        if "error" in p:
            errors.append(f"{p['part']}: mesh could not be checked ({p['error']})")
            continue
        if not p["watertight"]:
            reasons.append(f"{p['part']}: mesh not watertight")
        if p["min_thickness_mm"] < p["min_wall_mm"]:
            reasons.append(f"{p['part']}: thickness {p['min_thickness_mm']} mm under {p['min_wall_mm']} mm "
                           f"for {p['material']}")
        if p.get("print_fit"):
            reasons.append(f"{p['part']}: {p['print_fit']}")
        if p["overhang_fraction"] > MAX_OVERHANG_FRACTION:
            reasons.append(f"{p['part']}: overhang fraction {p['overhang_fraction']} over {MAX_OVERHANG_FRACTION} "
                           f"at orientation {p.get('orientation', 'flat')}")
    if reasons:
        status = "fail"
    elif errors or not raw["parts"]:
        status = "error"
    elif raw["slicer"] != "ok":
        status = "warn"
    else:
        status = "pass"
    reasons += errors
    if not raw["parts"]:
        reasons.append("no parts to check")
    if raw["slicer"] != "ok":
        reasons.append(f"slicer {raw['slicer']}: {raw['slicer_reason']}")
    rep = {"design_id": raw.get("design_id"), "status": status, "reasons": reasons, "per_part": raw["parts"],
           "time_s": raw.get("time_s"), "grams": raw.get("grams")}
    if qwen is not None:
        from biogripper.agents.jobs import run_job_text

        ans = run_job_text("dfm-summary", json.dumps(rep), qwen, note=f"design_id={rep['design_id']}")
        if isinstance(ans, dict):
            rep["summary"] = ans["summary"]
        else:
            rep["summary"] = f"qwen error: {ans.kind}"
            rep["qwen_error"] = ans.kind
    return rep
