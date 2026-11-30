"""Palm tendon holes against the root channels on the blind palms (2026-11-04,
docs/decisions/2026-11-04-palm-root-hole-alignment.md). Writes nothing.

    uv run --env-file ~/.config/biogripper/env python scripts/palm_root_holes.py [--n 2000] [--seed 1001]

For every palm design of the blind stream (`sampler.sample_blind`, the registry as is): each
root's channel exit against its palm hole (`assemble.palm_root_alignment`), counted as a miss
over the tolerance (`tol_mm`) and, as the coupler-strip entry counted, over the hole's radius;
and each hole against the bay opening (the render's test, `assembled_render.build_palm`).
"Old holes" drops the per-root context keys (`root_depths_mm`, `root_channel_depths_mm`), so
the palm places every hole for the deepest root as before the entry; on a checkout without
them both columns are the same.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import statistics

from biogripper.compiler.cad.assemble import palm_root_alignment
from biogripper.compiler.cad.hub import BAY
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import hub_context, with_context
from biogripper.grammar.sampler import sample_blind

PER_ROOT = ("root_depths_mm", "root_channel_depths_mm")


def in_bay(xy, hd) -> bool:
    return abs(xy[0]) < (BAY[0] + 0.6) / 2 - hd / 2 and abs(xy[1]) < (BAY[1] + 0.6) / 2 - hd / 2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=1001)
    a = ap.parse_args()
    reg = load_registry()
    ds = sample_blind(a.n, a.seed, reg)
    ids = "\n".join(d.design_id for d in ds)
    print("designs", len(ds), "rejected", sample_blind.rejected,
          "ids sha", hashlib.sha256(ids.encode()).hexdigest()[:16])
    palms = [d for d in ds if d.hub is not None and d.hub.type == "palm"]
    bay_palms = sum(int(d.hub is not None and hub_context(d, reg)["spool_count"] > 0) for d in palms)
    print("palms", len(palms), "with a bay", bay_palms,
          "with per-root keys", sum(any(k in hub_context(d, reg) for k in PER_ROOT) for d in palms))
    for label, strip in (("old holes", True), ("this checkout", False)):
        n_tol = n_rad = n_bay = n_ch_bay = 0
        worst = (0.0, None)
        reach = []
        for d in palms:
            hp = with_context(d.hub, reg, hub_context(d, reg))
            if strip:
                for k in PER_ROOT:
                    hp.pop(k, None)
            rows = palm_root_alignment(d, reg, hp)
            n_tol += any(r["miss_mm"] > r["tol_mm"] + 1e-9 for r in rows)
            n_rad += any(r["miss_mm"] > r["hole_mm"] / 2 for r in rows)
            n_bay += any(not in_bay(r["hole_xy"], r["hole_mm"]) for r in rows)
            n_ch_bay += any(not in_bay(r["channel_xy"], r["hole_mm"]) for r in rows)
            reach.append(max((math.hypot(*r["hole_xy"]) + r["hole_mm"] / 2 for r in rows), default=0.0))
            m = max((r["miss_mm"] for r in rows), default=0.0)
            if m > worst[0]:
                worst = (m, d.design_id)
        print(f"{label}: palms with a root channel off its hole over tol {n_tol}, over the hole "
              f"radius {n_rad}; largest {worst[0]:.2f} mm ({worst[1]}); palms with a hole outside "
              f"the bay opening {n_bay}; with a root channel exit outside it {n_ch_bay}")
        q = statistics.quantiles(reach, n=10)
        print(f"  farthest hole edge from the palm axis per palm: median {statistics.median(reach):.1f}, "
              f"p10 {q[0]:.1f}, p90 {q[-1]:.1f}, max {max(reach):.1f} mm")


if __name__ == "__main__":
    main()
