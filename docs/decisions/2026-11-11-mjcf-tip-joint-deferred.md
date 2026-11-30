# MJCF tip joint: deferred to the G1 calibration re-run

Date: 2026-11-11 11:41. Decided by: the orchestrator, on a read-only check by the sim-engineer.

## What

The printed one-piece chain (designs 13b4990c960c, aa1cd0703174) has 12 flexure joints: 11
between root and vertebrae and one bridge from vertebra 10 to the tip (x 89.9 mm in
`joints.json`). The MJCF builder has 11 hinges (`f0_j0` to `f0_j10`) and welds the tip to
`f0_seg10` with no joint (`biogripper/compiler/mjcf/build_mjcf.py` lines 1183 to 1201). The
tendon anchor (`build_mjcf.py:1218`, `anchor_segment` clamped to the last segment) is
therefore correct for the model as built; the gap is the missing tip joint, not the anchor.

## Effect

A scratch run with a twelfth hinge (j10's stiffness, range and position) and the tendon
extended onto the tip, plain compiled model, static load (not the bench travel protocol):

| Tendon force | Joints | Sum of joint angles | Root-to-tip chord |
|---|---|---|---|
| 5 N | 11 / 12 | 66.7 / 69.3 deg | 46.2 / 46.7 deg |
| 8.2 N | 11 / 12 | 109.2 / 113.6 deg | 75.8 / 76.5 deg |

Chord change under 1 deg, joint sum about +4 %. Small next to the bench-to-sim gap of
`2026-11-11-first-finger-bench-curl-fit.md` (133 deg simulated against 10 to 14 deg measured).
Scratch files were not kept in the repo.

## Decision

Fold the tip hinge (stiffness from the tip bridge, a tendon site on the tip) into the G1
calibration re-run, which already re-runs the vertebra archives and the curl fit. No change now.

## Alternatives

- Fix now: touches `tests/sim/test_curl_fit.py` (hardcodes 11 joints),
  `tests/sim/test_bench_batch04.py`, `tests/mjcf/` and every vertebra-family archive, for a
  sub-degree effect; the archives would be re-run twice.
- Leave: the model would keep one joint fewer than the part; rejected.

## Files

`biogripper/compiler/mjcf/build_mjcf.py`; usage row `tendon-anchor-check` in
`experiments/usage.csv`.
