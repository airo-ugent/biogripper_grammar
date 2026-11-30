"""Analysis of evaluated designs (plan Task 20): results table, Pareto fronts, QD metrics and the
archive heat map.

- `results_table(rows)`: one row per design sorted by composite score.
- `pareto_front(rows, x, y)`: the non-dominated rows for maximising `y` and minimising `x`
  (the spec's fronts: success against cost, success against the damage proxy); flip either
  with `maximize_x` / `maximize_y`.
- `qd_metrics(archive)`: QD-score (sum of elite scores shifted by the pre-registered offset),
  coverage (filled cells over 150) and best score (D5).
- `archive_heatmap(archive, path, reg)`: the archive's heat map with every elite that uses a
  restricted brick marked `R` and listed in the title, so it is not posted (CLAUDE.md: nothing
  restricted reaches Slack).
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def results_table(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    if "score" in df:
        df = df.sort_values("score", ascending=False, kind="stable").reset_index(drop=True)
    return df


def pareto_front(rows, x: str, y: str, maximize_x: bool = False, maximize_y: bool = True) -> pd.DataFrame:
    df = rows if isinstance(rows, pd.DataFrame) else pd.DataFrame(list(rows))
    if df.empty:
        return df
    xs = df[x].to_numpy(float) * (-1 if maximize_x else 1)     # minimise both after the flip
    ys = df[y].to_numpy(float) * (-1 if maximize_y else 1)
    keep = np.ones(len(df), bool)
    for i in range(len(df)):
        dominated = (xs <= xs[i]) & (ys <= ys[i]) & ((xs < xs[i]) | (ys < ys[i]))
        keep[i] = not dominated.any()
    return df[keep].sort_values(x, ascending=not maximize_x).reset_index(drop=True)


def qd_metrics(archive) -> dict:
    b = archive.best()
    return {"qd_score": float(archive.qd_score()), "coverage": float(archive.coverage()),
            "best": None if b is None else float(b[1]),
            "best_design_id": None if b is None else b[0].design_id, "elites": len(archive)}


def archive_heatmap(archive, path, reg=None) -> list[str]:
    """Write the heat map; returns the design ids of restricted elites (marked `R`)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    from biogripper.compiler.cad.base import is_restricted
    from biogripper.search.descriptors import B1_LABELS

    reg = reg if reg is not None else archive.reg
    n1, n2, n3 = archive.dims
    grid = np.full((n1, n2 * n3), np.nan)
    restricted = []
    fig, ax = plt.subplots(figsize=(10, 3.4))
    for r in archive.elite_rows():
        c1, c2, c3 = r["cell"]
        grid[c1, c2 * n3 + c3] = r["score"]
        if is_restricted(archive._designs[r["design_id"]], reg):
            restricted.append(r["design_id"])
            ax.text(c2 * n3 + c3, c1, "R", ha="center", va="center", color="red", fontsize=9, fontweight="bold")
    im = ax.imshow(grid, aspect="auto", cmap="viridis", interpolation="nearest")
    ax.set_yticks(range(n1), B1_LABELS[:n1])
    ax.set_xticks([k * n3 + (n3 - 1) / 2 for k in range(n2)], [f"b2 bin {k}" for k in range(n2)])
    for k in range(1, n2):
        ax.axvline(k * n3 - 0.5, color="white", lw=1.5)
    ax.set_xlabel("b2 slenderness bin, b3 stiffness bins within")
    m = qd_metrics(archive)
    title = f"coverage {m['coverage']:.3f}, QD-score {m['qd_score']:.2f}, best {m['best'] or 0:.3f}"
    if restricted:
        title += f"; R = restricted ({len(restricted)}), not for posting"
    ax.set_title(title)
    fig.colorbar(im, ax=ax, label="composite score")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return restricted
