# G0 pre-review (reviewer, 2026-10-19 22:30, read-only)

Dispatched by the orchestrator ahead of the formal `/gate-review G0`; the reviewer had no
shell, so `uv run pytest`, `docs/tasks.xlsx` and the reporter's cron log were not checked.
Saved verbatim by the orchestrator (the reviewer role cannot write files).

## Verdict table

| G0 need | Evidence | Verdict | Caveat |
|---|---|---|---|
| vLLM, qwen-task, throughput | `docs/decisions/2026-10-14-qwen-serving.md:44-48`: 121.5 tok/s on one stream, 1,303.2 tok/s total at 32 streams. `experiments/usage.csv:2-4`: qwen-task answered; 27b returned 404. Tool-call smoke test (`tests/test_qwen_api.py`). | met with a caveat | The bench ran once per level and the bots' load at the time was not measured (decision line 40). A second bench gives 92.8 single and 750.0 total at 24 streams (`usage.csv:7`). `tests/test_env.py:22-29` skips the scout-key test unless `BIOGRIPPER_REQUIRE_KEYS=1`. |
| Operations (bots, Research Plan, tracker) | `docs/kit/operations.md`, `biogripper/ops/`, `tests/ops/` | met with a caveat | The Research Plan was last updated Sat 2026-10-17 14:38; Monday 2026-10-19 had no update before 18:00, which `operations.md:108` requires. The plan contradicts itself (weak claim 2). Tracker and reporter not checked. |
| Sim back-end decision with the arm scene | `docs/decisions/2026-10-14-sim-backend.md`: MuJoCo passes all four scenes, Genesis fails cloth (line 44); arm scene 1.32 s per candidate (line 61); Raman confirmed (line 115). | met | none |
| Grammar v0 with wrist and Dynamixel bricks | `grammar/bricks/wrist.yaml:4` available; `dxl_joint.yaml:4`, `dxl_wrist.yaml:4` pending_drawing; tests `tests/cad/test_templates.py:173,196`, `tests/mjcf/test_build_mjcf.py:98,141`. | met with a caveat | Dynamixel dimensions are datasheet estimates; `pending_drawing` keeps both bricks out of sampling. The tendon wrist archive has one elite at coverage 0.02. |
| Compiler to STL and MJCF | `build/first-finger-v2/cfd08e0de7ef/compile.json`, `slice.json`, `dfm.json`; `tests/cad/`, `tests/mjcf/` | met with a caveat | The MJCF has no loops and models the return strip as bending stiffness (`docs/decisions/2026-10-16-chain-joint-links.md:163-167`); the bench build has neither loops nor a pinned strip. |
| Grammar-compiled finger printed, confirmed, curling | `hardware/prints/2026-10-15-a.yaml:15` (Raman, 2026-10-16 11:38); `hardware/prints/2026-10-16-a.yaml:16` (Raman, 14:43). | **not met** | No curl yet. `inspection: []` in both logs, against the calliper inspection plan Task 17 step 2 requires. `hardware/calibration/first-print.md` does not exist. |
| Batch 1: at least 40 verified cards and a promotion list | `experiments/scout/batch-01/ranked.csv` 700 rows; `dropped.csv` 17; smallest class 40 (`summary.md:36`); `docs/decisions/2026-10-14-promotions-batch-01.md`, Francis's no-objection at line 704. | met with a caveat | "Verified" means the DOI or arXiv id resolves and the title matches (spec line 138); no card was checked against what its paper says. 70 of 700 cards have FDM evidence (`summary.md:21`). |

## Four weakest claims

1. **The printed design's provenance is wrong.** `build/first-finger-v2/design.json` gives cfd08e0de7ef `agent: human, parent: null`; it is the fixture `tests/fixtures/vertebral_3finger.json` with `material: pla` on the roots, derived by the orchestrator. Fix: parent = the fixture's id, one line in a decision entry.
2. **The Research Plan contradicts the decision log and itself.** Line 34 says fold "four" was decided while the log and commit 03c93bc make "eight" the default; lines 143-144 give 44 min for the 2,000-evaluation library run (a spike figure) against 12 to 24 h for the full protocol; the G0 row still says "TPU spool tomorrow"; request 10 is listed open; "G0 is 17 days away".
3. **The simulated curl the bench will be compared against has no fixed number or file.** "about 180 degrees" (line 29) with no file; 190° at 30 % pull from a scratchpad video; the spike gives 359.5° at 20 N. The simulated model (strip as bending stiffness, no loops) differs from the bench build (glued strip, no loops, optional pins); readiness puts the tendon force at full curl at 32 N against the XL330's 31 N. Fix: one sim run of the bench configuration in 10 % spool steps, written to `experiments/`.
4. **The print-log test does not check what the rule says.** `biogripper/ops/prints.py:29` only requires `confirmed_by` non-empty, not one of Raman, Francis or Elias; it does not require the plate-clear and layer-3 snapshots nor an inspection on a confirmed first print. Related: `grammar/bricks/link_loop.yaml` entered as `available` on a cad-engineer decision with no brick-curator promotion entry.

## Before 31 October, besides the bench curl

1. Calliper inspection in both print logs: pin hole, tendon channel, wall thickness of two segments.
2. `hardware/calibration/first-print.md` with tip travel, curl angle, tendon force, mass, design_id, slicer time and grams.
3. The bench-matched sim curl in a committed file (claim 3).
4. Fix the provenance of cfd08e0de7ef (claim 1).
5. Bring the Research Plan up to date: fold, cost figures, G0 row, request list (claim 2).
6. Give `link_loop` a curator entry or set it to `template`.
7. Restrict `confirmed_by` to the three named humans; require snapshots and an inspection for confirmed prints (claim 4).
8. Fix the assembly guide: step 5 "pin the tip to seg10 with the 7 mm pin" contradicts step 4 and the 14 mm tip pin.
9. Run the full `uv run pytest` with `BIOGRIPPER_REQUIRE_KEYS=1` and the live Qwen tests; record the pass count.
10. Confirm `docs/tasks.xlsx` is current and the 18:00 reporter is posting.
11. Write `docs/decisions/2026-10-xx-gate-G0.md` after Francis's answer.

## What holds up

Batch-1 counts trace to files (700 verified, 17 dropped, 300 worker rows in `usage.csv`); the
throughput numbers trace to `usage.csv:2`; the sim decision has a spike report and Raman's
confirmation; both print logs carry a human confirmation, snapshot paths and the design_id; the
wrist and Dynamixel paths have CAD and MJCF tests; Francis's no-objection to both promotion lists
is logged; the Dynamixel bricks build for the XL330, XC330 and XM430 in tests.

## Orchestrator's actions (2026-10-19 night)

Items 4, 5, 6, 7, 8 applied the same night (commit noted in the Research Plan);
item 3 dispatched to the sim-engineer; items 1, 2 asked of Raman and Elias at assembly;
items 9 to 11 in the loop before the gate review.
