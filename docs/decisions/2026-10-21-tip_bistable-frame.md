# 2026-10-21: `tip_bistable` frame and leaf material (batch-4 merges)

Brick: `tip_bistable` (family tip, status `available`), template `TipBistableCAD` in
`biogripper/compiler/cad/tips.py`. Decided by the cad-engineer (Opus) on the orchestrator's
dispatch of 2026-10-21, from the merges in `docs/decisions/2026-10-21-promotions-batch-04.md`
(section "tip_bistable (4): the snap class" and "Merge variants"). Open to change by Francis and
the brick-curator. Written by the cad-engineer, no Qwen code.

## Changes

| Change | Card | Before | After |
|---|---|---|---|
| new parameter `frame` | blk_print_biased_tpu_sinusoidal_bistable (rank 52; Weaver and Mailen 2025, FFF TPU beams in PLA frames, snap 6 N, about 3 N back toward the printed state) | none | `none` \| `pla` \| `petg`, default `none` |
| range change `material` (the leaf) | blk_filament_choice_for_printed_bistable (rank 60: 210 to 321 cycles to failure in PETG, 48 to 73 ABS, 12 to 41 PLA+, 5 to 21 PLA; a TPU switch did not snap) | tpu95a, petg, pla | tpu95a, petg |
| rule: print the leaf in the state it returns to | rank 52 | implicit | stated; both routes print the rest state |
| rule: a TPU leaf needs a rigid restraint | ranks 52 and 60 | none | `snap_restraint(p)`; coupon `bs_tpu_none` |

Sources only: blk_preshaped_curved_beam_with_stop_blocks (rank 65; `snap_n` stays a target the
coupon calibrates; the open variant `stop` is not implemented) and
blk_venus_flytrap_bistable_snap_lobe (rank 61). Parameters after: 3 (`snap_n`, `material`,
`frame`).

## Parameters

`snap_n` 1 to 10 (default 4; leaf 0.5 + 0.1 `snap_n` mm thick, unchanged), `material` tpu95a |
petg (default tpu95a; the leaf), `frame` none | pla | petg (default none).

## Geometry

- **`frame: none`** builds the one part of 2026-10-14, byte for byte (the old body is
  `_monolithic`; STL hashes of every corner equal before and after, below). Material
  `material`, orientation `flat`.
- **`frame: pla | petg`**: two parts, joined by a press fit, no printed bond (kit rule: soft and
  hard parts separate). The frame (suffix "", `f<i>_tip`, the frame material, `flat`): the
  end blocks (tops at the leaf underside), the dorsal rails and the pin hole, as before, with a
  closed slot down into each end block, 1.6 mm along X, the width less two 1.2 mm walls, up to 3
  mm deep and 0.8 mm clear of the pin hole. The leaf (suffix `leaf`, `material`, `edge_flat`):
  the same arch (rise 8 % of the span) and 1.5 mm crown pad, flat lands over both block tops to
  the end faces, and a tab down each slot, line to line (`fit_mm` 0 until Task 18; TPU prints
  oversize). The arch's thrust bears on the outer slot walls when it snaps and on the inner ones
  when inverted: the rigid frame is the restraint rank 52 says a TPU leaf needs. Same bounding
  box (18 x 16 x 10 mm at the defaults) and the same crown and block heights, so the
  `pitch_holdoff: exempt` reason holds.
- **Print in the return state**: both routes build and print the leaf in its rest state, crown
  proud, the state it returns to. The press that snaps it toward the work is then the
  high-force direction (6 N in the source) and the return the low one (about 3 N). The leaf
  part prints on its side (arch profile on the bed), so the arch and tabs are perimeters with no
  overhang; flat, the arch underside would overhang about 72 degrees.
- **Slot clause** (`check()`): a framed leaf needs a slot of at least 1.5 mm; in sections under
  about 9 mm (at `snap_n` 4) the leaf sits too close to the pin hole. `rules._couple_bistable`
  redraws `snap_n` from the whole newtons that leave a slot, else sets `frame: none`; it draws
  nothing for `frame: none`, so existing derivations keep their stream apart from the new enum
  draw and the shorter `material` enum.
- **`material: pla`** leaves the YAML range (the validator rejects it); the template still
  builds it, so the archive elites and old genomes compile.

## The `frame: none` TPU snap check

`TipBistableCAD.snap_restraint(p)` returns the restraint (`frame` or `self`), whether a snap
is expected without a coupon (`snap_verified`: true with a frame or a PETG leaf), what is
needed otherwise ("coupon bs_tpu_none shows a snap") and the printed state (`rest`). The
default, `material: tpu95a` with `frame: none`, is the combination the filament study says may
not snap: it stays the default (the archive's two calibration elites are TPU without a frame)
but is unverified until the coupon. If `bs_tpu_none` does not snap, the curator takes
tpu95a with frame none out of the range (or the default becomes `frame: pla`). The bench and the
validator do not read the flag yet.

## Materials, parts, mass, DfM

At the defaults (`snap_n` 4): `frame: none` one TPU part, 1.96 g; `material: petg` 1.51 g;
`frame: pla` a PLA frame 1.15 g and a TPU leaf 0.60 g; `frame: petg` with a PETG leaf 1.18 and
0.63 g (shell-area model). Two nozzles: the frame on the hard nozzle, the TPU leaf on the TPU
nozzle, one plate per material. Slice of design e65e685e6713 (finger 1: `frame: pla`): frame 11
min 1.21 g, leaf 21 min 0.63 g; DfM pass, frame minimum thickness 1.2 mm, overhang 0.016; leaf
0.87 mm, 0.010. `parts_of` is 2 with a frame.

## Coupon

`hardware/calibration/coupons.yaml` `coupons.tip_bistable` (test `snap`): `bs_tpu_none` (the
check), `bs_tpu_pla`, `bs_tpu_petg` (held out), `bs_petg_none` (the cycle reference). It
records snap force, return force (a 3 mm rod under the arch from a side face, on the hanging
scale), whether the leaf stays inverted, the snap time from 240 fps video, and snap and return
cycles to failure (stop at 500). Accept: `bs_tpu_none` snaps three of three or the combination
leaves the range; a framed TPU leaf snaps at 3 to 6 N with the return lower than the trigger;
`bs_petg_none` lasts at least 120 cycles (one gripper's trials).

## Checks run

- `tests/cad/test_merge_variants_b4.py`: ranges and enums; `frame: none` is one part with the
  old materials, orientation and check; pla still builds; the framed parts for 2 frames x 2
  leaf materials x 3 `snap_n` (names, materials, orientations, one valid solid each, bounding
  box, frame and leaf meet without overlap, slot at least 1.5 mm, rest state); watertight frame
  and leaf; the slot clause in an 8 mm section; `snap_restraint`.
- `tests/cad/test_tip_bistable_rest.py`: the crown stands proud for every frame (18 cases) and
  the YAML parameter set.
- `tests/grammar/test_couplings.py`: 90 coupled framed draws pass `check()`, at least 30 keep
  the frame.
- `tests/cad/test_assemble.py`: `parts_of` against `parts()` with and without a frame.
- STL hashes: `tip_bistable` at the defaults and every range end of before (`snap_n` 1 and 10,
  `material` tpu95a, petg and pla) equal before and after.

## What the bench needs (sim-engineer)

The tips bench builds the leaf from the parameters; `frame` changes no contact geometry, so the
bench descriptors are those of `frame: none`. The snap force per frame and leaf material, and
the cycles, come from the coupon; the bench's constant-force slide at `snap_n` can then take a
per-frame factor. The `snap_verified` flag could gate the slide for tpu95a without a frame.
