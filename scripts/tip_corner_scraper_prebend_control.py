"""Control run for the tip_corner_scraper archive re-run of 2026-11-17
(docs/decisions/2026-11-17-scraper-prebend-archive-rerun.md): the same 8-dimensional genome, the
same seed (6001), budget and bench, with every `tooth_prebent` genome decoded as `form: tooth`
(TPU too, not only PETG). The random stream is the archive's; the designs differ only where the
pre-bend was drawn. The difference between this archive and experiments/bricks/tip_corner_scraper
is the pre-bend's effect on the search; the difference between this archive and the one of
2026-11-16 (7-dimensional genome) is the search's own variance.

Writes to experiments/calibration/tip-corner-scraper-prebend/control-no-prebend/ (not a per-brick
archive; never a coupon source). CPU MuJoCo only, 16 processes, about 5 minutes.

uv run --env-file ~/.config/biogripper/env python scripts/tip_corner_scraper_prebend_control.py
"""

from __future__ import annotations

import json
import pathlib

from biogripper.search.brick_qd import run_brick_qd
from biogripper.sim import bench as B

OUT = pathlib.Path("experiments/calibration/tip-corner-scraper-prebend/control-no-prebend")
_couple = B.couple_params


def no_prebend(family: str, params: dict) -> tuple[dict, bool]:
    if family == "tip_corner_scraper" and params.get("form") == "tooth_prebent":
        return {**params, "form": "tooth"}, True
    return _couple(family, params)


if __name__ == "__main__":
    B.couple_params = no_prebend   # decode runs in this process; the workers only evaluate
    a = run_brick_qd("tip_corner_scraper", evals=2000, seed=6001, out_dir=OUT, processes=16)
    print(json.dumps(a.summary()))
