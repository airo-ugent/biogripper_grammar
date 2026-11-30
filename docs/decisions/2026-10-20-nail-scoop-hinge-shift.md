# 2026-10-20: tip_nail_scoop hinge shift

Brick: `tip_nail_scoop` (template `biogripper/compiler/cad/tips.py:TipNailScoopCAD`, dimensions
in `biogripper/compiler/cad/nail_geometry.py`). Change: geometry of the one-way hinge on tall
sections, plus its check message. No parameter, range, default or status change in
`grammar/bricks/tip_nail_scoop.yaml`. Decided by the orchestrator on 2026-10-20 11:28 (the
open option of `docs/decisions/2026-10-20-tip-template-fixes.md` section 1, adopted in its
"Orchestrator's decisions"); implemented by the cad-engineer (Opus), no Qwen code. Open to
change by Francis and the brick-curator.

## Reason

On the bench vertebra's 18 x 20 mm section there are 14 to 16 mm of TPU under the nail, so the
dorsal slit relief (slope `k` times that depth) needs 2.7 to 5.5 mm, while the tail pocket
leaves 2.1 to 2.6 mm before the pin zone. 195 of the 430 invalid evaluations of the HEAD archive
(`experiments/bricks/tip_nail_scoop/`, seed 6001, 2,000 evaluations) failed the relief clause
only, most with pads long enough to place the hinge further out.

## Rule

In `nail_scoop_geometry`, with `yield_deg` > 0:

- `room = x_c - slit/2 - (x0 + 4.0)` and `relief` as before. If `relief > room`, the sleeve
  past the slit holds at least 3 mm of nail (pad length clause passes) and still would after
  moving by `shift = relief - room`, then the hinge `x_c`, the nail's tail end `x_s0` and the
  tail pocket's proximal end `pocket_x0` all move distally by `shift`. The relief then ends
  exactly at the pin zone; the tail-end clearance (`c_end`, the tail's travel plus 0.2 mm) and
  the 3 mm tail stay; the solid TPU between the pin zone and the pocket grows by `shift`.
  The nail is `shift` shorter (its tang starts later); its blade and wedge do not change.
- If the shift would leave the sleeve under 3 mm, nothing moves and the relief clause fails as
  before; its message now says why: "the hinge cannot move distally by the S mm missing: the
  sleeve would keep T mm of nail tang (needs 3.0); built rigid".
- If the pad length clause already fails, there is no shift (both clauses reported, as before).
- The stop clause depends on `pad_mm` only (the roof room under the contact skin), not on the
  hinge position, so a shift cannot break it. A shifted part with too thin a pad is reported
  under the stop clause (before, the relief message masked it). Its validity is the same.
- The shift is reported as a warning: "relief clause: yield_deg Y needs a dorsal slit relief
  of R mm over the D mm of TPU under the nail; hinge moved distally by S mm (hinge X mm from the
  proximal face, T mm of nail tang left in the sleeve)". `biogripper/grammar/validate.py`
  `GEOMETRY_WARNINGS` gains "hinge moved distally" (a two-line edit with a comment).
- `geometry()["hinge"]` carries `shift` (0.0 when nothing moves).

Pocket choice: the pocket follows the tail rather than staying at the pin zone with a longer
gap. A gap of `c_end + shift` behind the tail would let the nail slide proximally by up to
5 mm under a push along the finger before the tail lands; with the pocket following, the tail
lands after `c_end` as on every valid part today.

## What follows the shift

- **Pad and nail CAD** read `x_c`, `pocket_x0` and `x_s0`, so the slit, the relief, the pocket
  and the nail tang move together. The elite (2, 1) case on 18 x 20 mm: shift 3.37 mm, hinge
  10.8 mm from the proximal face, 8.6 mm of tang in the sleeve; pad and nail one valid solid
  each, pad bounding box 20.6 x 18.2 x 20.0 mm as before.
- **channel_ports**: unchanged. The tendon channel is blind, 3.2 mm deep from the proximal face,
  inside the pin zone; the shift moves the pocket and the relief away from it.
- **MJCF**: `_Builder.nail_tip` places body `f<i>_tip_nail` (and hinge `f<i>_nail_yield`) at the
  geometry's `x_c` and builds the wedge mesh relative to it, so both follow.
- **Bench** (`sim/bench.py`, tips cells): the nail cells read `x_p`, `ramp` and the nail top,
  the shift changes only the ramp, which is kept 0.5 mm off the slit and under half the tang:
  in 2 of the 187 shifted archive evaluations the ramp is shorter than it would be unshifted.
- **`rules._couple_tip`**: kept. Its yield redraw now treats the shift warning as passing
  (`_geometry_is_warning`), so it admits the degrees the shift rescues. It cannot be relaxed:
  its protrusion and pad bounds are the tang and height clauses, which the shift does not touch,
  and the hinge's pad length and stop clauses and the residual relief failures still need the
  redraw. On the 300 uniform draws of the tip fixes entry (vertebra, flexure, fin_ray chains,
  seed 20261020): invalid uncoupled 152 before, 74 after; coupled 0 and 0; hinged after coupling
  246 before, 261 after; 84 of the coupled tips have a shifted hinge.

## Numbers

Archive re-check (`sim.bench.brick_errors` on all 2,000 evaluations of the HEAD archive):

| Failing clauses | Before | After |
|---|---|---|
| none (valid) | 1,573 | 1,753 |
| relief only | 195 | 8 |
| stop only (shifted, pad too thin) | 0 | 7 |
| pad length only | 212 | 212 |
| pad length and relief | 20 | 20 |

So 187 of the 195 relief-only evaluations shift (the orchestrator's count): 180 become valid
and 7 are reported under the stop clause. The archive itself must be re-run to place them.

`scripts/range_validity.py --bricks tip_nail_scoop --n 2000 --seed 1001` (new `--bricks` mode:
named bricks of any status, YAML-uniform draws checked standalone and on the brick's bench):

| | Standalone (16 x 10 mm) fails | On the bench (18 x 20 mm) fails | First failing check on the bench |
|---|---|---|---|
| Before (ed94c72) | 17.8 % | 61.0 % | relief 952, pad length (hinge) 257, pad length (tang) 12 |
| After | 17.8 % | 22.1 % | pad length (hinge) 257, relief 104, stop 70, pad length (tang) 12 |

Bench validity of uniform draws 39.0 % to 77.9 %. The standalone figure does not move: on the
10 mm section no draw needed more relief than the pocket left.

Parts valid today are unchanged: the 20 elites of the HEAD archive (the three calibration
elites among them), each in the coupon context (`bench_parts`, 16 x 10 mm) and the validator
context (bench vertebra, 18 x 20 mm), and the four `coupons.yaml` variants: 44 cases, 88 parts,
every STL byte-identical before and after (sha256, exported at 0.02 mm), no message, no shift.
The committed test compares bounding boxes and volumes against
`tests/cad/data/nail_scoop_reference.json`, written from the tree at ed94c72.

DfM: `tests/fixtures/rolling_contact_finger.json` with both tips set to elite (2, 1) (its last
section is 16 x 14 mm and 14 x 14 mm: shift 0.19 mm): validator errors only `tip_nail_scoop has
status template`, the shift warning on both tips; compile, slice ok (`f0_tip` 35.2 min 3.66 g,
`f0_tip_nail` 8.4 min 0.65 g, `edge_flat`); DfM `pass` (pad minimum thickness 1.2 mm, overhang
fraction 0.017, watertight). The 3.4 mm shift on the 20 mm section was checked as one valid
solid per part; no fixture design carries a 20 mm last segment.

## Observation for the sim-engineer

The coupon tips are built with `bench_parts` (the tips bench's 16 x 10 mm section), while the
per-brick archive validates them on the bench vertebra (18 x 20 mm). The hinge shift appears
only in the second; a coupon of a shifted elite would print without the shift. Not changed here.

## Tests

- `tests/cad/test_nail_geometry.py`: the shift on elite (2, 1) (one warning message, shift 3.37
  mm, the relief ending at the pin zone, the pocket and tail following, the tail clearance kept,
  no shift on the 10 mm section); the relief failure that stands, with its reason; the stop
  clause after a shift; one valid solid per part and the tendon channel short of the shifted
  pocket and relief; the 44 reference parts unchanged (bounding box to 1e-6 mm, volume to 1e-9).
- `tests/mjcf/test_build_mjcf.py::test_nail_scoop_wedge_follows_the_shifted_hinge`: on the bench
  design, body `f0_tip_nail` and its hinge sit at the shifted `x_c`, and the wedge mesh spans
  from the tail (3 mm proximal of the hinge) to the edge.
- `tests/grammar/test_couplings.py::test_coupled_nail_scoop_tips_pass_their_check` unchanged and
  green.

## Orchestrator's note (2026-10-20 11:47)

Merged (2a3c088); the tip_nail_scoop archive is re-run the same day. Open item assigned to the
sim-engineer with the bench.yaml version 6 pass: coupons are built on the 16 x 10 mm standalone
section while the archive validates on the bench vertebra's 18 x 20 mm, so a coupon of a shifted
elite would print without the shift; the coupon section must follow the archive's.
