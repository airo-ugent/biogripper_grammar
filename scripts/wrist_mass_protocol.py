"""Wrist parts, brass inserts and spool servos on the MJCF bodies
(docs/decisions/2026-10-21-wrist-part-masses.md): body masses and the S1 / I1 protocol smoke
(5 poses, own g* per state) before and after, on the fixture a460bbd39fbb and on the same
three-finger design with each wrist family at its YAML defaults.

States:
- `parts`: the 2026-10-20 mapping (`body_masses` of the compiled parts without the wrist parts
  and the coupler, no BOM): wrist bodies on their box estimate, inserts and servos on no body.
- `parts+wrist+bom`: `compile_masses` (wrist parts on their bodies, inserts and spool servos
  where they sit).

Usage: uv run python scripts/wrist_mass_protocol.py --build <compile parent> [--jobs 10]
[--no-protocol] [--out experiments/sim/2026-10-21-wrist-masses/protocol.json]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import time
from dataclasses import asdict

import mujoco

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.mjcf.build_mjcf import body_masses, build_mjcf, compile_masses
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Brick, Design
from biogripper.grammar.validate import validate
from biogripper.sim import protocol as P
from biogripper.sim.backend import MujocoBackend
from biogripper.sim.tasks import load_tasks

FIXTURE = pathlib.Path("tests/fixtures/vertebral_3finger.json")
WRISTS = ("wrist_cross_flexure", "wrist_waterbomb", "wrist_buckle_ring", "dxl_wrist", "wrist")


def designs() -> list[tuple[str, Design]]:
    base = Design.model_validate_json(FIXTURE.read_text())
    out = [("fixture", base)]
    for w in WRISTS:
        raw = json.loads(FIXTURE.read_text())
        raw["wrist"] = Brick(type=w).model_dump()
        raw.pop("design_id", None)
        out.append((w, Design.model_validate(raw)))
    return out


def old_masses(folder: pathlib.Path) -> dict[str, float]:
    parts = json.loads((folder / "compile.json").read_text())["parts"]
    return body_masses([p for p in parts if not p["name"].startswith(("wrist_", "hub_"))])


def body_table(d: Design, reg, cal, old: dict, new: dict) -> dict:
    """Model body masses (g) of the gripper bodies whose mass changed, plus the totals."""
    def model(pm):
        return mujoco.MjModel.from_xml_string(build_mjcf(d, reg, cal, part_masses=pm))

    m0, m1 = model(old), model(new)
    rows = {}
    for b in range(m0.nbody):
        name = mujoco.mj_id2name(m0, mujoco.mjtObj.mjOBJ_BODY, b) or ""
        if name in ("mount", "hub") or name.startswith("w_"):
            rows[name] = [round(1000 * float(m0.body_mass[b]), 3), round(1000 * float(m1.body_mass[b]), 3)]
    root = mujoco.mj_name2id(m0, mujoco.mjtObj.mjOBJ_BODY, "mount")
    rows["gripper"] = [round(1000 * float(m0.body_subtreemass[root]), 1), round(1000 * float(m1.body_subtreemass[root]), 1)]
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", required=True)
    ap.add_argument("--jobs", type=int, default=10)
    ap.add_argument("--tasks", default="S1,I1")
    ap.add_argument("--poses", type=int, default=5)
    ap.add_argument("--no-protocol", action="store_true")
    ap.add_argument("--only", default="", help="comma list of labels (fixture, wrist families)")
    ap.add_argument("--out", default="experiments/sim/2026-10-21-wrist-masses/protocol.json")
    a = ap.parse_args()
    reg, cal = load_registry(), CalibParams.load()
    tasks = load_tasks(a.tasks)
    out: dict = {"tasks": a.tasks, "poses": a.poses, "designs": []}
    only = set(filter(None, a.only.split(",")))
    for label, d in designs():
        if only and label not in only:
            continue
        v = validate(d, reg, geometry=False)
        folder = pathlib.Path(a.build) / d.design_id
        if not (folder / "compile.json").exists():
            compile_design(d, reg, root=pathlib.Path(a.build))
        cj = json.loads((folder / "compile.json").read_text())
        old, new = old_masses(folder), compile_masses(folder)
        table = body_table(d, reg, cal, old, new)
        rec = {"label": label, "design_id": d.design_id, "valid": v.ok, "errors": v.errors[:5],
               "compile_mass_g": cj.get("mass_g"), "inserts": cj.get("inserts"),
               "wrist_parts": {p["name"]: p["mass_g"] for p in cj["parts"] if p["name"].startswith("wrist_")},
               "bodies_g": table, "unplaced_g": round(1000 * new.get("_unplaced", 0.0), 3), "runs": []}
        print(f"{label} {d.design_id} valid {v.ok}: {json.dumps(table)} unplaced {rec['unplaced_g']} g", flush=True)
        if not a.no_protocol:
            for state, pm in (("parts", old), ("parts+wrist+bom", new)):
                be = MujocoBackend().with_part_masses(d.design_id, pm)
                t0 = time.perf_counter()
                calib = P.design_calibration(d, reg, cal, be, tasks[0].platform_height_m)
                trials = P.run_protocol(d, reg, cal, tasks, be, poses=a.poses, jobs=a.jobs, calib=calib)
                row = {"mass": state, "g_star": calib["g_star"], "force_at_g_star_n": calib["force_at_g_star_n"],
                       "b3": calib["lateral_stiffness_n_per_mm"], "wall_s": round(time.perf_counter() - t0, 1),
                       "trials": [{k: v for k, v in asdict(t).items() if k != "peak_actuator"} for t in trials]}
                rec["runs"].append(row)
                print(f"  {state}: g* {row['g_star']:.4f} F {row['force_at_g_star_n']:.2f} N b3 {row['b3']:.3f} "
                      f"({row['wall_s']} s)", flush=True)
                for t in trials:
                    print(f"    {t.task_id} {t.pose_idx} succ {t.success} q {t.quality:.3f} "
                          f"cov {t.coverage if t.coverage is not None else float('nan'):.3f} "
                          f"peak {t.peak_force_n:.1f} retained {t.retained} {t.reason[:60]}", flush=True)
        out["designs"].append(rec)
    p = pathlib.Path(a.out)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(p)


if __name__ == "__main__":
    main()
