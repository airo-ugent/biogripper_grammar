"""Brick benches (plan Task 14b, decision D5): one MuJoCo scene per family group, the two
behaviour descriptors and the family fitness of one brick parameter vector.

`bench(family, params, cal) -> BenchResult(fitness, d1, d2, metrics, valid, reason)`.

Constraints first (an invalid brick is not simulated): `check_params`, the validator on the
bench design filtered to the brick under test (printability contract, build volume and the
template's own `brick_geometry` check; composition-level checks such as finger length or the
opening do not apply to a bench), and a quick DfM proxy on the CAD part(s). Then the scene:

- Segments (`vertebra`, `fin_ray`, `flexure`, `log_spiral`,
  `jamming_string`, `dxl_joint`): six segments of the family on a finger root welded to the
  world, built by `build_mjcf` from a minimal one-finger design (no arm, no platform). d1 is
  the tip bending stiffness at rest in the ventral direction (N/mm; the linear compliance
  J K^-1 J^T at q = 0 from the joint stiffnesses and, for servo joints, the position gain);
  d2 the curl at 60 % of the actuator limit (sum of the joint angles, degrees, free space).
  Joint stiffness: the family's geometry law (params.yaml `joint_stiffness_law`); vertebra
  joints are pins, so the vertebra bench carries the default return strip (no rest curl).
  Fitness 0.5 normalised enclosing force on a fixed 30 mm cylinder + 0.3 conformity
  (fraction of the six segments touching it) + 0.2 (1 - normalised print cost).
  Version 9 (docs/decisions/2026-11-06-bench-v9-option-b.md, 2026-11-09-bench-v9-segments.md):
  the bench options come from `groups.segments` (`cone`, `average_steps`, `replicates`,
  `qpos0_jitter`, `replicate_seed`); each evaluation is the mean of `replicates` runs (free
  curl and grasp), each from the hinge and slide reference positions `qpos0` + N(0,
  `qpos0_jitter`) drawn from a generator seeded by `replicate_seed` and the CRC32 of the family
  and the canonical parameter JSON (`replicate_rng`), so the same candidate gives the same
  score bit for bit; d1 is taken at the unjittered rest state, d2 and the fitness are the
  replicate means, their sd are metrics (`fitness_sd`, `curl_sd_deg`). Absent keys (one run,
  no jitter, the compiled cone) reproduce version 8.
- Tips (`pad_*`, `tip_bistable`): the pad pressed on a plane at 5 N and dragged 50 mm. The
  contact face is a set of rigid sphere cells on a 2 mm grid laid out from the template
  geometry (`_pad_cells`): `build_mjcf`'s tip is one box (four contact points at most), which
  has no patch, so this scene is written here (`tip_model`). d1 the contact patch area
  (mm^2, 2 mm grid cells carrying more than 0.01 N, on the plane), d2 the lateral-to-normal
  force ratio on a textured plane (1 mm ridges on a 4 mm grid; the plane ratio is a metric).
  Fitness 0.7 fraction of the patch cells above 0.5 x the mean cell force + 0.3 (1 -
  normalised print cost). `tip_nail_scoop` adds the scoop run (`scoop_model`): its tip as
  `build_mjcf` builds it, in the coupon's pinch pose, pushed into the leading flap of the M1
  cloth and lifted; fitness 0.35 cells + 0.35 lift fraction + 0.3 (1 - cost).
- Wrists (`wrist`, `dxl_wrist`, and the passive `wrist_cross_flexure`, `wrist_waterbomb`
  in `_bench_passive_wrist`): `build_mjcf` of the wrist on a mount with the tool axis
  horizontal, a 300 g payload and a 5 N load at the TCP. d1 the lateral compliance at the TCP
  (mm/N, linear at q = 0), d2 the bend reached at full actuator effort against the load
  (degrees, 0 when the wrist sags). Fitness 0.7 load margin + 0.3 (1 - normalised print
  cost); margin = min(1, available / needed moment): needed the largest joint torque that
  holds the loaded wrist straight, available the servo's stall torque (dxl_wrist) or the
  drive's tendon pull limit times the template's tendon moment arm (wrist; the drive is the
  wrist's own `servo` on its drum, `WristCAD.drive`, since 2026-10-21). A passive wrist
  (no `w_act_*` or `w_dxl` actuator) reports as d2 the bend under the load, and its margin is
  the spring moment at the hard stop over the holding torque. Its tilt stiffness is the
  family's geometry law (params.yaml `joint_stiffness_law`: the cross-axis pivot, the
  waterbomb ring; docs/decisions/2026-10-14-passive-wrist-stiffness-laws.md).
- Bricks of 2026-10-19 (bench.yaml version 4): `rolling_contact` on the segment bench (six
  modules, each two cam hinges coupled by an equality; `_coupling` reduces the tip compliance
  to the free coordinates); `pad_microspine` on the tips bench with one compliant cell per spine
  (`_spine_cells`) and the drags both ways (`tips.both_ways`), d2 the textured ratio
  proximal-first, the anisotropies as metrics (`anisotropy_spines` with the pad welded to the
  slide); `wrist_buckle_ring` on the wrist bench with its two-branch tilt hinge, the margin
  from the spring moment at the stop (`passive_moment`) and the measured moment-angle curve and
  knee (`wrists.tilt_curve`, `tilt_curve`, `knee_moment`).
- Bricks of 2026-10-20 (bench.yaml version 5, docs/decisions/2026-10-20-tread-core-benches.md):
  `pad_tread` on 1 mm land and groove cells from the template's `on_land` (`_tread_cells`), the
  patch weighted by land fraction, friction times the pattern's multiplier, and the ridge pair
  (`tips.tread`: ridges across and along the stroke, `_ridges(mode=...)`); `pad_core` with each
  cell on a normal slide carrying its share of the profile's stiffness (`core_stiffness`,
  `core_columns`).
- Batch-4 follow-ups (2026-10-21, added under bench.yaml version 5; decisions
  docs/decisions/2026-10-21-pad-miura-bench.md, -bistable-frame-bench.md, -bristle-rake-bench.md):
  `pad_miura` as a flat box face (`tips.miura.model: box`; `panels` puts the cells on hinged
  panel rows, `_miura_cells`, `_miura_rows_xml`) with the media runs of `sim/bench_media.py`
  (pick and wipe hold) as metrics (in the fitness with `tips.options.media_fitness`, off;
  `fitness_weights`), its cost from `_standin_pieces` until the template exists;
  `tip_bistable` `frame` (`bistable_frame`, `bistable_snap`: framed end blocks at the frame
  material's friction and a hard rest stop; the snap and cycle evidence as metrics);
  `pad_bristle` `rake_deg` (`_bristle_rake_cells`: the rake pair, metrics only). Absent
  parameters leave every earlier result unchanged.
- Multi-part templates (`part_materials`: tip_nail_scoop, the passive wrists) are costed and
  DfM-checked per printed piece in its own material and orientation (`_pieces`).
- Body masses (bench.yaml `body_mass`, docs/research/2026-10-20-mjcf-masses.md): `box` (the
  default when the key is absent) leaves the brick's bodies on `build_mjcf`'s box estimate;
  `compiled` gives them the mass of the brick's own CAD pieces at these parameters
  (`bench_masses`: the solids the quick DfM and the cost already build, cached, through the mass
  model), as the compiler would: the segment bodies on the segments bench, the tip body of the
  tips bench (the pad's slide body) and the pad and nail of the scoop scene. The other bench
  bodies (finger root, the tips bench's vertebrae, wrists) keep the estimate.

Every number of the benches lives in `experiments/bricks/bench.yaml`; joint stiffness,
damping, friction and densities come from `CalibParams` (params.yaml), never from here.
"""

from __future__ import annotations

import functools
import itertools
import json
import math
import pathlib
import re
import tempfile
import time
import zlib
from dataclasses import asdict, dataclass, field

import mujoco
import numpy as np
import yaml

from biogripper.compiler.mjcf.build_mjcf import (
    HUB_THICKNESS_M,
    TIMESTEP,
    body_masses,
    build_mjcf,
)
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import (
    BrickSpec,
    check_params,
    load_registry,
    with_defaults,
)
from biogripper.grammar.effective import fill_fraction, segment_context
from biogripper.grammar.schema import Brick, Design, Finger, Provenance, Tendon
from biogripper.grammar.validate import validate

BENCH_YAML = pathlib.Path("experiments/bricks/bench.yaml")
TIP_W_KEY, TIP_H_KEY = "width_mm", "height_mm"
WRIST_DEFAULT_MATERIAL = "petg"
_WARNINGS = [n for n in mujoco.mjtWarning.__members__ if n != "mjNWARNING"]


@dataclass
class BenchResult:
    fitness: float
    d1: float
    d2: float
    metrics: dict = field(default_factory=dict)
    valid: bool = True
    reason: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


def invalid(reason: str, **metrics) -> BenchResult:
    return BenchResult(0.0, float("nan"), float("nan"), dict(metrics), False, reason)


# ------------------------------------------------------------------ configuration


@functools.lru_cache(maxsize=4)
def _load_cfg(path: str) -> dict:
    return yaml.safe_load(pathlib.Path(path).read_text())


def load_bench_config(path: str | pathlib.Path = BENCH_YAML) -> dict:
    return _load_cfg(str(path))


def group_of(family: str, cfg: dict | None = None) -> str:
    cfg = cfg or load_bench_config()
    for g, gc in cfg["groups"].items():
        if family in gc["families"]:
            return g
    raise KeyError(f"{family}: no bench (locks, tendons, antagonists, hubs and mounts get no archive)")


def families(cfg: dict | None = None) -> list[str]:
    cfg = cfg or load_bench_config()
    return [f for gc in cfg["groups"].values() for f in gc["families"]]


def descriptor_bin(value: float, spec: dict, bins: int) -> int:
    """Bin index of a raw descriptor: equal bins over `range`, in log10 when `scale: log`;
    values outside the range land in the edge bins."""
    lo, hi = spec["range"]
    if spec.get("scale") == "log":
        v = math.log10(max(value, 1e-12))
        lo, hi = math.log10(lo), math.log10(hi)
    else:
        v = value
    k = math.floor((v - lo) / (hi - lo) * bins)
    return min(bins - 1, max(0, k))


# ------------------------------------------------------------------ bench designs


def _prov() -> Provenance:
    return Provenance(agent="map_elites", round=0)


def _bench_finger(segments: list[Brick], tip: Brick, tendon: bool, antagonist: Brick | None = None) -> Finger:
    tendons = []
    if tendon:
        tendons = [Tendon(actuator=Brick(type="spool"), anchor_segment=len(segments) - 1,
                          route=Brick(type="route"))]
    return Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"ratio": 1.0}),
                  segments=segments, tip=tip, tendons=tendons, antagonist=antagonist)


MIN_SEGMENT = Brick(type="vertebra", params={"pitch_mm": 3.0, "height_mm": 6.0, "width_mm": 6.0})
MIN_TIP = Brick(type="pad_plain", params={"length_mm": 8.0})


def bench_design(family: str, params: dict, cfg: dict | None = None) -> Design:
    """The minimal design that carries the brick on its bench."""
    cfg = cfg or load_bench_config()
    g = group_of(family, cfg)
    b = Brick(type=family, params=dict(params))
    if g == "segments":
        n = int(cfg["groups"]["segments"]["n_segments"])
        segs = [b.model_copy(deep=True) for _ in range(n)]
        ant = (cfg["groups"]["segments"].get("antagonist") or {}).get(family)
        ant_b = Brick(type=ant["type"], params=dict(ant.get("params", {}))) if ant else None
        f = _bench_finger(segs, Brick(type="pad_plain"), tendon=family != "dxl_joint", antagonist=ant_b)
        return Design(mount=Brick(type="iso50"), fingers=[f], provenance=_prov())
    if g == "tips":
        segs = [Brick(type="vertebra") for _ in range(3)]
        return Design(mount=Brick(type="iso50"), fingers=[_bench_finger(segs, b, tendon=True)],
                      provenance=_prov())
    f = _bench_finger([MIN_SEGMENT.model_copy(deep=True)], MIN_TIP.model_copy(deep=True), tendon=False)
    return Design(mount=Brick(type="iso50"), hub=Brick(type="palm"), wrist=b, fingers=[f], provenance=_prov())


def _where(group: str) -> tuple[str, ...]:
    return {"segments": ("finger 0 segment", "finger 0: segment"),
            "tips": ("finger 0 tip",),
            "wrists": ("wrist:", "wrist ")}[group]


def brick_errors(family: str, params: dict, reg: dict[str, BrickSpec], cfg: dict | None = None) -> list[str]:
    """`check_params`, then the validator on the bench design, kept to the brick under test.
    The status check is dropped: templates and pending drawings are benched too."""
    spec = reg[family]
    errs = check_params(Brick(type=family, params=dict(params)), spec)
    if errs:
        return errs
    cfg = cfg or load_bench_config()
    g = group_of(family, cfg)
    r = validate(bench_design(family, params, cfg), reg)
    prefixes = _where(g)
    out = [re.sub(r"segment \d+", "segment *", e) for e in r.errors
           if e.startswith(prefixes) and " has status " not in e]
    return sorted(set(out))


# ------------------------------------------------------------------ CAD: print cost and quick DfM


def bench_parts(family: str, params: dict, reg: dict[str, BrickSpec], cfg: dict | None = None) -> list[dict]:
    """Effective parameters of every printed part of the brick on its bench, as the compiler
    builds them (segments through `segment_context`: taper, channel, lock flags, spiral index)."""
    cfg = cfg or load_bench_config()
    g = group_of(family, cfg)
    if g == "segments":
        return segment_context(bench_design(family, params, cfg).fingers[0], reg)
    p = with_defaults(Brick(type=family, params=dict(params)), reg[family])
    if g == "tips":
        gc = cfg["groups"]["tips"]
        p.setdefault(TIP_W_KEY, float(gc["width_mm"]))
        p.setdefault(TIP_H_KEY, float(gc["height_mm"]))
        p.setdefault("channel_mm", 1.5)
    return [p]


def _fill(material: str, explicit: dict | None = None, volume_mm3: float | None = None,
          area_mm2: float | None = None) -> float:
    """Solid fraction the part prints at (`effective.fill_fraction`): the shell from the
    piece's surface area and the profile's walls, the core at the genome's explicit
    `infill_pct`, else the material profile's; not the YAML default."""
    return fill_fraction(material, explicit, volume_mm3=volume_mm3, area_mm2=area_mm2)


def _material(p: dict, family: str) -> str:
    return str(p.get("material", WRIST_DEFAULT_MATERIAL if family in ("wrist",) else "tpu95a"))


_CAD_CACHE: dict[tuple, dict] = {}


def _key(family: str, p: dict) -> tuple:
    return (family, tuple(sorted((k, repr(v)) for k, v in p.items())))


def _pieces(cad, family: str, p: dict, reg: dict[str, BrickSpec]) -> list[tuple[str, object, str, str]]:
    """(name, part, material, orientation) of the printed pieces of one bench brick. Templates
    with `part_materials` (tip_nail_scoop, the passive wrists) give each of their `parts` its
    own material and print orientation, as the compiler does (`assemble.py`); the others are
    one piece in the brick's material and orientation."""
    pr = reg[family].printability or {}
    orient = str(pr.get("orientation", "flat"))
    if hasattr(cad, "parts"):  # multi-part bricks: per-part material and orientation when given
        mats = cad.part_materials(dict(p)) if hasattr(cad, "part_materials") else {}
        ors = cad.part_orientations(dict(p)) if hasattr(cad, "part_orientations") else {}
        return [(n, pt, mats.get(n, _material(p, family)), ors.get(n, orient)) for n, pt in cad.parts(dict(p))]
    return [("", cad.build(dict(p)), _material(p, family), orient)]


def cad_part(family: str, p: dict, reg: dict[str, BrickSpec], samples: int = 100,
             dfm: bool = True) -> dict:
    """Volume (mm^3) per material, and with `dfm` the quick DfM numbers per piece, of one bench
    brick (cached). `volume_mm3` is the total; `volume_by_material` splits it."""
    key = _key(family, p) + (dfm,)
    if key in _CAD_CACHE:
        return _CAD_CACHE[key]
    from build123d import export_stl

    from biogripper.compiler.cad.base import load_cad

    out: dict = {}
    if not reg[family].cad and family in STANDIN_FAMILIES:
        # no template yet (a promotion stub): the stand-in volumes price the part; no DfM
        rows_va = _standin_pieces(family, p)
        vols: dict[str, float] = {}
        for _, mat, v, _ in rows_va:
            vols[mat] = vols.get(mat, 0.0) + v
        out = {"volume_mm3": sum(vols.values()), "volume_by_material": vols,
               "pieces_va": [(mat, v, a) for _, mat, v, a in rows_va], "piece_names": [n for n, _, _, _ in rows_va],
               "standin": STANDIN_FAMILIES[family]}
        if dfm:
            out["pieces"] = []
        _CAD_CACHE[key] = out
        return out
    try:
        pieces = _pieces(load_cad(reg[family]), family, p, reg)
        vols: dict[str, float] = {}
        for _, part, mat, _ in pieces:
            vols[mat] = vols.get(mat, 0.0) + float(part.volume)
        out["volume_mm3"] = sum(vols.values())
        out["volume_by_material"] = vols
        # (material, volume mm3, surface area mm2) per piece: the mass model's inputs
        out["pieces_va"] = [(mat, float(part.volume), float(part.area))
                            for _, part, mat, _ in pieces]
        out["piece_names"] = [name for name, _, _, _ in pieces]
        if dfm:
            import trimesh

            from biogripper.critics.dfm import (
                min_thickness,
                orient_up,
                overhang_fraction,
            )

            pr = reg[family].printability or {}
            rows = []
            for name, part, mat, orient in pieces:
                with tempfile.TemporaryDirectory() as td:
                    fn = str(pathlib.Path(td) / "part.stl")
                    export_stl(part, fn, tolerance=0.05, angular_tolerance=0.3)
                    mesh = trimesh.load(fn, force="mesh")
                up = orient_up(orient)  # strict: an unknown key raises
                rows.append({"piece": name, "material": mat,
                             "min_thickness_mm": round(min_thickness(mesh, samples), 3),
                             "overhang_fraction": round(overhang_fraction(mesh, up, float(pr.get("max_overhang_deg", 50))), 4),
                             "watertight": bool(mesh.is_watertight)})
            out["pieces"] = rows
            # one-piece bricks keep the flat keys of version 2 (evals.csv and elites.yaml readers)
            out["min_thickness_mm"] = min(r["min_thickness_mm"] for r in rows)
            out["overhang_fraction"] = max(r["overhang_fraction"] for r in rows)
            out["watertight"] = all(r["watertight"] for r in rows)
    except Exception as e:  # noqa: BLE001  a template that cannot build these parameters
        out["error"] = f"{type(e).__name__}: {str(e)[:160]}"
    _CAD_CACHE[key] = out
    return out


STANDIN_FAMILIES = {
    "pad_miura": "stand-in volumes, no template (cad: null): TPU body under the face, TPU hinge sheet, panels "
                 "with their relief (docs/decisions/2026-10-21-pad-miura-bench.md); no quick DfM",
}


def _standin_pieces(family: str, p: dict) -> list[tuple[str, str, float, float]]:
    """(piece, material, volume mm^3, area mm^2) of a brick that has no template yet. pad_miura:
    on the bench section L x W x H, the face (`miura.face_mm`: hinge sheet + panels + relief) on a
    TPU body that fills the rest of H (the pin2 block of PadPlainCAD, holes ignored); the hinge
    sheet L x W x hinge_t_mm in TPU; the panels (the rows of `miura.rows`) panel_t_mm thick plus
    the relief as triangular ridges (half the relief height over the panel area) in the panel
    material. The template replaces this as soon as the YAML names it."""
    from biogripper.compiler.mjcf import miura

    if family != "pad_miura":
        raise KeyError(family)
    L, W, H = float(p["length_mm"]), float(p[TIP_W_KEY]), float(p[TIP_H_KEY])
    ht, pt, rel = float(p.get("hinge_t_mm", 0.6)), float(p.get("panel_t_mm", 2.4)), float(p.get("relief_mm", 0.4))
    hb = max(H - miura.face_mm(p), 0.5)
    rs = miura.rows(p) or [(-L / 2, L / 2)]
    pl = sum(b - a for a, b in rs)

    def box(a, b, c):
        return a * b * c, 2 * (a * b + b * c + a * c)

    out = []
    for name, mat, (v, ar) in (("body", "tpu95a", box(L, W, hb)), ("hinge_sheet", "tpu95a", box(L, W, ht)),
                               ("panels", str(p.get("material", "pla")), box(pl, W, pt + rel / 2))):
        out.append((name, mat, v, ar))
    return out


def _min_wall(pr: dict, material: str) -> float:
    mw = pr.get("min_wall_mm", 0.8)
    if isinstance(mw, dict):
        mw = mw.get(material, 0.8)
    return float(mw)


def quick_dfm(family: str, parts: list[dict], reg: dict[str, BrickSpec], cfg: dict) -> tuple[list[str], dict]:
    """Quick DfM proxy (bench.yaml `dfm_quick`): reasons to reject and the per-part numbers.
    Each printed piece is held to its own material's minimum wall at its own orientation."""
    dq = cfg["dfm_quick"]
    pr = reg[family].printability or {}
    tol = float(dq.get("thickness_tol_mm", 0.0))
    reasons: list[str] = []
    rows = []
    seen = set()
    for p in parts:
        k = _key(family, p)
        if k in seen:
            continue
        seen.add(k)
        c = cad_part(family, p, reg, int(dq["samples"]))
        rows.append(c)
        if "error" in c:
            reasons.append(f"cad: {c['error']}")
            continue
        if family == "pad_miura" and "standin" in c:
            # the template's combination limit, ahead of it: fewer than two rows has no fold
            from biogripper.compiler.mjcf import miura

            if not miura.rows_ok(miura.rows(p)):
                reasons.append(f"rows: {len(miura.rows(p))} panel row(s) in length_mm {p.get('length_mm')}, "
                               "fewer than two has no fold")
        for r in c["pieces"]:
            mw = _min_wall(pr, r["material"])
            tag = f"{r['piece']} " if r["piece"] else ""
            if r["min_thickness_mm"] < mw - tol:
                reasons.append(f"dfm: {tag}thickness {r['min_thickness_mm']} mm under {mw} mm")
            if r["overhang_fraction"] > float(dq["max_overhang_fraction"]):
                reasons.append(f"dfm: {tag}overhang fraction {r['overhang_fraction']} over {dq['max_overhang_fraction']}")
    return sorted(set(reasons)), {"parts": rows}


def print_grams(family: str, parts: list[dict], reg: dict[str, BrickSpec], cal: CalibParams,
                explicit: dict | None = None) -> float:
    """Grams of the bench parts; `explicit` is the genome (the parameters a design would set),
    which decides the infill with each piece's material (`_fill`); each piece's shell comes
    from its own volume and surface area."""
    g = 0.0
    for p in parts:
        c = cad_part(family, p, reg, dfm=False)
        if "volume_mm3" not in c:
            return float("nan")
        for mat, v, a in c["pieces_va"]:
            g += v * cal.density(mat) * 1e-6 * _fill(mat, explicit, v, a)
    return g


def bench_masses(family: str, params: dict, reg: dict[str, BrickSpec], cal: CalibParams,
                 cfg: dict | None = None) -> dict[str, float]:
    """MJCF body masses (kg, `build_mjcf.body_masses`) of the brick under test from its CAD
    pieces at these parameters: segment j's pieces as `f0_seg{jj}[_<piece>]`, a tip's as
    `f0_tip[_<piece>]`, each piece volume x density x the fill it prints at (as `print_grams`
    and the compiler's part mass). Empty when bench.yaml `body_mass` is not `compiled`, for the
    wrists, or when the template cannot build the parameters."""
    cfg = cfg or load_bench_config()
    if cfg.get("body_mass", "box") != "compiled":
        return {}
    g = group_of(family, cfg)
    if g not in ("segments", "tips"):
        return {}
    parts = []
    for j, p in enumerate(bench_parts(family, params, reg, cfg)):
        c = cad_part(family, p, reg, dfm=False)
        if "pieces_va" not in c:
            return {}
        base = f"f0_seg{j:02d}" if g == "segments" else "f0_tip"
        for name, (mat, v, a) in zip(c["piece_names"], c["pieces_va"]):
            grams = v * cal.density(mat) * 1e-6 * _fill(mat, params, v, a)
            parts.append((f"{base}_{name}" if name else base, grams))
    return body_masses(parts)


_REF_CACHE: dict[tuple, float] = {}


def cost_ref_key(family: str, cal: CalibParams) -> tuple:
    """Cache key of the normaliser: the family and the densities it was computed with."""
    return (family, json.dumps(cal.data.get("material_density_kg_m3"), sort_keys=True, default=str))


def couple_params(family: str, params: dict) -> tuple[dict, bool]:
    """The per-brick genome's coupling: a combination of enum values that the brick's `check()`
    refuses is mapped to the one the grammar sampler draws instead, so every evaluation of the
    per-brick search is a design the library offers. Returns (params, whether it changed).

    tip_corner_scraper (2026-11-17, docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md):
    `form: tooth_prebent` with a material outside `tips.PREBEND_MATERIALS` (PETG) becomes
    `form: tooth`, the first step of `grammar/rules._couple_corner_scraper`. `bench()` itself
    stays strict (a PETG pre-bend passed to it directly is invalid)."""
    if family == "tip_corner_scraper" and params.get("form") == "tooth_prebent":
        from biogripper.compiler.cad.tips import PREBEND_MATERIALS

        if str(params.get("material", "tpu95a")) not in PREBEND_MATERIALS:
            return {**params, "form": "tooth"}, True
    return params, False


def cost_ref_g(family: str, reg: dict[str, BrickSpec], cal: CalibParams, cfg: dict | None = None) -> float:
    """Grams of the heaviest corner of the parameter box: continuous parameters at their
    maximum, infill 100 %, every enum combination tried; the per-family normaliser."""
    key = cost_ref_key(family, cal)
    if key in _REF_CACHE:
        return _REF_CACHE[key]
    cfg = cfg or load_bench_config()
    spec = reg[family]
    base = {k: (int(ps.max) if isinstance(ps.default, int) and not isinstance(ps.default, bool) else float(ps.max))
            for k, ps in spec.params.items() if ps.enum is None and ps.max is not None}
    if "infill_pct" in base:
        base["infill_pct"] = 100
    enums = {k: list(ps.enum) for k, ps in spec.params.items() if ps.enum is not None}
    best = 0.0
    for combo in itertools.product(*enums.values()):
        # an enum combination the brick refuses is weighed as the search evaluates it
        # (`couple_params`; 2026-11-17: tip_corner_scraper tooth_prebent in PETG weighs as tooth)
        p, _ = couple_params(family, {**base, **dict(zip(enums.keys(), combo))})
        parts = bench_parts(family, p, reg, cfg)
        for q in parts:   # at the heaviest corner the fill is solid
            q["infill_pct"] = 100
        g = print_grams(family, parts, reg, cal, {"infill_pct": 100})
        if np.isfinite(g):
            best = max(best, g)
    _REF_CACHE[key] = best or 1.0
    return _REF_CACHE[key]


# ------------------------------------------------------------------ MuJoCo helpers


def _warnings(d: mujoco.MjData) -> dict[str, int]:
    return {n: int(d.warning[i].number) for i, n in enumerate(_WARNINGS) if d.warning[i].number}


def _stable(d: mujoco.MjData) -> str:
    w = _warnings(d)
    if w:
        return f"unstable: warnings {w}"
    if not (np.isfinite(d.qpos).all() and np.isfinite(d.qvel).all()):
        return "unstable: non-finite state"
    return ""


def _id(m, kind, name: str) -> int:
    return mujoco.mj_name2id(m, kind, name)


def _inject(xml: str, body: str, inner: str) -> str:
    """Insert `inner` as a child of body `body` (right after its opening tag)."""
    pat = re.compile(rf'<body name="{re.escape(body)}"[^>]*>')
    mt = pat.search(xml)
    if mt is None:
        raise ValueError(f"body {body} not in the model")
    return xml[:mt.end()] + inner + xml[mt.end():]


def _contact_normal(m, d, i: int) -> float:
    f = np.zeros(6)
    mujoco.mj_contactForce(m, d, i, f)
    return float(f[0])


def _contact_world(m, d, i: int) -> np.ndarray:
    f = np.zeros(6)
    mujoco.mj_contactForce(m, d, i, f)
    frame = d.contact[i].frame.reshape(3, 3)
    return frame.T @ f[:3]


def _cost_term(family, parts, reg, cal, cfg, explicit: dict | None = None) -> tuple[float, float, float]:
    g = print_grams(family, parts, reg, cal, explicit)
    ref = cost_ref_g(family, reg, cal, cfg)
    return g, ref, float(min(1.0, max(0.0, g / ref)))


# ------------------------------------------------------------------ segments bench


def segment_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict) -> mujoco.MjModel:
    gc = cfg["groups"]["segments"]
    d = bench_design(family, params, cfg)
    kw = {"mount_pos": (0.0, 0.0, 0.5), "mount_quat": (0.0, 1.0, 0.0, 0.0)}
    xml = build_mjcf(d, reg, cal, **kw, part_masses=bench_masses(family, params, reg, cal, cfg) or None)
    m0 = mujoco.MjModel.from_xml_string(xml)
    h0 = float(m0.geom_size[_id(m0, mujoco.mjtObj.mjOBJ_GEOM, "f0_seg0_geom"), 0])     # H / 2
    base_h = 2 * float(m0.geom_size[_id(m0, mujoco.mjtObj.mjOBJ_GEOM, "f0_root_geom"), 2])
    R = float(gc["cylinder_d_mm"]) / 2000
    gap = float(gc["cylinder_gap_mm"]) / 1000
    # one finger: the root sits at the hub centre turned by yaw pi, so its ventral +x is hub -x
    pos = (-(h0 + R + gap), 0.0, HUB_THICKNESS_M + base_h + R + gap)
    cyl = (f'<body name="bench_cyl" pos="{pos[0]:.6f} {pos[1]:.6f} {pos[2]:.6f}">'
           f'<geom name="bench_cyl" type="cylinder" size="{R:.6f} 0.06" euler="1.5707963 0 0" '
           f'friction="0 0 0" rgba="0.3 0.8 0.3 1"/></body>')
    m = mujoco.MjModel.from_xml_string(_inject(xml, "hub", cyl))
    cone = gc.get("cone")   # version 9: elliptic; absent = the compiled default (pyramidal)
    if cone is not None:
        m.opt.cone = {"pyramidal": mujoco.mjtCone.mjCONE_PYRAMIDAL,
                      "elliptic": mujoco.mjtCone.mjCONE_ELLIPTIC}[str(cone)]
    return m


def replicate_rng(family: str, params: dict, gc: dict) -> np.random.Generator:
    """The replicate jitter generator of one evaluation: seeded by bench.yaml
    `replicate_seed` and the CRC32 of the family and the canonical parameter JSON, so a
    candidate's score does not depend on when or where it is evaluated."""
    key = json.dumps(params, sort_keys=True, default=str)
    return np.random.default_rng([int(gc.get("replicate_seed", 0)), zlib.crc32(family.encode()),
                                  zlib.crc32(key.encode())])


def _jitter_joints(m) -> list[int]:
    """qpos addresses of every hinge and slide joint (the noise-floor `qpos0` set)."""
    kinds = (int(mujoco.mjtJoint.mjJNT_HINGE), int(mujoco.mjtJoint.mjJNT_SLIDE))
    return [int(m.jnt_qposadr[j]) for j in range(m.njnt) if int(m.jnt_type[j]) in kinds]


def _finger_dofs(m) -> list[int]:
    out = []
    for j in range(m.njnt):
        n = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or ""
        if re.fullmatch(r"f0_j\d+(_c[12]?)?", n):   # rolling_contact: f0_j<j>_c1, _c2 (or _c)
            out.append(j)
    return out


def _coupling(m, joints: list[int]) -> np.ndarray:
    """Map T (len(joints) x free) from the free joint coordinates to all of `joints`: a joint
    equality q_a = c q_b (polycoef 0 c 0 0 0, the rolling_contact cams) makes q_a dependent."""
    dep: dict[int, tuple[int, float]] = {}
    for e in range(m.neq):
        if m.eq_type[e] != mujoco.mjtEq.mjEQ_JOINT or not m.eq_active0[e]:
            continue
        a, b = int(m.eq_obj1id[e]), int(m.eq_obj2id[e])
        if a in joints and b in joints:
            dep[a] = (b, float(m.eq_data[e, 1]))
    free = [j for j in joints if j not in dep]
    T = np.zeros((len(joints), len(free)))
    for r, j in enumerate(joints):
        if j in dep:
            b, c = dep[j]
            T[r, free.index(b)] = c
        else:
            T[r, free.index(j)] = 1.0
    return T


def _joint_stiffness(m, joints: list[int]) -> np.ndarray:
    """Spring stiffness of each joint plus the position gain of a servo actuator on it."""
    k = np.array([m.jnt_stiffness[j] for j in joints], float)
    for a in range(m.nu):
        if (m.actuator_trntype[a] == mujoco.mjtTrn.mjTRN_JOINT and m.actuator_trnid[a, 0] in joints
                and m.actuator_biastype[a] == mujoco.mjtBias.mjBIAS_AFFINE):
            k[joints.index(m.actuator_trnid[a, 0])] += float(m.actuator_gainprm[a, 0])
    return k


def tip_stiffness_n_per_mm(m, d, site: str, body_frame: str, axis: int = 0) -> float:
    """Ventral tip stiffness at rest: 1 / (n^T J K^-1 J^T n), `n` axis `axis` of `body_frame`."""
    joints = _finger_dofs(m)
    k = _joint_stiffness(m, joints)
    jacp = np.zeros((3, m.nv))
    mujoco.mj_jacSite(m, d, jacp, None, _id(m, mujoco.mjtObj.mjOBJ_SITE, site))
    n = d.xmat[_id(m, mujoco.mjtObj.mjOBJ_BODY, body_frame)].reshape(3, 3)[:, axis]
    cols = np.array([n @ jacp[:, m.jnt_dofadr[j]] for j in joints])
    T = _coupling(m, joints)
    g = T.T @ cols                                          # coupled joints move together
    Kz = T.T @ np.diag(np.maximum(k, 1e-12)) @ T
    c = float(g @ np.linalg.solve(Kz, g))                   # m/N
    return float("inf") if c <= 0 else 1.0 / c / 1000.0


def _ramp_targets(m, frac: float) -> tuple[list[int], np.ndarray]:
    """Actuators of the finger and their targets at `frac` of the limit: the spool's pull, or
    each servo's position range upper end."""
    acts, tgt = [], []
    for a in range(m.nu):
        n = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_ACTUATOR, a) or ""
        if n == "f0_act" or re.fullmatch(r"f0_dxl\d+", n):
            acts.append(a)
            tgt.append(frac * m.actuator_ctrlrange[a, 1])
    return acts, np.array(tgt)


def _run_ramp(m, d, acts, tgt, ramp: int, hold: int, on_step=None) -> None:
    mujoco.mj_resetData(m, d)
    total = ramp + hold
    for k in range(total):
        d.ctrl[acts] = tgt * min(1.0, (k + 1) / ramp)
        mujoco.mj_step(m, d)
        if on_step is not None:
            on_step(k, total)


def bench_segments(family, params, reg, cal, cfg) -> BenchResult:
    gc = cfg["groups"]["segments"]
    m = segment_model(family, params, reg, cal, cfg)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    k_tip = tip_stiffness_n_per_mm(m, d, "f0_tip", "f0_root")   # at the unjittered rest state
    joints = _finger_dofs(m)
    qadr = [m.jnt_qposadr[j] for j in joints]
    acts, tgt = _ramp_targets(m, float(gc["ctrl_fraction"]))
    ramp, hold = int(gc["ramp_steps"]), int(gc["hold_steps"])
    cyl = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "bench_cyl")
    ct, ca = int(m.geom_contype[cyl]), int(m.geom_conaffinity[cyl])
    n_seg = int(gc["n_segments"])
    seg_geoms = {_id(m, mujoco.mjtObj.mjOBJ_GEOM, f"f0_seg{j}{tag}_geom"): j
                 for j in range(n_seg) for tag in ("", "_dist")}   # rolling_contact: two blocks
    seg_geoms.pop(-1, None)
    tip_geom = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")
    finger_geoms = set(seg_geoms) | {tip_geom}
    navg = int(gc["average_steps"])
    thr = float(gc["contact_threshold_n"])
    sv = cal.servo(str(with_defaults(Brick(type="spool"), reg["spool"]).get("servo", "xl330_m288")))
    r_spool = float(with_defaults(Brick(type="spool"), reg["spool"]).get("spool_radius_mm", 10.0)) / 1000
    f_ref = float(gc["ctrl_fraction"]) * sv.stall_torque_nm / r_spool
    parts = bench_parts(family, params, reg, cfg)
    grams, ref, cost = _cost_term(family, parts, reg, cal, cfg, params)
    w = gc["fitness"]

    n_rep = int(gc.get("replicates", 1))
    sigma = float(gc.get("qpos0_jitter", 0.0))
    q0 = m.qpos0.copy()
    jadr = _jitter_joints(m)
    rng = replicate_rng(family, params, gc)

    def one_run(rep: int) -> dict | BenchResult:
        if sigma > 0:
            m.qpos0[:] = q0
            m.qpos0[jadr] += rng.normal(0.0, sigma, size=len(jadr))
        tag = f" (replicate {rep})" if n_rep > 1 else ""

        # free curl
        m.geom_contype[cyl] = m.geom_conaffinity[cyl] = 0
        _run_ramp(m, d, acts, tgt, ramp, hold)
        bad = _stable(d)
        if bad:
            return invalid(f"curl run{tag} {bad}", tip_stiffness_n_per_mm=k_tip)
        curl = float(np.degrees(np.sum(d.qpos[qadr])))

        # grasp of the fixed cylinder
        m.geom_contype[cyl], m.geom_conaffinity[cyl] = ct, ca
        forces: list[float] = []
        hits: list[float] = []

        def on_step(k, total):
            if k < total - navg:
                return
            tot = 0.0
            hit = np.zeros(n_seg)
            for i in range(d.ncon):
                c = d.contact[i]
                g = c.geom2 if c.geom1 == cyl else (c.geom1 if c.geom2 == cyl else -1)
                if g in finger_geoms:
                    fn = _contact_normal(m, d, i)
                    tot += fn
                    if g in seg_geoms and fn > thr:
                        hit[seg_geoms[g]] = 1.0
            forces.append(tot)
            hits.append(float(hit.mean()))

        _run_ramp(m, d, acts, tgt, ramp, hold, on_step)
        bad = _stable(d)
        if bad:
            return invalid(f"grasp run{tag} {bad}", tip_stiffness_n_per_mm=k_tip, curl_deg=curl)
        f_enc = float(np.mean(forces)) if forces else 0.0
        force_n = min(1.0, f_enc / f_ref)
        conformity = float(np.mean(hits)) if hits else 0.0
        fit = w["force"] * force_n + w["conformity"] * conformity + w["cost"] * (1 - cost)
        return {"fit": fit, "curl": curl, "f_enc": f_enc, "force_n": force_n, "conformity": conformity}

    runs = []
    try:
        for rep in range(n_rep):
            r = one_run(rep)
            if isinstance(r, BenchResult):
                return r
            runs.append(r)
    finally:
        m.qpos0[:] = q0

    def mean(k):
        return float(np.mean([r[k] for r in runs]))

    def sd(k):
        return float(np.std([r[k] for r in runs]))   # population sd over the replicates

    fit, curl, conformity = mean("fit"), mean("curl"), mean("conformity")
    metrics = {
        "tip_stiffness_n_per_mm": k_tip, "curl_deg": curl, "enclosing_force_n": mean("f_enc"),
        "force_ref_n": f_ref, "force_norm": mean("force_n"), "conformity": conformity,
        "segments_in_contact": round(conformity * n_seg, 2), "print_g": grams, "cost_ref_g": ref, "cost_norm": cost}
    if n_rep > 1:
        metrics.update({"replicates": n_rep, "fitness_sd": round(sd("fit"), 6), "curl_sd_deg": sd("curl"),
                        "enclosing_force_sd_n": sd("f_enc"), "conformity_sd": sd("conformity")})
    return BenchResult(round(fit, 6), k_tip, curl, metrics)


# ------------------------------------------------------------------ tips bench


def bistable_geometry(L: float) -> dict:
    """`TipBistableCAD.build` dimensions along the pad (mm; the template has no geometry query,
    `tests/sim/test_bench_bistable_locked.py` checks these against the built part): end blocks
    max(2 PIN_EDGE, 0.2 L), the arch over the span between them with a rise of 8 % of the span,
    the 1.5 mm crown pad min(span / 2, 10) long. The crown face stands pad + rise proud of the
    blocks at rest (`recess_mm`); when the arch inverts the crown moves 2 x rise
    (`inversion_mm`) and still stands pad - rise proud (`proud_after_mm`)."""
    from biogripper.compiler.cad.tips import PIN_EDGE

    block = max(2 * PIN_EDGE, 0.2 * L)
    span = L - 2 * block
    rise, pad_t = 0.08 * span, 1.5
    return {"block_mm": block, "span_mm": span, "rise_mm": rise, "pad_mm": pad_t,
            "crown_mm": min(0.5 * span, 10.0), "recess_mm": pad_t + rise, "inversion_mm": 2 * rise,
            "proud_after_mm": pad_t - rise}


BISTABLE_FRAMES = ("none", "pla", "petg")
# Cycles to failure of printed bistable switches (0.2 mm layers, 30 % infill), blk_filament_choice_for_printed_bistable
# (batch 4, rank 60; docs/decisions/2026-10-21-promotions-batch-04.md): PETG 210 to 321, PLA 5 to 21; a TPU switch did
# not snap. Framed TPU leaves (blk_print_biased_tpu_sinusoidal_bistable, rank 52, Weaver and Mailen 2025): snap 6 N,
# about 3 N back toward the printed-in state; no cycle count.
BISTABLE_CYCLES = {"petg": (210, 321), "pla": (5, 21)}
BISTABLE_FRAMED_TPU_SNAP_N = (3.0, 6.0)
BISTABLE_SNAP_BACK_RATIO = 0.5        # 3 N back over 6 N forward (rank 52)
TRIALS_PER_GRIPPER = 120              # one snap per trial at least (spec: 720 trials over six grippers)


def bistable_frame(p: dict) -> str:
    """`tip_bistable` `frame` (none | pla | petg; batch-4 merge variant). Absent: `none`, the
    unframed leaf of every result before 2026-10-21."""
    f = str(p.get("frame") or "none")
    if f not in BISTABLE_FRAMES:
        raise ValueError(f"tip_bistable frame={f!r}: one of {BISTABLE_FRAMES}")
    return f


def bistable_snap(p: dict) -> dict:
    """Whether the leaf snaps and what the batch-4 evidence says about it (metrics only; the
    bench's leaf gives way at `snap_n` either way). A TPU leaf without a rigid frame does not snap
    (rank 60); a framed TPU leaf snapped at 6 N and returned at about 3 N (rank 52); PETG and PLA
    leaves snap and fail after the rank-60 cycle counts, against TRIALS_PER_GRIPPER."""
    mat, frame = str(p.get("material", "tpu95a")), bistable_frame(p)
    snap_n = float(p.get("snap_n", 4.0))
    out = {"bistable_frame": frame, "bistable_snaps": not (mat == "tpu95a" and frame == "none"),
           "bistable_flag": "does not snap" if mat == "tpu95a" and frame == "none" else ""}
    cyc = BISTABLE_CYCLES.get(mat)
    out["bistable_cycles_lo"], out["bistable_cycles_hi"] = (cyc if cyc else (None, None))
    out["bistable_survives_trials"] = (cyc[0] >= TRIALS_PER_GRIPPER) if cyc else None
    if mat == "tpu95a" and frame != "none":
        lo, hi = BISTABLE_FRAMED_TPU_SNAP_N
        out["bistable_snap_in_source_range"] = bool(lo <= snap_n <= hi)
        out["bistable_snap_back_n"] = BISTABLE_SNAP_BACK_RATIO * snap_n
    return out


def _pad_cells(family: str, p: dict, gc: dict, cal: CalibParams | None = None) -> dict:
    """Contact cells of the pad face from the template geometry (compiler/cad/tips.py).

    Pad frame: x along the pad (+x distal), y across, contact face on z = 0 facing -z. Each
    cell: centre (x, y), radius, recess (mm: how far its highest point sits above the face
    plane, from the fillet, the scale ramps or the bistable frame) and whether it sits on the
    bistable leaf. Cells are rigid on the pad body: the pad is rigid (TPU at 5 N on a rigid
    plane compresses by micrometres) and the contact softness is MuJoCo's, equal for every
    cell. Returns {"cells": [...], "L", "W", "H", "leaf": {...} | None} in mm. `pad_core` cells
    carry `k_nmm`, their share of the core's normal stiffness (`core_stiffness`, E and the
    factor from `cal`); `pad_tread` cells sit on a finer grid (`_tread_cells`, `bed["cell"]`)."""
    from biogripper.compiler.cad.kit import PIN_R
    from biogripper.compiler.cad.tips import POCKET, POCKET_MIN_H, POCKET_MIN_W

    pin_edge = PIN_R + 1.2
    cell = float(gc["cell_mm"])
    L = float(p.get("length_mm", 18.0))
    W = float(p.get(TIP_W_KEY, gc["width_mm"]))
    H = float(p.get(TIP_H_KEY, gc["height_mm"]))
    if family == "pad_pocket":
        W, H = max(W, POCKET_MIN_W), max(H, POCKET_MIN_H)
    nx, ny = max(1, int(L // cell)), max(1, int(W // cell))
    xs = [-nx * cell / 2 + cell * (i + 0.5) for i in range(nx)]
    ys = [-ny * cell / 2 + cell * (j + 0.5) for j in range(ny)]
    r_cell = 0.45 * cell
    cells: list[dict] = []
    leaf = None

    if family == "pad_bristle":
        d_b = float(p.get("bristle_d_mm", 0.8))
        pitch = max(float(p.get("bristle_pitch_mm", 2.0)), d_b + 0.2)
        bh = float(p.get("bristle_h_mm", 5.0))
        bnx = max(1, int((L - 1.0 - d_b) // pitch) + 1)
        bny = max(1, int((W - 2.0 - d_b) // pitch) + 1)
        x0 = L / 2 - 0.5 - d_b / 2 - (bnx - 1) * pitch
        y0 = -(bny - 1) * pitch / 2
        for i in range(bnx):
            for j in range(bny):
                cells.append({"x": x0 + i * pitch, "y": y0 + j * pitch, "recess": 0.0, "leaf": False,
                              "r": d_b / 2})
        return {"cells": cells, "L": L, "W": W, "H": max(H - bh, 4.0) + bh, "leaf": None}

    if family == "tip_nail_scoop":
        # compiler/cad/nail_geometry.py: the TPU pad face over the pad length, its 45 deg nose
        # ramp down to the nail top, and the nail blade (protrusion_mm past the pad, nail_width_mm
        # wide) whose contact-side face sits pad_mm under the pad face. The one-way hinge is not
        # modelled here (the nail cells are rigid on the pad); the scoop run carries it.
        from biogripper.compiler.cad.nail_geometry import nail_scoop_geometry

        g = nail_scoop_geometry({**p, TIP_W_KEY: W, TIP_H_KEY: H})
        W = g["Wp"]
        ny = max(1, int(W // cell))
        ys = [-ny * cell / 2 + cell * (j + 0.5) for j in range(ny)]
        x_p, ramp, nail_rec = g["x_p"], g["ramp"], H / 2 - g["z_t"]
        for x in xs:
            x_hi = x - cell / 2   # the cell's highest point is its proximal edge
            for y in ys:
                if x_hi < x_p:
                    rec = max(0.0, x_hi - (x_p - ramp)) if ramp > 0 else 0.0
                elif abs(y) <= g["nail_w"] / 2:
                    rec = nail_rec
                else:
                    continue   # beside the blade: no material
                cells.append({"x": x, "y": y, "recess": min(rec, nail_rec), "leaf": False, "r": r_cell})
        return {"cells": cells, "L": L, "W": W, "H": H, "leaf": None, "nail": g}

    if family == "tip_corner_scraper":
        # compiler/cad/tips.py TipCornerScraperCAD: the profile's lower half seen from the plane;
        # the face is the pin block's flat (recess 0), then the shoulder and the flanks rise to the
        # edge (recess H/2 - h(s)); lip_width_mm across, not the bench width (bench.yaml version 7)
        from biogripper.compiler.cad.tips import TipCornerScraperCAD

        cad = TipCornerScraperCAD()
        g = cad.geometry(p)
        W = g["W"]
        ny = max(1, int(W // cell))
        ys = [-ny * cell / 2 + cell * (j + 0.5) for j in range(ny)]
        for x in xs:
            s = L / 2 - (x - cell / 2)   # the cell's lowest point is its proximal edge
            rec = max(0.0, H / 2 - cad._h(g, max(s, 0.0)))
            for y in ys:
                cells.append({"x": x, "y": y, "recess": rec, "leaf": False, "r": r_cell})
        return {"cells": cells, "L": L, "W": W, "H": H, "leaf": None}

    if family == "pad_microspine":
        return _spine_cells(p, xs, ys, r_cell, L, W, H)
    if family == "pad_tread":
        return _tread_cells(p, gc, L, W, H)
    if family == "pad_miura" and miura_model(gc) == "panels":
        return _miura_cells(p, xs, ys, r_cell, L, W, H)

    for x in xs:
        for y in ys:
            c = {"x": x, "y": y, "recess": 0.0, "leaf": False, "r": r_cell}
            if family == "pad_plain":
                r = max(0.0, min(0.3 * min(W, H), 0.4 * L, 3.0))
                x_f = L / 2 - r
                x_hi = x - cell / 2   # the cell's highest point is its proximal edge
                if r > 0.2 and x_hi > x_f:
                    c["recess"] = r - math.sqrt(max(0.0, r * r - (x_hi - x_f) ** 2))
            elif family == "pad_scales":
                pitch = float(p.get("scale_pitch_mm", 2.0))
                depth = min(0.4 * pitch, 0.25 * H)
                a0, a1 = -L / 2 + 2 * pin_edge, L / 2 - 1.0
                n = int((a1 - a0) // pitch)
                rec = [depth * (1 - ((sx - a0) % pitch) / pitch) if n >= 1 and a0 <= sx < a0 + n * pitch else 0.0
                       for sx in np.linspace(x - cell / 2, x + cell / 2, 21)]
                c["recess"] = float(min(rec))
            elif family == "pad_pocket":
                px, py = float(p.get("pocket_x_mm", POCKET[0])), float(p.get("pocket_y_mm", POCKET[1]))
                cx = L / 2 - 1.5 - px / 2
                if abs(x - cx) < px / 2 and abs(y) < py / 2:
                    continue   # open taxel pocket: no material at the face
            elif family == "tip_bistable":
                bg = bistable_geometry(L)
                if abs(x) <= bg["crown_mm"] / 2:
                    c["leaf"] = True
                elif abs(x) >= L / 2 - bg["block_mm"]:
                    c["recess"] = bg["recess_mm"]
                else:
                    continue   # the open span between the crown and the blocks
                # leaf travel (bench.yaml tips.options.bistable_leaf_travel): `inversion` is the
                # printed part's crown travel when the arch inverts (2 x rise; the crown pad stays
                # pad - rise proud of the blocks); `pad_plus_rise` the version-5 bench (the crown
                # sinks until it is level with the frame ends, which the printed part never does)
                mode = str(_opts(gc).get("bistable_leaf_travel", "pad_plus_rise"))
                if mode not in ("pad_plus_rise", "inversion"):
                    raise ValueError(f"tips.options.bistable_leaf_travel={mode!r}: pad_plus_rise or inversion")
                leaf = {"snap_n": float(p.get("snap_n", 4.0)), "mode": mode,
                        "travel_mm": bg["recess_mm"] if mode == "pad_plus_rise" else bg["inversion_mm"],
                        "frame": bistable_frame(p)}
                if not c["leaf"] and leaf["frame"] != "none":
                    c["frame"] = leaf["frame"]   # an end block printed in the rigid frame material
            cells.append(c)
    bed = {"cells": cells, "L": L, "W": W, "H": H, "leaf": leaf}
    if family == "pad_core":
        cal = cal or CalibParams.load()
        # on the bench's own section (L, W, H above), as the cells; the template's defaults
        # matched it only because bench.yaml uses the same 16 x 10 mm section
        bed["core"] = core_stiffness({**p, "length_mm": L, TIP_W_KEY: W, TIP_H_KEY: H},
                                     cal.modulus_mpa("tpu95a"), cal.pad_core_factor())
        cols = core_columns(bed["core"], xs, cell)
        for c in cells:
            c["k_nmm"] = cols[xs.index(c["x"])] / len(ys)
    return bed


def miura_model(gc: dict) -> str:
    """bench.yaml `tips.miura.model` (`box`, the default, or `panels`; compiler/mjcf/miura.py)."""
    from biogripper.compiler.mjcf import miura

    m = str((gc.get("miura") or {}).get("model", miura.MIURA_MODEL))
    if m not in miura.MIURA_MODELS:
        raise ValueError(f"tips.miura.model={m!r}: one of {miura.MIURA_MODELS}")
    return m


def _miura_cells(p: dict, xs: list[float], ys: list[float], r_cell: float, L: float, W: float,
                 H: float) -> dict:
    """`pad_miura` with `tips.miura.model: panels` (compiler/mjcf/miura.py): the 2 mm cells whose
    centre lies on a panel row carry `row`; cells over a hinge gap are dropped (the TPU sheet there
    sits `panel_t_mm` behind the panel faces). The bed's `miura` entry has the rows, the chain
    (anchor row bonded to the pad body, the others on crease hinges) and the panel thickness."""
    from biogripper.compiler.mjcf import miura

    rs = miura.rows(p)
    if not miura.rows_ok(rs):
        cells = [{"x": x, "y": y, "recess": 0.0, "leaf": False, "r": r_cell} for x in xs for y in ys]
        return {"cells": cells, "L": L, "W": W, "H": H, "leaf": None,
                "miura": {"rows": rs, "chain": [], "panel_t_mm": float(p.get("panel_t_mm", 2.4)), "folds": False}}
    cells = []
    for x in xs:
        k = next((i for i, (a, b) in enumerate(rs) if a - 1e-9 <= x <= b + 1e-9), None)
        if k is None:
            continue
        cells += [{"x": x, "y": y, "recess": 0.0, "leaf": False, "r": r_cell, "row": k} for y in ys]
    return {"cells": cells, "L": L, "W": W, "H": H, "leaf": None,
            "miura": {"rows": rs, "chain": miura.chain(rs), "panel_t_mm": float(p.get("panel_t_mm", 2.4)),
                      "folds": True}}


def _miura_rows_xml(bed: dict, p: dict, cal: CalibParams, cell_geom, W_m: float, prefix: str = "") -> str:
    """The hinged panel rows of a `pad_miura` bed (`_miura_cells`) in the pad frame (face on
    z = 0 facing -z): the anchor row's cells on the pad body, every other row a body `mr{k}` on
    hinge `mr{k}_j` about y at its crease, `panel_t_mm` above the face (the backing's face),
    chained outward; `cell_geom(i, c, x0, z0)` writes cell i relative to its body origin."""
    from biogripper.compiler.mjcf import miura

    mi = bed["miura"]
    rs, order = mi["rows"], mi["chain"]
    pt = mi["panel_t_mm"] / 1000
    k = miura.hinge_nmm(p, W_m * 1000, cal.modulus_mpa("tpu95a"), miura.hinge_factor(cal)) / 1000
    c = cal.joint_damping("pad_miura", "tpu95a") / 1000
    stops = miura.fold_stops(p)
    rho = cal.density(str(p.get("material", "pla")))
    by_row: dict[int, list[int]] = {}
    for i, cc in enumerate(bed["cells"]):
        by_row.setdefault(cc["row"], []).append(i)

    def row_geoms(kk: int, ox: float) -> str:
        a, b = rs[kk]
        box = (f'<geom name="{prefix}mr{kk}_panel" type="box" size="{(b - a) / 2000:.6f} {W_m / 2:.6f} {pt / 2:.6f}" '
               f'pos="{(a + b) / 2000 - ox:.6f} 0 {pt / 2 - pt:.6f}" mass="{rho * (b - a) / 1000 * W_m * pt:.6g}" '
               f'contype="0" conaffinity="0" rgba="0.95 0.9 0.6 0.5"/>') if ox is not None else ""
        return box + "".join(cell_geom(i, bed["cells"][i], ox, pt) for i in by_row.get(kk, []))

    a_row = order[0][0]
    anchor = "".join(cell_geom(i, bed["cells"][i], 0.0, 0.0) for i in by_row.get(a_row, []))

    def side(ks) -> str:
        out, prev, n = "", 0.0, 0
        for kk, _, xc in ks:
            ox = xc / 1000
            out += (f'<body name="{prefix}mr{kk}" pos="{ox - prev:.6f} 0 {pt:.6f}">' if n == 0 else
                    f'<body name="{prefix}mr{kk}" pos="{ox - prev:.6f} 0 0">')
            lo, hi = miura.hinge_range(kk, a_row, stops)
            out += (f'<joint name="{prefix}mr{kk}_j" type="hinge" axis="0 1 0" range="{lo:.6f} {hi:.6f}" stiffness="{k:.6g}" '
                    f'damping="{c:.6g}" armature="{max(cal.joint_armature(), 4.0 * k * TIMESTEP ** 2):.6g}" '
                    f'solreflimit="0.002 1"/>')
            out += row_geoms(kk, ox)
            prev, n = ox, n + 1
        return out + "</body>" * n

    return (anchor + side([r for r in order[1:] if r[0] > a_row]) + side([r for r in order[1:] if r[0] < a_row]))


def _tread_cells(p: dict, gc: dict, L: float, W: float, H: float) -> dict:
    """`pad_tread` (decision docs/decisions/2026-10-20-pad_tread-template.md): the contact face
    on the finer grid `tread.cell_mm` (1 mm: the 2 mm grid of the other pads under-resolves
    pitches under about 4 mm), each cell classified from `samples` x `samples` points of the
    template's `PadTreadCAD.on_land`; `w` is the land fraction of its points. Grooves at least
    one cell wide are resolved: a cell with half or more of its points on a land sits on the
    face, the others `relief_mm` above it (the groove floor), and a 1 mm ridge of the textured
    plane can drop into a groove. Grooves narrower than a cell (nothing at bench scale enters
    them) leave every cell on the face. The patch area weights each contact cell by `w`, so it
    is the land area in contact (`_drag`). Cached per parameter set (`_TREAD_CACHE`)."""
    from biogripper.compiler.cad.tips import PadTreadCAD

    tc = gc.get("tread") or {}
    cell, n_s = float(tc.get("cell_mm", 1.0)), int(tc.get("samples", 3))
    key = _key("pad_tread", p) + (cell, n_s, L, W, H)
    if key in _TREAD_CACHE:
        return _TREAD_CACHE[key]
    cad = PadTreadCAD()
    g = cad.geometry({**p, "length_mm": L, TIP_W_KEY: W, TIP_H_KEY: H})
    cad.geometry = lambda _q, _g=g: _g            # one parameter set: memoise the template's geometry
    if g["pattern"] == "hex_channel":
        centres = PadTreadCAD._hex_centres(g)
        cad._hex_centres = lambda _g, _c=centres: _c
    nx, ny = max(1, int(L // cell)), max(1, int(W // cell))
    xs = [-nx * cell / 2 + cell * (i + 0.5) for i in range(nx)]
    ys = [-ny * cell / 2 + cell * (j + 0.5) for j in range(ny)]
    offs = [cell * ((k + 0.5) / n_s - 0.5) for k in range(n_s)]
    resolved = g["groove"] >= cell
    cells, zone_w = [], []
    for x in xs:
        for y in ys:
            frac = float(np.mean([cad.on_land(p, x + dx, y + dy) for dx in offs for dy in offs]))
            land = frac >= 0.5 or not resolved
            if x - cell / 2 >= g["zone"][0]:
                zone_w.append(frac)
            cells.append({"x": x, "y": y, "recess": 0.0 if land else g["d"], "leaf": False, "r": 0.45 * cell,
                          "land": land, "w": frac})
    bed = {"cells": cells, "L": L, "W": W, "H": H, "leaf": None, "cell": cell,
           "tread": {"pattern": g["pattern"], "contact_frac_built": g["contact_frac"],
                     "land_frac_cells": float(np.mean(zone_w)) if zone_w else 1.0, "relief_mm": g["d"],
                     "land_mm": g["land"], "groove_mm": g["groove"], "grooves_resolved": resolved,
                     "land_cells": sum(c["land"] for c in cells)}}
    if len(_TREAD_CACHE) > 64:   # one evaluation reuses its bed; keep the worker's memory flat
        _TREAD_CACHE.clear()
    _TREAD_CACHE[key] = bed
    return bed


_TREAD_CACHE: dict[tuple, dict] = {}


def core_stiffness(p: dict, E: float, factor: float = 1.0) -> dict:
    """Normal stiffness of the `pad_core` profile (decision docs/decisions/2026-10-20-pad_plain-split.md,
    geometry `PadCoreCAD.geometry`), N/mm, from E (MPa) of TPU 95A and params.yaml
    `pad_core_stiffness_law.factor`.

    Every member between the dorsal base and the skin is a beam of width W clamped at both
    ends: axial k_a = E t W / l, transverse k_t = E W t^3 / l^3 (12 E I / l^3), and with the skin
    free to shift along the pad its normal stiffness is k_a k_t / (k_a sin^2 a + k_t cos^2 a), a
    the lean from the face normal (k_a for an upright member). Members:
    - `buckling_post`: the n - 1 inner posts, upright, `wall_mm` thick; Euler load (clamped)
      4 pi^2 E I / hc^2 per post is reported (`post_buckle_n`).
    - `auxetic_rib`: every zigzag rib (template `members`, `segments` straight runs leaning
      `lean_deg`, mirrored neighbours), the runs in series (2026-10-20 redraw; before, the
      material between two bow-tie cells was a bulged upright column).
    - `lamella`: every sheet (template `members`, leaning `lean_deg` toward distal, the
      outermost sheets are the end walls since the 2026-10-20 redraw); bending dominates.
    - `buckling_post`: the end blocks (end wall, the solid left over where the cells are
      centred, half a member) as upright columns. The lamella and auxetic cores have none
      (zero-stiffness markers at the pad ends, the members spread over the whole pad).
    The skin is taken as rigid between members (its span is one cell) and not over the whole
    pad (a Winkler bed, `core_columns`): the bench pad conforms more than the printed one. A
    core built solid (`check()` "built solid") is one upright block."""
    from biogripper.compiler.cad.tips import PadCoreCAD

    g = PadCoreCAD().geometry(p)
    L, W, t, cell, hc, n = g["L"], g["W"], g["t"], g["cell"], g["hc"], g["n"]
    E = E * factor

    def beam(w: float, length: float, lean: float) -> float:
        ka, kt = E * w * W / length, E * W * w ** 3 / length ** 3
        sa, ca = math.sin(lean), math.cos(lean)
        return ka * kt / (ka * sa * sa + kt * ca * ca)

    def taper(w0: float, w1: float) -> float:   # upright column, width w0 at the base, w1 at the skin
        if abs(w1 - w0) < 1e-9:
            return E * W * w0 / hc
        return E * W * (w1 - w0) / (hc * math.log(w1 / w0))

    if g["solid"]:
        h = max(hc, g["skin"])
        return {"core": g["core"], "solid": True, "blocks": [(-L / 2, L / 2, E * W * L / h)], "inner": [],
                "inner_span": (0.0, 0.0), "total_nmm": E * W * L / h, "hc_mm": hc, "post_buckle_n": None}
    buckle = None
    if g["core"] in ("lamella", "auxetic_rib"):
        # since 2026-10-20 (docs/decisions/2026-10-20-tip-template-fixes.md) these cores have no
        # end blocks: the outermost sheet or rib is the end wall; every member is a leaning
        # beam (a zigzag rib: its `segments` runs in series), spread over the whole pad
        lean = math.radians(g["lean_deg"])
        if g["core"] == "lamella":
            k_m = beam(t, hc / math.cos(lean), lean)
            sheet = {"ka": E * t * W / (hc / math.cos(lean)), "kt": E * W * t ** 3 / (hc / math.cos(lean)) ** 3,
                     "lean": lean, "n": len(g["members"])}
        else:
            runs = int(g["segments"])
            k_m = beam(t, hc / runs / math.cos(lean), lean) / runs
        blocks = [(-L / 2, -L / 2, 0.0), (L / 2, L / 2, 0.0)]
        inner = [k_m] * len(g["members"])
        span = (-L / 2, L / 2)
    else:
        x0 = (g["xa"] + g["xb"]) / 2 - n * cell / 2
        we = x0 + t / 2 + L / 2
        blocks = [(-L / 2, -L / 2 + we, taper(we, we)), (L / 2 - we, L / 2, taper(we, we))]
        inner = [beam(t, hc, 0.0)] * (n - 1)
        buckle = 4 * math.pi ** 2 * E * (W * t ** 3 / 12) / hc ** 2
        span = (blocks[0][1], blocks[1][0])
    total = sum(b[2] for b in blocks) + sum(inner)
    out = {"core": g["core"], "solid": False, "blocks": blocks, "inner": inner, "inner_span": span,
           "total_nmm": total, "inner_nmm": sum(inner), "hc_mm": hc, "post_buckle_n": buckle}
    if g["core"] == "lamella":
        out["sheet"] = sheet
    return out


def core_press_nmm(cs: dict, mu: float) -> float:
    """Normal stiffness of a `core_stiffness` profile pressed on a flat platen with Coulomb
    friction `mu` (N/mm; sim-engineer review 2026-10-20, docs/research/2026-10-20-bistable-bench.md).

    `total_nmm` takes the skin free to shift along the pad. The lamella sheets all lean the same
    way, so a press pushes the skin along the pad by Kns / Kss of the travel; a platen with
    friction resists that shift with mu x the normal force. With the member matrix in (normal,
    shift) Knn = ka c^2 + kt s^2, Kns = (ka - kt) s c, Kss = ka s^2 + kt c^2 (summed over the
    sheets), a sliding skin gives k_free / (1 - mu Kns / Kss) and a stuck skin (mu >= Kns / Kss)
    Knn. The mirrored auxetic ribs and the upright posts push the skin nowhere: `total_nmm`."""
    sh = cs.get("sheet")
    if sh is None or mu <= 0:
        return float(cs["total_nmm"])
    s, c = math.sin(sh["lean"]), math.cos(sh["lean"])
    ka, kt, n = sh["ka"], sh["kt"], sh["n"]
    knn, kns, kss = n * (ka * c * c + kt * s * s), n * (ka - kt) * s * c, n * (ka * s * s + kt * c * c)
    if mu >= kns / kss:
        return float(knn)
    return float(cs["total_nmm"] / (1 - mu * kns / kss))


def core_columns(cs: dict, xs: list[float], cell: float) -> list[float]:
    """Winkler bed of a `core_stiffness` profile on the cell columns at `xs` (N/mm per column):
    each end block over the columns it lies under (by overlap), the inner members' sum spread
    evenly over the span between the blocks. The outer columns reach to the pad ends."""
    lo = [x - cell / 2 for x in xs]
    hi = [x + cell / 2 for x in xs]
    lo[0], hi[-1] = min(lo[0], cs["blocks"][0][0]), max(hi[-1], cs["blocks"][-1][1])

    def ov(a0, a1, b0, b1):
        return max(0.0, min(a1, b1) - max(a0, b0))

    out = []
    for a0, a1 in zip(lo, hi, strict=True):
        k = sum(kb * ov(a0, a1, b0, b1) / max(b1 - b0, 1e-9) for b0, b1, kb in cs["blocks"])
        s0, s1 = cs["inner_span"]
        if s1 > s0:
            k += sum(cs["inner"]) * ov(a0, a1, s0, s1) / (s1 - s0)
        out.append(k)
    return out


def _spine_cells(p: dict, xs: list[float], ys: list[float], r_cell: float, L: float, W: float,
                 H: float) -> dict:
    """`pad_microspine` (decision docs/decisions/2026-10-19-pad_microspine-template.md): the
    spines as built by `PadMicrospineCAD.geometry` (rows, spines across, dropped or fused as the
    template does), one contact cell per spine at its tip, and the flat contact face as cells on
    the 2 mm grid that touch only when the spines are pressed flat.

    Spine cell: a sphere of radius land / 2 (0.4 mm; the 0.8 mm wire of `steel_insert`) whose
    lowest point is `protrusion_mm` under the face, `protrusion_mm` x tan(rake) proximal of the
    root centre (the axis leans `rake_deg` toward the proximal end). It sits on its own hinge
    about y at the root centre on the face: the blade root bending in the drag plane, the
    printed blade as a cantilever of height hp (the post under the wire for steel_insert, the
    wire taken as rigid in it) with section b along X (the root length) and t across Y
    (`hinge_mm`, the post for steel): tip stiffness E t b^3 / (4 hp^3), hinge stiffness that
    times hp^2 = E t b^3 / (4 hp) N mm/rad, E of TPU 95A from params.yaml (`_drag` reads it).
    The blade tapers from b to the land, so this is an upper estimate. Range from upright
    minus 45 deg (the spine bent toward distal) to flat on the face (90 deg - rake)."""
    from biogripper.compiler.cad.tips import PadMicrospineCAD

    g = PadMicrospineCAD().geometry({**p, TIP_W_KEY: W, TIP_H_KEY: H, "length_mm": L})
    h, rake, hp = g["h"], g["rake"], g["hp"]
    r_tip = 0.4
    spines = []
    for xa, xb in g["rows"]:
        xr = (xa + xb) / 2
        for y in g["ys"]:
            spines.append({"x_root": xr, "y": y, "x_tip": xr - h * math.tan(rake), "h": h, "r": r_tip,
                           "hp": hp, "b": g["b"], "t": g["t"]})
    cells = [{"x": x, "y": y, "recess": 0.0, "leaf": False, "r": r_cell} for x in xs for y in ys]
    for s in spines:
        cells.append({"x": s["x_tip"], "y": s["y"], "recess": -h, "leaf": False, "r": r_tip, "spine": s})
    return {"cells": cells, "L": L, "W": W, "H": H, "leaf": None,
            "spines": {"n": len(spines), "rake_deg": math.degrees(rake), "h": h, "hp": hp, "b": g["b"], "t": g["t"],
                       "steel": g["steel"], "throat_deg": g["throat_deg"]}}


def spine_hinge_nmm(E: float, s: dict) -> float:
    """Root hinge stiffness of one spine cell, N mm/rad: E t b^3 / (4 hp) (`_spine_cells`); a
    raked bristle cell (`_bristle_rake_cells`) carries its own `k_nmm`."""
    if "k_nmm" in s:
        return float(s["k_nmm"])
    return E * s["t"] * s["b"] ** 3 / (4 * s["hp"])


def bristle_rake_deg(p: dict) -> float:
    """`pad_bristle` `rake_deg` (0 to 40, batch-4 merge variant); absent: 0."""
    return float(p.get("rake_deg") or 0.0)


def bristle_hinge_nmm(E: float, d_mm: float, h_mm: float) -> float:
    """Root hinge of one bristle as a round cantilever of free length h: tip stiffness 3 E I / h^3,
    I = pi d^4 / 64, so the hinge at the root carries 3 E I / h N mm/rad (E in MPa)."""
    return 3.0 * E * (math.pi * d_mm ** 4 / 64.0) / h_mm


def _bristle_rake_cells(p: dict, gc: dict, cal: CalibParams) -> dict:
    """`pad_bristle` for the rake pair (`tips.bristle_rake`): every bristle of the plain bed
    (`_pad_cells`: same field, pitch and diameter) as a cell on its own root hinge about y, in the
    format of the microspine cells (`_spine_cells`): the bristle leans `rake_deg` from the face
    normal toward the proximal end, its tip sphere (radius d / 2) `bristle_h_mm` cos(rake) under
    the base and `bristle_h_mm` sin(rake) proximal of its root, the hinge stiffness
    `bristle_hinge_nmm` (E of TPU 95A from params.yaml). The base face carries 2 mm cells that
    touch only when the bristles lie flat. Dragged distal-first the tips trail and the field lays
    down (glides); proximal-first they lead and stand up (dig in): the earthworm setae friction
    diode of blk_backward_raked_bristle_friction_diode. MuJoCo has no interlock with the surface:
    the difference comes from the bristles' bending only."""
    plain = _pad_cells("pad_bristle", p, gc, cal)
    L, W = plain["L"], plain["W"]
    bh, d_b = float(p.get("bristle_h_mm", 5.0)), float(p.get("bristle_d_mm", 0.8))
    H_base = plain["H"] - bh
    rake = math.radians(bristle_rake_deg(p))
    h = bh * math.cos(rake)
    k = bristle_hinge_nmm(cal.modulus_mpa("tpu95a"), d_b, bh)
    cell = float(gc["cell_mm"])
    nx, ny = max(1, int(L // cell)), max(1, int(W // cell))
    xs = [-nx * cell / 2 + cell * (i + 0.5) for i in range(nx)]
    ys = [-ny * cell / 2 + cell * (j + 0.5) for j in range(ny)]
    cells = [{"x": x, "y": y, "recess": 0.0, "leaf": False, "r": 0.45 * cell} for x in xs for y in ys]
    for c in plain["cells"]:
        s = {"x_root": c["x"], "y": c["y"], "x_tip": c["x"] - bh * math.sin(rake), "h": h, "r": d_b / 2,
             "k_nmm": k}
        cells.append({"x": s["x_tip"], "y": c["y"], "recess": -h, "leaf": False, "r": d_b / 2, "spine": s})
    return {"cells": cells, "L": L, "W": W, "H": H_base, "leaf": None,
            "spines": {"n": len(plain["cells"]), "rake_deg": math.degrees(rake), "h": h, "hinge_nmm": k}}


def _ridges(gc: dict, both: bool = False, mode: str = "grid") -> tuple[str, float]:
    """Textured plane: a grid of square ridges (`ridge_mm` wide and high, `ridge_pitch_mm`
    apart) across and along the drag path. Returns (geoms, ridge height in m). `both`: the
    grid also covers a drag toward -x (same phase: whole pitches added before -40 mm).
    `mode`: `grid` (both families), `across` (only the ridges across the drag, `rx*`) or
    `along` (only the ridges along it, `ry*`): the `pad_tread` pair."""
    r = float(gc.get("ridge_mm", 1.0)) / 1000
    pitch = float(gc.get("ridge_pitch_mm", 4.0)) / 1000
    x0, x1 = -0.04, float(gc["drag_mm"]) / 1000 + 0.04
    if both:
        x0 -= math.ceil((float(gc["drag_mm"]) / 1000) / pitch) * pitch
    half_w = float(gc["width_mm"]) / 1000
    out = []
    for k in range(int((x1 - x0) / pitch) + 1 if mode != "along" else 0):
        out.append(f'<geom name="rx{k}" type="box" size="{r / 2:.6f} {half_w + 0.004:.6f} {r / 2:.6f}" '
                   f'pos="{x0 + k * pitch:.6f} 0 {r / 2:.6f}" friction="0 0 0" rgba="0.6 0.6 0.6 1"/>')
    ny = int(half_w / pitch) + 1
    for k in range(-ny, ny + 1) if mode != "across" else ():
        out.append(f'<geom name="ry{k + ny}" type="box" size="{(x1 - x0) / 2:.6f} {r / 2:.6f} {r / 2:.6f}" '
                   f'pos="{(x0 + x1) / 2:.6f} {k * pitch:.6f} {r / 2:.6f}" friction="0 0 0" rgba="0.6 0.6 0.6 1"/>')
    return "".join(out), r


def tip_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict,
              textured: bool = False, both: bool = False, lock_pitch: bool = False,
              ridges: str = "grid", bristle_rake: bool = False) -> tuple[mujoco.MjModel, dict]:
    """The tip bench. The pad hangs from a pitch hinge at its dorsal face over its centre with
    the stiffness and damping of the joint that carries a tip (params.yaml `vertebra`
    `tpu95a`); the holder above it is pressed down by a force actuator and dragged by a
    position servo. A bistable crown sits on a slide whose motor holds it out with the snap
    force (`snap_n`): it carries at most `snap_n`, then gives way by the leaf travel
    (`tips.options.bistable_leaf_travel`: until level with the frame ends in version 5, or the
    printed arch's inversion, 2 x rise, with the crown still proud).
    `textured`: the plane carries the ridge grid of `_ridges` (`both`: for drags either way).
    Spine cells (`pad_microspine`, `_spine_cells`) are bodies `sp{i}` on root hinges `sp{i}_j`
    with the stiffness `spine_hinge_nmm`; the pad then starts with the spine tips on the plane.
    `pad_core` cells are bodies `cc{i}` on normal slides `cc{i}_j` with their share of the core
    stiffness (`core_stiffness`, `core_columns`), critically damped with the armature 4 k dt^2
    (numerical: the bed then rings at 1 / (2 dt) whatever its stiffness).
    `ridges`: the textured plane's ridge families (`_ridges` mode; the `pad_tread` pair).
    Friction: `cal.pad_friction(family, p)` (pad_tread: times the pattern's multiplier).
    `bristle_rake` (pad_bristle, the rake pair): the bristles on root hinges (`_bristle_rake_cells`)."""
    gc = cfg["groups"]["tips"]
    p = bench_parts(family, params, reg, cfg)[0]
    bed = _bristle_rake_cells(p, gc, cal) if bristle_rake else _pad_cells(family, p, gc, cal)
    mu = cal.pad_friction(family, p)
    L, W, H = bed["L"] / 1000, bed["W"] / 1000, bed["H"] / 1000

    rho = cal.density(str(p.get("material", "tpu95a")))
    mass = max(1e-3, rho * L * W * H * 0.5)
    tip_kg = sum(v for k, v in bench_masses(family, params, reg, cal, cfg).items() if k.startswith("f0_tip"))
    if tip_kg > 0:   # bench.yaml body_mass: compiled
        mass = tip_kg
    k_pitch = cal.joint_stiffness("vertebra", "tpu95a") / 1000
    c_pitch = cal.joint_damping("vertebra", "tpu95a") / 1000
    # pitch armature 1e-5 kg m^2: with the 2 x timestep limit time constant the soft 20 deg stops hold
    # the friction moment (MuJoCo scales constraint stiffness with the inertia it acts on)
    arm_pitch = max(cal.joint_armature(), 4.0 * k_pitch * TIMESTEP ** 2, float(gc.get("pitch_armature_kgm2", 1e-5)))
    solref = str(gc.get("contact_solref", "0.002 1"))
    leaf = bed["leaf"]
    cells_xml, leaf_xml = [], []
    E_tip = cal.modulus_mpa("tpu95a")
    c_sp = cal.joint_damping(family, "tpu95a") / 1000
    for i, c in enumerate(bed["cells"]):
        r = c["r"] / 1000
        sp = c.get("spine")
        if sp is not None:   # on its own root hinge: the sphere's lowest point protrusion_mm under the face
            k_sp = spine_hinge_nmm(E_tip, sp) / 1000
            rake = math.radians(bed["spines"]["rake_deg"])
            dx = (sp["x_tip"] - sp["x_root"]) / 1000
            cells_xml.append(
                f'<body name="sp{i}" pos="{sp["x_root"] / 1000:.6f} {sp["y"] / 1000:.6f} 0">'
                f'<joint name="sp{i}_j" type="hinge" axis="0 1 0" range="{-rake - math.pi / 4:.6f} {math.pi / 2 - rake:.6f}" '
                f'stiffness="{k_sp:.6g}" damping="{c_sp:.6g}" armature="{4.0 * k_sp * TIMESTEP ** 2:.6g}" '
                f'solreflimit="0.002 1"/>'
                f'<geom name="cg{i}" type="sphere" size="{r:.6f}" pos="{dx:.6f} 0 {-sp["h"] / 1000 + r:.6f}" mass="1e-5" '
                f'friction="{mu} 0.005 0.0001" condim="3" solref="{solref}" rgba="0.9 0.3 0.2 1"/></body>')
            continue
        if "row" in c:   # pad_miura panels: written with their row body below
            continue
        cx, cy = c["x"] / 1000, c["y"] / 1000
        if "k_nmm" in c:   # pad_core: the cell on its share of the core's normal stiffness
            k_c = c["k_nmm"] * 1000
            cells_xml.append(
                f'<body name="cc{i}" pos="{cx:.6f} {cy:.6f} 0"><joint name="cc{i}_j" type="slide" axis="0 0 1" '
                f'range="0 {bed["core"]["hc_mm"] / 1000:.6f}" stiffness="{k_c:.6g}" '
                f'damping="{4 * k_c * TIMESTEP:.6g}" armature="{4 * k_c * TIMESTEP ** 2:.6g}" solreflimit="0.002 1"/>'
                f'<geom name="cg{i}" type="sphere" size="{r:.6f}" pos="0 0 {c["recess"] / 1000 + r:.6f}" mass="1e-5" '
                f'friction="{mu} 0.005 0.0001" condim="3" solref="{solref}" rgba="0.2 0.6 0.9 1"/></body>')
            continue
        # tip_bistable `frame`: the end blocks are the rigid frame material (params.yaml segment_friction)
        mu_c = cal.segment_friction(c["frame"]) if "frame" in c else mu
        geom = (f'<geom name="cg{i}" type="sphere" size="{r:.6f}" pos="{cx:.6f} {cy:.6f} '
                f'{c["recess"] / 1000 + r:.6f}" mass="1e-5" friction="{mu_c} 0.005 0.0001" condim="3" '
                f'solref="{solref}" rgba="0.2 0.6 0.9 1"/>')
        (leaf_xml if c["leaf"] else cells_xml).append(geom)
    if (bed.get("miura") or {}).get("folds"):
        def cell_geom(i, c, x0, z0):
            r = c["r"] / 1000
            return (f'<geom name="cg{i}" type="sphere" size="{r:.6f}" pos="{c["x"] / 1000 - x0:.6f} {c["y"] / 1000:.6f} '
                    f'{c["recess"] / 1000 + r - z0:.6f}" mass="1e-5" friction="{mu} 0.005 0.0001" condim="3" '
                    f'solref="{solref}" rgba="0.2 0.6 0.9 1"/>')
        cells_xml.append(_miura_rows_xml(bed, p, cal, cell_geom, W))
    drop = max(0.0, -min((c["recess"] for c in bed["cells"]), default=0.0)) / 1000   # spines below the face
    # `lock_pitch` (the pad_microspine anisotropy pair): no pitch hinge (the pad welded to the
    # slide), so the two drag directions differ only through the cells (the pad body is not
    # symmetric about its pitch hinge: the spines sit at the distal end)
    pitch_xml = "" if lock_pitch else (
        f'<joint name="pitch" type="hinge" axis="0 1 0" pos="0 0 {H:.6f}" stiffness="{k_pitch:.6g}" '
        f'damping="{c_pitch:.6g}" armature="{arm_pitch:.6g}" range="-0.35 0.35" solreflimit="0.002 1"/>')
    leaf_body = ""
    if leaf is not None:
        travel = leaf["travel_mm"] / 1000
        # `inversion` (the printed leaf): both ends of the travel are hard stops, the clamped
        # arch at rest and inverted. The version-5 leaf keeps MuJoCo's default soft limit, on
        # which the snap force pushed the crown 0.04 to 0.44 mm past its rest (snap_n 6 to 10).
        # A framed leaf (`frame` pla | petg) is clamped in rigid end blocks: its rest stop is hard too.
        lim = ' solreflimit="0.002 1"' if leaf.get("mode") == "inversion" or leaf.get("frame", "none") != "none" else ""
        leaf_body = (f'<body name="leaf"><joint name="leaf_j" type="slide" axis="0 0 1" range="0 {travel:.6f}" '
                     f'damping="5" armature="0.5"{lim}/>' + "".join(leaf_xml) + "</body>")
    press = float(gc["press_n"])
    ridges_xml, z0 = _ridges(gc, both, ridges) if textured else ("", 0.0)
    xml = f"""<mujoco model="tip_bench_{family}">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{TIMESTEP}" gravity="0 0 0" integrator="implicitfast" cone="elliptic" impratio="10"/>
  <worldbody>
    <geom name="plane" type="plane" size="0.3 0.1 0.01" friction="0 0 0"/>
    {ridges_xml}
    <body name="carriage" pos="0 0 {z0 + H + drop + 0.0002:.6f}">
      <joint name="drag" type="slide" axis="1 0 0" damping="50"/>
      <geom type="box" size="0.01 0.01 0.005" pos="0 0 0.03" mass="0.1" contype="0" conaffinity="0"/>
      <body name="press">
        <joint name="press" type="slide" axis="0 0 1" damping="{float(gc.get('press_damping_ns_m', 300))}" range="-0.02 0.02"/>
        <geom type="box" size="0.005 0.005 0.005" pos="0 0 0.02" mass="{float(gc.get('press_mass_kg', 0.5))}" contype="0" conaffinity="0"/>
        <body name="pad" pos="0 0 {-H:.6f}">
          {pitch_xml}
          <geom name="pad_body" type="box" size="{L / 2:.6f} {W / 2:.6f} {H / 2:.6f}" pos="0 0 {H / 2:.6f}"
                mass="{mass:.6g}" contype="0" conaffinity="0" rgba="0.95 0.55 0.2 0.4"/>
          {''.join(cells_xml)}{leaf_body}
        </body>
      </body>
    </body>
  </worldbody>
  <actuator>
    <position name="drag" joint="drag" kp="3000" kv="100" ctrlrange="-0.1 0.1"/>
    <motor name="press" joint="press" gear="1" ctrlrange="-{press * 2} {press * 2}"/>
    {'<motor name="leaf" joint="leaf_j" gear="1" ctrlrange="-100 100"/>' if leaf is not None else ''}
  </actuator>
</mujoco>"""
    m = mujoco.MjModel.from_xml_string(xml)
    return m, bed


def _opts(gc: dict) -> dict:
    """bench.yaml `tips.options` (question 21 of 2026-10-20; every option off by default)."""
    return gc.get("options") or {}


def fitness_weights(family: str, gc: dict) -> dict:
    """The family's fitness weights in a group: `fitness_by_family`, else the group's `fitness`;
    in the tips group `options.media_fitness` (off) swaps in its `weights` for the families it
    lists (pad_miura: the pick and wipe-hold terms of bench_media)."""
    w = (gc.get("fitness_by_family") or {}).get(family, gc["fitness"])
    mf = (gc.get("options") or {}).get("media_fitness") or {}
    if mf.get("enabled", False) and family in (mf.get("weights") or {}):
        w = mf["weights"][family]
    return w


def pitch_holdoff_exempt(family: str, reg: dict) -> bool:
    """The brick YAML's `bench: {pitch_holdoff: exempt}` (cad-engineer, 2026-10-20,
    docs/decisions/2026-10-20-tip-template-fixes.md): a tip whose contact face rests on its pitch
    stop by design (tip_bistable's proud crown); the hold-off option leaves its cells term as is."""
    spec = reg.get(family)
    return str((getattr(spec, "bench", None) or {}).get("pitch_holdoff", "")) == "exempt"


def pitch_locked(family: str, reg: dict, gc: dict) -> bool:
    """bench.yaml `tips.options.pitch_lock_exempt.enabled` and the brick exempt from the hold-off
    (sim-engineer, 2026-10-20, docs/research/2026-10-20-bistable-bench.md): its plane and textured
    drags run with the pad welded to the press slide (`tip_model(lock_pitch=True)`), so the face
    is dragged flat instead of resting on the 20 deg stop."""
    return bool((_opts(gc).get("pitch_lock_exempt") or {}).get("enabled", False)) and pitch_holdoff_exempt(family, reg)


def stall_of(run: dict, gc: dict) -> bool:
    """A drag run is a stall when the carriage got less than `stall.travel_fraction` of the
    commanded `drag_mm`, or its lateral-to-normal ratio exceeds `stall.ratio_cap`: a rigid pad
    locked on a commensurate rigid corrugation (decision 2026-10-20-tread-core-benches), not a
    friction value. Evaluated whatever `stall.enabled` says (a metric); only the option caps d2."""
    st = _opts(gc).get("stall") or {}
    frac, cap = float(st.get("travel_fraction", 0.5)), float(st.get("ratio_cap", 2.0))
    return bool(run["carriage_travel_mm"] < frac * float(gc["drag_mm"]) or run["ratio"] > cap)


def cells_term(run: dict, f: float | None, hold_off: bool) -> float:
    """The uniformity term of the tips fitness from the per-step records of a plane run: the mean
    over the contact steps of the fraction of patch cells above `cell_mean_fraction` x the mean
    cell force. `f` (`options.min_contact_fraction`): the term is zero when the loaded fraction
    of the pad face (area-weighted, averaged over the contact steps as the patch area d1) is under
    f; gated on the mean because the dragged pad chatters (per step the loaded fraction of a
    20 mm pad_plain runs from 0.1 to 0.3). `hold_off` (`options.pitch_hold_off`): a step on the
    pitch stop counts zero, so the term scales with the time off the stop. f None and no
    hold-off: the version-5 term."""
    st = run["steps"]
    if f is not None and float(np.mean(st["loaded"])) < float(f) - 1e-9:
        return 0.0
    ok = st["on_stop"] < 0.5 if hold_off else np.ones(len(st["frac_mean"]), bool)
    return float(np.mean(np.where(ok, st["frac_mean"], 0.0)))


SWEEP_F = (0.1, 0.25, 0.5)


def _drag(m, bed: dict, gc: dict, direction: float = 1.0) -> dict | str:
    """Press and drag one tip model; per-step contact metrics over the averaging window.
    `direction` +1 drags distal-first (+x, every family), -1 proximal-first (pad_microspine)."""
    d = mujoco.MjData(m)
    a_drag = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "drag")
    a_press = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "press")
    a_leaf = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "leaf")
    press, drag = float(gc["press_n"]), float(gc["drag_mm"]) / 1000
    n_press, n_drag = int(gc["press_steps"]), int(gc["drag_steps"])
    cell = float(bed.get("cell", gc["cell_mm"]))
    thr = float(gc["cell_threshold_n"])
    rel = float(gc.get("cell_mean_fraction", 0.5))
    cg = {_id(m, mujoco.mjtObj.mjOBJ_GEOM, f"cg{i}"): i for i in range(len(bed["cells"]))}
    # 2 mm patch grid over the pad footprint; each contact cell maps to one grid cell
    L, W = bed["L"], bed["W"]
    gx = [min(int((c["x"] + L / 2) // cell), max(0, int(L // cell) - 1)) for c in bed["cells"]]
    gy = [min(int((c["y"] + W / 2) // cell), max(0, int(W // cell) - 1)) for c in bed["cells"]]
    grid_of = [gx[i] * 1000 + gy[i] for i in range(len(bed["cells"]))]
    # area weight of a grid cell: 1, or the land fraction of the pad_tread cell on it
    w_of = {grid_of[i]: float(c["w"]) for i, c in enumerate(bed["cells"]) if "w" in c}
    # the pad face for the loaded fraction (`tips.options`): every grid cell the contact cells lie
    # on (area-weighted as the patch); pad_microspine: the grid cells of its spines (the flat face
    # under them touches only when they are pressed flat)
    spine_keys = {grid_of[i] for i, c in enumerate(bed["cells"]) if "spine" in c}
    face_w = sum(w_of.get(k, 1.0) for k in (spine_keys or set(grid_of)))
    j_pitch = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "pitch")
    q_pitch = m.jnt_qposadr[j_pitch] if j_pitch >= 0 else -1
    stop_deg = math.degrees(float(m.jnt_range[j_pitch][1])) if j_pitch >= 0 else math.inf
    on_stop_deg = stop_deg - float(_opts(gc).get("pitch_hold_off", {}).get("stop_margin_deg", 2.0))
    start = int(n_press + float(gc["average_from"]) * n_drag)
    rec: dict[str, list[float]] = {"area": [], "lateral": [], "frac_thr": [], "frac_mean": [], "normal": [],
                                   "loaded": [], "on_stop": []}
    core_j = [m.jnt_qposadr[j] for j in range(m.njnt)
              if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "").startswith("cc")]
    travel: list[float] = []   # pad_core: deepest cell travel into the core per step
    j_leaf = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "leaf_j")
    leaf_q: list[float] = []   # tip_bistable: crown travel per step
    if a_leaf >= 0:
        d.ctrl[a_leaf] = -bed["leaf"]["snap_n"]   # the leaf holds the crown out up to its snap force
    for k in range(n_press + n_drag):
        d.ctrl[a_press] = -press * min(1.0, (k + 1) / (0.5 * n_press))
        d.ctrl[a_drag] = 0.0 if k < n_press else direction * drag * min(1.0, (k - n_press + 1) / n_drag)
        mujoco.mj_step(m, d)
        if k < start:
            continue
        if core_j:
            travel.append(float(np.max(d.qpos[core_j])))
        if j_leaf >= 0:
            leaf_q.append(float(d.qpos[m.jnt_qposadr[j_leaf]]))
        per_grid: dict[int, float] = {}
        F = np.zeros(3)
        for i in range(d.ncon):
            c = d.contact[i]
            g = c.geom1 if c.geom1 in cg else (c.geom2 if c.geom2 in cg else -1)
            if g < 0:
                continue
            fw = _contact_world(m, d, i)
            if c.geom2 == g:   # contact frame normal points from geom1 to geom2
                fw = -fw
            F += fw
            key = grid_of[cg[g]]
            per_grid[key] = per_grid.get(key, 0.0) + np.linalg.norm(fw)
        vals = np.array([v for v in per_grid.values() if v > 0.01])
        rec["normal"].append(abs(F[2]))
        rec["lateral"].append(abs(F[0]))
        if len(vals):   # the dragged pad chatters: patch metrics over the steps in contact
            rec["area"].append(cell * cell * sum(w_of.get(k, 1.0) for k, v in per_grid.items() if v > 0.01))
            rec["frac_thr"].append(float(np.mean(vals > thr)))
            rec["frac_mean"].append(float(np.mean(vals > rel * vals.mean())))
            rec["loaded"].append(sum(w_of.get(k, 1.0) for k, v in per_grid.items()
                                     if v > 0.01 and (not spine_keys or k in spine_keys)) / max(face_w, 1e-9))
            rec["on_stop"].append(float(q_pitch >= 0 and abs(math.degrees(d.qpos[q_pitch])) >= on_stop_deg))
    bad = _stable(d)
    if bad:
        return f"drag run {bad}"
    if not rec["area"]:
        return "drag run: no contact"
    extra = {"core_travel_mm": 1000 * float(np.mean(travel))} if travel else {}
    if leaf_q:
        extra["leaf_travel_mm"] = 1000 * float(np.mean(leaf_q))
    extra["carriage_travel_mm"] = 1000 * abs(float(d.qpos[m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, "drag")]]))
    return {**extra, "area": float(np.mean(rec["area"])),
            "ratio": float(np.sum(rec["lateral"]) / max(np.sum(rec["normal"]), 1e-9)),   # ratio of the impulses
            "frac_thr": float(np.mean(rec["frac_thr"])), "frac_mean": float(np.mean(rec["frac_mean"])),
            "normal": float(np.mean(rec["normal"])), "contact_time": len(rec["area"]) / len(rec["normal"]),
            "loaded_fraction": float(np.mean(rec["loaded"])), "on_stop_fraction": float(np.mean(rec["on_stop"])),
            "steps": {k: np.asarray(rec[k]) for k in ("frac_mean", "loaded", "on_stop")},
            "pitch_deg": (float(np.degrees(d.qpos[m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, "pitch")]]))
                          if _id(m, mujoco.mjtObj.mjOBJ_JOINT, "pitch") >= 0 else 0.0)}


def _geom_min_max(m, d, geoms: list[int], axis: int) -> tuple[float, float]:
    """Lowest and highest world coordinate along `axis` of box and mesh geoms."""
    lo, hi = math.inf, -math.inf
    for g in geoms:
        R = d.geom_xmat[g].reshape(3, 3)
        if m.geom_type[g] == mujoco.mjtGeom.mjGEOM_MESH:
            mid = m.geom_dataid[g]
            v = m.mesh_vert[m.mesh_vertadr[mid]:m.mesh_vertadr[mid] + m.mesh_vertnum[mid]]
        else:
            s = m.geom_size[g]
            v = np.array(list(itertools.product(*[(-s[i], s[i]) for i in range(3)])))
        w = d.geom_xpos[g] + v @ R.T
        lo, hi = min(lo, float(w[:, axis].min())), max(hi, float(w[:, axis].max()))
    return lo, hi


def scoop_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict) -> tuple[mujoco.MjModel, dict]:
    """The scoop bench (bench.yaml `tips.scoop`): the tip as `build_mjcf` builds it (pad box,
    wedge mesh, one-way hinge `f0_nail_yield` when `yield_deg` > 0; `_Builder.nail_tip`) held
    in the pinch pose of the coupon, distal end down and leaning `lean_deg` toward the closing
    direction (+x), on a carriage pushed along the table and pressed down with `press_n`.

    The sheet is the M1 cloth of `sim/tasks.py`: 20 x 20 cm, 2 x CLOTH_R thick, mass and
    friction from params.yaml `media`, no bending stiffness (as the task cloth). Its leading
    strip of one task-cloth cell (20 mm) is a flap hinged to the rest along y; the flap's free
    edge is a capsule of radius CLOTH_R (the task cloth's vertex radius). Returns the model and
    the start state (push and lift joint positions that put the lowest point of the tip on the
    table, `approach_mm` before the flap's edge)."""
    from biogripper.compiler.mjcf.build_mjcf import _Builder
    from biogripper.sim.tasks import CLOTH_N, CLOTH_R, CLOTH_SIDE, SOFT, media_param

    sc = cfg["groups"]["tips"]["scoop"]
    gc = cfg["groups"]["tips"]
    p = bench_parts(family, params, reg, cfg)[0]
    b = _Builder(bench_design(family, params, cfg), reg, cal, None, False,
                 part_masses=bench_masses(family, params, reg, cal, cfg) or None)
    tip_xml, _ = b.nail_tip(0, p, float(p[TIP_W_KEY]) / 1000, float(p[TIP_H_KEY]) / 1000, 0.0)
    assets = "".join(b.parts.assets)
    lean = math.radians(float(sc["lean_deg"]))
    c, s = math.cos(lean), math.sin(lean)
    t = 2 * CLOTH_R
    side = CLOTH_SIDE
    flap = CLOTH_SIDE / (CLOTH_N - 1)
    bulk = side - flap
    areal = media_param(cal, "cloth_mass_kg") / side ** 2
    mu_c = media_param(cal, "cloth_friction")
    mu_s = media_param(cal, "surface_friction")
    press = float(sc["press_n"])
    fr = f'friction="{mu_c} 0.005 0.0001" condim="3" {SOFT}'
    plate = flap - CLOTH_R
    x_front = 0.0
    xml = f"""<mujoco model="scoop_bench_{family}">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{TIMESTEP}" gravity="0 0 -9.81" integrator="implicitfast" cone="elliptic" impratio="10"/>
  <asset>{assets}</asset>
  <worldbody>
    <geom name="table" type="plane" size="0.4 0.4 0.01" friction="{mu_s} 0.005 0.0001"/>
    <body name="cloth" pos="{x_front + flap + bulk / 2:.6f} 0 {t / 2:.6f}">
      <freejoint name="cloth_free"/>
      <geom name="cloth_bulk" type="box" size="{bulk / 2:.6f} {side / 2:.6f} {t / 2:.6f}" mass="{areal * bulk * side:.6g}" {fr}/>
      <body name="flap" pos="{-bulk / 2:.6f} 0 0">
        <joint name="flap_j" type="hinge" axis="0 1 0" damping="{float(sc['flap_damping_nms_per_rad']):.6g}"/>
        <geom name="flap_plate" type="box" size="{plate / 2:.6f} {side / 2:.6f} {t / 2:.6f}" pos="{-plate / 2:.6f} 0 0" mass="{areal * plate * side:.6g}" {fr}/>
        <geom name="flap_edge" type="capsule" fromto="{-plate:.6f} {-side / 2:.6f} 0 {-plate:.6f} {side / 2:.6f} 0" size="{CLOTH_R:.6f}" mass="{areal * CLOTH_R * side:.6g}" {fr}/>
        <site name="flap_front" pos="{-plate:.6f} 0 0" size="0.001"/>
      </body>
    </body>
    <body name="carriage" pos="0 0 0.05" gravcomp="1">
      <joint name="push" type="slide" axis="1 0 0" damping="50"/>
      <joint name="lift" type="slide" axis="0 0 1" damping="{float(gc.get('press_damping_ns_m', 300))}"/>
      <geom type="box" size="0.005 0.005 0.005" pos="0 0 0.03" mass="{float(gc.get('press_mass_kg', 0.5))}" contype="0" conaffinity="0"/>
      <frame xyaxes="{c:.9f} 0 {s:.9f} 0 -1 0">{tip_xml}</frame>
    </body>
  </worldbody>
  <actuator>
    <position name="push" joint="push" kp="3000" kv="100"/>
    <position name="lift" joint="lift" kp="5000" forcerange="{-press:.6g} 50"/>
  </actuator>
</mujoco>"""
    m = mujoco.MjModel.from_xml_string(xml)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    tip_bodies = {_id(m, mujoco.mjtObj.mjOBJ_BODY, n) for n in ("f0_tip", "f0_tip_nail")} - {-1}
    geoms = [g for g in range(m.ngeom) if m.geom_bodyid[g] in tip_bodies and m.geom_contype[g]]
    z_lo, _ = _geom_min_max(m, d, geoms, 2)
    _, x_hi = _geom_min_max(m, d, geoms, 0)
    nail = [_id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_nail_geom")]
    pad = [_id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")]
    # > 0: the nail edge is the lowest point of the tip in this pose (it meets the table first)
    clearance = _geom_min_max(m, d, pad, 2)[0] - _geom_min_max(m, d, nail, 2)[0]
    start = {"push": x_front - float(sc["approach_mm"]) / 1000 - x_hi, "lift": -z_lo + 0.0002,
             "edge_clearance_mm": 1000 * clearance}
    return m, start


def _scoop(m, start: dict, sc: dict) -> dict | str:
    """Lower the tip onto the table, push it `approach_mm + push_mm` toward the cloth while
    pressing down with `press_n`, then lift it `lift_mm`. Returns the flap's rise (front edge
    over its rest height) after the push and after the lift, the horizontal distance of the
    edge site past the flap's front after the push (it says nothing about height: an edge that
    rides over the cloth also passes it), how far the cloth was pushed, and the edge clearance
    of the pose (pad's lowest point minus the nail's; > 0 when the edge meets the table first)."""
    d = mujoco.MjData(m)
    jp, jl = (m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, n)] for n in ("push", "lift"))
    ap, al = (_id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, n) for n in ("push", "lift"))
    front = _id(m, mujoco.mjtObj.mjOBJ_SITE, "flap_front")
    edge = _id(m, mujoco.mjtObj.mjOBJ_SITE, "f0_tip")
    cloth = _id(m, mujoco.mjtObj.mjOBJ_BODY, "cloth")
    d.qpos[jp], d.qpos[jl] = start["push"], start["lift"]
    mujoco.mj_forward(m, d)
    z_rest = float(d.site_xpos[front][2])
    x_cloth0 = float(d.xpos[cloth][0])
    n_set, n_push, n_lift = int(sc["settle_steps"]), int(sc["push_steps"]), int(sc["lift_steps"])
    travel = (float(sc["approach_mm"]) + float(sc["push_mm"])) / 1000
    lift = float(sc["lift_mm"]) / 1000
    down = start["lift"] - 0.01   # under the table: the lift servo saturates at -press_n
    rise_push = under = 0.0
    z_push = 0.0
    for k in range(n_set + n_push + n_lift):
        if k < n_set + n_push:
            d.ctrl[ap] = start["push"] + travel * min(1.0, max(0, k - n_set + 1) / n_push)
            d.ctrl[al] = down
        else:
            if k == n_set + n_push:
                rise_push = float(d.site_xpos[front][2]) - z_rest
                under = float(d.site_xpos[edge][0] - d.site_xpos[front][0])
                z_push = float(d.qpos[jl])
            d.ctrl[al] = z_push + lift * min(1.0, (k - n_set - n_push + 1) / (0.6 * n_lift))
        mujoco.mj_step(m, d)
    bad = _stable(d)
    if bad:
        return f"scoop run {bad}"
    rise_lift = float(d.site_xpos[front][2]) - z_rest
    return {"rise_push_mm": 1000 * rise_push, "rise_lift_mm": 1000 * rise_lift,
            "edge_past_front_mm": 1000 * under, "edge_clearance_mm": start["edge_clearance_mm"],
            "cloth_pushed_mm": 1000 * (float(d.xpos[cloth][0]) - x_cloth0),
            "tip_lift_mm": 1000 * (float(d.qpos[jl]) - z_push),
            "scoop": float(min(1.0, max(0.0, rise_lift / lift)))}


def _scoop_ladder(m, start: dict, sc: dict) -> dict | str:
    """The scoop run at each press of `press_ladder_n` (bench.yaml; absent: `press_n` alone),
    each from a fresh state with the lift actuator's force limit set to that press. The lift
    fraction (`scoop`) is the mean over the ladder, `lift_at_<p>n` each run's; the other
    numbers are the run at `press_n` (else the ladder's first). A single press near a design's
    threshold flips the outcome between 0 and 1 on any small change (pad mass, timestep, push
    speed; docs/research/2026-10-20-mass-model.md, scoop section); the ladder grades it."""
    ladder = [float(x) for x in (sc.get("press_ladder_n") or [sc["press_n"]])]
    al = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "lift")
    fr0 = m.actuator_forcerange[al].copy()
    nominal, lifts = None, {}
    try:
        for p in ladder:
            m.actuator_forcerange[al] = (-p, fr0[1])
            r = _scoop(m, start, sc)
            if isinstance(r, str):
                return f"{r} (press {p:g} N)"
            lifts[p] = r["scoop"]
            if nominal is None or p == float(sc["press_n"]):
                nominal = r
    finally:
        m.actuator_forcerange[al] = fr0
    out = dict(nominal)
    if len(ladder) > 1:
        out["lift_fraction_nominal"] = nominal["scoop"]
        out.update({f"lift_at_{p:g}n": v for p, v in lifts.items()})
        out["scoop"] = float(np.mean(list(lifts.values())))
    return out


def corner_strips(p: dict, cc: dict, cal: CalibParams) -> list[dict]:
    """The cloth layer of the corner run (bench.yaml `tips.corner`): strips across the tip's
    width on its side profile (`TipCornerScraperCAD.profile`), every `strip_mm` of arc length
    from the edge back to `strip_back_mm` behind the full section, on both flanks. Each strip:
    the bare surface point (x, z), outward normal and tangent in the CAD profile plane (mm),
    its arc length `ds`, whether it lies on the lip (x > x_b, ahead of the body) and its
    stiffness: the folded cloth as a Winkler layer `cloth_mm` thick of modulus
    `media.pad_young_pa` (the compliant wiping pad of sim/tasks.py), k = E ds W / cloth_mm."""
    from biogripper.compiler.cad.tips import TipCornerScraperCAD
    from biogripper.sim.tasks import media_param

    cad = TipCornerScraperCAD()
    g = cad.geometry(p)
    c_mm = corner_cloth_mm(cc)
    if c_mm <= 0:
        return []
    ds = float(cc.get("strip_mm", 0.5))
    x_b = g["L"] / 2 - g["s_b"]
    x_end = g["L"] / 2 - min(g["L"], g["s_full"] + float(cc.get("strip_back_mm", 1.0)))
    pts = cad.profile(p)
    up = [q for q in pts if q[1] >= 0]            # edge's upper end back to the proximal top
    up = [q for q in up if q[0] > -g["L"] / 2 + 1e-9] + [(-g["L"] / 2, g["H"] / 2)]
    if up[0][1] > 1e-9:                            # start on the axis (the land's centre)
        up = [(up[0][0], 0.0)] + up
    seg = np.diff(np.array(up), axis=0)
    lens = np.hypot(seg[:, 0], seg[:, 1])
    cum = np.concatenate([[0.0], np.cumsum(lens)])
    E = media_param(cal, "pad_young_pa") * 1e-6   # N/mm^2
    out = []
    s = ds / 2
    while s < cum[-1]:
        k = int(np.searchsorted(cum, s, side="right") - 1)
        k = min(k, len(seg) - 1)
        t = seg[k] / max(lens[k], 1e-12)
        q = np.array(up[k]) + t * (s - cum[k])
        if q[0] < x_end:
            break
        n = np.array([t[1], -t[0]])                # outward: the profile runs clockwise on the upper half
        if n[1] < 0:
            n = -n
        for side in (1.0, -1.0):
            out.append({"x": float(q[0]), "z": side * float(q[1]), "nx": float(n[0]), "nz": side * float(n[1]),
                        "tx": float(t[0]), "tz": side * float(t[1]), "ds": ds, "lip": bool(q[0] > x_b),
                        "k_nmm": E * ds * g["W"] / c_mm})
        s += ds
    return out


def corner_cloth_mm(cc: dict) -> float:
    """Free thickness of the cloth over the edge (mm): `cloth_layers` x the microfibre layer of
    sim/tasks.py (`CLOTH_LAYER_TH_M`); 0 layers is the bare tip."""
    from biogripper.sim.tasks import CLOTH_LAYER_TH_M

    return float(cc.get("cloth_layers", 2)) * CLOTH_LAYER_TH_M * 1000


def corner_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict,
                 tilt_deg: float = 0.0) -> tuple[mujoco.MjModel, dict]:
    """The corner run (bench.yaml `tips.corner`, version 7): a 90 degree inside corner of two
    tiles (box walls at +-45 degrees about the vertical bisector, the corner line along world x,
    friction `media.surface_friction` of the task set's tiles), the tip as `build_mjcf` builds it
    (`_Builder.corner_tip`: lip and body meshes) with the cloth strips of `corner_strips` on
    normal slides, welded to a holder (pitch locked) at `tilt_deg` off the bisector about the
    corner line. The holder: a carriage dragged along x by a position servo, a free lateral
    slide across the corner (the corner centres the tip) and a press slide along the bisector
    pushed down with `press_n`. Gravity off. Returns the model and the run's bookkeeping."""
    from biogripper.compiler.mjcf.build_mjcf import _Builder
    from biogripper.sim.tasks import media_param

    gc = cfg["groups"]["tips"]
    cc = gc["corner"]
    p = bench_parts(family, params, reg, cfg)[0]
    H = float(p[TIP_H_KEY]) / 1000
    b = _Builder(bench_design(family, params, cfg), reg, cal, None, False,
                 part_masses=bench_masses(family, params, reg, cal, cfg) or None)
    tip_xml = b.corner_tip(0, p, H, 0.0, params)
    assets = "".join(b.parts.assets)
    from biogripper.compiler.cad.tips import TipCornerScraperCAD

    from biogripper.compiler.mjcf.build_mjcf import corner_neck

    cad = TipCornerScraperCAD()
    g = cad.geometry(p)
    L = g["L"] / 1000
    strips = corner_strips(p, cc, cal)
    c_m = corner_cloth_mm(cc) / 1000
    rc = float(cc.get("strip_radius_mm", 0.2)) / 1000
    mu_cloth = media_param(cal, "cloth_friction")
    half_w = g["W"] / 2000 - rc
    # form tooth (2026-11-16): the strips ahead of the keyhole centre x_k ride on the crown
    # (body f0_tip_lip, origin at the neck's hinge), so the cloth loads the neck
    ng = corner_neck(cad, p)
    # form tooth_prebent (2026-11-17, docs/decisions/2026-11-17-scraper-lip-prebend.md): the
    # crown's strips sit on the as-drawn crown, turned by -prebend_deg about the hinge like its meshes
    pre = cad.prebend_deg(ng)
    sx, sx_crown, on_crown = [], [], []
    for i, st in enumerate(strips):
        crown = ng is not None and st["x"] > ng["x_k"]
        if crown and pre:
            x, z = cad.turn((st["x"], st["z"]), ng["hinge"], -pre)
            nx, nz = cad.turn((st["nx"], st["nz"]), (0.0, 0.0), -pre)
            tx, tz = cad.turn((st["tx"], st["tz"]), (0.0, 0.0), -pre)
            st = strips[i] = {**st, "x": x, "z": z, "nx": nx, "nz": nz, "tx": tx, "tz": tz}
        k = st["k_nmm"] * 1000
        # body frame of the tip: x = CAD z, y = CAD y (width), z = CAD x + L/2
        bx, bz = st["z"] / 1000 + st["nz"] * c_m, st["x"] / 1000 + L / 2 + st["nx"] * c_m
        on_crown.append(crown)
        if crown:
            bx, bz = bx - ng["hinge"][1] / 1000, bz - (ng["hinge"][0] / 1000 + L / 2)
        (sx_crown if crown else sx).append(f'<body name="cs{i}" pos="{bx:.6f} 0 {bz:.6f}">'
                  f'<joint name="cs{i}_j" type="slide" axis="{-st["nz"]:.6f} 0 {-st["nx"]:.6f}" range="0 {c_m:.6f}" '
                  f'stiffness="{k:.6g}" damping="{4 * k * TIMESTEP:.6g}" armature="{4 * k * TIMESTEP ** 2:.6g}" '
                  f'solreflimit="0.002 1"/>'
                  f'<geom name="cs{i}_g" type="capsule" size="{rc:.6f}" fromto="{-st["nz"] * rc:.6f} {-half_w:.6f} {-st["nx"] * rc:.6f} '
                  f'{-st["nz"] * rc:.6f} {half_w:.6f} {-st["nx"] * rc:.6f}" mass="1e-5" friction="{mu_cloth} 0.005 0.0001" '
                  f'condim="3" contype="2" conaffinity="0" solref="{gc.get("contact_solref", "0.002 1")}" rgba="0.9 0.9 0.3 1"/></body>')
    tip_xml = _inject(tip_xml, "f0_tip", "".join(sx))
    if sx_crown:
        tip_xml = _inject(tip_xml, "f0_tip_lip", "".join(sx_crown))
    # the tip meshes collide with the walls only (contype 4); the strips (2) only with the walls
    tip_xml = re.sub(r'(<geom name="f0_tip(?:_lip|_neck)?_geom" )', r'\1contype="4" conaffinity="0" ', tip_xml)
    phi = math.radians(tilt_deg)
    c, s = math.cos(phi), math.sin(phi)
    mu_w = media_param(cal, "surface_friction")
    drag = float(cc.get("drag_mm", gc["drag_mm"])) / 1000
    x0, x1 = -0.04, drag + 0.04
    up0, up1 = -0.005, float(cc.get("wall_mm", 60.0)) / 1000
    t_w = 0.005
    r2 = math.sqrt(0.5)
    walls = ""
    for name, xa, ya, nrm in (("wall_a", (1, 0, 0), (0, r2, r2), (0, -r2, r2)),
                              ("wall_b", (-1, 0, 0), (0, -r2, r2), (0, r2, r2))):
        um = (up0 + up1) / 2
        pos = [um * ya[j] - t_w * nrm[j] for j in range(3)]
        walls += (f'<body name="{name}" pos="{(x0 + x1) / 2:.6f} {pos[1]:.6f} {pos[2]:.6f}" '
                  f'xyaxes="{xa[0]} {xa[1]} {xa[2]} {ya[0]:.9f} {ya[1]:.9f} {ya[2]:.9f}">'
                  f'<geom name="{name}" type="box" size="{(x1 - x0) / 2:.6f} {(up1 - up0) / 2:.6f} {t_w:.6f}" '
                  f'friction="{mu_w} 0.005 0.0001" contype="0" conaffinity="6" rgba="0.92 0.92 0.95 1"/></body>')
    z0 = L * c + c_m * math.sqrt(2) + 0.0015
    press = float(cc.get("press_n", gc["press_n"]))
    pd = float(gc.get("press_damping_ns_m", 300))
    xml = f"""<mujoco model="corner_bench_{family}">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{TIMESTEP}" gravity="0 0 0" integrator="implicitfast" cone="elliptic" impratio="10"/>
  <asset>{assets}</asset>
  <worldbody>
    {walls}
    <body name="carriage" pos="0 {-L * s:.6f} {z0:.6f}">
      <joint name="drag" type="slide" axis="1 0 0" damping="50"/>
      <geom type="box" size="0.01 0.01 0.005" pos="0 0 0.03" mass="0.1" contype="0" conaffinity="0"/>
      <body name="lat">
        <joint name="lat" type="slide" axis="0 1 0" damping="{pd}"/>
        <geom type="box" size="0.005 0.005 0.005" pos="0 0 0.025" mass="0.1" contype="0" conaffinity="0"/>
        <body name="press">
          <joint name="press" type="slide" axis="0 0 1" damping="{pd}" range="-0.02 0.02"/>
          <geom type="box" size="0.005 0.005 0.005" pos="0 0 0.02" mass="{float(gc.get('press_mass_kg', 0.5))}" contype="0" conaffinity="0"/>
          <frame xyaxes="0 {c:.9f} {s:.9f} 1 0 0">{tip_xml}</frame>
        </body>
      </body>
    </body>
  </worldbody>
  <actuator>
    <position name="drag" joint="drag" kp="3000" kv="100" ctrlrange="-0.1 0.1"/>
    <motor name="press" joint="press" gear="1" ctrlrange="-{press * 2} {press * 2}"/>
  </actuator>
</mujoco>"""
    m = mujoco.MjModel.from_xml_string(xml)
    info = {"strips": strips, "tilt_deg": tilt_deg, "cloth_mm": c_m * 1000, "L": g["L"], "W": g["W"]}
    if ng is not None:
        info.update({"on_crown": on_crown, "theta_stop_deg": ng["theta_stop_deg"]})
    return m, info


def _corner(m, info: dict, gc: dict) -> dict | str:
    """Press the tip into the corner with `press_n` along the bisector, drag it `drag_mm` along
    the corner line. Per step after `average_from` of the drag: the corner-row cover of each wall
    (the arc length of the loaded strips whose contact lies within `row_mm` of the corner line,
    projected on the wall, over `row_mm`; a strip is loaded above `cell_load_n` per cell_mm^2 of
    its area), and the body's gap: the least distance of the body mesh to a wall minus the lip's
    to the same wall (the gap model of `TipCornerScraperCAD.corner_gap`, which it reproduces with
    the bare tip). A step whose body gap is under `min_gap_mm` counts zero (body touch)."""
    cc = gc["corner"]
    d = mujoco.MjData(m)
    a_drag = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "drag")
    a_press = _id(m, mujoco.mjtObj.mjOBJ_ACTUATOR, "press")
    press = float(cc.get("press_n", gc["press_n"]))
    drag = float(cc.get("drag_mm", gc["drag_mm"])) / 1000
    n_press, n_drag = int(gc["press_steps"]), int(gc["drag_steps"])
    start = int(n_press + float(gc["average_from"]) * n_drag)
    row = float(cc.get("row_mm", 20.0)) / 1000
    cell = float(gc["cell_mm"])
    thr_p = float(cc.get("cell_load_n", 0.01)) / (cell * cell)   # N per mm^2
    min_gap = float(cc.get("min_gap_mm", 1.0)) / 1000
    strips = info["strips"]
    sg = {_id(m, mujoco.mjtObj.mjOBJ_GEOM, f"cs{i}_g"): i for i in range(len(strips))}
    walls = [_id(m, mujoco.mjtObj.mjOBJ_GEOM, n) for n in ("wall_a", "wall_b")]
    lip = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_lip_geom")
    body = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_geom")
    tip_b = _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip")
    # form tooth (2026-11-16): the crown body and its shoulder band; the band turns with the crown
    # but counts as body in the gap (TipCornerScraperCAD._pose), the neck angle is reported
    # (2026-11-16, fix: the flag is the key's presence, not the list's truth value, so a run with
    # cloth_layers 0, whose strip list is empty, still counts the band as body and reports the neck)
    on_crown = info.get("on_crown")
    tooth = on_crown is not None
    crown_b = _id(m, mujoco.mjtObj.mjOBJ_BODY, "f0_tip_lip") if tooth else -1
    band = _id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_tip_neck_geom") if tooth else -1
    neck_q = m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, "f0_tip_neck")] if tooth else -1
    rec_neck: list[float] = []
    r2 = math.sqrt(0.5)
    up_dir = [np.array([0, r2, r2]), np.array([0, -r2, r2])]
    rec: dict[str, list] = {"cover": [], "touch": [], "gap": [], "lip_mm": [], "fx": [], "fn": [], "body_n": [],
                            "reach": []}
    for k in range(n_press + n_drag):
        d.ctrl[a_press] = -press * min(1.0, (k + 1) / (0.5 * n_press))
        d.ctrl[a_drag] = 0.0 if k < n_press else drag * min(1.0, (k - n_press + 1) / n_drag)
        mujoco.mj_step(m, d)
        if k < start:
            continue
        R = d.xmat[tip_b].reshape(3, 3)
        Rc = d.xmat[crown_b].reshape(3, 3) if tooth else R
        if tooth:
            rec_neck.append(math.degrees(float(d.qpos[neck_q])))
        cov = [0.0, 0.0]
        fx = fn = fb = 0.0
        reach = math.inf
        for i in range(d.ncon):
            con = d.contact[i]
            w = 0 if walls[0] in (con.geom1, con.geom2) else (1 if walls[1] in (con.geom1, con.geom2) else -1)
            if w < 0:
                continue
            other = con.geom2 if con.geom1 == walls[w] else con.geom1
            fw = _contact_world(m, d, i)
            if con.geom1 == other:   # force on the tip side: the frame normal points from geom1 to geom2
                fw = -fw
            fx += abs(fw[0])
            nrm = abs(_contact_normal(m, d, i))
            fn += nrm
            if other == body or (tooth and other == band):
                fb += nrm
            j = sg.get(other)
            if j is None:
                continue
            st = strips[j]
            if nrm < thr_p * st["ds"] * info["W"]:
                continue
            pos = con.pos
            reach = min(reach, math.hypot(pos[1], pos[2]))
            if math.hypot(pos[1], pos[2]) > row:
                continue
            t_w = (Rc if on_crown and on_crown[j] else R) @ np.array([st["tz"], 0.0, st["tx"]])   # tangent, world
            cov[w] += abs(float(t_w @ up_dir[w])) * st["ds"] / 1000
        gaps = []
        for wg in walls:
            db = mujoco.mj_geomDistance(m, d, body, wg, 0.05, None)
            if tooth:
                db = min(db, mujoco.mj_geomDistance(m, d, band, wg, 0.05, None))
            dl = mujoco.mj_geomDistance(m, d, lip, wg, 0.05, None)
            gaps.append(db - dl)
        gap = min(gaps)
        rec["cover"].append(float(np.mean([min(1.0, cv / row) for cv in cov])))
        rec["touch"].append(gap < min_gap)
        rec["gap"].append(gap)
        rec["lip_mm"].append(1000 * min(mujoco.mj_geomDistance(m, d, lip, wg, 0.05, None) for wg in walls))
        rec["fx"].append(fx)
        rec["fn"].append(fn)
        rec["body_n"].append(fb)
        if math.isfinite(reach):
            rec["reach"].append(reach)
    bad = _stable(d)
    if bad:
        return f"corner run {bad}"
    cover, touch = np.array(rec["cover"]), np.array(rec["touch"], bool)
    travel = 1000 * abs(float(d.qpos[m.jnt_qposadr[_id(m, mujoco.mjtObj.mjOBJ_JOINT, "drag")]]))
    neck = {}
    if tooth and rec_neck:   # form tooth: the neck angle (deg, + toward the stop) over the scored steps
        stop = float(info["theta_stop_deg"])
        neck = {"neck_deg": float(np.mean(rec_neck)), "neck_min_deg": float(np.min(rec_neck)),
                "neck_on_stop_fraction": float(np.mean(np.array(rec_neck) >= stop - 0.25))}
    return {**neck, "corner": float(np.mean(np.where(touch, 0.0, cover))), "cover_raw": float(np.mean(cover)),
            "touch_fraction": float(np.mean(touch)), "body_gap_mm": 1000 * float(np.min(rec["gap"])),
            "lip_wall_mm": float(np.mean(rec["lip_mm"])), "body_force_n": float(np.mean(rec["body_n"])),
            # the loaded strip contact nearest the corner line (mm, mean over the steps): how close the
            # cloth is pressed to the line (not in the score; the jig's corner radius is not modelled)
            "reach_mm": 1000 * float(np.mean(rec["reach"])) if rec["reach"] else None,
            "drag_ratio": float(np.sum(rec["fx"]) / max(len(rec["fx"]) * press, 1e-9)),
            "wall_normal_n": float(np.mean(rec["fn"])), "carriage_travel_mm": travel,
            "stalled": bool(travel < float((_opts(gc).get("stall") or {}).get("travel_fraction", 0.5)) * 1000 * drag)}


def _corner_ladder(family, params, reg, cal, cfg) -> dict | str:
    """The corner run at each tilt of `tips.corner.tilt_ladder_deg`; `corner` is the mean of the
    runs' corner terms (body-touch steps at zero), the other numbers per tilt."""
    gc = cfg["groups"]["tips"]
    cc = gc["corner"]
    out: dict = {}
    terms = []
    for tilt in [float(x) for x in cc.get("tilt_ladder_deg", [0.0])]:
        m, info = corner_model(family, params, reg, cal, cfg, tilt)
        r = _corner(m, info, gc)
        if isinstance(r, str):
            return f"{r} (tilt {tilt:g} deg)"
        terms.append(r["corner"])
        tag = f"{tilt:g}deg"
        out.update({f"corner_{k}_{tag}": v for k, v in r.items()})
        out["corner_strips"] = len(info["strips"])
        out["corner_cloth_mm"] = info["cloth_mm"]
    out["corner_row_fraction"] = float(np.mean(terms))
    out["corner_stalled"] = any(v for k, v in out.items() if k.startswith("corner_stalled_"))
    out["corner_body_touch"] = any(v > 0 for k, v in out.items() if k.startswith("corner_touch_fraction_"))
    return out


def bench_tips(family, params, reg, cal, cfg) -> BenchResult:
    """Plane run: patch area (d1) and the fitness; textured run: the force ratio (d2); for the
    families of `scoop.families` also the scoop run, whose lift fraction enters the fitness."""
    gc = cfg["groups"]["tips"]
    bi = family in (gc.get("both_ways") or {}).get("families", [])
    # options.pitch_lock_exempt: a brick exempt from the pitch hold-off (it rests on its stop by
    # design, `pitch_holdoff_exempt`) is dragged with the pitch hinge locked at zero, its face flat
    locked = pitch_locked(family, reg, gc)
    m, bed = tip_model(family, params, reg, cal, cfg, both=bi, lock_pitch=locked)
    flat = _drag(m, bed, gc)
    if isinstance(flat, str):
        return invalid(f"plane {flat}")
    mt, bed_t = tip_model(family, params, reg, cal, cfg, textured=True, both=bi, lock_pitch=locked)
    tex = _drag(mt, bed_t, gc)
    if isinstance(tex, str):
        return invalid(f"textured {tex}")
    two: dict = {}
    if bi:
        # bench.yaml tips.both_ways: the same runs proximal-first, where surface features run
        # into the throats under the raked spines; d2 is the textured ratio of that run
        flat_p = _drag(m, bed, gc, -1.0)
        if isinstance(flat_p, str):
            return invalid(f"plane proximal-first {flat_p}")
        tex_p = _drag(mt, bed_t, gc, -1.0)
        if isinstance(tex_p, str):
            return invalid(f"textured proximal-first {tex_p}")
        ml, bed_l = tip_model(family, params, reg, cal, cfg, textured=True, both=True, lock_pitch=True)
        lk = [_drag(ml, bed_l, gc, sgn) for sgn in (1.0, -1.0)]
        if any(isinstance(x, str) for x in lk):
            return invalid(f"textured, pitch locked: {next(x for x in lk if isinstance(x, str))}")
        sp = bed["spines"]
        two = {"lateral_to_normal_textured_distal_first": tex["ratio"],
               "lateral_to_normal_textured_proximal_first": tex_p["ratio"],
               "lateral_to_normal_plane_proximal_first": flat_p["ratio"],
               "anisotropy_textured": tex_p["ratio"] / max(tex["ratio"], 1e-9),
               "lateral_to_normal_locked_distal_first": lk[0]["ratio"],
               "lateral_to_normal_locked_proximal_first": lk[1]["ratio"],
               "anisotropy_spines": lk[1]["ratio"] / max(lk[0]["ratio"], 1e-9),
               "anisotropy_plane": flat_p["ratio"] / max(flat["ratio"], 1e-9),
               "patch_area_proximal_first_mm2": flat_p["area"],
               "frac_cells_above_half_mean_proximal_first": flat_p["frac_mean"],
               "spines": sp["n"], "spine_rake_deg": sp["rake_deg"], "spine_root_mm": sp["b"],
               "spine_hinge_nmm_per_rad": spine_hinge_nmm(cal.modulus_mpa("tpu95a"), bed["cells"][-1]["spine"])
               if sp["n"] else None}
        tex = tex_p
    if family in (gc.get("tread") or {}).get("families", []):
        # bench.yaml tips.tread: the pad on its pitch hinge, dragged distal-first (the wiping
        # stroke) over one ridge family at a time: ridges across the stroke, then along it;
        # `direction_deg` turns the lands against both. MuJoCo friction is isotropic, so the
        # difference comes from the lands and grooves meeting the ridges only.
        runs = []
        for mode in ("across", "along"):
            mp, bed_p = tip_model(family, params, reg, cal, cfg, textured=True, ridges=mode)
            runs.append(_drag(mp, bed_p, gc))
        if any(isinstance(x, str) for x in runs):
            return invalid(f"ridge pair: {next(x for x in runs if isinstance(x, str))}")
        tr = bed["tread"]
        two = {"lateral_to_normal_ridges_across": runs[0]["ratio"],
               "lateral_to_normal_ridges_along": runs[1]["ratio"],
               "anisotropy_tread": runs[0]["ratio"] / max(runs[1]["ratio"], 1e-9),
               "patch_area_ridges_across_mm2": runs[0]["area"], "patch_area_ridges_along_mm2": runs[1]["area"],
               "tread_contact_frac_built": tr["contact_frac_built"], "tread_land_frac_cells": tr["land_frac_cells"],
               "carriage_travel_ridges_across_mm": runs[0]["carriage_travel_mm"],
               "carriage_travel_ridges_along_mm": runs[1]["carriage_travel_mm"],
               "tread_land_mm": tr["land_mm"], "tread_groove_mm": tr["groove_mm"],
               "pad_friction": cal.pad_friction(family, bench_parts(family, params, reg, cfg)[0])}
    if family in (gc.get("bristle_rake") or {}).get("families", []):
        # bench.yaml tips.bristle_rake: the bristles on root hinges, the pad welded to the slide (as the
        # microspine pair), dragged both ways on the plane and on the ridge grid; metrics only
        pair = {}
        for tag, tx in (("plane", False), ("textured", True)):
            mr, bed_r = tip_model(family, params, reg, cal, cfg, textured=tx, both=True, lock_pitch=True, bristle_rake=True)
            rr = [_drag(mr, bed_r, gc, sgn) for sgn in (1.0, -1.0)]
            if any(isinstance(x, str) for x in rr):
                return invalid(f"rake pair ({tag}): {next(x for x in rr if isinstance(x, str))}")
            pair.update({f"lateral_to_normal_rake_{tag}_distal_first": rr[0]["ratio"],
                         f"lateral_to_normal_rake_{tag}_proximal_first": rr[1]["ratio"],
                         f"anisotropy_bristle_{tag}": rr[1]["ratio"] / max(rr[0]["ratio"], 1e-9),
                         f"carriage_travel_rake_{tag}_distal_first_mm": rr[0]["carriage_travel_mm"],
                         f"carriage_travel_rake_{tag}_proximal_first_mm": rr[1]["carriage_travel_mm"]})
        two = {**two, **pair, "bristle_rake_deg": bed_r["spines"]["rake_deg"],
               "bristle_hinge_nmm_per_rad": bed_r["spines"]["hinge_nmm"],
               "bristle_buckle_n": bed_r["spines"]["hinge_nmm"] / max(bed_r["spines"]["h"], 1e-9) * bed_r["spines"]["n"]}
    if "core" in bed:
        cs = bed["core"]
        two = {"core_stiffness_nmm": cs["total_nmm"], "core_inner_nmm": cs.get("inner_nmm", 0.0),
               "core_end_blocks_nmm": sum(b[2] for b in cs["blocks"]), "core_solid": cs["solid"],
               "core_height_mm": cs["hc_mm"], "post_buckle_n": cs["post_buckle_n"],
               # the press coupon on a flat with the pad's friction (`core_press_nmm`; the skin cannot shift freely)
               "core_press_platen_nmm": core_press_nmm(cs, cal.pad_friction(family, bench_parts(family, params, reg, cfg)[0])),
               "core_travel_plane_mm": flat.get("core_travel_mm"), "core_travel_textured_mm": tex.get("core_travel_mm")}
    if bed.get("leaf") is not None:
        lf = bed["leaf"]
        two = {**two, "pitch_locked": locked, "leaf_travel_limit_mm": lf["travel_mm"], "leaf_travel_mode": lf["mode"],
               "leaf_travel_plane_mm": flat.get("leaf_travel_mm"), "leaf_travel_textured_mm": tex.get("leaf_travel_mm"),
               "leaf_snapped_plane": bool((flat.get("leaf_travel_mm") or 0.0) > 0.5 * lf["travel_mm"]),
               **bistable_snap(bench_parts(family, params, reg, cfg)[0])}
    sc = gc.get("scoop") or {}
    scoop: dict = {}
    if family in sc.get("families", []):
        ms, start = scoop_model(family, params, reg, cal, cfg)
        r = _scoop_ladder(ms, start, sc)
        if isinstance(r, str):
            return invalid(r)
        scoop = {f"scoop_{k}" if k != "scoop" else "scoop_lift_fraction": v for k, v in r.items()}
    corner: dict = {}
    if family in (gc.get("corner") or {}).get("families", []):
        # bench.yaml tips.corner (version 7): the tip pressed into a 90 degree inside corner and
        # dragged along it, at each tilt of the ladder; its corner-row term enters the fitness
        r = _corner_ladder(family, params, reg, cal, cfg)
        if isinstance(r, str):
            return invalid(r)
        corner = r
    media: dict = {}
    if family in (gc.get("pick") or {}).get("families", []) or family in (gc.get("wipe_hold") or {}).get("families", []):
        from biogripper.sim.bench_media import media_metrics

        mr = media_metrics(family, params, reg, cal, cfg)
        if isinstance(mr, str):
            return invalid(mr)
        media = mr
    if family == "pad_miura":
        from biogripper.compiler.mjcf import miura as _mi

        pm = bench_parts(family, params, reg, cfg)[0]
        media.update({"miura_model": miura_model(gc), "miura_rows": len(_mi.rows(pm)),
                      "miura_rows_source": _mi.rows_source(pm),
                      "miura_folds": bool((bed.get("miura") or {}).get("folds", False))})
    parts = bench_parts(family, params, reg, cfg)
    grams, ref, cost = _cost_term(family, parts, reg, cal, cfg, params)
    w = fitness_weights(family, gc)
    op = _opts(gc)
    f_min = op.get("min_contact_fraction")
    hold = bool((op.get("pitch_hold_off") or {}).get("enabled", False)) and not pitch_holdoff_exempt(family, reg)
    cells = cells_term(flat, f_min, hold)
    rest = w["cost"] * (1 - cost) + w.get("scoop", 0.0) * scoop.get("scoop_lift_fraction", 0.0)
    rest += w.get("corner", 0.0) * corner.get("corner_row_fraction", 0.0)
    if "pick" in w or "hold" in w:   # pad_miura: the media runs (bench_media); absent for the other tips
        rest += w.get("pick", 0.0) * media.get("pick", 0.0) + w.get("hold", 0.0) * media.get("hold", 0.0)
    fit = w["cells"] * cells + rest
    # stall (options.stall): the run that gives d2 locked on the ridges; d2 takes the cap
    stall = {"stalled": stall_of(tex, gc), "stalled_plane": stall_of(flat, gc),
             "carriage_travel_textured_mm": tex["carriage_travel_mm"],
             "carriage_travel_plane_mm": flat["carriage_travel_mm"]}
    for k in ("ridges_across", "ridges_along"):
        if f"carriage_travel_{k}_mm" in two:
            stall[f"stalled_{k}"] = stall_of({"carriage_travel_mm": two[f"carriage_travel_{k}_mm"],
                                               "ratio": two[f"lateral_to_normal_{k}"]}, gc)
    d2 = tex["ratio"]
    if (op.get("stall") or {}).get("enabled", False) and stall["stalled"]:
        d2 = float((op.get("stall") or {}).get("ratio_cap", 2.0))
    # the fitness under each swept f, with and without the hold-off (metrics; the sweep of question 21)
    sweep = {f"fitness_f{round(100 * f):03d}{'_hold' if h else ''}":
             round(w["cells"] * cells_term(flat, f, h) + rest, 6) for f in SWEEP_F for h in (False, True)}
    sweep["fitness_hold"] = round(w["cells"] * cells_term(flat, None, True) + rest, 6)
    return BenchResult(round(fit, 6), flat["area"], d2, {
        "loaded_fraction": flat["loaded_fraction"], "on_stop_fraction": flat["on_stop_fraction"],
        "cells_term": cells, **stall, **sweep,
        "patch_area_mm2": flat["area"], "lateral_to_normal_textured": tex["ratio"],
        "lateral_to_normal_plane": flat["ratio"],
        "frac_cells_above_half_mean": flat["frac_mean"], "frac_cells_above_0_5n": flat["frac_thr"],
        "normal_n": flat["normal"], "contact_time_fraction": flat["contact_time"],
        "contact_time_fraction_textured": tex["contact_time"], "patch_area_textured_mm2": tex["area"],
        "contact_cells": len(bed["cells"]), "pitch_deg": flat["pitch_deg"], "pitch_deg_textured": tex["pitch_deg"],
        **scoop, **corner, **two, **media, "print_g": grams, "cost_ref_g": ref, "cost_norm": cost})


# ------------------------------------------------------------------ wrists bench


def wrist_model(family: str, params: dict, reg, cal: CalibParams, cfg: dict) -> mujoco.MjModel:
    gc = cfg["groups"]["wrists"]
    d = bench_design(family, params, cfg)
    s = math.sqrt(0.5)
    # mount +z (tool axis) along world +x: gravity lies in the bending plane of a flex wrist
    xml = build_mjcf(d, reg, cal, mount_pos=(0.0, 0.0, 0.5), mount_quat=(s, 0.0, s, 0.0))
    tcp = float(gc["tcp_mm"]) / 1000
    pay = (f'<body name="bench_payload" pos="0 0 {tcp:.6f}"><geom name="bench_payload" type="sphere" '
           f'size="0.02" mass="{float(gc["payload_kg"]):.6g}" contype="0" conaffinity="0" rgba="0.8 0.2 0.2 1"/>'
           f'<site name="bench_tcp" size="0.003"/></body>')
    # the mount is welded to the world here: build_mjcf excludes the mount and w_seg0 pair
    return mujoco.MjModel.from_xml_string(_inject(xml, "hub", pay))


def _wrist_joints(m) -> list[int]:
    return [j for j in range(m.njnt)
            if re.fullmatch(r"w_j\d+", mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_JOINT, j) or "")]


def _apply_tip_load(m, d, load_n: float) -> None:
    """Point load (world -z) at the TCP site, as a wrench on the payload body."""
    b = _id(m, mujoco.mjtObj.mjOBJ_BODY, "bench_payload")
    s = _id(m, mujoco.mjtObj.mjOBJ_SITE, "bench_tcp")
    F = np.array([0.0, 0.0, -load_n])
    d.xfrc_applied[:] = 0
    d.xfrc_applied[b, :3] = F
    d.xfrc_applied[b, 3:] = np.cross(d.site_xpos[s] - d.xipos[b], F)


def wrist_tendon_drive(params: dict, reg, cal: CalibParams, gc: dict | None = None) -> tuple[float, float, dict]:
    """(tendon pull limit N, moment arm m, record) of a tendon wrist from its own drive
    (`WristCAD.drive`, docs/decisions/2026-10-21-wrist-drive-sim.md): the wrist's `servo` (YAML
    default XL330) at its supply voltage over the drum radius per servo (7.0 mm on the XL330
    and XC330 horn, 11.5 mm on the XM430), and the largest offset of the template's tendon
    holes from the bending axis at the bench's 74 mm hub. The stall torque comes from `cal`
    (`hardware/servos.yaml`, a `params.yaml` override where one exists). `gc` is unused (the
    bench.yaml `tendon_drive` key, an XL330 on a 10 mm spool, is gone)."""
    from biogripper.compiler.cad.wrist import WristCAD

    p = with_defaults(Brick(type="wrist", params=dict(params)), reg["wrist"])
    p.setdefault("hub_diameter_mm", 74.0)
    g = WristCAD().drive(p)
    sv = cal.servo(g["servo"])
    f_pull = sv.stall_torque_nm / (g["drum_radius_mm"] / 1000)
    arm = g["arm_mm"] / 1000
    return f_pull, arm, {"drive_servo": g["servo"], "drum_radius_mm": g["drum_radius_mm"],
                         "stall_torque_nm": sv.stall_torque_nm, "supply_v": sv.supply_v,
                         "tendon_pull_n": f_pull, "tendon_arm_mm": 1000 * arm}


def bench_wrists(family, params, reg, cal, cfg) -> BenchResult:
    gc = cfg["groups"]["wrists"]
    m = wrist_model(family, params, reg, cal, cfg)
    d = mujoco.MjData(m)
    joints = _wrist_joints(m)
    dofs = [m.jnt_dofadr[j] for j in joints]
    qadr = [m.jnt_qposadr[j] for j in joints]
    mujoco.mj_forward(m, d)
    load = float(gc["tip_load_n"])
    # d1: lateral (world z) compliance at the TCP, linear at q = 0
    k = _joint_stiffness(m, joints)
    jacp = np.zeros((3, m.nv))
    mujoco.mj_jacSite(m, d, jacp, None, _id(m, mujoco.mjtObj.mjOBJ_SITE, "bench_tcp"))
    cols = jacp[2, dofs]
    comp = float(np.sum(cols ** 2 / np.maximum(k, 1e-12))) * 1000.0   # mm/N

    # load margin: torque to hold the loaded wrist straight against the actuator capacity;
    # mj_inverse gives gravity (payload included), the TCP load adds -J^T F
    d.xfrc_applied[:] = 0
    d.qacc[:] = 0
    mujoco.mj_inverse(m, d)
    tau = d.qfrc_inverse[dofs].copy() - jacp[:, dofs].T @ np.array([0.0, 0.0, -load])
    acts = [a for a in range(m.nu) if (mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_ACTUATOR, a) or "").startswith(("w_act_", "w_dxl"))]
    servo = any((mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_ACTUATOR, a) or "") == "w_dxl" for a in acts)
    needed = float(np.max(np.abs(tau)))
    if not acts:
        return _bench_passive_wrist(family, params, reg, cal, cfg, m, d, joints, tau, comp)
    drive: dict = {}
    if servo:
        a = acts[0]
        available = float(m.actuator_forcerange[a, 1])        # stall torque at the supply voltage
        lo, hi = m.actuator_ctrlrange[a]
        lift = (a, hi if tau[0] >= 0 else lo)   # command toward the side the load resists
    else:
        # available moment: the drive's tendon pull limit (the wrist servo's stall torque / its
        # drum radius, WristCAD.drive) times the moment arm of the template's tendon holes
        f_pull, arm, drive = wrist_tendon_drive(params, reg, cal, gc)
        available = f_pull * arm
        dense = np.zeros((m.nu, m.nv))
        mujoco.mju_sparse2dense(dense, d.actuator_moment, d.moment_rownnz, d.moment_rowadr, d.moment_colind)
        best = None
        for a in acts:
            mom = dense[a, dofs]   # carries the gear: N m per joint at ctrl 1
            agree = float(np.sum(np.sign(mom) == np.sign(tau)))   # the tendon that holds the load
            if best is None or agree > best[0]:
                best = (agree, a, float(np.max(np.abs(mom))))
        _, a, mom_max = best
        # the bend run uses the same available moment: scale the MJCF tendon's gear
        for b_ in acts:
            m.actuator_gear[b_, 0] *= available / max(mom_max, 1e-12)
        lift = (a, 1.0)
    margin = float(min(1.0, available / needed)) if needed > 0 else 1.0
    need = needed / available if available > 0 else float("inf")

    # d2: bend reached at full effort against the load
    mujoco.mj_resetData(m, d)
    a, u = lift
    n = int(gc["settle_steps"])
    mujoco.mj_forward(m, d)
    for kk in range(n):
        _apply_tip_load(m, d, load)
        d.ctrl[:] = 0
        d.ctrl[a] = u * min(1.0, (kk + 1) / (n / 3))
        mujoco.mj_step(m, d)
    bad = _stable(d)
    if bad:
        return invalid(f"bend run {bad}", lateral_compliance_mm_per_n=comp, load_margin=margin)
    # bend against the load: the lifting direction is the sign of the holding torque; a wrist
    # that sags under the load reaches 0
    tilt = float(np.sign(tau[0]) * np.degrees(np.sum(d.qpos[qadr])))
    bend = max(0.0, tilt)
    parts = bench_parts(family, params, reg, cfg)
    grams, ref, cost = _cost_term(family, parts, reg, cal, cfg, params)
    w = gc["fitness"]
    fit = w["margin"] * margin + w["cost"] * (1 - cost)
    return BenchResult(round(fit, 6), comp, bend, {
        "lateral_compliance_mm_per_n": comp, "max_bend_deg": bend, "load_margin": margin,
        "torque_needed_nm": [float(t) for t in tau], "moment_needed_nm": needed, "moment_available_nm": available,
        "capacity_ratio": float(need), **drive,
        # signed: the wrist's summed tilt at full effort under the load, negative when it sags
        # (d2 clips it at 0; 2026-10-21, docs/decisions/2026-10-21-wrist-drive-sim.md)
        "tilt_under_load_deg": tilt,
        "print_g": grams, "cost_ref_g": ref, "cost_norm": cost})


def axial_curve(m, strains: np.ndarray, height_mm: float) -> np.ndarray | None:
    """Force against compression of the axial slide `w_axial` (N, positive resisting
    compression) at the given strains of `height_mm`, read from the model's passive forces
    (joint spring and tendon springs) at rest elsewhere; None when the model has no slide."""
    j = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "w_axial")
    if j < 0:
        return None
    d = mujoco.MjData(m)
    out = []
    for e in strains:
        d.qpos[:] = m.qpos0
        d.qvel[:] = 0
        d.qpos[m.jnt_qposadr[j]] = float(e) * height_mm / 1000
        mujoco.mj_forward(m, d)
        out.append(-float(d.qfrc_passive[m.jnt_dofadr[j]]))
    return np.array(out)


def passive_moment(m, joint: int, q: float) -> float:
    """Restoring moment of the model's passive springs (joint stiffness and fixed-tendon
    springs) on hinge `joint` held at angle `q`, every other coordinate at rest, N m."""
    d = mujoco.MjData(m)
    d.qpos[:] = m.qpos0
    d.qpos[m.jnt_qposadr[joint]] = q
    mujoco.mj_forward(m, d)
    return -float(d.qfrc_passive[m.jnt_dofadr[joint]])


def tilt_curve(m, joint: int, moments: np.ndarray, steps: int, k_ref: tuple[float, float]) -> np.ndarray:
    """Measured moment-angle curve of a tilt hinge: gravity off, the moment applied on the
    hinge (qfrc_applied) in quasi-static steps, the angle read after `steps` at each level
    (degrees). Loading only; the model has no hysteresis. The bench rig adds a damper on the
    hinge for the run, 2 sqrt(sqrt(k_s k_c) I) with I the hinge's inertia and (k_s, k_c) =
    `k_ref` (N m/rad), so both branches settle within a level (the hinge's own damping leaves
    the 300 g payload ringing); the model's damping is restored afterwards."""
    gravity = m.opt.gravity.copy()
    dof = m.jnt_dofadr[joint]
    damping = float(m.dof_damping[dof])
    m.opt.gravity[:] = 0
    try:
        d = mujoco.MjData(m)
        mujoco.mj_forward(m, d)
        full = np.zeros((m.nv, m.nv))
        mujoco.mj_fullM(m, d, full)
        inertia = float(full[dof, dof])
        m.dof_damping[dof] = damping + 2 * math.sqrt(math.sqrt(k_ref[0] * k_ref[1]) * inertia)
        out, prev = [], 0.0
        for M in moments:
            for s in range(steps):   # ramp to the level over the first half, then hold
                d.qfrc_applied[dof] = prev + (float(M) - prev) * min(1.0, (s + 1) / (0.5 * steps))
                mujoco.mj_step(m, d)
            prev = float(M)
            out.append(math.degrees(float(d.qpos[m.jnt_qposadr[joint]])))
        bad = _stable(d)
        if bad:
            raise RuntimeError(f"tilt curve {bad}")
        return np.array(out)
    finally:
        m.opt.gravity[:] = gravity
        m.dof_damping[dof] = damping


def knee_moment(moments: np.ndarray, angles_deg: np.ndarray) -> tuple[float, float, float]:
    """Knee of a two-branch moment-angle curve: lines fitted to the first and last third of the
    points, the moment where they cross. Returns (knee N m, stiff slope, soft slope N m/rad)."""
    n = len(moments)
    a = np.radians(angles_deg)
    k = max(2, n // 3)
    s1, b1 = np.polyfit(a[:k], moments[:k], 1)
    s2, b2 = np.polyfit(a[-k:], moments[-k:], 1)
    if abs(s1 - s2) < 1e-12:
        return float("nan"), float(s1), float(s2)
    x = (b2 - b1) / (s1 - s2)
    return float(s1 * x + b1), float(s1), float(s2)


def _buckle_metrics(family, params, reg, cal, tc: dict, m, joint: int, stop: float, q_load, tau) -> dict:
    """bench.yaml `wrists.tilt_curve` (wrist_buckle_ring): the law's buckling moment and angle,
    the measured moment-angle curve of hinge w_j0 (`tilt_curve`) from 0 to M_hi = min(
    `max_threshold_ratio` M_th, M_th + `stop_fraction` k_c (stop - q_th)) in `points` levels, its
    knee (`knee_moment`) and both slopes, and on which branch the D5 load leaves the wrist."""
    p = with_defaults(Brick(type=family, params=dict(params)), reg[family])
    law = cal.buckle_ring_law(p)
    ks, kc = law["k_stiff_nmm_per_rad"] / 1000, law["k_soft_nmm_per_rad"] / 1000
    m_th = law["threshold_nmm"] / 1000
    q_th = m_th / ks
    # static equilibrium of the law under the holding torque of the D5 load (the load run's
    # snapshot rings: the hinge is underdamped and a step load overshoots past the knee)
    t = float(np.max(np.abs(tau)))
    q_static = t / ks if t <= m_th else min(stop, q_th + (t - m_th) / max(kc, 1e-12))
    out = {"buckle_threshold_nm": m_th, "buckle_threshold_deg": math.degrees(q_th),
           "tilt_stiffness_soft_nm_per_rad": kc, "buckled_under_load": bool(t > m_th),
           "bend_static_deg": math.degrees(q_static),
           "bend_load_run_beyond_knee": bool(np.max(np.abs(q_load)) > q_th)}
    if q_th >= stop:
        out.update({"tilt_curve_moment_nm": None, "tilt_curve_deg": None, "buckle_knee_nm": None})
        return out
    m_hi = min(float(tc.get("max_threshold_ratio", 3.0)) * m_th,
               m_th + float(tc.get("stop_fraction", 0.8)) * kc * (stop - q_th))
    # levels: about half below 0.9 M_th, the rest from 15 % of the soft span past M_th to M_hi,
    # so the first and the last third of the points each lie on one branch
    n = int(tc.get("points", 15))
    n_lo = (n + 1) // 2
    moments = np.concatenate([np.linspace(0.0, 0.9 * m_th, n_lo),
                              np.linspace(m_th + 0.15 * (m_hi - m_th), m_hi, n - n_lo)])
    ang = tilt_curve(m, joint, moments, int(tc.get("steps", 600)), (ks, kc))
    knee, s1, s2 = knee_moment(moments, ang)
    out.update({"tilt_curve_moment_nm": [round(float(v), 5) for v in moments],
                "tilt_curve_deg": [round(float(v), 4) for v in ang], "buckle_knee_nm": knee,
                "tilt_curve_stiff_nm_per_rad": s1, "tilt_curve_soft_nm_per_rad": s2})
    return out


def _bench_passive_wrist(family, params, reg, cal, cfg, m, d, joints, tau, comp) -> BenchResult:
    """Passive wrist (no actuator: `wrist_cross_flexure`, `wrist_waterbomb`) under the D5 load.
    d1 the lateral compliance at the TCP (as for the others); d2 the bend under the load,
    degrees (the deflection of the loaded wrist after `settle_steps`, the sum of the tilt
    hinges, capped by their stops). Margin = min(1, k range / needed) per tilt hinge: the
    spring moment at the hard stop against the torque that holds the loaded wrist straight,
    so 1 means the load does not drive the wrist onto its stop. A wrist with the axial slide
    also reports its force-against-compression curve (metrics `axial_*`)."""
    gc = cfg["groups"]["wrists"]
    qadr = [m.jnt_qposadr[j] for j in joints]
    load = float(gc["tip_load_n"])
    k = np.array([m.jnt_stiffness[j] for j in joints])
    stop = np.array([m.jnt_range[j, 1] for j in joints])
    # spring moment at the stop from the model's passive forces (joint spring plus any branch
    # tendon): k x stop for a linear hinge, the knee law of wrist_buckle_ring
    avail = np.array([passive_moment(m, j, float(s)) for j, s in zip(joints, stop, strict=True)])
    margins = [min(1.0, a / abs(t)) if abs(t) > 1e-9 else 1.0 for a, t in zip(avail, tau, strict=True)]
    margin = float(min(margins))
    mujoco.mj_resetData(m, d)
    mujoco.mj_forward(m, d)
    for _ in range(int(gc["settle_steps"])):
        _apply_tip_load(m, d, load)
        mujoco.mj_step(m, d)
    bad = _stable(d)
    if bad:
        return invalid(f"load run {bad}", lateral_compliance_mm_per_n=comp, load_margin=margin)
    q = d.qpos[qadr]
    bend = float(abs(np.degrees(np.sum(q))))
    metrics = {"lateral_compliance_mm_per_n": comp, "max_bend_deg": bend, "load_margin": margin,
               "torque_needed_nm": [float(t) for t in tau], "moment_needed_nm": float(np.max(np.abs(tau))),
               "moment_available_nm": float(np.min(avail)), "tilt_stiffness_nm_per_rad": float(k[0]),
               "tilt_stop_deg": float(np.degrees(stop[0])), "kind": "passive"}
    ja = _id(m, mujoco.mjtObj.mjOBJ_JOINT, "w_axial")
    if ja >= 0:
        p = with_defaults(Brick(type=family, params=dict(params)), reg[family])
        sc = (gc.get("axial") or {})
        lo, hi = (float(v) for v in sc.get("plateau_strain", [0.1, 0.6]))
        e = np.linspace(0.0, float(sc.get("max_strain", 0.7)), int(sc.get("points", 15)))
        f = axial_curve(m, e, float(p["height_mm"]))
        win = (e >= lo - 1e-9) & (e <= hi + 1e-9)
        mean = float(np.mean(f[win]))
        metrics.update({"axial_strain": [round(float(v), 4) for v in e], "axial_force_n": [round(float(v), 4) for v in f],
                        "axial_plateau_n": mean,
                        "axial_band_pct": float(100 * np.max(np.abs(f[win] - mean)) / mean) if mean > 0 else float("nan"),
                        "axial_compression_under_load_mm": 1000 * float(d.qpos[m.jnt_qposadr[ja]])})
    tc = gc.get("tilt_curve") or {}
    if family in tc.get("families", []):
        metrics.update(_buckle_metrics(family, params, reg, cal, tc, m, joints[0], float(stop[0]), q, tau))
    parts = bench_parts(family, params, reg, cfg)
    grams, ref, cost = _cost_term(family, parts, reg, cal, cfg, params)
    w = gc["fitness"]
    fit = w["margin"] * margin + w["cost"] * (1 - cost)
    metrics.update({"print_g": grams, "cost_ref_g": ref, "cost_norm": cost})
    return BenchResult(round(fit, 6), comp, bend, metrics)


# ------------------------------------------------------------------ entry point


_BENCHES = {"segments": bench_segments, "tips": bench_tips, "wrists": bench_wrists}


def bench(family: str, params: dict, cal: CalibParams, *, reg: dict[str, BrickSpec] | None = None,
          cfg: dict | None = None) -> BenchResult:
    """Constraints, then the family group's scene. Never raises for a bad parameter vector:
    the result is `valid=False` with the reason."""
    t0 = time.perf_counter()
    reg = reg if reg is not None else _registry()
    cfg = cfg or load_bench_config()
    g = group_of(family, cfg)
    errs = brick_errors(family, params, reg, cfg)
    if errs:
        return invalid("; ".join(errs))
    parts = bench_parts(family, params, reg, cfg)
    if family == "tip_corner_scraper":
        # form tooth (2026-11-16): the validator checks the tip on the bench design's section, the
        # corner run builds it on the bench section (tips.height_mm); a lip whose neck does not fit
        # there would be simulated as the rigid wedge, so it is invalid here
        from biogripper.compiler.cad.tips import TipCornerScraperCAD

        ng = TipCornerScraperCAD().neck_geometry(parts[0])
        if ng is not None and not ng.get("fits"):
            return invalid(f"tip_corner_scraper: no neck fits on the {parts[0][TIP_H_KEY]:g} mm bench section "
                           f"({ng.get('reason')})")
    reasons, dfm = quick_dfm(family, parts, reg, cfg)
    if reasons:
        return invalid("; ".join(reasons), dfm=dfm)
    try:
        r = _BENCHES[g](family, params, reg, cal, cfg)
    except Exception as e:  # noqa: BLE001  a model that does not compile is an invalid candidate
        return invalid(f"bench error {type(e).__name__}: {str(e)[:200]}")
    r.metrics["ms"] = round(1000 * (time.perf_counter() - t0), 1)
    if r.valid and not (np.isfinite(r.d1) and np.isfinite(r.d2) and np.isfinite(r.fitness)):
        return invalid("non-finite descriptor or fitness", **r.metrics)
    return r


@functools.lru_cache(maxsize=1)
def _registry() -> dict[str, BrickSpec]:
    return load_registry()
