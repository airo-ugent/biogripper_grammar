# Pre-registration draft: retired bricks and the catfish lip (registrar pass 5)

Date: 2026-11-16. Experiment-registrar (Claude Opus 5.5), dispatched by the Fable orchestrator.
File changed: `experiments/prereg/prereg-v1-draft.md` only. `prereg-v1` is not tagged, so the
draft is edited in place (its "How to read" section). The registrar decided nothing: every
change carries a decision of 2026-11-14 into the draft. No score weight, descriptor, bin, task or
policy primitive changed (`experiments/prereg/score-weights.yaml` untouched).

Causes:
- `docs/decisions/2026-11-14-bio-inspired-bricks-only.md` (Raman Talwar's direction: every
  mechanism brick needs a real biological source card; open to change by Francis).
- `docs/decisions/2026-11-14-bio-audit-actions.md` (the actions Raman agreed).
- `docs/decisions/2026-11-14-retire-waterbomb-miura.md` (`wrist_waterbomb` and `pad_miura`
  status `unavailable`).
- `docs/decisions/2026-11-14-tip-corner-scraper-catfish-lip.md` (`tip_corner_scraper` redrawn as a
  catfish-tooth lip, `form: tooth`, `neck_mm`; `wrist_cross_flexure` cites the knee).
- `docs/decisions/2026-11-14-promotions-batch-05.md` (hedgehog card parked, no new brick).

## Edits

Line numbers: "before" in the draft at `5676b5c`, "after" in this commit. Long rows are quoted in
the part that changed. Two further edits outside the table: the version line (line 3) names pass 5,
and a section "Changes on 2026-11-16 (registrar pass 5)" (lines 79 to 96 after) lists the changes
by section.

| # | Line before / after | Where | Before | After |
|---|---|---|---|---|
| 1 | 693 / 710 | section 5, per-brick family table, Wrists row | "wrist, dxl_wrist, wrist_cross_flexure, wrist_waterbomb, wrist_buckle_ring" | "wrist, dxl_wrist, wrist_cross_flexure, wrist_buckle_ring (`wrist_waterbomb` retired 2026-11-14, status `unavailable`, retire entry: still in the bench.yaml list, skipped by `bricks qd --all`, not searched)" |
| 2 | 709 / 726 | section 5, tip archives under version 6 | "pad_miura has no archive" | "pad_miura has no archive (retired 2026-11-14, status `unavailable`, retire entry)" |
| 3 | 711 / 728 | section 5, version 7 `tip_corner_scraper` row | ends "the nine version-6 tip archives stand" | adds: the numbers are the solid wedge's; since 2026-11-14 a catfish-tooth lip (`form: tooth`, `neck_mm`); the archive is stale, its re-run owed by the sim-engineer; bench and MJCF simulate the lip as the rigid wedge, no neck hinge, no calibrated neck stiffness (`neck_bend` on the `csl_*` coupons, not printed). The archive numbers (coverage 0.188, 12 elites, best 0.740, QD 7.34) kept |
| 4 | 716 / 733 | section 5, wrist archives re-run 2026-11-05 | "wrist_waterbomb 6 / 0.094 / 3.44 / 0.869;" | same numbers plus "(retired 2026-11-14, status `unavailable`; archive kept in `experiments/bricks/wrist_waterbomb/` as a record, not searched; retire entry)" |
| 5 | 721 / 738 | section 5, stale-archives paragraph | "the four other wrist families, `wrist`, fin_ray" | "the four other wrist families (one of them `wrist_waterbomb`, retired 2026-11-14), `wrist`, fin_ray" |
| 6 | 727 / 744 | same paragraph | "pad_miura has no archive." | "pad_miura has no archive and is retired (2026-11-14, retire entry). The tip_corner_scraper archive among the ten is the wedge's and stale since the lip of 2026-11-14 (version 7 row above)." |
| 7 | 785 / 804 | section 5, open items | "whether the waterbomb plateau force becomes a descriptor (that changes D5);" | the same, plus: no brick carries it since the retirement; no wrist left caps the axial force (the waterbomb's slide `w_axial` was the only one); a hedgehog-spine column wrist is a candidate, not promoted (card `blk_hedgehog_spine_axial_buckling_limiter` parked); whether the search needs an axial force cap is open for Francis (flag 1). Kept open |
| 8 | 1300 / 1323 | section 14, "Bench version and families", value | "10 tip archives (pad_miura listed without an archive), 5 wrist families" | "10 tip archives (pad_miura listed without an archive, retired 2026-11-14; the tip_corner_scraper archive is the wedge's, stale since the lip of 2026-11-14), 5 wrist families in bench.yaml of which 4 are searched (`wrist_waterbomb` retired 2026-11-14, archive kept)" |
| 9 | 1300 / 1323 | same row, sources | ends "`docs/decisions/2026-11-09-bench-v9-segments.md`" | adds the retire entry and the catfish-lip entry |
| 10 | 1301 / 1324 | section 14, tip_corner_scraper fitness, state | ends "is the orchestrator's bench.yaml change)" | adds "; the brick is a catfish-tooth lip since 2026-11-14 (catfish-lip entry), the weights unchanged". Weights 0.35 / 0.35 / 0.3 untouched |
| 11 | 1304 / 1327 | section 14, noise floor | "tip_corner_scraper 0.00002," | "tip_corner_scraper 0.00002 (the wedge, before 2026-11-14)," |
| 12 | 1324 / 1347 | section 14, search space, scraper row | "Engineered inside-corner scraper tip \| `tip_corner_scraper` (brick 39, status `template`, `biology: none`), one-part symmetric wedge ... ; bench version 7 archive; the `corner_wipe` coupon not printed" | "Inside-corner scraper tip \| ... built 2026-10-26 as an engineered wedge (`biology: none`); since 2026-11-14 a catfish-tooth lip (crown on a dorsal neck, `neck_mm` 0.8 to 2.0, one-way bend onto a stop; `biology:` suckermouth catfish scraping teeth; corner seating engineered); designs without `form` build the wedge; archive stale, re-run owed; no neck hinge in bench or MJCF, stiffness uncalibrated; the `csl_*` coupons not printed". Sources add the catfish-lip, actions and `coupons.yaml`; state adds "redrawn 2026-11-14" and flag 3 |
| 13 | 1466 / 1489 | section 15 item 24 | ends at "(... tip-corner-scraper-bench.md section 6)." | five lines added: the lip; range stops, invalid count and archive are the wedge's; archive stale until the re-run; lip simulated as the rigid wedge; neck hinge neither modelled nor calibrated (`neck_bend`, not printed) |
| 14 | 1477 / 1505 | section 15 item 27 | "the waterbomb plateau;" | "the waterbomb plateau (no brick carries it since the retirement of 2026-11-14; whether the search needs an axial force cap is flag 1 of this entry);" |
| 15 | 1484 / 1513 | section 15 item 29 | "Sensing and wrist decisions (plan Task 23 steps 3 and 4)." | adds: four wrist bricks remain (`wrist` available, `wrist_buckle_ring` available, `wrist_cross_flexure` template, `dxl_wrist` pending_drawing); none caps the axial force; hedgehog-spine column wrist a candidate, not promoted; the wrist decision is a G1 item for Francis (flag 1) |
| 16 | 1627 / 1662 | section 16 item 19 | ends "A word from Francis reverses item 19 and the brick with it." | adds: since 2026-11-14, on Raman's direction, the brick is a catfish-tooth lip with the corner seating still engineered; archive stale, neck hinge uncalibrated; whether item 19's "engineered brick" stands beside that direction is for Francis (flag 3) |

Left as they are, on purpose: the change logs of earlier passes (lines 150, 160 and 237 before),
which record what was true then; the Tips family row (line 692 before), which never listed
`pad_miura` or `tip_corner_scraper`.

## Force-capping wrist: what depends on it

No wrist left in the library caps the axial (pressing) force: the waterbomb was the only one
(retire entry, "G1 wrist decision"). A hedgehog-spine column wrist is a candidate only: its card
is parked without a force-displacement curve (promotions batch 5, "Candidates for a later
promotion" item 2). In the draft:

- The trial and simulation protocol does not rely on a passive force cap. The wipe primitive
  regulates the normal force with the wrist F/T sensor (draft line 542 after), and the real 20 N
  surface limit has a safety stop (line 1072 after, Q12). No protocol item is flagged on this
  ground.
- Dependent items, flagged and left open: the D5 question whether the waterbomb plateau becomes
  a descriptor (section 5 open items, line 804 after; section 15 item 27) and the G1 wrist
  decision (section 15 item 29).

## Flags for Francis (not resolved here)

1. **Axial force cap.** With `wrist_waterbomb` retired, should the search have a wrist that caps
   the pressing force before `prereg-v1`? If yes, the hedgehog-spine column wrist needs a card
   promotion and a coupon that shows a plateau first (retire entry; promotions batch 5). If no, the
   D5 plateau-descriptor question closes as moot. Part of the G1 wrist decision.
2. **bench.yaml still names the retired bricks.** `experiments/bricks/bench.yaml` lists
   `wrist_waterbomb` in the wrist families (line 352) and `pad_miura` in the tips families (line
   134), its fitness (line 211) and runs (lines 265, 292). The code skips both
   (`biogripper/search/brick_qd.py` line 494, `QD_STATUSES`), and the retire entry left the file
   as is because it freezes with `prereg-v1`. Whether the frozen bench drops them is a bench change
   (orchestrator) for Francis's signature at the freeze.
3. **Q19 against the 2026-11-14 direction.** Item 19 (decided by silence on 2026-10-23) allowed an
   engineered corner brick; Raman's direction of 2026-11-14 requires a biological source per
   mechanism brick, and the lip meets it for the edge only: the corner seating stays engineered
   (catfish-lip entry, "Task B"). The direction is open to change by Francis.
4. **Scraper archive and sim model at the freeze.** The tip_corner_scraper archive is the wedge's
   and stale; the lip's archive re-run and the neck hinge (stiffness, one-way stop) in the bench
   and MJCF are owed by the sim-engineer, and the stiffness has no calibration until the `csl_*`
   coupons print. The bench weights 0.35 / 0.35 / 0.3 were set for the wedge and stand until
   `prereg-v1`. Whether the freeze waits for the re-run and the hinge, or freezes with the lip
   simulated as a rigid wedge and says so, is for Francis.

## Bricks the draft names against `grammar/bricks/*.yaml`

Every brick the draft names exists. Only `wrist_waterbomb` and `pad_miura` are `unavailable`, and
every mention of them is now marked retired. Other mismatches found:

- `dxl_joint` and `dxl_wrist` are `pending_drawing`; the draft lists both among the benched
  families with archives. `bricks qd --all` takes them only with `--include-pending`
  (`biogripper/search/brick_qd.py` lines 57 and 494). Not changed; recorded.
- `experiments/bricks/bench.yaml` line 31 still calls the scraper "engineered brick of prereg
  question 19" (comment).
- `experiments/bricks/README.md` line 24 lists `pad_miura` in the Tips row without a retired mark
  (lines 29 and 85 mark it).
- `docs/research-plan.md` line 328 still says the draft names `wrist_waterbomb`; done by this
  entry once merged.
- b2 edges: the retirements do not move the blind stream (both bricks were `template` and never
  drawn, retire entry "What `unavailable` does"); `tip_corner_scraper` is `template`, not drawn.
  Once it is promoted, the sampler writes `form: tooth` and `neck_mm`, which changes the stream,
  and the section 15 item 25 re-pin rule applies.

## Tests

No test reads `experiments/prereg/prereg-v1-draft.md` (grep of `tests/` and `biogripper/` for
`experiments/prereg` finds only `score-weights.yaml` in `biogripper/critics/task.py`, unchanged).
The 11 test files that mention "prereg" were run after the edits
(`uv run --extra dev --env-file ... pytest -q $(grep -rl prereg tests/)`): 236 passed, 0 failed,
in 127 s.
