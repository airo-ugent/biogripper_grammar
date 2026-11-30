"""Composition descriptors (D5, spec section 6.5); bins in `experiments/archive/descriptors.yaml`.

- b1 morphology class: finger set on a host gripper, complete two-finger, complete
  three-finger, times wrist none or present: 0..5. Exact, from the tree.
- b2 reach slenderness: finger length (the validator's chain length, `chain_lengths_mm`) over
  the largest lateral cross-section width of the distal half, mean over fingers. From parameters alone; the funnel uses it as the predicted
  b2 and the archive uses the same value (no simulation needed).
- b3 compliance: lateral stiffness of the grasp frame under the 5 N probe, N/mm, measured in
  simulation by the Task 20 protocol (`b3_compliance`). Until Task 20 exists, `b3_predicted`
  is a geometric placeholder (cantilever fingers in parallel, a joint knock-down for jointed
  chains, a wrist in series); it feeds the toy evaluator and the funnel's prediction only and
  is replaced by the measured value wherever a simulation runs.
"""

from __future__ import annotations

import pathlib

import numpy as np
import yaml

from biogripper.grammar.bricks import with_defaults, wrist_kind
from biogripper.grammar.effective import box_area_mm2, built_section_mm, fill_fraction, segment_params
from biogripper.grammar.validate import chain_lengths_mm, segment_section_mm

FINGER_MOUNTS = {"rq85_finger", "dg2f_tip"}
BINS = {"b1": 6, "b2": 5, "b3": 5}
DESCRIPTORS_YAML = pathlib.Path(__file__).resolve().parents[2] / "experiments/archive/descriptors.yaml"
B1_LABELS = ["finger_set", "two_finger", "three_finger",
             "finger_set+wrist", "two_finger+wrist", "three_finger+wrist"]


def load_config(path: str | pathlib.Path | None = None) -> dict:
    return yaml.safe_load(pathlib.Path(path or DESCRIPTORS_YAML).read_text())


def b1_class(d) -> int:
    k = 0 if d.mount.type in FINGER_MOUNTS else (1 if len(d.fingers) == 2 else 2)
    return k + (3 if d.wrist is not None else 0)


def b2_width_mm(kind: str, p: dict, reg) -> float:
    """Built width of one segment for b2: `effective.built_section_mm` on its effective
    parameters, else the validator's parameter estimate where the template gives none."""
    w = built_section_mm(kind, p, reg)[0]
    return float(w) if w is not None else float(segment_section_mm(kind, p)[0])


def b2_slenderness(d, reg) -> float:
    """Finger length over the widest distal section, mean over fingers. The length is the
    validator's (`validate.chain_lengths_mm`, each segment's effective length as the compiler
    lays it out: a jamming_string segment is `bead_count * pitch_mm`, a fin_ray its
    `length_mm`); until 2026-10-20 it summed `pitch_mm` (an eight-bead segment was 9 mm, not 72;
    docs/decisions/2026-10-20-prereg-code-alignment.md).

    The width is the built section (`effective.built_section_mm` over `effective.segment_params`:
    taper, log_spiral index, fin_ray `width_mm`, the dxl_joint fork) since 2026-11-04 (prereg
    item 30, docs/decisions/2026-11-04-b2-built-section.md); until then it was the validator's
    `segment_section_mm` on the untapered parameters."""
    vals = []
    for f in d.fingers:
        ps = list(zip([s.type for s in f.segments], segment_params(f, reg)))
        length = sum(chain_lengths_mm(f, reg))
        distal = ps[len(ps) // 2:]
        width = max(b2_width_mm(t, p, reg) for t, p in distal)
        vals.append(length / width)
    return float(sum(vals) / len(vals))


def b3_compliance(measured: dict) -> float:
    """Measured lateral stiffness (N/mm) from the Task 20 simulation record."""
    return float(measured["lateral_stiffness_n_per_mm"])


# Placeholder material moduli (MPa = N/mm2) and joint knock-down for b3_predicted.
_E_MPA = {"tpu95a": 26.0, "petg": 2000.0, "pla": 3500.0}
_JOINTED = {"vertebra": 0.2, "jamming_string": 0.1, "log_spiral": 0.2,
            "fin_ray": 0.6, "flexure": 0.5, "dxl_joint": 1.0}


_K_WRIST = {"servo": 2.0, "tendon": 0.5, "passive": 0.3}   # N/mm, placeholder series spring


def b3_predicted(d, reg) -> float:
    """Geometric placeholder for b3 (N/mm) until Task 20 measures it; see the module docstring."""
    k_total = 0.0
    for f in d.fingers:
        ps = [(s.type, with_defaults(s, reg[s.type])) for s in f.segments]
        length = max(sum(p.get("pitch_mm", 8.0) for _, p in ps), 1.0)
        ks = []
        for (t, p), s in zip(ps, f.segments, strict=True):
            w, h = segment_section_mm(t, p)
            # solid fraction as the segment prints (box of pitch x section, the infill the
            # design sets, else the material profile's); until 2026-10-20 0.35 + 0.65 x the
            # YAML infill_pct (15), 0.4475
            pitch = float(p.get("pitch_mm", 8.0))
            fill = fill_fraction(str(p.get("material", "tpu95a")), s.params,
                                 volume_mm3=pitch * w * h, area_mm2=box_area_mm2(pitch, w, h))
            e = _E_MPA.get(str(p.get("material", "tpu95a")), 26.0)
            if t == "dxl_joint":
                e, fill = _E_MPA["petg"], 0.3
            ks.append(e * h * w**3 / 12.0 * fill * _JOINTED.get(t, 0.3))
        ei = float(np.mean(ks))
        k_total += 3.0 * ei / length**3
    if d.wrist is not None:
        kind = wrist_kind(reg[d.wrist.type]) if d.wrist.type in reg else "tendon"
        k_wrist = _K_WRIST[kind]
        k_total = 1.0 / (1.0 / max(k_total, 1e-9) + 1.0 / k_wrist)
    return float(k_total)


def quantile_edges(values, bins: int, decimals: int = 2) -> list[float]:
    """Inner bin edges at the 1/bins, 2/bins, ... quantiles of `values`, rounded to `decimals`
    (numpy's default linear quantile). The b2 edges of prereg-v1 are this on the 2,000-draw
    blind sample at seed 1001 (docs/decisions/2026-10-23-b2-rebin.md, scripts/b2_rebin.py)."""
    qs = np.quantile(np.asarray(values, float), [k / bins for k in range(1, bins)])
    return [round(float(q), decimals) for q in qs]


def blind_b2_sample(n: int = 2000, seed: int = 1001, reg=None) -> list[float]:
    """b2 of the first `n` blind designs at `seed` (`sampler.sample_blind`, default mounts and
    library), the sample the prereg-v1 b2 edges are set on."""
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.sampler import sample_blind
    reg = reg if reg is not None else load_registry()
    return [b2_slenderness(d, reg) for d in sample_blind(n, seed, reg)]


def cell_index(value: float, edges: list[float]) -> int:
    """Bin index for a value given the inner edges (values beyond the range clip to the end bins)."""
    return int(np.searchsorted(np.asarray(edges, float), value, side="right"))
