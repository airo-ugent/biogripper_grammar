# 2026-10-21: the b3 probe design set re-validated, a valid redraw beside it

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 4): "two fingers of
`experiments/archive/b3-probe-designs-2026-10-19.json` now fail validation after today's rules;
replace or repair them with the same seed and method the diagnosis used, so the set stays 40
valid designs".

## Finding: 30 of 40 fail, not 2

`validate(design, registry)` on this branch (main c5f732b plus the sim items of today):

| Cause (rule, since) | Designs | Errors |
|---|---|---|
| finger length outside 60 to 180 mm (finger length from each segment's effective length, `6e19b72`, 2026-10-20 07:49) | 28 | 34 fingers, 216 to 420 mm (fin_ray `length_mm`, bead `bead_count x pitch`) |
| palm root pockets overlap or pass the disc (`d7cf12f`, 2026-10-20 08:10) | 16 | 12 overlap, 6 disc errors |
| `tip_bistable.material` pla (`2026-10-21-tip_bistable-frame.md`) | 3 | blind1001_8 f1, _29 f1, _36 f2 |
| `tpu_strip` on a `jamming_string` chain (`d7f338d`, `2026-10-21-strip-on-bead-chain.md`) | 2 | blind1001_2 f1, blind1001_35 f1 |
| return strip yoke narrower than the strip (2026-10-20) | 1 | blind1001_35 f1 |

The two fingers of the dispatch are finger 1 of `blind1001_2` (76dc31856a3e) and finger 1 of
`blind1001_35` (92c689f2eee6): a strip tendon threaded through a bead chain, which beads cannot
carry (their hole is sized from `string_mm`). Both designs also fail on length (420 mm; 420 and
368 mm), so repairing the route as `derive` now does (`rules._route_without_strip`: route to
`nylon_0_7`, no draw) leaves them invalid. At the diagnosis commit (3039d41) all 40 were valid;
the set went invalid at 6e19b72, a day before today's rules. Failing on one cause only: length 10,
palm 1, `blind1001_8` on the bistable material (a rule of today) 1. Index k is `blind1001_k`.

## What I did

- `experiments/archive/b3-probe-designs-2026-10-19.json` is unchanged: it is the input of
  `b3-probe-diagnosis-2026-10-20.json` and `.txt`, and every number of
  `docs/research/2026-10-20-probe-diagnosis.md` refers to its design_ids. Repairing 30 designs by
  hand would not be "the same method" and would change their ids anyway.
- New `experiments/archive/b3-probe-designs-2026-10-21.json`: `sample_blind(40, 1001)` on this
  branch (the diagnosis's seed and method), 40 of 40 valid, 0 rejected draws, 0 design_ids shared
  with the 2026-10-19 set. 28 on `iso50`, 12 on `rq85_finger`; 27 two-finger, 13 three-finger; 14
  with a wrist (8 `wrist_buckle_ring`, 6 `wrist`); 44 `tpu_strip` tendons.
- Not re-run: the probe diagnosis on the new set (12 processes, CPU, about the 2026-10-20 run's
  wall time) is for the orchestrator to order; `scripts/b3_probe_diagnosis.py --designs` takes
  the new file as it is.

## Open

- The new set follows the code: any later change to `derive` or the registry gives another draw
  at seed 1001, as 41e9cc3 and 6e19b72 did.
