# 2026-10-23: coupler in the blind draws (prereg item 20): stopped at the grammar rules

Sim-engineer (Opus), dispatched by the orchestrator to implement item 20 of
`docs/decisions/2026-10-23-prereg-decisions-by-silence.md` ("the coupler (one servo, one spool,
floating yoke) with the XL330 for G1") in `rules.derive` / `sampler.sample_blind`, with the
instruction to stop and report if drawing the coupler needs a grammar rule change beyond the
sampler. It does, twice. No change to `biogripper/grammar/`, `experiments/archive/descriptors.yaml`,
the b2 edges or their pinned test. No Qwen, no Slack.

## What blocks it

1. **Status.** `grammar/bricks/coupler.yaml` is `status: template`. The validator's library rule
   (`validate.py` rule 6, `USABLE = {"available", "printed_ok"}`) rejects every design that
   carries it ("coupler has status template", as `tests/cad/test_coupler.py` pins). A sampler that
   draws the coupler today returns no valid coupled design. Needed: a brick-curator promotion
   entry moving `coupler` to `available` (CLAUDE.md: a brick enters the library only so). For
   `library-v1` it must also be `printed_ok` with its coupon (`hardware/calibration/coupons.yaml`
   `coupler`).
2. **Tendon kind.** The validator joins only `nylon_0_7` tendons on a coupler ("coupler: takes
   nylon_0_7 tendons only", `validate.py`; the yoke holes are sized for the 0.7 mm cord,
   `CouplerCAD.check`). In the blind stream at seed 1001, 1,374 of 2,000 designs have a palm;
   by (tendons, of which nylon_0_7): (2, 0) 119, (2, 1) 340, (2, 2) 248, (3, 0) 58, (3, 1) 192,
   (3, 2) 291, (3, 3) 126. Only 374 palms (27 %) can put all their tendons on one coupler; 291
   more can couple two and keep a spool for the strip tendon; 709 cannot couple at all. "One
   servo per gripper" for every palm needs one of:
   - (a) the coupler taking `tpu_strip` tendons: a validator rule change and a yoke hole for the
     strip section in `CouplerCAD` (cad-engineer, template change with its decision entry);
   - (b) palm designs drawing `nylon_0_7` routes only: a sampler change, but it removes the
     strip tendon from every complete gripper, a search-space decision for the orchestrator and
     Francis, not a coupling;
   - (c) accepting a coupler for the nylon tendons and a spool per strip tendon (two or three
     servos on those palms), which is not what item 20 says.

## What-if numbers (in memory only; `scripts/coupler_blind_whatif.py`, writes nothing)

The coupler set `available` in a copy of the registry; `derive` wrapped so that a palm's spool
tendons on `nylon_0_7` share one coupler where there are at least two (coupler parameters drawn
uniformly, `inputs` = the count, servo fixed to `xl330_m288` as decided, spool radius above the
horn counterbore floor as `_spool` does). 2,000 draws, seed 1001.

| | Baseline (main, unchanged) | (c) nylon tendons coupled | (b) palm routes forced to nylon |
|---|---|---|---|
| Valid designs / derivations | 2,000 / 2,000 (100 %) | 2,000 / 2,001 (99.95 %; the reject is a fin_ray rib draw) | 2,000 / 2,000 (100 %) |
| Palms | 1,374 | 1,343 | 1,339 |
| Palms with a coupler (2 / 3 inputs) | 0 | 593 (469 / 124) | 1,339 (658 / 681) |
| Palms by bay servos (1 / 2 / 3) | 0 / 707 / 667 | 328 / 748 / 267 | 1,339 / 0 / 0 |
| b2 quantile edges | 4.83, 5.94, 7.41, 9.67 | 4.87, 6.00, 7.41, 9.56 | 4.90, 6.09, 7.36, 9.49 |
| Occupancy under today's edges | 404, 395, 401, 400, 400 | 382, 398, 421, 411, 388 | 382, 373, 460, 403, 382 |
| Occupancy under its own edges | 404, 395, 401, 400, 400 | 402, 398, 401, 399, 400 | 398, 401, 401, 401, 399 |

Baseline fingerprint: sha256 of the 2,000 design_ids c8af9668c122147d, first db64dd20cd08, last
3a5384143cb0 (the b2 re-bin entry's sample). Every variant re-validates 2,000 of 2,000. Either
coupling moves the b2 edges by at most 0.18 (bin 4's lower edge); b2 itself is the chain's
length over its distal width and does not read the actuator, so the shift comes from the stream
(the coupler draw consumes random numbers).

A consequence for the scores, from `docs/decisions/2026-10-21-coupler-mjcf.md`: the XL330
coupler gives 17.3 N per tendon with three inputs at the default 10 mm spool radius against
52 N per spool servo, and the three-finger fixture's tips moved 18.8 / 13.3 / 13.3 mm against
126.7 / 87.4 / 110.4 mm with three spools in the curl smoke. Coupling every palm will lower the
blind arm's grasp scores; the XM430 fallback of item 20 is for when the coupons show the force
short.

## What is needed before the b2 edges are re-pinned

1. The brick-curator's promotion of `coupler` to `available` (and its coupon for `printed_ok`).
2. The orchestrator's (or Francis's) choice among (a), (b), (c) for strip-tendon palms; (a) goes
   to the cad-engineer.
3. Then the `derive` change (sampler only), blind validity on 2,000 draws at seed 1001,
   `scripts/b2_rebin.py`, and the edges re-pinned in `descriptors.yaml`, the prereg draft
   sections 5 and 14 and `tests/search/test_descriptors.py`, as the b2 re-bin entry's caveat
   says. The edges in force stay 4.83, 5.94, 7.41, 9.67.

Also open from the record: Remko's view on the servo orientation in the bay (item 20); the
mutation and crossover operators (`rules.mutate`, `rules.crossover`) will need the same coupling
after a tendon edit or a finger swap, or the MAP-Elites arm's mutants fail the coupler's
`inputs` rule.
