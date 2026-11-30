# 2026-10-23: pre-registration questions 1 to 21 and 26 decided by the silence rule

Decided by the Fable orchestrator at the 09:01 loop tick on Friday 2026-10-23, under the rule
stated to Francis in `#request` on 2026-10-20 at 08:55 ("my recommendation in brackets; silence by
Friday 2026-10-23 means the recommendation") and repeated in
`experiments/prereg/prereg-v1-draft.md` section 16 ("decided by silence on 2026-10-23 unless
Francis answers"). Francis did not answer in the thread, in `#request` or in `#general` between
2026-10-20 08:55 and 2026-10-23 09:01 (thread ts 1792479351.631159 read at the tick: only the
orchestrator's own follow-ups 20, 21, 21-update and 22/26). Any later answer from Francis is an
amendment under section 12 of the draft; before `prereg-v1` is tagged it replaces the item here
without an amendment file. No Qwen run.

## Decisions (the recommendation of each item stands)

| # | Item | Decided |
|---|---|---|
| 1 | Pad model for scoring | Block in the rounds and arms; draping sheet at 10 mm with the weight-share held rule at the shortlist and in videos; prereg-v1 states both. Open detail for the registrar (section 7): which ranking selects when block and sheet disagree, and which enters H3 |
| 2 | Surface patches on bowl, pipe, corner | The real stencils follow the simulated patches (80 and 50 cells); S1 and S4 keep 20 x 20 cm |
| 3 | Bowl | Shallow serving bowl, 5 to 7 cm deep; S2 lanes clipped inside the rim |
| 4 | Compliance descriptor b3 | Probe cap 100 mm (bin 0 reachable, edges unchanged); held-check probe with the cylinder in the fingertip gap; "no grasp" recorded as a sentinel. Open detail for the registrar (section 4): sentinel as a flag in bin 0 or as a value outside the grid |
| 5 | Arm budgets | DfM failures free and replaced in every arm (spec 8.1, the code default). Correction 2026-10-23 11:00: the agent arm already replaces (rounds.run_round, 2026-10-20 alignment, commit e11a84a); the draft's section 1 note was stale and the registrar pass removed it |
| 6 | H1 "beats" | Pooled success rate, exact test per pair and per printed design, corrected across designs |
| 7 | H2 with one seed per arm | Bootstrap over candidates |
| 8 | H3 | Point estimate rho > 0.5; after the fallback rule, on the cells that remain |
| 9 | Coverage denominator | 150 cells always, reachable count reported beside it |
| 10 | Library-run seed | 7001 |
| 11 | Trial order | Interleaved within sessions, grouped by pair (fixture swaps 110 to 11) |
| 12 | Real force limits | 20 N on surfaces; a per-trial safety stop scores as a fail |
| 13 | Real cloth fold | Eight, as in simulation |
| 14 | Cleared-cell threshold | 10 % of the dot's ink remaining |
| 15 | Camera | A second fixed camera for S3's outer rows and the S4 wall |
| 16 | "Laminated tile" | Glazed ceramic |
| 17 | Return strip model | Decided by the bench curl: the MJCF default switches to the tension model if the printed finger bends at the root only (`experiments/calibration/first-finger-sim-curl.md`). No change until the bench runs |
| 18 | 85A TPU in the print profiles | Yes, after a coupon: 85A enters `hardware/print-profiles/materials.yaml` only once a printed coupon (with a durometer reading of the H2D's TPU 95A beside it, as asked on 2026-10-21) is on record. Nothing is bought or printed for it without the usual `#request` approval |
| 19 | Engineered inside-corner scraper tip | Yes: the cad-engineer may add it as an engineered brick (like the mounts) with its own decision entry and a printed coupon as its evidence, since four scouting batches found no biological source. Not scheduled yet; it enters the plan after the bench v6 pass |
| 20 | One servo per gripper or per finger | The coupler (one servo, one spool, floating yoke) with the XL330 for G1; XM430 if the coupons show the force is short (`docs/decisions/2026-10-20-palm-fit.md`). Remko's view on the servo orientation in the bay is still wanted (hardware brief item 1) |
| 21 | Tips bench fitness | Stall cap on (travel under 0.5 of 50 mm or ratio above 2.0; flag; flagged elites not used as coupons); pitch hold-off on (2 deg margin); no `min_contact_fraction`; `tip_bistable` dragged pitch-locked with the printed leaf travel and `material` frozen at tpu95a. bench.yaml goes to version 6; the nine tip archives are re-run at seed 6001 |
| 26 | b2 reach-slenderness bin edges | Re-binned on the 2,000-draw blind sample's quantiles at prereg-v1 (seed 1001), since the frozen edges were set on the old length rule |

Items 18 and 19 are the two where the draft's registrar read "no recommendation" into the
question text; the `#request` post Francis saw carried the brackets "[yes, after a coupon]" and
"[yes]", and the rule as communicated is what binds. They are recorded as the brackets say and
named first in the `#request` notice so that one word from Francis reverses either.

## Still open (no silence default)

- 22: force-band width around 5 N for the descriptive analysis. Not yet put to Francis.
- 23: how force is read on the RM75 for the force limit and the safety stop of 12. Not yet put
  to Francis.
- 24: the spec 14 item 1 proposals (5 N wiping target, composite weights, readiness rules,
  optional fourth arm, D5 descriptors, bins and budgets). Covered by Francis's signature at the
  freeze.
- 25: the spool bay. Same item as 20; decided there.
- Four-finger palms (asked 2026-10-21 and 2026-10-22): a spec revision of the finger count (2 or
  3) is Francis's; the validator keeps rejecting four until then.

## What this triggers

1. The bench.yaml v6 pass (sim-engineer, dispatched at this tick): item 21 (stall cap,
   hold-off, bistable locked), the nine tip archive re-runs at seed 6001, the b2 re-bin of 26
   on the seed-1001 blind sample, the wrist archive re-run with the real drive of 2026-10-21
   (`docs/decisions/2026-10-21-wrist-drive-sim.md`), the b3 probe diagnosis on the redrawn set
   (`experiments/archive/b3-probe-designs-2026-10-21.json`) with the 100 mm cap and the held
   check of item 4, the coupon section of the archives written against the archive's own
   context, per-family wrist stiffness, and the lamella press note. Every change carries its own
   decision entry; this file only records that the questions are closed.
2. `experiments/prereg/prereg-v1-draft.md` section 16: the items above marked decided with a
   pointer to this file (edited at this tick).
3. Items 1, 4 and 5 leave a registrar detail each (noted in the table) for the
   experiment-registrar pass before the freeze.

## Files

- `experiments/prereg/prereg-v1-draft.md` (section 16, the questions and their recommendations)
- `docs/research/2026-10-20-tips-bench-fitness.md`, `docs/research/2026-10-20-bistable-bench.md`
  (item 21), `docs/decisions/2026-10-20-prereg-code-alignment.md` (item 26),
  `docs/decisions/2026-10-20-palm-fit.md` (item 20), `hardware/fixtures/README.md` (items 2, 3,
  11, 14, 15, 16)
- `#request` thread ts 1792479351.631159 (the questions as put to Francis)
