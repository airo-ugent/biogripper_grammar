"""Composition archive (D5): a pyribs `GridArchive` over (b1, b2, b3) with the designs beside it.

pyribs holds one elite per cell with objective = composite score + `score_offset`; the
solution is a one-element index into `self._ids`, and the design JSON is the solution of
record. The b2 and b3 bin edges come from `experiments/archive/descriptors.yaml`: each raw
descriptor is mapped to its bin index plus 0.5 and the grid spans (0, bins) per axis, so the
edges are exactly the pre-registered ones (equal width is not assumed).

On disk (`root/`): `archive.parquet` (one row per elite: design_id, raw descriptors, cell,
score) and `elites/<design_id>.json`.
"""

from __future__ import annotations

import pathlib
from dataclasses import dataclass

import numpy as np
import pandas as pd
from ribs.archives import GridArchive

from biogripper.grammar.schema import Design

from .descriptors import B1_LABELS, b1_class, b2_slenderness, cell_index, load_config

STATUS = {0: "not_better", 1: "improved", 2: "new"}


@dataclass
class InsertResult:
    status: str  # "new" | "improved" | "not_better"
    cell: tuple[int, int, int]


class CompositionArchive:
    def __init__(self, root, cfg=None, reg=None):
        self.root = pathlib.Path(root)
        self.cfg = cfg if isinstance(cfg, dict) else load_config(cfg)
        self._reg = reg
        self.offset = float(self.cfg.get("score_offset", 1.0))
        self.dims = [int(self.cfg[k]["bins"]) for k in ("b1", "b2", "b3")]
        self.grid = GridArchive(solution_dim=1, dims=self.dims, ranges=[(0, n) for n in self.dims])
        self._ids: list[str] = []
        self._designs: dict[str, Design] = {}
        self._meta: dict[tuple, dict] = {}  # cell -> raw descriptors and score of its elite

    @property
    def reg(self):
        if self._reg is None:
            from biogripper.grammar.bricks import load_registry
            self._reg = load_registry()
        return self._reg

    @property
    def n_cells(self) -> int:
        return int(np.prod(self.dims))

    def cell(self, b1: int, b2: float, b3: float) -> tuple[int, int, int]:
        return (int(b1), cell_index(b2, self.cfg["b2"]["edges"]), cell_index(b3, self.cfg["b3"]["edges"]))

    def descriptors(self, d: Design, b3: float) -> tuple[int, float, float]:
        return b1_class(d), b2_slenderness(d, self.reg), float(b3)

    def try_insert(self, d: Design, score: float, b3: float) -> InsertResult:
        return self._insert(d, float(score), *self.descriptors(d, b3))

    def _insert(self, d: Design, score: float, b1: int, b2: float, b3: float) -> InsertResult:
        cell = self.cell(b1, b2, b3)
        did = d.design_id
        if did in self._designs:
            idx = self._ids.index(did)
        else:
            idx = len(self._ids)
            self._ids.append(did)
        add = self.grid.add(np.array([[idx]], float), objective=np.array([score + self.offset]),
                            measures=np.array([[c + 0.5 for c in cell]]))
        status = STATUS[int(add["status"][0])]
        if status != "not_better":
            self._designs[did] = d
            self._meta[cell] = {"b1": b1, "b2": b2, "b3": b3, "score": score}
        return InsertResult(status, cell)

    # ------------------------------------------------------------- queries

    def _data(self) -> dict:
        return self.grid.data()

    def elite_rows(self) -> list[dict]:
        data = self._data()
        rows = []
        for sol, obj, meas in zip(data["solution"], data["objective"], data["measures"], strict=True):
            cell = tuple(int(m) for m in meas)
            rows.append({"design_id": self._ids[round(float(sol[0]))], "cell": cell, "objective": float(obj),
                         **self._meta[cell]})
        return rows

    def elites(self) -> list[Design]:
        return [self._designs[r["design_id"]] for r in self.elite_rows()]

    def __len__(self) -> int:
        return len(self.grid)

    def qd_score(self) -> float:
        """Sum of elite scores shifted by the pre-registered offset (clipped at zero)."""
        return float(sum(max(0.0, r["objective"]) for r in self.elite_rows()))

    def coverage(self) -> float:
        return len(self.grid) / self.n_cells

    def best(self) -> tuple[Design, float] | None:
        rows = self.elite_rows()
        if not rows:
            return None
        r = max(rows, key=lambda r: r["score"])
        return self._designs[r["design_id"]], r["score"]

    # ------------------------------------------------------------- disk

    def save(self) -> None:
        (self.root / "elites").mkdir(parents=True, exist_ok=True)
        rows = self.elite_rows()
        df = pd.DataFrame([{"design_id": r["design_id"], "b1": r["b1"], "b2": r["b2"], "b3": r["b3"],
                            "cell_b1": r["cell"][0], "cell_b2": r["cell"][1], "cell_b3": r["cell"][2],
                            "score": r["score"]} for r in rows],
                          columns=["design_id", "b1", "b2", "b3", "cell_b1", "cell_b2", "cell_b3", "score"])
        df.to_parquet(self.root / "archive.parquet", index=False)
        for r in rows:
            p = self.root / "elites" / f"{r['design_id']}.json"
            p.write_text(self._designs[r["design_id"]].model_dump_json(indent=2) + "\n")

    @classmethod
    def load(cls, root, cfg=None, reg=None) -> CompositionArchive:
        a = cls(root, cfg=cfg, reg=reg)
        df = pd.read_parquet(a.root / "archive.parquet")
        for row in df.itertuples(index=False):
            d = Design.model_validate_json((a.root / "elites" / f"{row.design_id}.json").read_text())
            a._insert(d, float(row.score), int(row.b1), float(row.b2), float(row.b3))
        return a

    def heatmap(self, path_png) -> None:
        """b1 rows by (b2, b3) columns; empty cells blank."""
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        n1, n2, n3 = self.dims
        grid = np.full((n1, n2 * n3), np.nan)
        for r in self.elite_rows():
            c1, c2, c3 = r["cell"]
            grid[c1, c2 * n3 + c3] = r["score"]
        fig, ax = plt.subplots(figsize=(10, 3.2))
        im = ax.imshow(grid, aspect="auto", cmap="viridis", interpolation="nearest")
        ax.set_yticks(range(n1), B1_LABELS[:n1])
        ax.set_xticks([k * n3 + (n3 - 1) / 2 for k in range(n2)], [f"b2 bin {k}" for k in range(n2)])
        for k in range(1, n2):
            ax.axvline(k * n3 - 0.5, color="white", lw=1.5)
        ax.set_xlabel("b2 slenderness bin, b3 stiffness bins within")
        ax.set_title(f"coverage {self.coverage():.3f}, QD-score {self.qd_score():.2f}")
        fig.colorbar(im, ax=ax, label="composite score")
        fig.tight_layout()
        fig.savefig(path_png, dpi=150)
        plt.close(fig)

    def summary(self) -> dict:
        b = self.best()
        return {"elites": len(self), "coverage": round(self.coverage(), 4), "qd_score": round(self.qd_score(), 4),
                "best_design_id": None if b is None else b[0].design_id,
                "best_score": None if b is None else round(b[1], 4)}
