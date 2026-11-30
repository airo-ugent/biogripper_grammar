# Research Plan consistency pass (writer, 2026-10-20)

Dispatched by the orchestrator on 2026-10-20 14:05. Text only, no decisions. Worktree branch
`worktree-agent-a980863b4b387b2c6`, at main 5f414f3 at the start (no fast-forward needed). The
session had no shell: `uv run biogripper ops tracker show` and `pytest` were not run, and the
"merged" checks below come from files and code present on main, not from `git log`. The
"Last updated" line was left as it was, as instructed, although it still lists "Francis's 19
decisions" (now 26 questions) and "20 in review".

Sources checked: `docs/research/2026-10-19-g0-prereview.md` (weak claim 2), the decision
entries of 2026-10-16 to 2026-10-20, `experiments/prereg/prereg-v1-draft.md` (sections 13 and
16), `experiments/calibration/first-finger-sim-curl.md`, `hardware/prints/*.yaml`,
`hardware/calibration/coupon-plates/`, `experiments/bricks/bench.yaml`, `grammar/bricks/*.yaml`,
`grammar/blocks/index.yaml`, `experiments/usage.csv`, and `biogripper/` (validate, descriptors,
grammar CLI, ops/prints, nail_geometry, sim).

## Changes (38)

Structure
1. New section "State on 2026-10-20" with cards, bricks, archives, designs, tests and
   dispatches, each with its file.
2. Stage table header "Status 2026-10-14" changed to "Status 2026-10-20". Rows reordered 0 to 7,
   then real-world and paper (row 1 had stood above row 0). One line above the table states
   that every branch named in the rows is merged.
3. Every row rewritten as one paragraph in date order. Duplicates merged: Task 13 and Task 14
   each appeared three times in row 2. Row 2's stray "8 to 10 (rules, validators, blind sampler
   and MAP-Elites)" was removed, because Task 10 is in row 6.
4. The batch-1 templates (`tip_nail_scoop`, the two passive wrists) moved from row 1 to row 2.
   The batch-1 bench dispatch moved from row 1 to row 3, which points to the "New bricks"
   follow-up.

Stale statements corrected
5. Row 1: "Francis reads the list (request 12)" and "(request 13)" now read: no objection on
   2026-10-17, with card-level decisions delegated to the curator
   (`docs/decisions/2026-10-20-promotions-batch-03.md` line 7).
6. Row 1: "`pad_microspine` waits for a coupon, `rolling_contact` for batch 2" was dropped. Both
   were templated on 2026-10-19 and benched on 2026-10-20 (rows 2 and 3).
7. Row 1: the batch-3 counts with the j023 escalation (680 and 669) were added from
   `experiments/scout/batch-03/summary.md`.
8. Row 2: "Task 12 ... every brick has a template" is now limited to the bricks then in the
   registry; `taper` stays a rule (`docs/decisions/2026-10-19-taper-template.md`).
9. Row 2: `link_loop` back at `template` since 2026-10-19 (`grammar/bricks/link_loop.yaml`).
10. Row 2: the 2026-10-19 templates of `pad_microspine`, `rolling_contact` and
    `wrist_buckle_ring` were added (decision files of 2026-10-19).
11. Row 2: "the fixture curls about 180 degrees per finger" now carries the reconciliation: it
    is a 3-finger mean, 192.9 deg on the 2026-10-20 code
    (`experiments/calibration/first-finger-sim-curl.md`).
12. Row 2: the 2026-10-20 slicer-infill and default-infill decisions were added; they were
    missing.
13. Row 2: the `body_mass` text said "proposed for the 6002 re-run". It now gives the
    orchestrator's decision of 11:18 (`docs/decisions/2026-10-20-default-infill.md`).
14. Row 2: `docs/research/2026-10-20-mjcf-masses.md`, "branch ... not merged", now reads merged.
15. Row 2: `docs/decisions/2026-10-20-nail-scoop-hinge-shift.md`, "branch ... not merged", now
    reads merged (`biogripper/compiler/cad/nail_geometry.py` carries the shift).
16. Row 2: the palm fit now points to prereg questions 20 and 25.
17. Row 3: the mass-model branch `worktree-agent-ad1bffa7642b7dc3e`, "not merged", now reads
    merged.
18. Row 3: the bistable branch `worktree-agent-af4b88f84c0696a70`, "not merged", now reads
    merged (`biogripper/sim/bench.py`, bench.yaml version 5).
19. Row 3: the scoop press ladder decision (10:38) and the tip_nail_scoop re-run at 10:44
    (4820260) were added.
20. Row 3: the pad_core re-run decision (11:28) and the orchestrator's note of 11:46 (locked
    tip_bistable for version 6) were added.
21. Row 3: the family count (21: 7 segments, 9 tips, 5 wrists) was added.
22. Row 4: "resent 13:48" changed to 13:47, as in `hardware/prints/2026-10-15-a.yaml`.
23. Row 4: the bench reference `experiments/calibration/first-finger-sim-curl.md` (2026-10-19,
    updated 2026-10-20) was added with its two predictions. The "next" list gained the calliper
    inspection and `first-print.md` (pre-review items 1 and 2).
24. Row 5: branch `worktree-agent-aa2596ea1d75407b5`, "not merged", now reads merged. The
    open tranche-1 approval and the lamella press-coupon note were added.
25. Row 6: "the arms run only with `--toy` until the Task 20 runner exists" was stale. The arms
    use the runner by default (`biogripper/grammar/cli.py`).
26. Row 6: b3 is now measured by the probe, with `b3_predicted` kept as the placeholder for
    predictions (`biogripper/search/descriptors.py`).
27. Row 6: the round-machinery and parameter-range branches, "not merged", now read merged.
    The validity sequence 2.6 % to 100 % to 75.0 % (at 0bea262) to 98.8 % is now stated in
    order.
28. Row 6: the prereg code alignment (ac3910b) was added: agent-arm replacements, b2 on chain
    lengths with 860 of 2,000 draws changing bin, and question 26.
29. Row 7: "The wiping protocol needs a design decision before `prereg-v1` (request 10 to
    Francis)" now states that request 10 was answered on 2026-10-16.
30. Row 7: the fold contradiction of pre-review weak claim 2 was fixed. The sentence "the pad
    is now ... eight ... and with it neither the control nor the fixture lifts the pad" put the
    four-fold result under "eight". It now reads: four, 0 of 20; eight, 18 of 20, set as the
    default by Francis at 14:34.
31. Row 7: "block or sheet stays with Francis" now gives Francis's 14:38 addendum (converge on
    the sheet) and the 2026-10-20 non-convergence result (prereg question 1).
32. Row 7: the 44 min library-run figure is now labelled a spike figure, not the full protocol
    (pre-review weak claim 2).
33. Row 7: the probe-diagnosis, sheet-convergence and media-models branches, "not merged", now
    read merged and point to prereg questions 1 and 4.
34. Real-world row: Task 19 branch, "not merged", now reads merged. "prereg Q6" (patch sizes)
    was stale after the renumbering: the patch sizes are now question 2, and the bowl, threshold,
    camera and tile are questions 3, 14, 15 and 16. Francis's 2026-10-17 arm decision (UR5e only)
    was added.
35. G0 row: rewritten with the pre-review items done (3 to 9) and the items still open (1, 2,
    10, 11, bench curl).
36. Follow-ups: in the batch-2 item, the done parts (buckle ring, pad_plain split, brief 03)
    were marked. The "190° at 30 %" figure carries its 2026-10-20 value and its load case. The
    validator item's fin_ray window was marked fixed on 2026-10-20. The wrist-slot "still open"
    was marked overtaken by the 2026-10-14 passive benches. The coupler and the tip_bistable
    items point to their decisions and prereg questions. "The first-finger plates sliced today"
    now reads "sliced that day".
37. Risks: the simulation-cost item now names the spike and full-protocol figures separately
    and adds the converged-grid cost.
38. "Open requests for humans" was reduced to four open items: the 26 prereg questions, the
    tranche-1 approval, the printer outage and the bench curl, plus one "not yet raised" line.
    Requests 1 to 14 were removed as answered.

## Contradictions not resolved

1. Brick count. The orchestrator's dispatch says 36 bricks; `grammar/bricks/` holds 37 YAML
   files. The 37th is probably `coupler` (09:18), after a count of 36 at 07:12, but no file
   gives a count. The plan uses 37.
2. Archive count. The dispatch says 19 archives. `experiments/bricks/bench.yaml` version 5
   lists 21 families and `experiments/bricks/` has 21 folders with `archive.parquet`.
3. Tranche-1 size. `hardware/calibration/coupon-plates/README.md` (table) gives 3 plates,
   22:49, 297 g and 22 coupons completed. `approval-requests.md` gives 23:12, 295 g, 24 coupons
   and 8 values. The plan states both. The likely cause is a regeneration after the per-part
   infill change, but no file says so.
4. Blind validity. Task 10 (2026-10-14) gave 0.31 over 1,000 draws.
   `docs/decisions/2026-10-20-parameter-ranges.md` measured 2.6 % at f006468 and reached 100 %.
   `docs/decisions/2026-10-20-palm-fit.md` then measured 75.0 % at 0bea262 "old test, old
   coupling". No entry explains the fall from 31 % to 2.6 % or from 100 % to 75 %, presumably
   the validator checks added between (the 08:12 palm-fit check in `experiments/usage.csv` line
   838). The plan states the numbers in order without an explanation.
5. Prereg question 26. Section 16 of the draft says questions 22 to 25 have not been put to
   Francis and gives no status for question 26, which still carries a silence default for
   2026-10-23. Whether it was posted is not recorded.
6. The printer outage named in the dispatch and in the "Last updated" line has no file in the
   repository (not in `docs/decisions/`, `hardware/prints/` or `docs/kit/`). The plan lists it
   without detail.
7. The test count (1,040 passed at 6185f63) has no source file; it appears only in this plan.
   Merges after 6185f63 (prereg code alignment, fixtures, coupons) are not counted.
8. Pre-review item 4 (provenance of cfd08e0de7ef): the pre-review records it as applied on
   2026-10-19, but `build/` is git-ignored, there is no decision entry, and the fix could not be
   checked.

## Not checked

- `docs/tasks.xlsx` (no shell for `ops tracker show`).
- Whether the pad_core archive was in fact re-run on the redrawn cores (decided at 11:28). The
  archive exists, but its date could not be read without git.
- Whether the MJCF still sizes fin_ray by `pitch_mm` (the grep on `build_mjcf.py` found no
  direct reference either way).

## Orchestrator's resolutions (14:14)

1. Bricks: 37 with the `coupler` stub of 09:18; the plan's number stands.
2. Archives: 21 under `experiments/bricks/`; the plan's number stands.
3. Tranche 1: the regenerated plates (23:12, 295 g, 24 coupons, `approval-requests.md` of 10:53) are the
   ones posted for approval; the README table predates the re-runs and is refreshed with the next build.
4. Blind validity: 100 % after the range couplings, 75 % when the palm's real-root fit check was added
   (a new check), 98.8 % after the spacing coupling; sentence added in the plan.
5. Question 26 was posted to Francis in `#request` on 2026-10-20 13:35 (thread of the 19 decisions).
6. Printer outage: recorded here. The H2D has been unreachable since 2026-10-20 about 08:00 (no LAN MQTT,
   no cloud status, camera off); its last job was `part.gcode` at 17:19 on 2026-10-16, not from this session;
   Raman asked in `#request` 08:55 to restore it. No print starts before a plate-clear snapshot.
7. Test count: the full run's output is now `docs/research/2026-10-20-pytest-full.txt`.
8. Provenance of cfd08e0de7ef: `tests/fixtures/first_finger_cfd08e0de7ef.json` carries parent
   a460bbd39fbb (commit 717b879); the ignored `build/` copy was set the same way.
