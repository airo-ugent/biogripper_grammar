---
name: run-trials
description: Run one trial session (one gripper, 120 trials over the twelve cleaning task-target pairs) from the pre-registered order, with live scoring, coverage photos, video and the second-rater sample. Usage /run-trials <session-date> <gripper>
---
# Run a trial session

Preconditions: tag `prereg-v1` exists; the gripper is assembled and its "as built" section is
filled; the fixtures, media and instruments are at hand and their poses are in
`experiments/trials/fixtures.yaml` (checked with the tape, 1 cm, photo filed); the overhead
coverage camera and the video camera are set; the gripper's TCP offset is measured; the UR5e
stands on the platform at the height used in simulation for the session's task families
(`experiments/trials/fixtures.yaml` records the height). If the platform is not available,
the UR5e runs from its table with the fixtures raised or lowered to the same relative height,
and the session log says so (a declared deviation, logged as an amendment if it persists).

1. Create `experiments/trials/session-<date>/`. Order:
   `uv run biogripper trials order --seed 3001 --gripper <gripper> --out experiments/trials/session-<date>/order.csv`
   (the same global seed yields the same order every time; blocked by gripper, randomised
   within the session).
2. `uv run biogripper trials sheet order.csv` writes `sheet.csv` (trial_id, gripper, task,
   pose_idx, success, damage, coverage, notes, photo_before, photo_after, video); Qwen job
   `trial-sheet` renders the printable copy.
3. Scripted primitives per platform from the same pre-sampled poses: UR5e with Robotiq or a
   printed gripper: `scripts/trials/ur_run.py` (airo-mono, wrist force regulation); UR with
   the DG-2F: the same script with `--gripper dg2f` (its own 24 V supply on); Realman RM75
   with the hand: `scripts/trials/rm75_run.py`. The primitive follows the task family: `wipe`
   (5 N, five lines, 4 cm spacing, 5 cm/s), `brush_pass` (three passes through the station),
   `pick_place` (lift 10 cm, hold 5 s, place).
4. Per trial: surfaces: draw the dot grid through the stencil, photo before, run `wipe`,
   photo after; the runner scores success live (cloth retained, no force alarm) and
   `biogripper trials coverage` fills the coverage column from the photos at the end of the
   session (success requires coverage at least 0.9). Instruments: run `brush_pass`; success
   if held through the passes and released within 2 cm. Media: run `pick_place`; success if
   lifted, held 5 s and placed within 2 cm. Damage: visible, or force above the target's
   threshold. Video file `<gripper>_<task>_<trial>.mp4`, photos `<gripper>_<task>_<trial>_{before,after}.jpg`.
5. End of session: `log.csv` complete (120 rows, coverage filled), videos and photos copied
   to Mammoet and OneDrive, commit the session folder (videos and photos git-ignored). Post
   the session's success count per pair and one or two clips to `#show-and-tell` (none of a
   gripper with a restricted brick); update `docs/research-plan.md` and
   `docs/tasks.xlsx`. Hardware problems during a session go to `#request`.
6. After the last session: `uv run biogripper trials rater-sample --seed 4001` writes
   `experiments/trials/second-rater-sample.csv` with hashed video and photo names; the second
   rater scores them blind into `second-rater-log.csv`. Then `git tag data-lock`.
