"""Calibration coupons of plan Task 18: expand, build, group onto plates.

Decision `docs/decisions/2026-10-20-calibration-coupons.md`. Inputs:

- `hardware/calibration/coupons.yaml`: the fixed coupons (tip_nail_scoop, pad_microspine,
  wrist_cross_flexure, wrist_waterbomb, wrist_buckle_ring, rolling_contact, link_loop);
- `experiments/bricks/<family>/elites.yaml`: the three calibration elites of every per-brick
  archive (Task 14b), each built as on its bench (`sim.bench.bench_design`: a six-segment
  cantilever on a petg root with a pad_plain tip for segments; the tip alone for tips; the wrist
  brick alone for wrists);
- the fixed pieces of the plan and spec section 7 that no entry covers yet (`EXTRA`): flexure
  hinges at 0.4, 0.6 and 0.8 mm, a bead string of eight, a ratchet strip, the vertebra elites
  with the intervertebral lock, the strip tensile coupon (sim-engineer, 2026-10-19,
  `experiments/calibration/first-finger-sim-curl.md`), the wiping coupon (the parallel-pinch
  control design ee87183ac012 of `experiments/sim/2026-10-16-wipe-slip/`) and the clearance bars;
- per MJCF joint key of the vertebra (`default` -> `joint_stiffness_law.vertebra.factor`,
  `half_round_lock` -> `.half_round_lock`), a fitting coupon `vertebra_<fw|hrl>` and a held-out
  check `vertebra_<fw|hrl>_check` from the vertebra archive, each only when no calibration elite
  takes that role (`vertebra_key_coupons`, docs/decisions/2026-11-05-vertebra-half-round-lock-coupon.md,
  docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md); the `default` key's check is the
  archive elite farthest in descriptor cells from its fit; a lock key is fitted on its most
  responsive candidate (coupon or archive, in the joint's majority material, `vertebra_hrl_fit`
  when from the archive) and checked on the most responsive other coupon at 5 % or more, else the
  next archive candidate (`key_doubling_response`; docs/decisions/2026-11-10-coupon-plate-pass-v9.md);
- the measurement fixtures of `fixtures.py`.

Held-out coupon per archive family: the medoid of the three elites in bin coordinates (the
"middle one in descriptor space" of Task 18 Step 1); fixed entries keep their `held_out`.

Restricted bricks are never built here: a restricted family (and any coupon whose design is
restricted) is listed in `skipped` with the reason; its coupons are the restricted compile
path's job (`assets/restricted/out/`), outside this command.

`build_coupons(out)` writes one folder per plate group under `out/` (`compile.json` with every
part of the group, named `<coupon id>__<part>`), and `out/coupons.json` (the manifest: coupons,
parts, predictions, held-out flags, skipped). `biogripper coupons build --slice` then runs
`biogripper slice` and the DfM critic on each group (one plate per material, more when they do
not fit 300 x 300 mm).
"""

from __future__ import annotations

import json
import math
import pathlib
import shutil
import tempfile
from dataclasses import asdict, dataclass, field
from typing import Any

import yaml

from biogripper.grammar.effective import fill_fraction

from .base import (
    DENSITY,
    CompileResult,
    PartRecord,
    export_part,
    load_cad,
    slicer_settings,
)
from .fixtures import FIXTURES, ORIENT

COUPONS_YAML = pathlib.Path("hardware/calibration/coupons.yaml")
BRICKS_DIR = pathlib.Path("experiments/bricks")
WIPE_DESIGN = pathlib.Path("experiments/sim/2026-10-16-wipe-slip/control_rq85_pinch.json")
LINK_CARRIER = pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json")
DEFAULT_OUT = pathlib.Path("build/coupons")
# plate groups: printable tonight, and the Dynamixel housings held until the servo drawings
# and the inventory (status pending_drawing, estimate dimensions in hardware/servos.yaml)
HOLD_FAMILIES = {"dxl_joint": "pending_drawing: servo pocket from datasheet estimates (hardware/servos.yaml); print after the Task 26 Step 0 inventory",
                 "dxl_wrist": "pending_drawing: servo pocket from datasheet estimates (hardware/servos.yaml); print after the Task 26 Step 0 inventory"}
RESTRICTED_SKIP = "restricted brick: coupons only through the restricted compile path under assets/restricted/out/, not built here"
SKIP_PARTS = ("_spool",)   # the press and tendon tests pull the tendon by hand on the hanging scale
NAIL_CARRIER_VARIANT = "nail_rigid_petg"   # the carrier's own tips (coupons.yaml: first variant)


@dataclass
class Coupon:
    id: str
    family: str
    source: str                     # elite | fixed | extra | archive (vertebra_key_coupons)
    test: str                       # press | tip_drag | moment_angle | force_compression | ...
    params: dict = field(default_factory=dict)
    held_out: bool = False
    group: str = "main"
    prediction: dict = field(default_factory=dict)
    fits: str = ""
    design_id: str | None = None
    parts: list[str] = field(default_factory=list)
    note: str = ""


# --------------------------------------------------------------------------- expansion


def _medoid(cells: list[list[int]]) -> int:
    best, arg = math.inf, 0
    for i, a in enumerate(cells):
        s = sum(math.dist(a, b) for b in cells)
        if s < best - 1e-12:
            best, arg = s, i
    return arg


def _group_of(family: str) -> str:
    from biogripper.sim.bench import group_of

    return group_of(family)


def _law_target(family: str, params: dict) -> str:
    if family == "vertebra" and params.get("joint") == "half_round_lock":
        return "joint_stiffness_law.vertebra.half_round_lock"
    if family == "rolling_contact":
        return "joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default"
    if family == "dxl_joint":
        return f"servos.{params.get('servo', 'xl330_m288')}.kp_nm_per_rad"
    return f"joint_stiffness_law.{family}.factor"


# the segment bench's noise floor on version 9 (docs/decisions/2026-11-09-bench-v9-segments.md):
# per comparison the coupon choice rests on, whether the measured fitness ranges support it
NOISE_RANKS = pathlib.Path("experiments/calibration/noise-floor-v9/bench-noise-floor-ranks.csv")


def noise_ties(path: pathlib.Path | None = NOISE_RANKS) -> dict[tuple[str, int], list[dict]]:
    """{(family, eval): comparisons} of the noise-floor file whose coupon side (`a`) is not
    supported by the measured ranges (`supported_measured` 0): ties within the noise. Each
    comparison keeps the stored fitness of `a`, so a caller can check it is still the same elite
    (a later archive re-run reuses eval indices for other parameters)."""
    import csv
    import re

    out: dict[tuple[str, int], list[dict]] = {}
    if path is None or not pathlib.Path(path).exists():
        return out
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            if str(r.get("supported_measured")) != "0":
                continue
            m = re.search(r"([a-z0-9_]+):eval(\d+)", r["a"])
            if not m:
                continue
            out.setdefault((m.group(1), int(m.group(2))), []).append(
                {"comparison": r["comparison"], "b": r["b"].split()[-1], "stored_a": float(r["stored_a"]),
                 "gap": float(r["stored_gap"]), "reverses": str(r["order_kept_on_means"]) == "0"})
    return out


def _tie_note(e: dict, fam: str, ties: dict, path: pathlib.Path | None) -> str:
    rows = [t for t in ties.get((fam, int(e.get("eval", -1))), [])
            if abs(t["stored_a"] - float(e.get("fitness", math.nan))) <= 1e-5]
    if not rows:
        return ""
    parts = [f"{t['comparison']} against {t['b']} (gap {t['gap']:.4f}"
             f"{', reverses on the perturbed means' if t['reverses'] else ''})" for t in rows]
    return (f"tie within the measured noise: {'; '.join(parts)}; kept for determinism (the bench "
            f"resolves it the same way every run; another elite would be a coupon of about the same "
            f"fitness), source {path}")


def elite_coupons(bricks_dir: pathlib.Path = BRICKS_DIR, reg: dict | None = None,
                  noise_ranks: pathlib.Path | None = NOISE_RANKS) -> list[Coupon]:
    """Three calibration elites per archive family (the medoid held out). An elite whose choice
    the noise floor (`noise_ranks`) does not support carries a tie note (`noise_ties`)."""
    ties = noise_ties(noise_ranks)
    out: list[Coupon] = []
    for f in sorted(bricks_dir.glob("*/elites.yaml")):
        d = yaml.safe_load(f.read_text())
        fam = d["family"]
        elites = d.get("calibration_elites") or []
        if not elites:
            continue
        # the medoid of three is held out; with two, the second (fit on one, check on the other);
        # with one, nothing is held out (2026-10-20: jamming_string has two calibration elites)
        held = _medoid([e["cell"] for e in elites]) if len(elites) >= 3 else (1 if len(elites) == 2 else -1)
        g = d.get("group") or _group_of(fam)
        for k, e in enumerate(elites):
            m = e.get("metrics") or {}
            cid = f"{fam}_e{k + 1}"
            if g == "segments":
                pred = {"tip_stiffness_n_per_mm": m.get("tip_stiffness_n_per_mm", e.get("d1")),
                        "curl_deg_at_60pct": m.get("curl_deg", e.get("d2")),
                        "enclosing_force_n": m.get("enclosing_force_n")}
                test = "servo_torque" if fam == "dxl_joint" else "press"
                fits = _law_target(fam, e["params"])
            elif g == "tips":
                pred = {"patch_area_mm2": m.get("patch_area_mm2", e.get("d1")),
                        "lateral_to_normal_textured": m.get("lateral_to_normal_textured", e.get("d2")),
                        "lateral_to_normal_plane": m.get("lateral_to_normal_plane")}
                test, fits = "tip_drag", f"pad_friction.{fam}"
                mat = str(e["params"].get("material") or "tpu95a")
                if fam == "tip_corner_scraper" and mat != "tpu95a":
                    # a PETG lip's geom takes segment_friction.<material> (CalibParams.pad_friction), so
                    # its drag says nothing about the TPU value pad_friction.tip_corner_scraper; reported,
                    # not fitted (2026-11-17, docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md)
                    fits = (f"none: a {MAT_TEXT.get(mat, mat)} lip takes segment_friction.{mat} in the MJCF "
                            "(CalibParams.pad_friction); drag reported against it, not fitted here")
            else:
                pred = {"lateral_compliance_mm_per_n": m.get("lateral_compliance_mm_per_n", e.get("d1")),
                        "bend_deg_under_load": m.get("max_bend_deg", e.get("d2")),
                        "tilt_stiffness_nm_per_rad": m.get("tilt_stiffness_nm_per_rad"),
                        "moment_available_nm": m.get("moment_available_nm")}
                test = "servo_torque" if fam == "dxl_wrist" else "moment_angle"
                fits = (f"servos.{e['params'].get('servo')}.kp_nm_per_rad" if fam == "dxl_wrist"
                        else ("joint_stiffness_nmm_per_rad.wrist.tpu95a.default" if fam == "wrist"
                              else f"joint_stiffness_law.{fam}.factor"))
            pred = {k2: (round(float(v), 6) if isinstance(v, (int, float)) else v)
                    for k2, v in pred.items() if v is not None}
            pred["cell"] = e["cell"]
            note = "; ".join(x for x in (HOLD_FAMILIES.get(fam, ""), _tie_note(e, fam, ties, noise_ranks)) if x)
            out.append(Coupon(id=cid, family=fam, source="elite", test=test, params=dict(e["params"]),
                              held_out=(k == held), group=HOLD_FAMILIES.get(fam) and "hold" or "main",
                              prediction=pred, fits=fits, note=note))
    return out


# the params.yaml leaf each fixed coupon entry's `fits:` text names (the first one; the others
# are the MJCF fits of biogripper/sim/calibrate.py)
FIXED_FITS = {"wrist_cross_flexure": "joint_stiffness_law.wrist_cross_flexure.factor",
              "wrist_waterbomb": "wrist_axial_force.wrist_waterbomb.plateau_n",
              "wrist_buckle_ring": "joint_stiffness_law.wrist_buckle_ring.factor",
              "rolling_contact": "joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default",
              "link_loop": "link_loop eye_clearance_mm default (brick YAML, by pick)",
              "coupler": "CouplerCAD.equalise_mm (YOKE_TILT_DEG); the coupler load share in the MJCF"}


def _fixed_fits(fam: str, ent: dict, tip: dict) -> str:
    """What a fixed tip coupon fits (coupons.yaml `coupons.<fam>`)."""
    if fam == "tip_nail_scoop":
        return "pick success; joint_stiffness_law.tip_nail_scoop.factor from the hinge run"
    if fam in ("pad_core", "pad_miura", "tip_bistable", "tip_corner_scraper"):    # press (2026-10-20), pick and snap (2026-10-21), corner wipe (2026-10-26)
        return str(ent.get("fits", ""))
    if tip["type"] == "pad_tread":                          # 2026-10-20 pad_tread template
        return f"pad_tread_friction_multiplier.{(tip.get('params') or {}).get('pattern', 'knurl')}"
    return f"pad_friction.{tip['type']}"


# test of each fixed tip entry (coupons.yaml `coupons.<fam>`); the others are `tip_drag`.
# pad_miura: picks with two pads on the 2F-85 (two tip holders), 2026-10-21; tip_bistable: the
# snap press and cycles, 2026-10-21; tip_corner_scraper: pairs on the nail carrier wiping the S4
# corner and the S2 rim against a pad_plain pair, 2026-10-26 (docs/decisions/2026-10-26-tip-corner-scraper.md)
FIXED_TESTS = {"tip_nail_scoop": "pick", "pad_core": "force_compression", "pad_miura": "pick",
               "tip_bistable": "snap", "tip_corner_scraper": "corner_wipe"}
PAIR_TESTS = ("pick", "corner_wipe")      # two copies of the tip, one per finger of the carrier


def _fixed_entries(doc: dict) -> list[Coupon]:
    out: list[Coupon] = []
    for fam, ent in (doc.get("coupons") or {}).items():          # tip_nail_scoop, pad_microspine
        for v in ent.get("variants", []):
            tip = v["tip"]
            out.append(Coupon(id=v["id"], family=tip["type"], source="fixed",
                              test=FIXED_TESTS.get(fam, "tip_drag"),
                              params=dict(tip.get("params") or {}), held_out=v["id"] == ent.get("held_out"),
                              fits=_fixed_fits(fam, ent, tip),
                              note=f"coupons.yaml coupons.{fam}"))
    for fam in ("wrist_cross_flexure", "wrist_waterbomb", "wrist_buckle_ring", "rolling_contact",
                "link_loop", "coupler"):
        ent = doc.get(fam)
        if not ent:
            continue
        kind = (ent.get("measure") or {}).get("kind", "inspection") if isinstance(ent.get("measure"), dict) else "inspection"
        if fam == "link_loop":
            kind = "link_loop"
        for c in ent.get("coupons", []):
            out.append(Coupon(id=c["id"], family=fam, source="fixed", test=kind,
                              params=dict(c.get("params") or {}), held_out=c["id"] == ent.get("held_out"),
                              fits=FIXED_FITS.get(fam, ""),
                              prediction={"text": str((ent.get("measure") or {}).get("prediction", ""))}
                              if isinstance(ent.get("measure"), dict) and (ent.get("measure") or {}).get("prediction") else {},
                              note=f"coupons.yaml {fam}"))
    return out


def extra_coupons() -> list[Coupon]:
    """Fixed pieces of the plan and spec section 7 that coupons.yaml has no entry for yet."""
    out = [Coupon(id=f"fx_h{int(h * 10):02d}", family="flexure", source="extra", test="press",
                  params={"hinge_mm": h, "material": "tpu95a"}, held_out=h == 0.6,
                  fits="joint_stiffness_law.flexure.factor",
                  note="spec section 7: flexure hinges at 0.4, 0.6 and 0.8 mm (six-segment cantilever, TPU 95A)")
           for h in (0.4, 0.6, 0.8)]
    out.append(Coupon(id="js_b8", family="jamming_string", source="extra", test="inspection",
                      params={"bead_count": 8}, fits="none: threading, bead slide and the breakaway moment on the hanging scale (reported; the elites fit the factor)",
                      note="plan Task 18 Step 1: a bead string of eight (one segment at the YAML defaults)"))
    out.append(Coupon(id="js_b8_collar", family="jamming_string", source="extra", test="inspection",
                      params={"bead_count": 8, "material": "pla", "collar": "tpu"},
                      fits="none: stiffness gain per newton of tendon tension, jammed against free, with and without collars (reported)",
                      note="2026-10-20 batch-3 merge variants (Westermann 2025): PLA beads with TPU 95A collars; "
                           "the source's 20 N pretension floor and 0.48 to 1.95 N m/rad over 1 to 80 N are 83A collars"))
    out.append(Coupon(id="ratchet_default", family="ratchet", source="extra", test="ratchet",
                      params={}, note="plan Task 18 Step 1: a ratchet strip and pawl at the YAML defaults"))
    out.append(Coupon(id="ratchet_release", family="ratchet", source="extra", test="ratchet",
                      params={"release": "cable_pawl", "material": "petg"},
                      note="2026-10-20 batch-3 merge variants (Broers and Armanini 2024): the cable-pulled pawl; "
                           "release force on the hanging scale (source 1.6 to 2.6 N), hold force with the cable slack"))
    out.append(Coupon(id="strip_tensile", family="return_strip", source="extra", test="tensile",
                      params={"width_mm": 6.0, "thickness_mm": 3.5, "material": "tpu95a"},
                      fits="antagonist_modulus_mpa.tpu95a",
                      note="sim-engineer 2026-10-19 (experiments/calibration/first-finger-sim-curl.md): "
                           "strip-modulus fit from a tensile coupon of the 6 x 3.5 mm strip; three specimens"))
    out.append(Coupon(id="wipe_pinch", family="wipe", source="extra", test="wipe",
                      fits="media.pad_friction, media.pad_young_pa",
                      note="spec section 7 and plan Task 18 Step 5b: the parallel-pinch control design "
                           "(experiments/sim/2026-10-16-wipe-slip/control_rq85_pinch.json) holding the "
                           "microfibre cloth folded in eight (tasks.PAD_FOLD), pressed on the flat tile at 3, 5 and 8 N"))
    for m in ("pla", "petg", "tpu95a"):
        out.append(Coupon(id=f"clearance_{m}", family="interface", source="extra", test="clearance",
                          params={"material": m}, fits="fit classes (hardware/interfaces)",
                          note="plan Task 18 Step 1: clearance pieces 0.15, 0.20, 0.25, 0.30 mm for the pin and insert fits"))
    return out


HRL_ID = "vertebra_hrl_fit"   # the archive fit of the lock key (2026-11-10; "vertebra_hrl" on 2026-11-05)
HRL_KEY = "joint_stiffness_law.vertebra.half_round_lock"
TRANCHE1_MATERIALS = ("pla", "tpu95a")   # tranche 1 prints PLA and TPU 95A only (no spool swap)
MAT_TEXT = {"pla": "PLA", "tpu95a": "TPU 95A", "petg": "PETG"}


def lock_check(cs: list[Coupon], base_id: str | None = None) -> str:
    """What a `vertebra_e*_lock` coupon checks, from the coupon list itself (`expand` writes it
    into the `_lock` coupons' note and `prediction["check"]`): the coupons that fit
    `joint_stiffness_law.vertebra.half_round_lock` (`fits == HRL_KEY`, not held out) and its
    held-out coupons. `base_id`: the lock coupon's own elite, flagged when it is one of the
    fitting coupons (the lock variant then checks the factor on the geometry it was fitted on).
    Generated so the text cannot name a coupon the selection no longer makes (the 2026-11-09
    bench v9 re-run dropped vertebra_hrl while the constant still named it)."""
    fit = sorted(c.id for c in cs if c.fits == HRL_KEY and not c.held_out)
    held = sorted(c.id for c in cs if c.fits == HRL_KEY and c.held_out)
    txt = f"fitted on {', '.join(fit)}" if fit else "no coupon fits it, it keeps its default-law value"
    if held:
        txt += f"; its held-out coupon {', '.join(held)}"
    if base_id is not None and base_id in fit:
        txt += f"; {base_id} is a fitting coupon, so this lock variant checks the factor on the geometry it was fitted on"
    return (f"held-out check of {HRL_KEY} ({txt}); not a fit: the joints after an intervertebral lock "
            "take the half_round_lock key, as in the MJCF")


# label of each MJCF joint key in the ids of the coupons `vertebra_key_coupons` adds:
# `vertebra_<label>` fits the key, `vertebra_<label>_check` is its held-out check. `default` is
# every joint that is not half_round_lock (full_width, round, rectangular), `fw` after the
# commonest; a lock key's archive fit is `vertebra_<label>_fit` (vertebra_hrl_fit; "vertebra_hrl" on 2026-11-05).
VERTEBRA_KEY_LABEL = {"default": "fw", "half_round_lock": "hrl"}


def _vertebra_key_target(key: str) -> str:
    """params.yaml leaf of an MJCF joint key of the vertebra (`CalibParams.segment_stiffness`:
    the law's `factor` for `default`, times the key's own factor otherwise)."""
    return "joint_stiffness_law.vertebra.factor" if key == "default" else f"joint_stiffness_law.vertebra.{key}"


def vertebra_joint_keys(reg: dict | None = None) -> dict[str, list[str]]:
    """{MJCF joint key: the vertebra `joint` values that take it}, from the MJCF's own rule
    (`build_mjcf.joint_stiffness_key`) over the brick YAML's `joint` enum, plus the key every
    joint after an intervertebral lock takes."""
    from biogripper.compiler.mjcf.build_mjcf import joint_stiffness_key
    from biogripper.grammar.bricks import load_registry

    reg = reg or load_registry()
    out: dict[str, list[str]] = {}
    for j in reg["vertebra"].params["joint"].enum or []:
        out.setdefault(joint_stiffness_key("vertebra", {"joint": j}, 0, set()), []).append(str(j))
    out.setdefault(joint_stiffness_key("vertebra", {}, 1, {0}), [])
    return {k: sorted(v) for k, v in sorted(out.items())}


def _canon(params: dict) -> str:
    return json.dumps(params, sort_keys=True, default=str)


# a vertebra lock key's held-out check must move by at least this much (rest tip stiffness, the
# segment bench mount with the return strip) when the key's factor doubles, else the next archive
# candidate that does checks it (orchestrator, 2026-11-10, docs/decisions/2026-11-10-coupon-plate-pass-v9.md)
LOCK_RESPONSE_MIN_PCT = 5.0
_RESP: dict[str, float] = {}


def key_doubling_response(params: dict, key: str = "half_round_lock", reg: dict | None = None,
                          cal=None) -> float:
    """Percent change of a vertebra bench design's MJCF rest tip stiffness when the params.yaml
    factor of MJCF joint key `key` doubles (`joint_stiffness_law.vertebra.factor` for `default`,
    `.half_round_lock` for the lock key): the segment bench model (`sim.bench.segment_model`,
    hanging mount, return strip and bench masses included) at rest, `tip_stiffness_n_per_mm` as
    the bench's d1. The test of docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md
    (vertebra_e1 1.8 %, vertebra_e3 9.9 %, vertebra_e2 72.9 %, eval 874 84.1 %). Cached by key and
    parameters when `cal` is the committed params.yaml (None)."""
    import copy

    import mujoco

    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.sim import bench as B

    ck = f"{key}|{_canon(params)}"
    if cal is None and ck in _RESP:
        return _RESP[ck]
    if reg is None:
        from biogripper.grammar.bricks import load_registry

        reg = load_registry()
    base = cal or CalibParams.load()
    cfg = B.load_bench_config()
    leaf = _vertebra_key_target(key).rsplit(".", 1)[1]
    dbl = CalibParams(copy.deepcopy(base.data), base.servo_data)
    dbl.data["joint_stiffness_law"]["vertebra"][leaf]["value"] *= 2.0

    def k_rest(c) -> float:
        m = B.segment_model("vertebra", params, reg, c, cfg)
        d = mujoco.MjData(m)
        mujoco.mj_forward(m, d)
        return float(B.tip_stiffness_n_per_mm(m, d, "f0_tip", "f0_root"))

    k0 = k_rest(base)
    out = round(100.0 * (k_rest(dbl) / k0 - 1.0), 3) if k0 > 0 else 0.0
    if cal is None:
        _RESP[ck] = out
    return out


def _cell_dist(a, b) -> float:
    return math.dist((int(a[0]), int(a[1])), (int(b[0]), int(b[1])))


def _row_material(r: dict) -> str:
    return str(r["params"].get("material", "tpu95a"))


def lock_key_materials(rows: list[dict], joints: list[str]) -> tuple[tuple[str, ...], str]:
    """(materials a lock key's candidates may use, why): the plurality material of the archive
    elites with the key's joint, the regime the designs use the factor in (orchestrator,
    2026-11-10: a near-rigid PLA check tested the factor outside it). No elite, or a tie for the
    most elites: the tranche-1 materials (PLA, TPU 95A), said so."""
    from collections import Counter

    n = Counter(_row_material(r) for r in rows if r["joint"] in joints)
    if not n:
        return TRANCHE1_MATERIALS, "no archive elite with the joint: tranche-1 materials"
    top = n.most_common()
    counts = ", ".join(f"{m} {k}" for m, k in top)
    if len(top) > 1 and top[0][1] == top[1][1]:
        return TRANCHE1_MATERIALS, f"no majority material among the joint's elites ({counts}): tranche-1 materials"
    return (top[0][0],), f"the joint's majority material ({counts})"


def vertebra_key_coupons(cs: list[Coupon], bricks_dir: pathlib.Path = BRICKS_DIR, reg: dict | None = None
                         ) -> tuple[list[Coupon], list[dict]]:
    """(coupons to add, skip entries): one fitting coupon and one held-out check for every MJCF
    joint key of the vertebra (`vertebra_joint_keys`: `default` -> `joint_stiffness_law.vertebra.factor`,
    `half_round_lock` -> `.half_round_lock`). May change the role (`held_out`, `fits`, `note`) of
    the vertebra coupons of a lock key in `cs` (below).

    The spread rule that picks the three vertebra calibration elites ignores the joint, so a key
    can end up with no fitting coupon (2026-11-05: no half_round_lock elite) or no held-out check
    (2026-11-09, bench v9: the factor on vertebra_e2 alone). Rules
    (docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md,
    docs/decisions/2026-11-10-coupon-plate-pass-v9.md):

    `default` key, fit before check:
    - fit: a coupon of `cs` with `fits` = the key's leaf and not held out exists: nothing added
      (skip entry "not needed"); else `vertebra_fw`, the best-fitness archive elite of the key's
      joints, tranche-1 material (PLA or TPU 95A) first, then fitness, eval index and cell;
    - check: a held-out coupon with that leaf exists: nothing added; else `vertebra_fw_check`,
      the archive elite farthest in descriptor cells (Euclidean bin distance) from the key's
      nearest fitting coupon, tranche-1 material first, ties by fitness, then cell.

    Lock keys (every key but `default`; orchestrator revision of 2026-11-10), by
    `key_doubling_response` (rest tip stiffness change when the key's factor doubles):
    - candidates: the key's coupons in `cs` and the archive elites of its joint not already a
      coupon, in the materials of `lock_key_materials` (the joint's majority material);
    - fit: the most responsive candidate, coupon or archive (`vertebra_<label>_fit` when archive);
    - check: the most responsive other coupon if it reaches `LOCK_RESPONSE_MIN_PCT` (5 %); else
      the next archive candidate that does (`vertebra_<label>_check`); else the most responsive
      other coupon is kept with a weakness note (or, with none, the next archive candidate);
    - every other coupon of the key stays printed and measured, not held out, and fits no key
      (its `fits` says why).

    An archive elite is "already a coupon" when it has the parameters or the cell of a vertebra
    coupon. No candidate: a skip entry with the reason. `_lock` coupons count for neither role."""
    from biogripper.grammar.bricks import load_registry

    reg = reg or load_registry()
    keys = vertebra_joint_keys(reg)
    jdef = str(reg["vertebra"].params["joint"].default)
    path = pathlib.Path(bricks_dir) / "vertebra" / "archive.parquet"
    rows: list[dict] = []
    if path.exists():
        import pandas as pd

        for r in pd.read_parquet(path).to_dict("records"):
            p = json.loads(r["params"]) if isinstance(r["params"], str) else dict(r["params"])
            rows.append({**r, "params": p, "joint": str(p.get("joint", jdef)),
                         "cell": (int(r["cell_d1"]), int(r["cell_d2"])),
                         "t1": str(p.get("material", "tpu95a")) in TRANCHE1_MATERIALS})
    rows.sort(key=lambda r: (not r["t1"], -float(r["fitness"]), int(r["eval"]), r["cell"]))
    added: list[Coupon] = []
    skips: list[dict] = []
    DEC = "docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md, docs/decisions/2026-11-10-coupon-plate-pass-v9.md"

    def vert() -> list[Coupon]:
        return [c for c in cs + added if c.family == "vertebra" and not c.id.endswith("_lock")]

    def free(joints: list[str]) -> list[dict]:
        taken_p = {_canon(c.params) for c in vert()}
        taken_c = {tuple(c.prediction["cell"]) for c in vert() if c.prediction.get("cell") is not None}
        return [r for r in rows if r["joint"] in joints and _canon(r["params"]) not in taken_p
                and r["cell"] not in taken_c]

    def from_row(r: dict, cid: str, held: bool, target: str, key: str, how: str, extra: str, n_joint: int,
                 jtxt: str) -> Coupon:
        cell = list(r["cell"])
        pred = {"tip_stiffness_n_per_mm": round(float(r["d1"]), 6),
                "curl_deg_at_60pct": round(float(r["d2"]), 6), "cell": cell}
        note = (f"{'held-out check' if held else 'fitting coupon'} of {target} (MJCF joint key {key}): "
                f"{how} {jtxt} elite of the vertebra archive not already a coupon "
                f"{'in a tranche-1 material' if r['t1'] else '(none in a tranche-1 material; PETG segments in t3)'}, "
                f"cell ({cell[0]},{cell[1]}), fitness {float(r['fitness']):.6f}, eval {int(r['eval'])}{extra} "
                f"({n_joint} {jtxt} elites); not a calibration elite (the spread rule ignores the joint); {DEC}")
        return Coupon(id=cid, family="vertebra", source="archive", test="press", params=dict(r["params"]),
                      held_out=held, prediction=pred, fits=target, note=note)

    def _lock_key(key: str, target: str, label: str, joints: list[str], jtxt: str, n_joint: int,
                  no_arch: str | None) -> None:
        mats, mwhy = lock_key_materials(rows, joints)
        rtxt = f"rest tip stiffness change when {target} doubles"

        def resp(params: dict) -> float:
            return key_doubling_response(params, key, reg)

        mine = [c for c in vert() if c.fits == target]
        for c in mine:
            c.prediction["doubling_response_pct"] = resp(c.params)
        in_set = [c for c in mine if (coupon_material(c, reg) or "tpu95a") in mats]
        arch = sorted(((resp(r["params"]), r) for r in free(joints) if _row_material(r) in mats),
                      key=lambda t: (-t[0], -float(t[1]["fitness"]), int(t[1]["eval"]), t[1]["cell"]))
        ranked_c = sorted(in_set, key=lambda c: (-c.prediction["doubling_response_pct"], c.id))
        mtxt = "/".join(MAT_TEXT.get(m, m) for m in mats)
        fit_c = fit_r = None
        if ranked_c and (not arch or ranked_c[0].prediction["doubling_response_pct"] >= arch[0][0]):
            fit_c = ranked_c[0]
        elif arch:
            fit_r = arch[0]
        # the check: the most responsive other coupon at 5 % or more, else the next archive
        # candidate that reaches 5 %, else the most responsive other coupon, flagged
        others = [c for c in ranked_c if c is not fit_c]
        rest = [t for t in arch if fit_r is None or t[1] is not fit_r[1]]
        chk_c = chk_r = None
        weak = False
        if others and others[0].prediction["doubling_response_pct"] >= LOCK_RESPONSE_MIN_PCT:
            chk_c = others[0]
        elif rest and rest[0][0] >= LOCK_RESPONSE_MIN_PCT:
            chk_r = rest[0]
        elif others:
            chk_c, weak = others[0], True
        elif rest:
            chk_r, weak = rest[0], True
        rule = (f"fit on the most responsive candidate, check on the most responsive other coupon at "
                f"{LOCK_RESPONSE_MIN_PCT:g} % or more, else the next archive candidate; candidates in {mtxt}, "
                f"{mwhy}; {DEC}")
        for c in mine:
            pct = c.prediction["doubling_response_pct"]
            if c is fit_c:
                c.held_out = False
                c.note = "; ".join(x for x in (c.note, f"fitting coupon of {target} ({rtxt}: {pct:+.1f} %; {rule})") if x)
            elif c is chk_c:
                c.held_out = True
                w = (f"; weak check: under {LOCK_RESPONSE_MIN_PCT:g} % and no candidate reaches it" if weak else "")
                c.note = "; ".join(x for x in (c.note, f"held-out check of {target} ({rtxt}: {pct:+.1f} %{w}; {rule})") if x)
            else:
                c.held_out = False
                why = ("outside the key's candidate material " + mtxt if c not in in_set
                       else "neither the most responsive candidate nor the check")
                c.fits = (f"none: not a fitting or check coupon of {target} ({rtxt} {pct:+.1f} %; {why}); "
                          "measured and reported, never fitted")
                c.note = "; ".join(x for x in (c.note, f"fits no key ({rule})") if x)
        for role, cid, held, pick, have in (("fit", f"vertebra_{label}_fit", False, fit_r, fit_c),
                                            ("check", f"vertebra_{label}_check", True, chk_r, chk_c)):
            what = "held-out check" if held else "fitting coupon"
            if have is not None:
                skips.append({"id": cid, "family": "vertebra",
                              "reason": f"not needed: {have.id} is the {what} of {target} "
                                        f"(MJCF joint key {key}, joint {jtxt}; {have.prediction['doubling_response_pct']:+.1f} %)"})
                continue
            if pick is None:
                why = no_arch or f"the vertebra archive has no {jtxt} elite in {mtxt} that is not already a coupon"
                tail = (f"{target} has no held-out check" if held
                        else f"{target} keeps its default-law value, no coupon fits it")
                skips.append({"id": cid, "family": "vertebra", "reason": f"{why} ({path}): {tail}"})
                continue
            pct, r = pick
            how = "the most responsive" if not held else "the next most responsive"
            extra = f", {rtxt} {pct:+.1f} %" + (f" (weak check: under {LOCK_RESPONSE_MIN_PCT:g} %)" if held and weak else "")
            c = from_row(r, cid, held, target, key, how, extra, n_joint, jtxt)
            c.prediction["doubling_response_pct"] = pct
            c.note += f"; candidates in {mtxt}, {mwhy}"
            added.append(c)

    for key, joints in keys.items():
        target = _vertebra_key_target(key)
        label = VERTEBRA_KEY_LABEL.get(key, key)
        jtxt = (", ".join(joints[:-1]) + " or " + joints[-1] if len(joints) > 1
                else (joints[0] if joints else "no joint value (locks only)"))
        n_joint = sum(1 for x in rows if x["joint"] in joints)
        no_arch = "no vertebra archive" if not path.exists() else None

        if key != "default":
            _lock_key(key, target, label, joints, jtxt, n_joint, no_arch)
            continue
        for role in ("fit", "check"):
            held = role == "check"
            cid = f"vertebra_{label}" + ("_check" if held else "")
            have = sorted(c.id for c in vert() if c.fits == target and c.held_out == held)
            if have:
                what = "held-out check" if held else "fitting coupon"
                skips.append({"id": cid, "family": "vertebra",
                              "reason": f"not needed: {', '.join(have)} is the {what} of {target} "
                                        f"(MJCF joint key {key}, joint {jtxt})"})
                continue
            cand = free(joints)
            fit_cells = [tuple(c.prediction["cell"]) for c in vert()
                         if c.fits == target and not c.held_out and c.prediction.get("cell") is not None]
            far = held and bool(fit_cells)
            dist = {id(r): min(_cell_dist(r["cell"], f) for f in fit_cells) for r in cand} if far else {}
            cand.sort(key=lambda r: (not r["t1"], -dist.get(id(r), 0.0), -float(r["fitness"]))
                      + ((r["cell"], int(r["eval"])) if far else (int(r["eval"]), r["cell"])))
            if not cand:
                why = no_arch or f"the vertebra archive has no {jtxt} elite that is not already a coupon"
                tail = (f"{target} has no held-out check" if held
                        else f"{target} keeps its default-law value, no coupon fits it")
                skips.append({"id": cid, "family": "vertebra", "reason": f"{why} ({path}): {tail}"})
                continue
            r = cand[0]
            how = (f"the farthest in descriptor cells from its fitting coupon (cell {', '.join(map(str, fit_cells))})"
                   if far else "the best")
            extra = f", cell distance {dist[id(r)]:.2f}" if far else ""
            added.append(from_row(r, cid, held, target, key, how, extra, n_joint, jtxt))
    return added, skips


def half_round_lock_coupon(cs: list[Coupon], bricks_dir: pathlib.Path = BRICKS_DIR
                           ) -> tuple[Coupon | None, dict | None]:
    """(coupon, None) or (None, skip entry) for the fitting coupon of
    `joint_stiffness_law.vertebra.half_round_lock` (`vertebra_hrl_fit`, `HRL_ID`): the half_round_lock fit role
    of `vertebra_key_coupons` (docs/decisions/2026-11-05-vertebra-half-round-lock-coupon.md, kept
    for `scripts/bench_noise_floor.py`)."""
    added, skips = vertebra_key_coupons(cs, bricks_dir)
    c = next((c for c in added if c.id == HRL_ID), None)
    return (c, None) if c is not None else (None, next(s for s in skips if s["id"] == HRL_ID))


# Coupons of a retired brick that stay on the plates (2026-11-14,
# docs/decisions/2026-11-14-retire-waterbomb-miura.md): mi_plain_reference (two pad_plain tips, the
# pick control of pad_miura) is on tranche-1 plate-tpu95a, whose print approval was pending with
# Raman when pad_miura was retired. It stays until that request is answered, so a rebuild in the
# main checkout makes the plate the request describes; dropping it is a tranche-1 change with its
# own decision and approval. Answered 2026-11-17 (Raman, "approved, P1S, drop"): dropped,
# docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md; no retired coupon is kept now.
RETIRED_KEEP: dict[str, str] = {}


def retired_coupon_ids(doc: dict, reg: dict) -> dict[str, str]:
    """Coupon id -> skip reason for the coupons of `unavailable` bricks: the archive elites of the
    family (`<family>_e<k>`), the fixed entries of coupons.yaml filed under the brick
    (`coupons.<brick>` variants, controls on other bricks included, and top-level `<brick>:`
    coupons), less `RETIRED_KEEP`. A retired brick still compiles; only its coupons leave the plates."""
    out: dict[str, str] = {}
    for name, spec in reg.items():
        if spec.status != "unavailable":
            continue
        why = f"retired brick {name} (status unavailable: {spec.model_extra.get('reason', 'no reason given')})"
        ids = [f"{name}_e{k}" for k in range(1, 10)]
        ids += [v["id"] for v in ((doc.get("coupons") or {}).get(name) or {}).get("variants", [])]
        ids += [c["id"] for c in (doc.get(name) or {}).get("coupons", [])] if isinstance(doc.get(name), dict) else []
        for cid in ids:
            if cid not in RETIRED_KEEP:
                out[cid] = why
    return out


def expand(coupons_yaml: pathlib.Path = COUPONS_YAML, bricks_dir: pathlib.Path = BRICKS_DIR,
           reg: dict | None = None) -> tuple[list[Coupon], list[dict]]:
    """(coupons to build, skipped with reasons)."""
    from biogripper.grammar.bricks import load_registry

    reg = reg or load_registry()
    doc = yaml.safe_load(pathlib.Path(coupons_yaml).read_text())
    cs = elite_coupons(bricks_dir, reg) + _fixed_entries(doc) + extra_coupons()
    # the vertebra elites also with the lock (plan Task 18 Step 1)
    for c in [c for c in cs if c.family == "vertebra" and c.source == "elite"]:
        cs.append(Coupon(id=c.id + "_lock", family="vertebra", source="elite", test="press",
                         params=dict(c.params), held_out=c.held_out, prediction={"text": "as " + c.id + " with "
                         "an intervertebral lock after every joint; no bench run (the bench has no locks); "
                         "the joints after a lock take the half_round_lock key (lock_prediction)"},
                         fits="none yet: lock engagement (stop angle, out-of-plane play) against "
                              + c.id, note="intervertebral locks after joints 0 to 4"))
    # a fitting coupon and a held-out check per MJCF joint key of the vertebra when the
    # calibration elites lack one (after the lock loop: no lock variants of these)
    vk_added, vk_skips = vertebra_key_coupons(cs, bricks_dir, reg)
    cs.extend(vk_added)
    by_id = {c.id: c for c in cs}
    for c in [c for c in cs if c.family == "vertebra" and c.id.endswith("_lock")]:
        c.held_out = by_id[c.id[: -len("_lock")]].held_out   # the lock key rule may swap the elites' roles
    # what the lock coupons check, from the final coupon list (lock_check)
    for c in [c for c in cs if c.family == "vertebra" and c.id.endswith("_lock")]:
        chk = lock_check(cs, c.id[: -len("_lock")])
        c.note = "intervertebral locks after joints 0 to 4; " + chk
        c.prediction["check"] = chk
    keep, skipped = [], list(vk_skips)
    retired = retired_coupon_ids(doc, reg)
    from biogripper.grammar.validate import LEGACY_ABSENT

    for c in cs:
        spec = reg.get(c.family)
        if spec is not None and spec.restricted:
            skipped.append({"id": c.id, "family": c.family, "reason": RESTRICTED_SKIP})
            continue
        if c.id in retired:
            skipped.append({"id": c.id, "family": c.family, "reason": retired[c.id]})
            continue
        legacy = [k for (bt, k) in LEGACY_ABSENT if bt == c.family and k not in c.params]
        if c.source == "elite" and legacy:
            # an archive drawn before the shape it names was replaced (2026-11-14: the
            # tip_corner_scraper wedge, docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md)
            skipped.append({"id": c.id, "family": c.family,
                            "reason": f"legacy elite without {', '.join(legacy)} (an archive of a shape "
                                      "the library no longer offers); re-run the per-brick archive"})
            continue
        keep.append(c)
    for name, spec in reg.items():   # restricted families with an archive outside experiments/
        if spec.restricted and not any(s["family"] == name for s in skipped):
            skipped.append({"id": f"{name}_*", "family": name, "reason": RESTRICTED_SKIP})
    return keep, skipped


# --------------------------------------------------------------------------- predictions


def predict(c: Coupon, reg: dict, cal=None) -> dict:
    """Numbers the current params.yaml (`source: default` and laws) predicts for the coupon's
    measurement, so the fit is a comparison. Bench descriptors of elites are kept as they are
    (`elites.yaml`, seed 6001); this adds the law values the fit compares against."""
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.schema import Brick

    cal = cal or CalibParams.load()
    out = dict(c.prediction)
    fam = c.family
    try:
        if c.test in ("press", "servo_torque") and fam in reg and reg[fam].family == "segment":
            if fam == "dxl_joint":
                sv = cal.servo(str(c.params.get("servo", "xl330_m288")))
                out.update(kp_nm_per_rad=round(sv.kp_nm_per_rad, 4), stall_torque_nm=sv.stall_torque_nm)
            elif fam == "rolling_contact" or (c.source == "extra" and c.id.startswith("js_b8")):
                p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
                k = (cal.joint_stiffness(fam, "tpu95a") if fam == "rolling_contact"
                     else cal.segment_stiffness(fam, p, explicit=c.params))
                out["joint_stiffness_nmm_per_rad"] = round(k, 4)
            elif c.id.endswith("_lock"):
                out.update(lock_prediction(c, reg, cal))
            else:
                from biogripper.sim.bench import bench_parts

                p = bench_parts(fam, c.params, reg)[0]
                joint = "half_round_lock" if p.get("joint") == "half_round_lock" else "default"
                out["joint_stiffness_nmm_per_rad"] = round(cal.segment_stiffness(fam, p, joint, c.params), 4)
                if c.source == "extra" and "tip_stiffness_n_per_mm" not in out:
                    # not an archive elite: run its bench once for the descriptors
                    from biogripper.sim.bench import bench

                    r = bench(fam, c.params, cal, reg=reg)
                    if r.valid:
                        out.update(tip_stiffness_n_per_mm=round(float(r.d1), 6),
                                   curl_deg_at_60pct=round(float(r.d2), 3), bench="one deterministic run of the "
                                   "segment bench, experiments/bricks/bench.yaml")
                    else:
                        out["bench_invalid"] = r.reason[:160]
            if "tip_stiffness_n_per_mm" in out:
                out["tip_force_n_at_20mm"] = round(20.0 * out["tip_stiffness_n_per_mm"], 4)
                out["method"] = press_method(out["tip_stiffness_n_per_mm"])
        elif c.test in ("tip_drag", "pick") and fam in reg:
            out["pad_friction"] = cal.pad_friction(fam, c.params)
        elif fam in ("wrist_cross_flexure", "wrist_waterbomb", "wrist_buckle_ring", "wrist") and fam in reg:
            p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
            if fam == "wrist_buckle_ring":
                bl = cal.buckle_ring_law(p)
                out.update(tilt_stiffness_nmm_per_rad=round(bl["k_stiff_nmm_per_rad"], 2),
                           switch_moment_nmm=round(bl["threshold_nmm"], 2),
                           switch_deg=round(bl["threshold_deg"], 2),
                           post_buckle_ratio=bl["post_buckle_ratio"])
            elif fam == "wrist":
                out["tilt_stiffness_nmm_per_rad"] = cal.joint_stiffness("wrist", "tpu95a")
            else:
                k, _ = cal.passive_wrist_stiffness(fam, p)
                out["tilt_stiffness_nmm_per_rad"] = round(k, 2)
                if fam == "wrist_waterbomb":
                    out["plateau_n"] = round(cal.wrist_axial_law(fam, p)["plateau_n"], 3)
        elif fam == "rolling_contact":
            out["joint_stiffness_nmm_per_rad"] = cal.joint_stiffness("rolling_contact", "tpu95a")
            out["tilt_stiffness_nmm_per_rad"] = out["joint_stiffness_nmm_per_rad"]   # the moment_angle fit key
            p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
            out["stop_deg"] = float(p.get("range_deg", 60.0))
        elif fam == "return_strip":
            E = cal.antagonist_modulus_pa("tpu95a") / 1e6
            A = c.params["width_mm"] * c.params["thickness_mm"]
            out.update(modulus_mpa=E, axial_n_per_mm_over_gauge=round(E * A / 60.0, 3),
                       gauge_mm=60.0, area_mm2=A)
        elif fam == "link_loop":
            spec = reg["link_loop"]
            p = {**{k: v.default for k, v in spec.params.items() if v.default is not None}, **c.params}
            E = cal.modulus_mpa("tpu95a")
            t, band = float(p.get("thickness_mm", 1.2)), float(p.get("band_mm", 1.0))
            out.update(loop_n_per_mm=round(E * 2 * t * band / float(p["centre_mm"]), 3),
                       slot_mm=round(2.0 + float(p.get("eye_clearance_mm", 0.3)), 2),
                       centre_mm=float(p["centre_mm"]))
        elif fam == "wipe":
            out.update(commanded_n=[3.0, 5.0, 8.0], pad_friction=cal._value(0.6, "media", "pad_friction"),
                       pad_young_pa=cal._value(2e5, "media", "pad_young_pa"), force_error_accept_pct=20.0)
        elif fam == "interface":
            out.update(fit_classes_mm=[0.15, 0.20, 0.25, 0.30],
                       pin_holes_mm=[2.15, 2.20, 2.25, 2.30], insert_bores_mm=[4.0, 4.05, 4.10, 4.15])
    except Exception as e:  # noqa: BLE001  a prediction gap must not stop the build
        out["prediction_error"] = f"{type(e).__name__}: {str(e)[:160]}"
    return out


def lock_prediction(c: Coupon, reg: dict, cal) -> dict:
    """Prediction of a `vertebra_e*_lock` coupon: its bench design with the locks
    (`_bench_seg_design`), each joint's params.yaml key by the MJCF's own rule
    (`build_mjcf.finger_joint_keys`: `half_round_lock` for every joint after a lock), the law
    stiffness per joint (`segment_stiffness` with that key, as the MJCF calls it, without the
    return strip), and the MJCF tip stiffness at rest of the locked design (the segment bench's
    mount and `tip_stiffness_n_per_mm`, return strip included; the bench itself has no locks, so
    no grasp run). The coupon is a held-out check of the half_round_lock factor, not a fit (`fits`
    names no params.yaml key, so `scripts/fit_coupons.py` skips it); the coupons the factor is
    fitted and checked on are named in `prediction["check"]`, which `expand` writes from the
    coupon list (`lock_check`) and `predict` keeps. docs/decisions/2026-11-06-segment-bench-noise-floor.md,
    docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md."""
    import mujoco

    from biogripper.compiler.mjcf.build_mjcf import build_mjcf, finger_joint_keys
    from biogripper.grammar.effective import segment_params
    from biogripper.sim import bench as B

    d = _bench_seg_design(c, reg)
    f = d.fingers[0]
    ps = segment_params(f, reg)
    keys = finger_joint_keys(f, ps)
    ks = [round(cal.segment_stiffness(s.type, p, k, s.params), 4) for s, p, k in zip(f.segments, ps, keys)]
    # the segment bench's mount (`sim.bench.segment_model`): finger hanging down from the hub
    m = mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, mount_pos=(0.0, 0.0, 0.5),
                                                  mount_quat=(0.0, 1.0, 0.0, 0.0)))
    md = mujoco.MjData(m)
    mujoco.mj_forward(m, md)
    k_tip = B.tip_stiffness_n_per_mm(m, md, "f0_tip", "f0_root")
    return {"joint_keys": keys, "joint_stiffness_nmm_per_rad_by_joint": ks,
            "joint_stiffness_nmm_per_rad": ks[0],
            "joint_stiffness_nmm_per_rad_after_lock": ks[-1],
            "tip_stiffness_n_per_mm": round(float(k_tip), 6),
            "tip_stiffness_source": "MJCF at rest with the locks (build_mjcf, segment bench mount), no grasp run"}


UR_PRESS_MIN_N = 10.0      # the UR5e wrist F/T resolves a few newtons
GRAVITY_MAX_N = 0.05       # under this tip force at 20 mm, the chain's own weight (a few grams on
                           # 60 to 180 mm) restores about as much as the joints: no linear fit


def press_method(k_n_per_mm: float) -> str:
    """How to load a segment cantilever, from its expected tip force at 20 mm of travel:
    `ur_press` (at least 10 N) the UR presses the tip, wrist F/T; `thread_mass` (0.05 to 10 N)
    the coupon hangs tip down and a horizontal thread at the tip pin runs over a smooth 4 mm rod
    to the mass hanger; `tendon_curl` (under 0.05 N) the press is gravity-dominated, so the fitted
    measurement is the curl against tendon force on the hanging scale (newtons, angles from a
    photo), fitted in MuJoCo with gravity by biogripper/sim/calibrate.py; the thread run is still
    recorded."""
    f = 20.0 * k_n_per_mm
    if f >= UR_PRESS_MIN_N:
        return "ur_press"
    return "thread_mass" if f >= GRAVITY_MAX_N else "tendon_curl"


# --------------------------------------------------------------------------- building


def _rec(name: str, part, material: str, orientation: str, brick: str, folder: pathlib.Path,
         infill_pct: float | None = None, explicit: dict | None = None) -> PartRecord:
    """`explicit`: the coupon's own parameters; their slicer settings (`slicer_settings`, e.g.
    `infill_pct`) go to the slicer with the part. The mass takes `infill_pct` when given (a
    model-only value, e.g. 100 for thin solid parts), else the infill the part prints at
    (`effective.fill_fraction`: the explicit `infill_pct`, else the material profile's)."""
    stl, step = export_part(part, name, folder)
    fill = fill_fraction(material, {"infill_pct": infill_pct} if infill_pct is not None else explicit,
                         volume_mm3=part.volume, area_mm2=part.area)
    return PartRecord(name=name, stl=stl, step=step, material=material,
                      volume_mm3=round(part.volume, 2),
                      mass_g=round(part.volume * fill * DENSITY.get(material, DENSITY["pla"]), 3),
                      restricted=False, orientation=orientation, brick=brick,
                      slicer=slicer_settings(explicit or {}))


def _bench_seg_design(c: Coupon, reg: dict):
    from biogripper.grammar.schema import Lock
    from biogripper.sim.bench import bench_design

    d = bench_design(c.family, c.params)
    if c.id.endswith("_lock"):
        f = d.fingers[0]
        f.locks = [Lock(type="intervertebral", after=j) for j in range(len(f.segments) - 1)]
        for s in f.segments:   # the lock replaces the half-round contact band
            if s.params.get("joint") == "half_round_lock":
                s.params["joint"] = "full_width"
    return d


def _compile_into(d, reg: dict, cid: str, folder: pathlib.Path, finger: int | None) -> tuple[list[PartRecord], str]:
    from .assemble import compile_design

    with tempfile.TemporaryDirectory(prefix="coupon-") as td:
        res = compile_design(d, reg, root=pathlib.Path(td), finger=finger)
        if res.missing:
            raise RuntimeError("; ".join(res.missing))
        out = []
        for p in res.parts:
            if any(s in p.name for s in SKIP_PARTS):
                continue
            name = f"{cid}__{p.name}"
            for ext in ("stl", "step"):
                src = pathlib.Path(getattr(p, ext))
                shutil.copy(src, folder / f"{name}.{ext}")
            out.append(PartRecord(**{**asdict(p), "name": name, "stl": str(folder / f"{name}.stl"),
                                     "step": str(folder / f"{name}.step")}))
        return out, res.design_id


def _brick_pieces(family: str, p: dict, reg: dict) -> list[tuple[str, Any, str, str]]:
    from biogripper.sim.bench import _pieces

    return _pieces(load_cad(reg[family]), family, p, reg)


def _tip_params(family: str, params: dict, reg: dict) -> dict:
    """The tip's parameters on its bench; a tip family with no bench yet (`pad_miura` until the
    sim-engineer adds it to bench.yaml groups.tips) on the tip templates' own 16 x 10 mm
    section, as the tip holder fixture takes it."""
    from biogripper.sim.bench import bench_parts

    try:
        return bench_parts(family, params, reg)[0]
    except KeyError:
        from biogripper.grammar.bricks import with_defaults
        from biogripper.grammar.effective import TIP_DEFAULT_WH
        from biogripper.grammar.schema import Brick

        p = with_defaults(Brick(type=family, params=dict(params)), reg[family])
        p.setdefault("width_mm", TIP_DEFAULT_WH[0])
        p.setdefault("height_mm", TIP_DEFAULT_WH[1])
        p.setdefault("channel_mm", 1.5)
        return p


def build_coupon(c: Coupon, reg: dict, folder: pathlib.Path) -> list[PartRecord]:
    """Parts of one coupon into `folder`; sets `c.parts` and `c.design_id`."""
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.schema import Brick, Design

    folder.mkdir(parents=True, exist_ok=True)
    recs: list[PartRecord] = []
    fam = c.family
    if (c.test in ("press", "servo_torque") or c.id.startswith("js_b8")) and fam in reg and reg[fam].family == "segment":
        if c.source == "extra" and c.id.startswith("js_b8"):
            p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
            for n, part, mat, orient in _brick_pieces(fam, p, reg):
                recs.append(_rec(f"{c.id}__{n or 'seg'}", part, mat, orient, fam, folder,
                                 explicit=c.params))
        else:
            d = _bench_seg_design(c, reg)
            recs, c.design_id = _compile_into(d, reg, c.id, folder, finger=0)
    elif fam in reg and reg[fam].family == "tip":
        p = _tip_params(fam, c.params, reg)
        # pick coupons (tip_nail_scoop) are a pair on the two-finger carrier, whose own tips are
        # the first variant (`_nail_carrier`); corner-wipe pairs (tip_corner_scraper) swap onto it
        copies = 2 if c.test in PAIR_TESTS else 1
        if c.test == "pick" and c.id == NAIL_CARRIER_VARIANT:
            copies = 0
        for k in range(copies):
            sfx = f"_{k + 1}" if copies > 1 else ""
            for n, part, mat, orient in _brick_pieces(fam, p, reg):
                recs.append(_rec(f"{c.id}__{n or 'tip'}{sfx}", part, mat, orient, fam, folder,
                                 explicit=c.params))
    elif fam in reg and reg[fam].family == "wrist":
        p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
        p.setdefault("hub_diameter_mm", 74.0)
        for n, part, mat, orient in _brick_pieces(fam, p, reg):
            recs.append(_rec(f"{c.id}__{n or 'wrist'}", part, mat, orient, fam, folder))
    elif fam == "rolling_contact":       # one module on its own (coupons.yaml rolling_contact)
        p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
        for n, part, mat, orient in _brick_pieces(fam, p, reg):
            recs.append(_rec(f"{c.id}__{n or 'module'}", part, mat, orient, fam, folder, 100.0))
    elif fam in ("ratchet", "coupler"):
        p = with_defaults(Brick(type=fam, params=c.params), reg[fam])
        for n, part, mat, orient in _brick_pieces(fam, p, reg):
            recs.append(_rec(f"{c.id}__{n}", part, mat, orient, fam, folder))
    elif fam == "link_loop":
        spec = reg["link_loop"]
        p = {**{k: v.default for k, v in spec.params.items() if v.default is not None}, **c.params}
        cad = load_cad(spec)
        sheet = cad.sheet([p["centre_mm"]] * 2, p)   # two loops: one per side of the joint
        recs.append(_rec(f"{c.id}__loops", sheet, str(p.get("material", "tpu95a")),
                         str(spec.printability.get("orientation", "pin_axis_vertical")), "link_loop",
                         folder, 100.0))
    elif fam == "return_strip":
        cad = FIXTURES["tensile_strip"]()
        for k in range(3):
            recs.append(_rec(f"{c.id}__s{k + 1}", cad.build(c.params), "tpu95a", ORIENT, "fixture",
                             folder, 100.0))
    elif fam == "wipe":
        d = Design.model_validate_json(WIPE_DESIGN.read_text())
        recs, c.design_id = _compile_into(d, reg, c.id, folder, finger=None)
    elif fam == "interface":
        recs.append(_rec(f"{c.id}__bar", FIXTURES["clearance_bar"]().build({}), c.params["material"],
                         ORIENT, "fixture", folder, 100.0))
    else:
        raise ValueError(f"{c.id}: no builder for family {fam} test {c.test}")
    c.parts = [r.name for r in recs]
    return recs


def _nail_carrier(doc: dict, reg: dict, folder: pathlib.Path) -> tuple[list[PartRecord], str]:
    """The two-finger PETG flexure carrier of coupons.yaml tip_nail_scoop with the default
    tip (nail_rigid_petg); the other variants are tips only, swapped onto it."""
    from biogripper.grammar.schema import Brick, Design, Finger, Provenance

    car = doc["coupons"]["tip_nail_scoop"]["carrier"]
    fing = car["finger"]
    tip = doc["coupons"]["tip_nail_scoop"]["variants"][0]["tip"]
    f = Finger(root=Brick(**fing["root"]), taper=Brick(**fing["taper"]),
               segments=[Brick(**s) for s in fing["segments"]], tip=Brick(**tip))
    d = Design(mount=Brick(**car["mount"]), fingers=[f, f.model_copy(deep=True)],
               provenance=Provenance(agent="human", round=0))
    return _compile_into(d, reg, "nail_carrier", folder, finger=None)


def _link_carrier(reg: dict, folder: pathlib.Path) -> tuple[list[PartRecord], str]:
    """coupons.yaml link_loop carrier: f0_root, f0_seg04 and f0_seg05 of the first finger
    cfd08e0de7ef (pins 19.5 and 21 mm) and a short return strip (yoke_in 23.2 mm, rise 2.2 mm)
    whose proximal yoke takes the root pin."""
    from biogripper.grammar.schema import Design

    from .tendon import ReturnStripCAD

    d = Design.model_validate_json(LINK_CARRIER.read_text())
    recs, did = _compile_into(d, reg, "ll_carrier", folder, finger=0)
    keep = [r for r in recs if r.name.split("__")[1] in ("f0_root", "f0_seg04", "f0_seg05")]
    for r in recs:
        if r not in keep:
            for ext in ("stl", "step"):
                pathlib.Path(getattr(r, ext)).unlink(missing_ok=True)
    strip = ReturnStripCAD().build({"length_mm": 40.0, "yoke_in_mm": 23.2, "rise_mm": 2.2,
                                    "thickness_mm": 3.5})
    keep.append(_rec("ll_carrier__strip", strip, "tpu95a", "flat", "return_strip", folder, 100.0))
    return keep, did


def fixture_parts(coupons: list[Coupon], reg: dict, folder: pathlib.Path) -> tuple[list[PartRecord], list[dict]]:
    """The measurement fixtures the built coupons need (PLA)."""
    from biogripper.compiler.cad.rolling import KNUCKLE_MM, RollingContactCAD
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.schema import Brick

    want: list[tuple[str, str, dict, str]] = [
        ("fix_root_clamp_1", "root_clamp", {}, "segment press and tendon tests, finger roots, tip_nail_scoop carrier"),
        ("fix_root_clamp_2", "root_clamp", {}, "second clamp (two coupons set up at once)"),
        ("fix_tip_holder_1", "tip_holder", {}, "every 16 x 10 mm tip: drag and inspection"),
        ("fix_tip_holder_2", "tip_holder", {}, "second holder"),
        ("fix_scale_link_pin_1", "scale_link", {"hole_mm": 2.2}, "hanging scale on a 2 mm coupon pin"),
        ("fix_scale_link_pin_2", "scale_link", {"hole_mm": 2.2}, "second pin link"),
        ("fix_scale_link_m3", "scale_link", {"hole_mm": 3.4}, "hanging scale on an M3 screw or the tensile eye"),
        ("fix_mass_hanger", "mass_hanger", {}, "known-mass hanger for the thread-and-mass and hanging-load runs"),
        ("fix_wrist_lever", "wrist_lever", {}, "100 mm lever on the hub pattern, wrist moment_angle runs"),
        ("fix_press_plate", "press_plate", {}, "axial compression of wrist_waterbomb and wrist_buckle_ring"),
        ("fix_ridge_plate", "ridge_plate", {}, "the tips bench textured plane (1 mm ridges on a 4 mm grid)"),
    ]
    rc = [c for c in coupons if c.family == "rolling_contact" and c.source == "fixed"]
    seen = set()
    for c in rc:
        p = with_defaults(Brick(type="rolling_contact", params=c.params), reg["rolling_contact"])
        g = RollingContactCAD().geometry(p)
        key = (round(g["W"], 2), round(g["H"], 2), round(g["t"], 2))
        if key in seen:
            continue
        seen.add(key)
        base = {"block_w_mm": g["W"], "block_h_mm": g["H"], "pin_x_mm": KNUCKLE_MM / 2,
                "pin_z_mm": g["t"] / 2 + KNUCKLE_MM / 2}
        tag = f"t{round(g['t'] * 10):02d}"
        want.append((f"fix_rc_lever_{tag}", "pin_lever", {**base, "arm_mm": 50.0},
                     f"rolling_contact lever, band {g['t']} mm (distal block)"))
        want.append((f"fix_rc_grip_{tag}", "pin_lever", {**base, "arm_mm": 20.0},
                     f"rolling_contact grip, band {g['t']} mm (proximal block in the jaws)"))
    recs, rows = [], []
    for name, kind, p, why in want:
        recs.append(_rec(name, FIXTURES[kind]().build(p), "pla", ORIENT, "fixture", folder, 100.0))
        rows.append({"id": name, "kind": kind, "params": p, "use": why})
    return recs, rows


# --------------------------------------------------------------------------- tranches
# Orchestrator 2026-10-20: 127 h of coupon printing cannot all go before G1, so the plates come
# in tranches. Tranche 1 (about 24 h at most, PLA and TPU 95A only, no spool swap) calibrates the
# families every design so far uses (vertebra, return_strip, finger_root, pad_plain, route,
# spool, flexure, fin_ray) plus the link-loop, strip tensile and wiping coupons, the clearance
# bars and the three thin-feature test parts; tranche 2 the other PLA and TPU coupons (the other
# tips, the remaining segment families, the wrists); tranche 3 every PETG part (after a spool
# swap on the right nozzle); `hold` the Dynamixel housings.
TRANCHE1_FAMILIES = {"vertebra", "flexure", "fin_ray", "pad_plain", "link_loop", "return_strip",
                     "wipe", "interface"}
THIN_FEATURE_TESTS = {"pad_bristle_e1", "pad_scales_e3", "ratchet_default"}
# Kept out of tranche 1 by rule (docs/decisions/2026-11-09-coupon-heldout-and-tranche-rules.md),
# for the archive coupons (source elite or archive) of the tranche-1 families: a coupon whose own
# material (the brick's `material`, else its YAML default) is not PLA or TPU 95A (its segments
# would print in t3 after the spool swap, so it cannot be measured in t1: vertebra_e2 in PETG on
# 2026-10-20), or whose TPU 95A parts weigh TRANCHE1_MAX_TPU_G or more (the 42 g of TPU of the
# long fin ray fin_ray_e2 deferred on 2026-10-20 to hold tranche 1 under 24 h at about 8 g/h of
# TPU 95A). The grams are the compiled parts' model masses (`PartRecord.mass_g`, as built).
TRANCHE1_MAX_TPU_G = 42.0
# not coupons of an archive, deferred by id as on 2026-10-20: the three fixed flexure hinges
# (spec section 7; about 15 g of TPU 95A each), to hold tranche 1 under 24 h
TRANCHE1_DEFER = {"fx_h04", "fx_h06", "fx_h08"}
# rigid anchors whose material does not enter any measurement: PETG -> PLA on the coupons, so a
# tranche-1 coupon needs no PETG (finger_root is a fixed body in the MJCF; the mounts are clamped)
RIGID_ANCHORS = {"finger_root", "rq85_finger", "iso50", "rm49"}
FIXTURE_TRANCHE = {"fix_wrist_lever": "t2", "fix_press_plate": "t2", "fix_root_clamp_2": "t2"}   # rest t1, rc levers t2
TRANCHE_ORDER = ("t1", "t2", "t3", "hold")


def coupon_material(c: Coupon, reg: dict | None = None) -> str | None:
    """The coupon brick's own material: its `material` parameter, else the brick YAML's default;
    None for a coupon whose family has no brick or no material parameter."""
    if c.params.get("material") is not None:
        return str(c.params["material"])
    if reg is None:
        from biogripper.grammar.bricks import load_registry

        reg = load_registry()
    spec = reg.get(c.family)
    ps = spec.params.get("material") if spec is not None else None
    return None if ps is None or ps.default is None else str(ps.default)


_TPU_G: dict[str, float] = {}


def tpu_grams(c: Coupon, reg: dict | None = None) -> float:
    """Model grams of the coupon's TPU 95A parts as `build_coupon` makes them (built once into a
    temporary folder, cached by id and parameters; `c` itself is not modified)."""
    import copy

    key = f"{c.id}|{_canon(c.params)}"
    if key not in _TPU_G:
        if reg is None:
            from biogripper.grammar.bricks import load_registry

            reg = load_registry()
        with tempfile.TemporaryDirectory(prefix="coupon-g-") as td:
            recs = build_coupon(copy.deepcopy(c), reg, pathlib.Path(td))
        _TPU_G[key] = round(sum(r.mass_g for r in recs if r.material == "tpu95a"), 3)
    return _TPU_G[key]


def tranche_of(c: Coupon, tpu_g: float | None = None, reg: dict | None = None) -> str:
    """The coupon's tranche (t1, t2 or hold; `_tranche_parts` moves its PETG parts to t3).
    `tpu_g`: the grams of its TPU 95A parts when already built (`build_coupons`), else built here
    for an archive coupon that the grams rule could defer (`tpu_grams`)."""
    if c.family in HOLD_FAMILIES:
        return "hold"
    if c.id in THIN_FEATURE_TESTS:
        return "t1"
    if (c.family not in TRANCHE1_FAMILIES or c.id.endswith("_lock") or c.id == "ms_plain_reference"
            or c.id in TRANCHE1_DEFER):
        return "t2"
    if c.source in ("elite", "archive"):
        mat = coupon_material(c, reg)
        if mat is not None and mat not in TRANCHE1_MATERIALS:
            return "t2"
        if tpu_g is None:
            tpu_g = tpu_grams(c, reg)
        if tpu_g >= TRANCHE1_MAX_TPU_G:
            return "t2"
    return "t1"


def _part_tranche(name: str, by_id: dict[str, str]) -> str:
    cid, _, part = name.partition("__")
    if not part:                                  # fixture
        if name.startswith("fix_rc_"):
            return "t2"
        return FIXTURE_TRANCHE.get(name, "t1")
    if cid == "ll_carrier":
        return "t1"
    if cid == "nail_carrier":
        return "t2"
    return by_id.get(cid, "t2")


def _tranche_parts(groups: dict[str, list[PartRecord]], built: list[Coupon], manifest: dict
                   ) -> dict[str, list[PartRecord]]:
    """Re-group every part by tranche: the coupon's tranche, PETG anchors as PLA, every other PETG
    part into t3 (`hold` keeps its parts as they are). Records which coupons span tranches."""
    by_id = {c.id: c.group for c in built}
    out: dict[str, list[PartRecord]] = {}
    overrides, spans = [], {}
    for recs in groups.values():
        for r in recs:
            t = _part_tranche(r.name, by_id)
            if t != "hold" and r.material == "petg":
                if r.brick in RIGID_ANCHORS:
                    r.mass_g = round(r.mass_g * DENSITY["pla"] / DENSITY["petg"], 3)
                    r.material = "pla"
                    overrides.append(r.name)
                else:
                    t = "t3"
            out.setdefault(t, []).append(r)
            cid = r.name.partition("__")[0]
            spans.setdefault(cid, set()).add(t)
    for c in built:
        c.group = "+".join(sorted(spans.get(c.id, {c.group}), key=TRANCHE_ORDER.index))
    manifest["coupons"] = [asdict(c) for c in built]
    manifest["material_overrides"] = {"rule": "rigid anchors (finger_root, mounts) PETG -> PLA",
                                      "parts": overrides}
    manifest["spans"] = {k: sorted(v, key=TRANCHE_ORDER.index) for k, v in spans.items() if len(v) > 1}
    return {k: out[k] for k in TRANCHE_ORDER if k in out}


def build_coupons(out: pathlib.Path = DEFAULT_OUT, only: set[str] | None = None,
                  reg: dict | None = None) -> dict:
    """Build every coupon and fixture; write `out/<group>/compile.json` per plate group and the
    manifest `out/coupons.json`. Returns the manifest."""
    from biogripper.grammar.bricks import load_registry

    reg = reg or load_registry()
    out = pathlib.Path(out)
    coupons, skipped = expand(reg=reg)
    if only:
        coupons = [c for c in coupons if c.id in only or c.family in only]
    doc = yaml.safe_load(COUPONS_YAML.read_text())
    groups: dict[str, list[PartRecord]] = {}
    failed: list[dict] = []
    for c in coupons:
        folder = out / "parts"
        try:
            recs = build_coupon(c, reg, folder)
        except Exception as e:  # noqa: BLE001  one coupon must not stop the others
            c.group = tranche_of(c, tpu_g=0.0, reg=reg)
            failed.append({"id": c.id, "family": c.family, "reason": f"{type(e).__name__}: {str(e)[:300]}"})
            continue
        # the tranche after the build: the grams rule reads the built TPU 95A parts
        c.group = tranche_of(c, tpu_g=sum(r.mass_g for r in recs if r.material == "tpu95a"), reg=reg)
        groups.setdefault(c.group, []).extend(recs)
    built = [c for c in coupons if c.parts or c.id == NAIL_CARRIER_VARIANT]
    for c in built:
        c.prediction = predict(c, reg)
    carrier = None
    if any(c.family == "tip_nail_scoop" and c.source == "fixed" for c in built):
        try:
            recs, did = _nail_carrier(doc, reg, out / "parts")
            groups.setdefault("pending", []).extend(recs)
            carrier = {"id": "nail_carrier", "design_id": did, "parts": [r.name for r in recs]}
            for c in built:
                if c.id == NAIL_CARRIER_VARIANT:
                    c.parts, c.design_id = [r.name for r in recs if "_tip" in r.name], did
        except Exception as e:  # noqa: BLE001
            failed.append({"id": "nail_carrier", "family": "tip_nail_scoop", "reason": f"{type(e).__name__}: {e}"})
    link = None
    if any(c.family == "link_loop" for c in built):
        try:
            recs, did = _link_carrier(reg, out / "parts")
            groups.setdefault("pending", []).extend(recs)
            link = {"id": "ll_carrier", "design_id": did, "parts": [r.name for r in recs]}
        except Exception as e:  # noqa: BLE001
            failed.append({"id": "ll_carrier", "family": "link_loop", "reason": f"{type(e).__name__}: {e}"})
    fx, fx_rows = fixture_parts(built, reg, out / "parts")
    groups.setdefault("pending", []).extend(fx)
    manifest = {"coupons_yaml": str(COUPONS_YAML), "decision": "docs/decisions/2026-10-20-calibration-coupons.md",
                "print_class": "calibration",
                "coupons": [asdict(c) for c in built], "carrier": carrier, "link_carrier": link,
                "fixtures": fx_rows,
                "skipped": skipped, "failed": failed, "groups": {}}
    groups = _tranche_parts(groups, built, manifest)
    for g, recs in groups.items():
        res = CompileResult(design_id=f"coupons-{g}", parts=recs,
                            mass_g=round(sum(r.mass_g for r in recs), 1))
        (out / g).mkdir(parents=True, exist_ok=True)
        (out / g / "compile.json").write_text(json.dumps(res.to_dict(), indent=2))
        by_mat: dict[str, int] = {}
        for r in recs:
            by_mat[r.material] = by_mat.get(r.material, 0) + 1
        manifest["groups"][g] = {"compile_json": str(out / g / "compile.json"), "parts": len(recs),
                                 "parts_by_material": by_mat,
                                 "hold": sorted({c.note for c in built if c.group == g and c.group == "hold"})}
    (out / "coupons.json").write_text(json.dumps(manifest, indent=2, default=str))
    return manifest
