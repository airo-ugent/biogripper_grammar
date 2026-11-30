"""Per-phase force table of the media-model trials (reads experiments/sim/2026-10-20-media-models/*.jsonl).

    uv run python scripts/media_models_phases.py <set> <variant>[,<variant>] <design> <pair>
"""

from __future__ import annotations

import json
import pathlib
import sys

OUT = pathlib.Path(__file__).resolve().parents[1] / "experiments/sim/2026-10-20-media-models"
PHASES = ("settle", "descent", "arrive", "close", "lift", "hold", "brush", "shake", "margin")


def main() -> None:
    name, variants, design, pair = sys.argv[1], sys.argv[2].split(","), sys.argv[3], sys.argv[4]
    rows = [json.loads(x) for x in (OUT / f"{name}.jsonl").read_text().splitlines() if x.strip()]
    rows = sorted((r for r in rows if r["variant"] in variants and r["design"] == design and r["pair"] == pair),
                  key=lambda r: (r["variant"], r["pose"]))
    for r in rows:
        dg = r.get("diag", {})
        print(f"\n{r['variant']} {design} {pair} pose {r['pose']}: success {r.get('success')} held {r.get('retained')} "
              f"peak {r.get('peak_force_n', 0):.1f} N support {r.get('medium_support')} margin {r.get('hold_margin_n')} "
              f"rest tips r mm {dg.get('rest_tip_r_mm')} reason '{r.get('reason', '')}'")
        for ph in PHASES:
            p = dg.get("phases", {}).get(ph)
            if not p:
                continue
            line = (f"  {ph:8s} t {p['t_end']:6.2f}  grip-obj {p['peak_grip_obj_n']:7.2f}  grip-env {p['peak_grip_env_n']:7.2f}  "
                    f"obj-env {p['peak_obj_env_n']:7.2f}  share {p['support']:6.2f}  ncon {p['ncon']:3d}  drift {p.get('drift_mm', '-')}")
            print(line)
            if "tips" in p:
                print(f"           tips {p['tips']}  lowest {p.get('lowest_geom_bound_mm')} top {p.get('obj_top_mm')}")


if __name__ == "__main__":
    main()
