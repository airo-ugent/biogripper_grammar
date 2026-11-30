# 2026-10-21: tip_bistable `frame` on the tips bench

The sim-engineer (Opus) decided this on the orchestrator's dispatch of 2026-10-21, for the
batch-4 merge variant `frame` none | pla | petg of `tip_bistable`
(`docs/decisions/2026-10-21-promotions-batch-04.md`, "tip_bistable (4)" and "Merge variants").
CPU only. The entry sits under bench.yaml version 5. The cad-engineer is implementing the variant
in parallel. Until it lands the YAML has no `frame`, the bench reads the design and defaults to
`none`.

## Model

- `frame` is read from the design. If it is absent it is `none` (`bench.bistable_frame`), and
  any other value raises.
- With `frame: none` the physics do not change. The leaf still gives way at `snap_n` on its
  slide, as in version 5. The batch-4 evidence goes into metrics only:
  - `bistable_snaps` is false for `material: tpu95a` with `frame: none`, and `bistable_flag` is
    "does not snap". The source is `blk_filament_choice_for_printed_bistable` (rank 60): a printed
    TPU switch did not snap at all. With rank 52, this gives the rule that a TPU leaf snaps only
    against a rigid restraint.
  - `bistable_cycles_lo` and `bistable_cycles_hi` come from rank 60 (0.2 mm layers, 30 % infill):
    PETG 210 to 321 and PLA 5 to 21. They are None for TPU, which has no count.
  - `bistable_survives_trials` asks whether the low count is at least 120. That is one snap per
    trial over the 120 trials of one gripper (720 over six). PETG is true (210) and PLA is false
    (5).
- With `frame: pla | petg` the root is stiffer:
  - The end-block cells are the rigid frame material, with friction params.yaml
    `segment_friction.<frame>` (0.4 for both, `source: default`). The TPU pad value is 0.6.
  - The leaf is clamped in rigid blocks, so its rest stop is a hard limit
    (`solreflimit 0.002 1`), as in the `inversion` travel mode. Under the version-5 soft limit
    the snap force pushed the crown 0.04 to 0.44 mm past its rest
    (`docs/research/2026-10-20-bistable-bench.md`).
  - The snap force stays `snap_n`, the template's target. For a framed TPU leaf two metrics
    carry rank 52 (Weaver and Mailen 2025, FFF TPU beams in PLA frames, 6 N forward and about
    3 N back toward the printed-in state). `bistable_snap_in_source_range` asks whether
    3 <= snap_n <= 6. `bistable_snap_back_n` is 0.5 x snap_n, the 3 over 6 ratio.
- Not modelled: the snap-back hysteresis in the drag, because the bench's leaf only moves one
  way during a press and drag. The frame's mass and print cost are also absent until the template
  gives the frame its own piece (`part_materials`). The cost term is the same for every frame
  value today.

## Unchanged results

- 76 of 76 fixed points are identical to main at 2547884 in fitness, d1, d2, valid, reason and
  every earlier metric. The points are tip_bistable's 30 parameter points, 12 points each from
  the tip_bistable, pad_bristle and pad_plain `evals.csv`, and the defaults of ten other
  families. Only `bistable_*` metrics are added. The check runs HEAD's `bench.py` and
  `bench.yaml` next to this branch's on the same points.
- The pinned tests are unchanged and pass. New pins: snap_n 4 tpu95a gives fitness 0.725009,
  d1 34.5161, d2 0.755607. snap_n 8 petg gives fitness 0.793669, d1 32.0, d2 0.865922.
- The committed `experiments/bricks/tip_bistable/` archive was run before the per-material
  default infill (`docs/decisions/2026-10-20-default-infill.md`). Its d1 and d2 match today's
  code on all 34 stored points I checked. Its fitness does not, by up to 0.146, and that gap is
  on main already, not from this change.

## Numbers with the variant (registry with `frame` added as the YAML will carry it)

| snap_n | material | frame | Fitness | d1 (mm^2) | d2 | Snaps | Cycles | Survives 120 |
|---|---|---|---|---|---|---|---|---|
| 4 | tpu95a | none | 0.7250 | 34.5 | 0.756 | no ("does not snap") | none | none |
| 4 | tpu95a | pla, petg | 0.6922 | 40.7 | 0.848 | yes (in 3 to 6 N) | none | none |
| 4 | petg | none | 0.7859 | 34.6 | 0.801 | yes | 210 to 321 | yes |
| 4 | petg | pla, petg | 0.7517 | 40.4 | 0.824 | yes | 210 to 321 | yes |
| 8 | tpu95a | none | 0.7322 | 32.0 | 0.859 | no ("does not snap") | none | none |
| 8 | tpu95a | pla, petg | 0.7322 | 32.0 | 0.813 | yes (outside 3 to 6 N) | none | none |
| 8 | petg | none | 0.7937 | 32.0 | 0.866 | yes | 210 to 321 | yes |
| 8 | petg | pla, petg | 0.7937 | 32.0 | 0.823 | yes | 210 to 321 | yes |

Without a frame, the snap force holds the crown 0.017 mm past its rest on the soft limit (snap_n
4, plane, mean leaf travel -0.017 mm). Framed, the hard stop holds it at rest and the press sinks
it 0.015 mm. The frame ends then carry more of the drag (patch 34.5 to 40.7 mm^2 at snap_n 4),
and the lower block friction lowers the ridge ratio at snap_n 8 (0.859 to 0.813). pla and petg
frames give the same numbers because both have `segment_friction` 0.4.

## What the cad-engineer's variant must provide for the switch-on

- `frame` in `grammar/bricks/tip_bistable.yaml` (enum none | pla | petg, default none). The bench
  reads it as it is. `material` dropping `pla` needs no bench change.
- `TipBistableCAD.parts` and `part_materials` with the frame blocks as their own piece in the
  frame material. The cost and the mass then follow through `_pieces`.
- `bistable_geometry(L)` should keep matching the framed part's block length and arch rise, or
  the template needs a geometry query the bench can read.
  `tests/sim/test_bench_bistable_locked.py` checks the unframed part.

## Open points

- The snap-or-not evidence is a flag, not physics. An unframed TPU leaf is still benched as one
  that gives way at `snap_n`. Whether "does not snap" should make the point invalid, or zero its
  leaf travel, is a question for the version-6 pass. That pass also decides the locked and
  inversion entry of `docs/research/2026-10-20-bistable-bench.md`.
- Coupon set (Task 18): snap force per frame and material, and cycles to failure in PETG against
  120 trials per gripper.
