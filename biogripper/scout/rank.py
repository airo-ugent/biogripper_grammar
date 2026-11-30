"""Deterministic ranking of verified cards (plan Task 16, Step 5).

score = 2 x resolved-reference share + 2 x FDM evidence present + 1 x other print evidence
(resin, SLS, ...; counted only without FDM evidence) + 1.5 x actuation by tendon, passive
deflection, host jaw or servo + 1.5 x overlap of `print_scale_mm` with 5 to 150 mm + 2 x share of
the cleaning task tags covered + 1 x novelty against existing bricks + 0.5 x confidence.
Ties break on id. The weights are in `WEIGHTS`.

An `fdm_evidence` entry counts as FDM only when its own text names the filament process (FDM,
FFF, fused deposition or filament, material extrusion, extrusion, a filament printer by name).
An entry that says the process is not named, names a cast or moulded part, names a
continuous-fibre composite printer (Markforged, Onyx), or names no process at all ("printed in
PLA") earns the `other_print` score instead (decision 2026-10-21-scout-pipeline-fixes; batch-4
ranks 3, 15 and 16). An entry that names SLA, resin or PolyJet without naming FDM falls under
"no process". `fdm_demoted` counts the demoted entries per card.
"""
from __future__ import annotations

import difflib
import re

import pandas as pd

from .cards import Card, norm_name

WEIGHTS = {"refs": 2.0, "fdm": 2.0, "other_print": 1.0, "actuation": 1.5, "scale": 1.5, "tags": 2.0, "novelty": 1.0, "confidence": 0.5}
OK_ACTUATION = {"tendon", "passive", "host_jaw", "servo"}
SCALE = (5.0, 150.0)
TASK_TAGS = {"conform", "clean", "scrape", "brush", "wipe", "reach", "wrap", "grasp", "capture"}


# the entry says the process is not named, or only "3D printed"
_NOT_NAMED = re.compile(
    r"process\W+(?:is\W+|was\W+)?(?:not|never)\W+(?:named|stated|given|reported|specified|said)"
    r"|(?:process|method)\W+(?:\w+\W+){0,2}unstated|unstated\W+(?:print\w*\W+)?process"
    r"|(?:never|not|n't)\W+(?:\w+\W+){0,2}(?:says?|names?|states?|mentions?)\W+(?:the\W+)?(?:FDM|FFF|process)"
    r"|(?:stated|described|given|reported)\W+only\W+as\W+(?:3D\W?)?print",
    re.IGNORECASE)
# continuous-fibre composite printers: not FDM evidence in the batch-4 decisions
_COMPOSITE = re.compile(r"markforged|\bonyx\b|continuous\W+(?:carbon\W+)?fib(?:re|er)", re.IGNORECASE)
# the part itself is cast or moulded (an FDM mould does not make the part FDM evidence)
_CAST = re.compile(r"\bcast\b|\bcasting\b|\bmou?lded\b|\binto\W+(?:\w+\W+){0,3}mou?lds?\b", re.IGNORECASE)
_FDM = re.compile(
    r"\bFDM\b|\bFFF\b|\bMEX\b|fused\W+(?:deposition|filament)|material\W+extrusion|filament|extru(?:ded|sion|der)"
    r"|\b(?:prusa|ender|creality|bambu|ultimaker|makerbot|fortus|flying\W+bear|artillery|reprap|sovol|raise3d|makergear|tronxy|qidi|voron|snapmaker"
    r"|flashforge|lulzbot|zortrax)\b",
    re.IGNORECASE)


def fdm_entry_counts(entry: str) -> bool:
    """True when an `fdm_evidence` entry's own text names the filament process (module doc)."""
    if _NOT_NAMED.search(entry) or _COMPOSITE.search(entry) or _CAST.search(entry):
        return False
    return bool(_FDM.search(entry))


def _scale_fit(lo: float, hi: float) -> float:
    """Share of the card's range inside 5 to 150 mm (1 for a point inside, 0 when disjoint)."""
    a, b = max(lo, SCALE[0]), min(hi, SCALE[1])
    if b < a:
        return 0.0
    return 1.0 if hi == lo else (b - a) / (hi - lo)


def _novelty(c: Card, reg) -> float:
    cited = {s for b in reg.values() for s in (b.sources or [])}
    if c.id in cited:
        return 0.0
    n = norm_name(c.name)
    best = max((difflib.SequenceMatcher(None, n, norm_name(b.biology or b.name)).ratio() for b in reg.values()),
               default=0.0)
    return 0.5 if best >= 0.6 else 1.0


def rank_cards(cards: list[Card], reg, task_tags: set[str] | None = None) -> pd.DataFrame:
    tt = set(task_tags or TASK_TAGS)
    rows = []
    for c in cards:
        n = len(c.references)
        fdm = [e for e in c.fdm_evidence if fdm_entry_counts(e)]
        demoted = len(c.fdm_evidence) - len(fdm)
        parts = {"refs": (sum(r.resolved for r in c.references) / n) if n else 0.0,
                 "fdm": 1.0 if fdm else 0.0,
                 "other_print": 1.0 if (c.other_print_evidence or demoted) and not fdm else 0.0,
                 "actuation": 1.0 if OK_ACTUATION & set(c.actuation) else 0.0,
                 "scale": _scale_fit(*c.print_scale_mm),
                 "tags": len(tt & set(c.tags)) / len(tt) if tt else 0.0,
                 "novelty": _novelty(c, reg),
                 "confidence": max(0.0, min(1.0, c.confidence))}
        score = sum(WEIGHTS[k] * v for k, v in parts.items())
        rows.append({"id": c.id, "name": c.name, "organism": c.organism, "score": round(score, 4),
                     **{k: round(v, 3) for k, v in parts.items()},
                     "actuation_list": ",".join(c.actuation), "tag_list": ",".join(c.tags),
                     "bio_scale_mm": f"{c.bio_scale_mm[0]:g}-{c.bio_scale_mm[1]:g}",
                     "print_scale_mm": f"{c.print_scale_mm[0]:g}-{c.print_scale_mm[1]:g}", "n_refs": n,
                     "restricted": c.restricted, "seed": c.provenance.get("seed", ""), "fdm_demoted": demoted})
    cols = ["rank", "id", "name", "organism", "score", *WEIGHTS, "actuation_list", "tag_list", "bio_scale_mm", "print_scale_mm",
            "n_refs", "restricted", "seed", "fdm_demoted"]
    if not rows:
        return pd.DataFrame(columns=cols)
    df = pd.DataFrame(rows).sort_values(["score", "id"], ascending=[False, True], kind="mergesort")
    df.insert(0, "rank", range(1, len(df) + 1))
    return df.reset_index(drop=True)[cols]
