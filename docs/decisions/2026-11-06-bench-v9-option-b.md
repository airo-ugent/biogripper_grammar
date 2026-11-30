# 2026-11-06: segment bench version 9, option B (elliptic cones, whole-hold average, mean of 8 runs)

Decided by the orchestrator on 2026-11-06 after the noise-floor measurement
(`docs/decisions/2026-11-06-segment-bench-noise-floor.md`, merge e2a80fe).

## What

The segment bench changes to option B of that entry: elliptic friction cones (as the tips bench
already uses), the enclosing force and conformity averaged over the whole 1000-step hold, and
every evaluation scored as the mean of 8 runs with `qpos0` jitter N(0, 1e-9) from a deterministic
seed, the sd kept as a metric. `experiments/bricks/bench.yaml` goes to version 9. Every
segment-bench archive is re-run at its committed seed; the calibration coupons follow from the
new archives (sim-engineer dispatch `bench-v9-segments`, its own entry).

## Why

- On the current bench a physically meaningless 1e-9 to 1e-7 perturbation moves a segment
  design's fitness by up to 0.246 sd (jamming_string), 0.141 (log_spiral), 0.068 (fin_ray) and
  0.054 (vertebra). 31 of 252 coupon comparisons are not supported by the noise, among them
  `vertebra_hrl` (stored 0.7245, perturbed range 0.509 to 0.658), the jamming_string e1/e2
  order and four cell wins. The calibration fits rank coupons by fitness, and G1 needs those
  fits, so the ranking has to rest on differences larger than the noise.
- Option B brings the estimated sd of the score to 0.0084 or less in every family. Option A keeps
  the levels but leaves 0.060 (jamming_string) and 0.040 (log_spiral), the two families whose
  end states branch; averaging does not remove the branch, the elliptic cones do.
- The cost, a mean fall of 0.068 in segment fitness (up to 0.459), lands on nothing frozen: the
  per-brick archives are descriptive and outside the hypotheses (prereg draft section 5),
  `prereg-v1` is not tagged, and the coupon plates are regenerated before any coupon print
  anyway (printer offline since 2026-10-20). The 0.7 x best coupon cutoff is relative.
- Eight runs per evaluation cost CPU only (segment bench 0.1 to 1.6 s per run, 16 processes),
  which needs no request.

## Alternatives

- Option A (whole-hold average and mean of 8, no cone change): rejected for the residual noise in
  jamming_string and log_spiral.
- Timestep 0.5 ms or a softer joint limit: measured, less effective than B and they shift the
  means as much (entry of this morning, candidate table).
- No change, with coupon choices restricted to gaps above the noise: rejected; with sd up to 0.25
  most jamming_string and log_spiral choices would stay unsupported, and the bench would still
  feed the composition search.

## Consequences

- Segment archives, their coupon picks (including `vertebra_hrl`) and the kit catalogue change;
  the plate pass after the printer is back picks up the new coupons and the `_lock` predictions.
- The prereg draft's bench description (section 5) follows in the next registrar pass, before
  `prereg-v1`, which freezes bench.yaml.
- Tip, wrist and other benches are unchanged.
