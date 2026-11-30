# Vertebra half-round lock coupon (vertebra_hrl)

Date: 2026-11-05. Author: cad-engineer (Opus), dispatched by the orchestrator. Branch
`vertebra-hrl-coupon`. Coupon selection only: no template geometry, archive, bench or spread-rule
change, no brick added or removed.

## Problem

`hardware/calibration/params.yaml` `joint_stiffness_law.vertebra.half_round_lock` (1.5,
`source: default-law`) scales every vertebra joint with `joint: half_round_lock` (the brick's
default) and every joint after an intervertebral lock in the MJCF
(`biogripper/compiler/mjcf/build_mjcf.py`, the `key = "half_round_lock" if ...` lines of the
segment loop). Until the 2026-11-05 re-run vertebra_e1 was a half_round_lock elite and fitted it
in tranche 1. After the re-run all three vertebra calibration elites are `full_width`
(`docs/decisions/2026-11-05-stale-archive-reruns-2.md`, "Two consequences for the fits"), so
`_law_target` gives none of them the key and nothing would fit it after the plate pass.

## Decision

`biogripper/compiler/cad/coupons.py` `half_round_lock_coupon`, called by `expand` after the
`_lock` loop, adds one coupon `vertebra_hrl` (source `archive`, test `press`, fits
`joint_stiffness_law.vertebra.half_round_lock`, not held out):

- If a vertebra calibration elite already fits the key (a future re-run brings a
  half_round_lock elite back into e1 to e3), no `vertebra_hrl`; `skipped` says which elite covers it.
- Otherwise the half_round_lock rows of `experiments/bricks/vertebra/archive.parquet`, ordered by
  material in PLA or TPU 95A first, then fitness (descending), then eval index and cell; the first.
- No such row, or no archive: `skipped` with the reason; the factor keeps its default-law value.

The coupon is added after the lock loop, so it gets no `_lock` variant (a lock variant replaces
the half-round band with `full_width`, which is what the three `_lock` coupons already are).

Today's choice: cell (3,3), fitness 0.724488, eval 366, TPU 95A, pitch 9.606, height 21.692,
width 9.522, wedge 73, wall 1.135, infill 36 (mm, degrees, percent). Built on its bench
(six-segment cantilever, root as PLA anchor, pad_plain tip): 10 parts, 19.5 g, design_id
30bd1a4d1838, tranche t1. Prediction: tip stiffness 0.0055 N/mm, 0.11 N at 20 mm, so
`press_method` gives `thread_mass` and the fit is a press slope by `scripts/fit_coupons.py`
(not the gravity curl fit vertebra_e1 needed at 0.011 N); joint stiffness 4.71 N mm/rad with
the half_round_lock key; bench curl 165 degrees.

## Why

- The archive's best half_round_lock elite, (5,2) at 0.775, is PETG. Its segments would print
  in tranche 3 after the spool swap, so tranche 1 would lose the fit it had with vertebra_e1, and
  `joint_stiffness_law.vertebra.half_round_lock` would unlock only with the PETG plates. (3,3) is
  the best in a tranche-1 material, and its 0.11 N at 20 mm is a direct press-slope measurement
  rather than a gravity-dominated curl fit.
- An extra coupon leaves the spread rule and the three calibration elites as they are, so the
  held-out medoid and `joint_stiffness_law.vertebra.factor` are unchanged.
- The rule is idempotent across re-runs: no duplicate when an elite carries the joint, a stated
  skip when the archive has none.

## Alternatives

- Best half_round_lock elite regardless of material, (5,2) PETG 0.775: rejected for the tranche
  reason above. The rule falls back to it only if no PLA or TPU 95A half_round_lock elite exists.
- Fit the factor on the `vertebra_e*_lock` coupons, instead of or as well as vertebra_hrl. The MJCF
  uses the same key for every joint after a lock, so those coupons do exercise it. Not done: they
  are in tranche 2 (e1, e3) and t2+t3 (e2), so tranche 1 would still have no fit; the lock
  adds a stop and out-of-plane contact, so a stiffness slope mixes engagement with the joint law;
  and their prediction does not use the key yet (`predict` picks the joint key from the bench
  params, which are `full_width`, while the MJCF gives the joints after a lock the
  half_round_lock key). Recommended later, as a held-out check rather than a fit: once
  `predict` gives locked joints the half_round_lock key, the `_lock` coupons can check the
  locked-joint use of the factor fitted on vertebra_hrl. Only vertebra_hrl is implemented here.
- Change the spread rule to force one half_round_lock elite into e1 to e3: rejected (out of
  scope; it would move the held-out medoid and the vertebra factor fit).

## Not done here

- `hardware/calibration/coupon-plates/manifest.yaml` and the generated README tables: only
  `biogripper coupons build` writes the manifest, and a full build now would pull every change of
  the 2026-11-05 re-run into it while the plates and their tables stay the old ones. They are
  regenerated together in the plate pass after question 27 (2026-11-05 entry, "Open" 1), which
  will list vertebra_hrl in t1. The README prose says this now.
- No STL plate, slice or print.

## Files

- `biogripper/compiler/cad/coupons.py`: `HRL_ID`, `HRL_KEY`, `TRANCHE1_MATERIALS`,
  `half_round_lock_coupon`, the call in `expand`, docstring.
- `tests/cad/test_coupons.py`: `test_hrl_coupon_from_committed_archive`,
  `test_hrl_coupon_no_duplicate_when_an_elite_has_the_joint`,
  `test_hrl_coupon_skipped_without_half_round_lock_elites`,
  `test_hrl_coupon_choice_is_deterministic`, `test_hrl_coupon_builds_in_tranche_1`;
  `test_tranche_rules` lists vertebra_hrl in t1.
- `hardware/calibration/coupon-plates/README.md`: tranche 1 bullet, the note above the tables,
  the `press` row.
