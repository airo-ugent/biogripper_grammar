"""b2 re-bin (prereg item 26, docs/decisions/2026-10-23-b2-rebin.md).

Prints the quantile edges of b2 over the 2,000-draw blind sample at seed 1001 and the bin
occupancy of that sample under the edges in experiments/archive/descriptors.yaml and under the
quantile edges. Writes nothing.

    uv run --env-file ~/.config/biogripper/env python scripts/b2_rebin.py [--n 2000] [--seed 1001]
"""

from __future__ import annotations

import argparse

import numpy as np

from biogripper.search.descriptors import blind_b2_sample, cell_index, load_config, quantile_edges


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=1001)
    ap.add_argument("--old", type=float, nargs="*", default=[2.0, 4.0, 6.0, 8.0])
    a = ap.parse_args()
    cfg = load_config()
    b2 = np.asarray(blind_b2_sample(a.n, a.seed))
    bins = int(cfg["b2"]["bins"])
    q = quantile_edges(b2, bins)
    print(f"n={len(b2)} seed={a.seed} min={b2.min():.2f} max={b2.max():.2f} "
          f"median={np.median(b2):.2f} mean={b2.mean():.2f}")
    print("quantile edges:", q)
    for name, e in (("old", a.old), ("yaml", cfg["b2"]["edges"]), ("quantile", q)):
        counts = np.bincount([cell_index(v, e) for v in b2], minlength=bins).tolist()
        print(f"{name:9s} {list(e)} -> {counts}")


if __name__ == "__main__":
    main()
