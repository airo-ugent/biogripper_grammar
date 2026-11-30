---
name: calibrate-brick
description: Print the coupon set for one brick family and material (three elites from its per-brick MAP-Elites archive, or the wiping coupon and the media models) through the bambu print workflow, measure it on the UR and with the hanging scale, fit the MuJoCo parameters, report fidelity, mark the brick printed_ok and re-run its archive with the fitted parameters. Usage /calibrate-brick <family|wipe|media> <material>
---
# Calibrate a brick family

Inputs: a segment, tip or wrist family from `grammar/bricks/` (including `dxl_joint` and
`dxl_wrist`) and a material (`tpu95a`, `petg`, `pla`), or `wipe` (the wiping coupon of spec
section 7) or `media` (sponge, cloth, brush models). Coupon definitions:
`hardware/calibration/coupons.yaml`. Protocol: `hardware/calibration/protocol.md`. Lock,
tendon, antagonist, hub and mount families have no archive; their coupons are the fixed ones
in `coupons.yaml`.

1. Coupons from the archive: `uv run biogripper calibrate coupons <family> <material>` picks
   three elites from `experiments/bricks/<family>/archive` spread over the descriptor grid
   (the elite nearest the grid centre and the two farthest apart in descriptor space) and
   writes their design JSONs under `hardware/calibration/coupons/`, plus the fixed coupons
   (cantilevers, flexure hinges, clearance pieces). Compile and slice:
   `uv run biogripper compile hardware/calibration/coupons/<family>_<material>_<k>.json --root build/calib`
   then `uv run biogripper slice build/calib/<id>/compile.json`.
2. Print through the print workflow of `/print-queue` step 3 (approval in `#request` with print
   class `calibration`, plate-clear snapshot, `bambu print`, layer-3 snapshot,
   `bambu wait h2d --interval 30 --snapshot`, pause and `#request` on a failure, removal notice
   and success confirmation in `#request`, inspection into `hardware/prints/<job>.yaml`).
   TPU 95A from the external spool on the left nozzle. Log actual print time and grams against
   the slicer prediction in `hardware/calibration/print-log.csv`. A coupon is measured only
   after a human confirmed the print.
3. Measure. Force against displacement on the UR: `uv run python hardware/calibration/ur_press.py --coupon <name> --out hardware/calibration/measurements/<family>_<material>.csv`
   (1 mm steps to 20 mm, dwell 2 s, three repeats; `--dry-run` first). Tendon test with the
   hanging scale at 0, 5, 10, 15, 20 N tendon force, tip force on the second scale, appended
   to the same CSV with `kind=tendon`; for Dynamixel bricks, the servo at 20, 40, 60% of its
   current limit with the tip force on the scale, `kind=servo`. Mass on the 0.1 g scale. Photos
   at each step into `hardware/calibration/photos/`.
4. Fit: `uv run biogripper calibrate fit <family> <material>` writes the fitted stiffness,
   damping and friction (and for Dynamixel bricks the effective torque constant) into
   `hardware/calibration/params.yaml` with `source: fitted <date>` and prints the held-out
   error.
5. Report: `uv run biogripper calibrate report` updates `hardware/calibration/report.md`
   (family, material, fitted value, RMSE, held-out error, acceptance 20% met yes/no; for
   `wipe` the force error against the command and the pad slip; for `media` the fitted
   stiffness and drape numbers).
6. Status: a brick whose coupons printed, were confirmed and measured gets
   `status: printed_ok` in its YAML (the only status the frozen search library accepts);
   record the print log paths and the measurement CSV path next to it.
7. Archive re-run (the sim-to-real refinement): dispatch `sim-engineer` to run
   `uv run biogripper bricks qd <family> --evals 2000 --seed 6002` with the fitted parameters into a new
   archive version; report per family the change in coverage, QD-score and the elites that
   moved cell. The fitted archive is the one `library-v1` freezes.
8. If a brick cannot be printed reliably after two attempts, set `status: unavailable` with a
   `reason:` in its YAML and write `docs/decisions/<date>-<family>-unavailable.md`.
9. Commit measurements, params, report, print logs and the archive. The orchestrator may post
   the fidelity plot and the archive heat maps to `#show-and-tell`.

GPU: the bench runs on the CPUs; if a batched GPU run is wanted, it waits for the night window
and a human stopping Qwen on a `#request` message with the VRAM estimate.
