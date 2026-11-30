"""Slice a compiled design with the bambu-agent `slice.sh` for the H2D.

One `slice.sh` call per part gives the metrics (time, grams) that the DfM critic and the
readiness check read; one call per plate of each print group (a material and the parts' slicer
settings, `group_tag`) gives the file the orchestrator prints with
`bambu print` (docs/kit/printing.md). A plate is one combined STL of all parts of one
material, laid out in rows 5 mm apart; `slice.sh` then centres it (`--arrange 1`).

The material mapping (`hardware/print-profiles/materials.yaml`) gives `slice.sh` its
environment per material. Project overrides that the system profiles lack are applied through
a profile overlay: a temporary folder with an `AppRun` symlink to the real Bambu Studio and a
`resources/profiles/BBL/` tree of symlinks to the system profiles plus one derived filament
and one derived process profile per material. `slice.sh` reads profiles next to
`$BAMBU_STUDIO`, so pointing it at the overlay is enough; `slice.sh` itself is not changed.

Before slicing, each part is turned to the orientation of its `PartRecord.orientation`
(the up vectors of the DfM critic, `critics.dfm.orient_up`); a part whose key is unknown is
refused, never laid flat. `slice.sh` also passes `--orient 1`, so the slicer may
turn it further.

Parts the slicer cannot place are refused before it runs (`critics.dfm.print_fit_problem`):
larger than the nozzle area of their material even on the diagonal, or lower than two layers.
Every part gets a `per_part` row with `status` (`ok`, or `failed` with the `reason`, the
slicer's message for a slicer failure); a failed part does not stop the others and stays off
the plates, and the result's `status` is then `failed`. A part wider or deeper than the plate
row area gets a plate of its own.

Support grams: the slicer reports support filament weight only for a separate support
filament. Without it, the support is estimated as the overhang area (DfM critic, 50 degrees)
times a 1 mm shell at the material density, and `support_estimated` is set.
"""

from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from typing import Any

import numpy as np
import trimesh
import yaml

from biogripper.compiler.cad.base import DENSITY, SLICER_PARAMS, CompileResult
from biogripper.critics.dfm import UnknownOrientation, orient_up, print_fit_problem

DEFAULT_SLICE_SH = os.path.expanduser("~/tools/bambu-agent/scripts/slice.sh")
DEFAULT_STUDIO = os.path.expanduser("~/.local/share/bambu-agent/BambuStudio/AppRun")
DEFAULT_MATERIALS = "hardware/print-profiles/materials.yaml"
ENV_KEYS = ("PRINTER", "PROCESS", "FILAMENT", "EXTRUDER", "BED")
PLATE_GAP_MM = 5.0
PLATE_XY_MM = (300.0, 300.0)  # inside the right nozzle's 325 x 320 mm area, with margin
SUPPORT_SHELL_MM = 1.0
SUPPORT_OVERHANG_DEG = 50.0
TIMEOUT_S = 900
DEFAULT_NOZZLE_AREA = {"left": {"x": [0, 325], "y": [0, 320], "z_max": 320},
                       "right": {"x": [25, 350], "y": [0, 320], "z_max": 325}}


@dataclass
class SliceResult:
    status: str  # ok | unavailable | failed
    time_s: float = 0.0
    grams: float = 0.0
    support_g: float = 0.0
    per_part: list[dict] = field(default_factory=list)
    plates: dict[str, str] = field(default_factory=dict)
    reason: str = ""
    per_plate: list[dict] = field(default_factory=list)
    support_estimated: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def parse_slice_info(xml: str) -> tuple[float, float, float]:
    """(time s, grams, support grams) from `Metadata/slice_info.config` of a .gcode.3mf.

    Support grams are the `support_used_g` attributes if present, plus the `used_g` of every
    filament used for support only (a separate support filament)."""
    t = re.search(r'key="prediction" value="([\d.]+)"', xml)
    g = re.search(r'key="weight" value="([\d.]+)"', xml)
    sup = sum(float(x) for x in re.findall(r'support_used_g="([\d.]+)"', xml))
    for tag in re.findall(r"<filament\b[^>]*>", xml):
        if 'used_for_object="false"' in tag and 'used_for_support="true"' in tag:
            m = re.search(r'used_g="([\d.]+)"', tag)
            sup += float(m.group(1)) if m else 0.0
    return (float(t.group(1)) if t else 0.0, float(g.group(1)) if g else 0.0, sup)


def _support_used(xml: str) -> bool:
    return 'key="support_used" value="true"' in xml


def load_materials(path: str | os.PathLike = DEFAULT_MATERIALS) -> dict[str, dict]:
    data = yaml.safe_load(pathlib.Path(path).read_text())
    return {k: v for k, v in data.items() if isinstance(v, dict) and "FILAMENT" in v}


def layer_mm(m: dict) -> float:
    """Layer height of a material entry: the process override, else the `0.20mm` in the
    process name, else 0.2 mm."""
    ov = ((m.get("overrides") or {}).get("process") or {}).get("layer_height")
    if ov is not None:
        return float(ov)
    hit = re.match(r"\s*(\d+(?:\.\d+)?)mm", str(m.get("PROCESS", "")))
    return float(hit.group(1)) if hit else 0.2


def bed_limits(material: str, path: str | os.PathLike = DEFAULT_MATERIALS
               ) -> tuple[tuple[float, float], float, float]:
    """(x, y) area, z max and layer height in mm for `material` on its nozzle (EXTRUDER 1 =
    left, else right), from the `machine.nozzle_area_mm` of the material mapping."""
    data = yaml.safe_load(pathlib.Path(path).read_text())
    m = data[material]
    side = "left" if str(m.get("EXTRUDER", 2)) == "1" else "right"
    a = ((data.get("machine") or {}).get("nozzle_area_mm") or {}).get(side) or DEFAULT_NOZZLE_AREA[side]
    return ((float(a["x"][1]) - float(a["x"][0]), float(a["y"][1]) - float(a["y"][0])),
            float(a["z_max"]), layer_mm(m))


# --- profile overlay ---------------------------------------------------------------------

def _flatten(flatten_py: str, profiles: str, kind: str, name: str, work: str) -> dict:
    out = os.path.join(work, f"flat-{kind}.json")
    subprocess.run([sys.executable, "-I", flatten_py, profiles, kind, name, out],
                   check=True, capture_output=True, text=True, timeout=60)
    return json.loads(pathlib.Path(out).read_text())


def _broadcast(parent_value: Any, value: Any) -> Any:
    if isinstance(value, bool):
        raise TypeError("override values are strings as in the profiles ('1', not true)")
    if isinstance(parent_value, list):
        return [str(value)] * max(1, len(parent_value))
    return str(value)


def build_overlay(sh: str, studio: str, materials: dict[str, dict], work: str) -> dict[str, dict]:
    """Write the overlay under `work`; return per material the env changes for `slice.sh`
    (BAMBU_STUDIO, and FILAMENT and PROCESS for the derived profiles). Materials without
    `overrides` get no changes."""
    need = {k: m for k, m in materials.items() if m.get("overrides")}
    if not need:
        return {}
    profiles = os.path.join(os.path.dirname(studio), "resources", "profiles", "BBL")
    flatten_py = os.path.join(os.path.dirname(os.path.realpath(sh)), "flatten_profile.py")
    root = pathlib.Path(work) / "studio"
    bbl = root / "resources" / "profiles" / "BBL"
    for kind in ("machine", "process", "filament"):
        (bbl / kind).mkdir(parents=True, exist_ok=True)
        for f in os.listdir(os.path.join(profiles, kind)):
            (bbl / kind / f).symlink_to(os.path.join(profiles, kind, f))
    (root / "AppRun").symlink_to(os.path.realpath(studio))
    env: dict[str, dict] = {}
    for key, m in need.items():
        e = {"BAMBU_STUDIO": str(root / "AppRun")}
        for kind, base_key in (("filament", "FILAMENT"), ("process", "PROCESS")):
            ov = (m["overrides"] or {}).get(kind) or {}
            if not ov:
                continue
            parent = m.get(base_key) or ("0.20mm Standard @BBL H2D" if kind == "process" else "")
            flat = _flatten(flatten_py, profiles, kind, parent, work)
            name = f"{parent} biogripper {key}"
            derived = {"name": name, "inherits": parent, "from": "User", "instantiation": "true"}
            for k, v in ov.items():
                derived[k] = _broadcast(flat.get(k), v)
            (bbl / kind / f"{name}.json").write_text(json.dumps(derived, indent=1))
            e[base_key] = name
        env[key] = e
    return env


# --- geometry ----------------------------------------------------------------------------

def _orient_up(orientation: str) -> np.ndarray:
    """The DfM critic's up vector; an unknown key raises `UnknownOrientation`."""
    return orient_up(orientation)


def oriented_mesh(stl: str, orientation: str) -> trimesh.Trimesh:
    """The part turned so its print-up vector is +Z, resting on z = 0, centred in x and y."""
    mesh = trimesh.load(stl, force="mesh")
    mesh.apply_transform(trimesh.geometry.align_vectors(_orient_up(orientation), [0, 0, 1.0]))
    lo, hi = mesh.bounds
    mesh.apply_translation([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
    return mesh


def support_estimate_g(mesh: trimesh.Trimesh, material: str) -> float:
    from biogripper.critics.dfm import overhang_fraction

    area = overhang_fraction(mesh, np.array([0, 0, 1.0]), SUPPORT_OVERHANG_DEG) * mesh.area
    return float(area * SUPPORT_SHELL_MM * DENSITY.get(material, 1.24e-3))


def layout_plates(meshes: list[trimesh.Trimesh], xy=PLATE_XY_MM, gap=PLATE_GAP_MM
                  ) -> list[list[trimesh.Trimesh]]:
    """Shelf packing in rows; a new plate when the rows exceed the plate depth. A part wider or
    deeper than `xy` gets a plate of its own, where the slicer may arrange it on the diagonal
    (packed with others, the combined object fits nowhere and the slicer answers code -50).
    Returns the placed copies per plate."""
    big = [i for i, m in enumerate(meshes) if m.extents[0] > xy[0] or m.extents[1] > xy[1]]
    alone = []
    for i in big:
        m = meshes[i].copy()
        lo = m.bounds[0]
        m.apply_translation([-lo[0], -lo[1], -lo[2]])
        alone.append([m])
    order = sorted((i for i in range(len(meshes)) if i not in big), key=lambda i: -meshes[i].extents[1])
    plates: list[list[trimesh.Trimesh]] = [[]]
    x = y = row_d = 0.0
    for i in order:
        m = meshes[i].copy()
        w, d = m.extents[0], m.extents[1]
        if x > 0 and x + w > xy[0]:
            x, y, row_d = 0.0, y + row_d + gap, 0.0
        if y > 0 and y + d > xy[1]:
            plates.append([])
            x = y = row_d = 0.0
        lo = m.bounds[0]
        m.apply_translation([x - lo[0], y - lo[1], -lo[2]])
        plates[-1].append(m)
        x += w + gap
        row_d = max(row_d, d)
    return [p for p in plates if p] + alone


# --- slicing -----------------------------------------------------------------------------

def _run(sh: str, stl: str, out: str, env_extra: dict) -> tuple[bool, str]:
    env = {**os.environ, **{k: str(v) for k, v in env_extra.items() if k.isupper()}}
    try:
        r = subprocess.run([sh, stl, out], check=False, capture_output=True, text=True, timeout=TIMEOUT_S,
                           env=env)
    except subprocess.TimeoutExpired:
        return False, f"timeout after {TIMEOUT_S} s"
    return r.returncode == 0 and pathlib.Path(out).exists(), (r.stdout + r.stderr)[-400:]


def _read_info(target: str) -> str:
    with zipfile.ZipFile(target) as z:
        return z.read("Metadata/slice_info.config").decode()


def _stl_path(stl: str, base: pathlib.Path | None) -> str:
    p = pathlib.Path(stl)
    if not p.exists() and not p.is_absolute() and base is not None and (base / p.name).exists():
        return str(base / p.name)
    return str(p)


def _env_for(material: str, mats: dict, overlay: dict) -> dict:
    m = mats[material]
    return {**{k: m[k] for k in ENV_KEYS if k in m}, **overlay.get(material, {})}


def group_tag(material: str, slicer: dict | None) -> str:
    """Print-group name of a part: its material, plus its per-part slicer settings
    (`PartRecord.slicer`) as short labels, e.g. `tpu95a` or `tpu95a-infill30`."""
    if not slicer:
        return material
    short = {key: label for key, label, _ in SLICER_PARAMS.values()}
    bits = [f"{short.get(k, k)}{re.sub(r'[^0-9A-Za-z.]', '', str(v))}"
            for k, v in sorted(slicer.items())]
    return "-".join([material, *bits])


def print_groups(parts, mats: dict[str, dict]) -> dict[str, dict]:
    """Group tag -> material entry, the part's slicer settings merged over the material's
    `overrides.process`. Parts without settings keep their material's entry unchanged.

    Why groups and not per-object settings on one plate: `slice.sh` takes one model and loads
    one process profile. A 3MF carrying a per-object `sparse_infill_density` in
    `Metadata/model_settings.config` was tried on 2026-10-20 (Bambu Studio 02.08.02.61): as a
    plain 3MF the setting was ignored (two 20 mm cubes, one at 80 %, 7.17 g both ways); marked
    as a Bambu Studio project the CLI crashed (segfault). So each (material, settings) group gets
    its own derived process profile and its own plates."""
    out: dict[str, dict] = {}
    for p in parts:
        tag = group_tag(p.material, p.slicer)
        if tag in out:
            continue
        m = mats[p.material]
        if p.slicer:
            ov = dict(m.get("overrides") or {})
            ov["process"] = {**(ov.get("process") or {}), **p.slicer}
            m = {**m, "overrides": ov}
        out[tag] = m
    return out


def slice_parts(res: CompileResult, materials: str = DEFAULT_MATERIALS, plates: bool = True,
                base: str | os.PathLike | None = None, jobs: int | None = None) -> SliceResult:
    """Slice every part (metrics) and, with `plates`, one plate per print group (for printing).

    A print group is a material and the part's slicer settings (`group_tag`): a part with
    `PartRecord.slicer` (e.g. `infill_pct` 30 -> `sparse_infill_density` 30 %) is sliced with
    its material's process profile plus those settings, alone and on its group's plate.

    Outputs: `<folder>/slice/<part>.stl` and `.gcode.3mf`, `<folder>/plate-<group>.gcode.3mf`
    (`-2`, `-3` when one group needs more plates), where `<folder>` is the compile folder
    (`base`, else the folder of the first part's STL)."""
    sh = os.environ.get("BIOGRIPPER_SLICE_SH", DEFAULT_SLICE_SH)
    if os.environ.get("BIOGRIPPER_NO_SLICER") == "1" or not pathlib.Path(sh).exists():
        return SliceResult("unavailable", reason=f"slice.sh not found at {sh} "
                           "(install ~/tools/bambu-agent with --slicer)")
    studio = os.environ.get("BAMBU_STUDIO", DEFAULT_STUDIO)
    if not os.access(studio, os.X_OK):
        return SliceResult("unavailable", reason=f"Bambu Studio not found at {studio} "
                           "(set BAMBU_STUDIO; slice.sh needs it)")
    if not res.parts:
        return SliceResult("failed", reason="no parts to slice")
    mats = load_materials(materials)
    unknown = sorted({p.material for p in res.parts} - set(mats))
    if unknown:
        return SliceResult("failed", reason=f"materials not in {materials}: {', '.join(unknown)}")
    base_p = pathlib.Path(base) if base else None
    folder = base_p or pathlib.Path(_stl_path(res.parts[0].stl, None)).parent
    sdir = folder / "slice"
    sdir.mkdir(parents=True, exist_ok=True)
    out = SliceResult("ok")
    work = tempfile.mkdtemp(prefix="biogripper-slice-")
    try:
        groups = print_groups(res.parts, mats)
        overlay = build_overlay(sh, studio, groups, work)
        meshes: dict[str, trimesh.Trimesh] = {}
        refused: dict[str, str] = {}
        for p in res.parts:
            try:
                meshes[p.name] = oriented_mesh(_stl_path(p.stl, base_p), p.orientation)
            except UnknownOrientation as e:  # refused like an oversize part, never laid flat
                refused[p.name] = f"not sliced: {e}"
                continue
            meshes[p.name].export(sdir / f"{p.name}.stl")
            problem = print_fit_problem(meshes[p.name].extents, *bed_limits(p.material, materials))
            if problem:
                refused[p.name] = f"not sliced: {problem}"

        def one(p):
            target = str(sdir / f"{p.name}.gcode.3mf")
            if p.name in refused:
                return p, target, False, refused[p.name]
            ok, log = _run(sh, str(sdir / f"{p.name}.stl"), target,
                           _env_for(group_tag(p.material, p.slicer), groups, overlay))
            return p, target, ok, log

        n = jobs or int(os.environ.get("BIOGRIPPER_SLICE_JOBS", "4"))
        with ThreadPoolExecutor(max_workers=max(1, n)) as ex:
            results = list(ex.map(one, res.parts))
        sliced: set[str] = set()
        for p, target, ok, log in results:
            if not ok:
                msg = log.strip().splitlines()[-1] if log.strip() else "slicer failed without output"
                if p.name not in refused:
                    msg = next((ln for ln in log.splitlines() if ln.startswith("slice:")), msg).strip()
                out.status = "failed"
                out.reason += f"{p.name}: {msg}\n"
                out.per_part.append({"part": p.name, "material": p.material, "status": "failed",
                                     "reason": msg})
                continue
            sliced.add(p.name)
            xml = _read_info(target)
            t, g, sup = parse_slice_info(xml)
            row = {"part": p.name, "material": p.material, "status": "ok", "time_s": t, "grams": g,
                   "support_g": round(sup, 2), "support_estimated": False,
                   "support_used": _support_used(xml), "gcode_3mf": target}
            if p.slicer:
                row["slicer"] = dict(p.slicer)
            if sup == 0.0:
                row["support_g"] = round(support_estimate_g(meshes[p.name], p.material), 2)
                row["support_estimated"] = True
                out.support_estimated = True
            out.time_s += t
            out.grams += g
            out.support_g += row["support_g"]
            out.per_part.append(row)
        if plates:
            for gtag in sorted(groups):
                members = [p for p in res.parts
                           if group_tag(p.material, p.slicer) == gtag and p.name in sliced]
                if not members:
                    continue
                material, settings = members[0].material, dict(members[0].slicer)
                group = [meshes[p.name] for p in members]
                for i, placed in enumerate(layout_plates(group), start=1):
                    tag = gtag if i == 1 else f"{gtag}-{i}"
                    stl = sdir / f"plate-{tag}.stl"
                    trimesh.util.concatenate(placed).export(stl)
                    target = str(folder / f"plate-{tag}.gcode.3mf")
                    ok, log = _run(sh, str(stl), target, _env_for(gtag, groups, overlay))
                    if not ok:
                        out.status = "failed"
                        out.reason += f"plate {tag}: {log.strip()}\n"
                        continue
                    xml = _read_info(target)
                    t, g, sup = parse_slice_info(xml)
                    est = sup == 0.0
                    if est:
                        sup = sum(support_estimate_g(m, material) for m in placed)
                    out.plates[tag] = target
                    out.per_plate.append({"plate": tag, "material": material, "file": target,
                                          "time_s": t, "grams": g, "support_g": round(sup, 2),
                                          "support_estimated": est,
                                          "support_used": _support_used(xml),
                                          "parts": len(placed),
                                          **({"slicer": settings} if settings else {})})
    finally:
        shutil.rmtree(work, ignore_errors=True)
    out.time_s, out.grams, out.support_g = (round(out.time_s, 1), round(out.grams, 2),
                                            round(out.support_g, 2))
    out.reason = out.reason.strip()
    return out
