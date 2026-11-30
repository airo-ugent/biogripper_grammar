# 2026-11-03: pre-registration questions 22 and 27 to 30 decided by the silence rule

The silence deadline for these five questions was Friday 2026-10-30. The orchestrator session was
down from the evening of 2026-10-28 to 2026-11-03 15:20 CET, so they are recorded today
(2026-11-03 15:25 CET), not on the deadline. Francis did not answer in `#request` or `#general` between
the asks and this entry. The threads were read at recording time: 27 (ts 1792745406.849489), 28
and 29 (ts 1792748197.984279), 22 and 30 (ts 1793089943.750339; only Raman's answer to question
23, recorded in `docs/decisions/2026-10-27-rm75-force-reading.md`). Any later answer from Francis
replaces the item here before `prereg-v1` is tagged; after that it is an amendment. No Qwen run.

## Decisions (the recommendation of each item stands)

| # | Item | Decided | Follow-up |
|---|---|---|---|
| 22 | Force band for the descriptive conformance analysis | 4 to 6 N (±20 % around 5 N) as the main band, 3 to 7 N reported beside it; raster phase only, on the filtered reading the controller uses; if the wiping coupon misses 20 % at 5 N, 3 to 7 N becomes the main band | experiment-registrar, draft sections 9 and 16 |
| 27 | Coupon material for pad_plain, pad_scales, pad_pocket | `material` frozen at tpu95a in the per-brick search for these three families (as for tip_bistable); the three archives re-run | sim-engineer: re-runs, then the plate regeneration |
| 28 | Coupler and strip tendons | Option (a): the coupler takes strip tendons through the yoke coupling (cad-engineer template change plus a validator rule); the brick-curator promotes the coupler to available once its template compiles | cad-engineer, after the chain-integrity branch of 2026-11-03 merges (both touch `actuator.py`) |
| 29 | Trial order details | Each gripper's trials grouped inside a pair block; gripper list order frozen as in `hardware/fixtures/README.md`; pairing by pose and repetition, not by session | experiment-registrar |
| 30 | b2 reads the built section | b2 reads `built_section_mm`; edges re-pinned with `scripts/b2_rebin.py` in the same change (what-if: 5.57 / 6.66 / 7.92 / 9.97 on the seed-1001 blind stream) | sim-engineer |

## Order of the follow-ups

The first physical finger came back from assembly on 2026-10-30 with two hardware faults (no
segment-to-segment connection, a spool drilled for the XL330 horn on an AX-12A). That redesign
runs first (`docs/decisions/` entry from the cad-engineer, 2026-11-03), since the bench curl is an
open G0 item. The follow-ups above then run one dispatch at a time: 27 and 30 (sim-engineer),
22 and 29 (registrar), 28 (cad-engineer), then the stale archives and the plate regeneration.
