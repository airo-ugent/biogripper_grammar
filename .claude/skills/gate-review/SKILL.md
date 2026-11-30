---
name: gate-review
description: "Run the go/no-go review of a gate (G0 to G4) with the right reviewers, ask Francis for the decision in #request and record it. Usage /gate-review G<n>"
---
# Gate review

Evidence per gate (spec section 10):
- G0 (2026-10-31): `uv run pytest` green including the vLLM tools smoke test and a `qwen-task`
  smoke run; the Qwen throughput figure in the serving decision file; operations running
  (Slack channels, investigator, reporter cron, `docs/research-plan.md`, `docs/tasks.xlsx`,
  `hardware/prints/` log); `docs/decisions/*-sim-backend.md` with the spike report on the
  UR5e scene; compile and MJCF of the fixture work (wrist and Dynamixel paths tested);
  `hardware/calibration/first-print.md` shows a grammar-compiled vertebral finger printed
  through the bambu workflow, confirmed by a human (`hardware/prints/<job>.yaml`), that curls
  under its tendon; `experiments/scout/batch-01/ranked.csv` with at least 40 verified cards
  and the promotions decision file.
- G1 (2026-11-30): per-brick archives in `experiments/bricks/`; `hardware/calibration/report.md`
  with fidelity per family on the elite coupons and the wiping coupon, archives re-run with the
  fitted parameters; `assets/tasks/tasks.yaml`, the fixtures built and
  `experiments/trials/fixtures.yaml`; `grammar/library-v1.yaml` and tag `library-v1`;
  `biogripper readiness` running; tag `prereg-v1` with descriptors, bins and QD metrics;
  decision files for sensing and the wrist exit.
- G2 (2026-12-20): ten agent rounds, `funnel.csv`, `isolation-audit.txt`, the agent archive;
  `experiments/arms/blind-results.csv` and `map-elites-results.csv` with their archives (and
  `workers-results.csv` if run); the library run archive; `experiments/shortlist.md` with
  three designs from three different b1 cells, readiness evidence and
  `experiments/finger-proofs.md` reviewed by the panel trio;
  `experiments/shortlist-approved.md` written by Francis; `experiments/print-queue.csv`
  started.
- G3 (2027-01-31): six grippers assembled (as-built sections), every part confirmed in
  `hardware/prints/`; fixtures as built; 720 trials with coverage filled; tag `data-lock`;
  `docs/kit/` complete (bio-block catalogue, page per brick with its archive, composition
  archive, tutorial, worked examples, scouting guide).
- G4 (2027-02-22): paper draft, figures and video.

Procedure:
1. Collect the evidence paths; list what is missing before any review.
2. Reviewers: G0, G1, G3 dispatch `reviewer` (Opus) here on Mammoet. G2 and G4 run from
   Francis's Clairo session on his Mac against the local clone of this repo (pull first): G2
   dispatches the panel trio panel-asfour, panel-kuppuswamy and panel-de-baets on
   `experiments/shortlist.md`, `experiments/finger-proofs.md` plus `prereg-v1.md`; G4 runs
   `/panel-review` with the full panel on `paper/`. Those agents only read; the repo stays
   private on both machines.
3. Post in `#request` for Francis: the gate, the evidence list with what is missing, and the
   must-fix list. Settle each point with him in that thread; never write a point straight
   into the log. No restricted content in the thread.
4. Write `docs/decisions/<date>-gate-G<n>.md`: evidence checked, must-fix items with their
   resolution, go or no-go, fallbacks activated (four-gripper block, wrist dropped, optional
   arm or scouting batch 2 cut, DG-2F lane dropped), Francis's word with the Slack thread
   link and the date.
5. Update `docs/research-plan.md` and `docs/tasks.xlsx`; post the outcome to `#general`;
   commit and push.
