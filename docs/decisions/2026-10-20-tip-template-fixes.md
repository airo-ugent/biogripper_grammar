# 2026-10-20: tip template fixes: nail-scoop check messages, pad_core cores, tip_bistable rest

Bricks: `tip_nail_scoop` (check messages, no geometry change; a parameter coupling in
`rules.derive`), `pad_core` (geometry of two cores), `tip_bistable` (see section 3). Decided by
the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-20 11:00, answering the
remaining issues of `docs/research/2026-10-20-tips-bench-fitness.md` and finding 3 of
`docs/decisions/2026-10-20-tread-core-benches.md`. No parameter range changes. Written by the
cad-engineer, no Qwen code. Open to change by Francis and the brick-curator.

## 1. tip_nail_scoop: one message per clause

`biogripper/compiler/cad/nail_geometry.py` had one message for two hinge conditions: a hinge
that did not fit (sleeve under `MIN_TANG`, or the dorsal slit relief reaching the pin zone) was
reported as "yield_deg Y needs a pad of at least N mm (length_mm - protrusion_mm is P)", so a
relief failure quoted a pad length that was long enough. Each message now names its clause and
its numbers, one message per failing clause:

| Clause | Condition | Message carries | Status in the validator |
|---|---|---|---|
| height | dorsal TPU under the nail < 0.8 mm | height, TPU left, nail thickness, pad_mm built | error (as before); ValueError when no pad fits |
| pad length (tang) | `yield_deg` 0, tang < 3 mm | length_mm, protrusion_mm, tang held | error (as before) |
| pad length (hinge) | sleeve past the slit < 3 mm | pad needed with its four terms, length_mm - protrusion_mm | error, "built rigid" (as before) |
| relief | dorsal slit relief > tail pocket before the pin zone | relief, TPU depth under the nail (height - pad_mm - nail), room left | error, "built rigid" (as before) |
| stop | pad_mm leaves room for a smaller stop than yield_deg | stop built, yield_deg | error (as before) |
| wedge | `wedge_deg` outside (0, 90) | wedge_deg | ValueError (the YAML range 10 to 45 never reaches it) |

Nail width has no failing clause: a nail wider than the section less two 1.2 mm side walls
grows the pad, by design (the bounding box is the pad, already at the standalone defaults:
16 mm nail on a 16 mm section, 18.4 mm pad). `geometry()["pad_grown_mm"]` reports it; no
message, so no validity change. Which messages are errors and which warnings is unchanged.

Tests: `tests/cad/test_nail_geometry.py` (one test per clause, both hinge clauses at once,
defaults and the bench section clean, the elite (2, 1) case: one relief message, no pad-length
quote); `tests/cad/test_templates.py` nail tests unchanged and green.

### The five invalid elites

They are elites of the first archive (commit 8cb453c, 2026-10-14, 16 elites, bench version 3),
not of the archive at HEAD (4820260, re-run 2026-10-20 10:44, 20 elites, all 20 valid under the
current validator; checked with `brick_errors`). The audit in
`experiments/bricks/_candidates/tips-f025/audit_committed_elites.json` read the 16-elite
`elites.yaml`, so it ran on a tree from before 4820260. All five fail the relief clause only;
their pads are 18.8 to 26.3 mm long, well over the 11.2 to 11.6 mm the hinge needs:

| Cell | length_mm | protrusion_mm | pad_mm | edge_mm | yield_deg | Relief needed | Room | TPU under the nail |
|---|---|---|---|---|---|---|---|---|
| (2, 1) | 21.913 | 1.321 | 3.709 | 1.172 | 30 | 5.5 | 2.1 | 13.9 |
| (2, 0) | 21.188 | 0.847 | 3.897 | 0.995 | 26 | 5.0 | 2.4 | 13.9 |
| (5, 1) | 24.535 | 0.646 | 1.5 | 1.142 | 12 | 2.7 | 2.6 | 16.2 |
| (3, 1) | 19.5 | 0.655 | 1.5 | 0.855 | 13 | 3.0 | 2.6 | 16.4 |
| (7, 1) | 28.121 | 1.806 | 2.242 | 1.629 | 21 | 4.3 | 2.5 | 14.9 |

Cause: the relief is the slope `k = sin(stop) - slit (1 + cos stop) / (2 d) + 0.05` times the
TPU depth under the nail (height - pad_mm - nail). On 2026-10-14 the template was checked at its
standalone 16 x 10 mm section (about 4 to 6 mm of TPU under the nail), where all five pass. Since
2026-10-20 (`docs/decisions/2026-10-20-parameter-ranges.md`) tips are checked with the compiler's
context, the bench vertebra's 18 x 20 mm section: 14 to 16 mm of TPU, so the relief needs 2.7 to
5.5 mm and the 3 mm tail pocket leaves 2.1 to 2.6. The template is unchanged since 2026-10-14
(c3516d7); what changed is the section it is checked in. In the HEAD archive's 2,000
evaluations, 397 of the 430 invalid fail a hinge clause: 195 the relief only, 182 the pad length
only, 20 both.

### Coupling in derive: added

Yes: the relief and stop clauses depend on the last segment's height, which no YAML range can
see, so `rules._couple_tip` (called in `_finger` after `_fit_bed` and on the `retip` mutation)
redraws a `tip_nail_scoop`'s parameters from what the template leaves on that section:
`protrusion_mm <= length_mm - 4.0 - 3.0 - 0.2` (pad length, tang), `pad_mm <= height - nail -
0.8 - 0.2` (height), and with `yield_deg > 0` the whole degrees from 1 to 30 that build a hinge
with no message (pad length, stop and relief, read from `nail_scoop_geometry`, not copied),
drawn uniformly; 0 (a rigid nail) when none does. No range changes. On 300 uniform draws on
vertebra, flexure and fin_ray chains: 152 invalid uncoupled, 0 coupled; 295 hinged draws before,
246 after. Test: `tests/grammar/test_couplings.py::test_coupled_nail_scoop_tips_pass_their_check`.
`tip_nail_scoop` is status `template`, so `_tip` does not draw it today; the coupling applies
once the curator changes its status.

The coupling does not reach the per-brick archive: `brick_qd` draws in the YAML box and the
validator rejects. Open option for the template (not done, it changes geometry): when the relief
is the only failing clause, move the hinge distally by the missing room (a longer tail pocket),
which the pad length allows in 187 of the 195 relief-only evaluations. That would change no
currently valid part. Decision for the orchestrator before the next tip_nail_scoop re-run.

## 2. pad_core: bending cores without end blocks

Finding 3 of `2026-10-20-tread-core-benches.md`: as built, the material between two auxetic
cells was an upright column bulging to t + 2r at mid-height (stiffer than a post), and the
lamella pad's solid end blocks (the end walls plus the solid left where the cells were centred,
widened by the sheets' 45 deg run) carried 99 % of its stiffness (365 and 126 of 496 N/mm).
Template `PadCoreCAD` in `biogripper/compiler/cad/tips.py`; parameters, ranges and defaults
unchanged (six). The rule for both cores: the outermost member is the end wall, so no upright
column joins the base to the skin.

- `lamella`: sheets `wall_mm` thick leaning 45 deg toward distal at a pitch of at least
  `cell_mm` (and a perpendicular gap of at least 0.8 mm: pitch cos 45 - t >= 0.8; before, the
  gap rule was horizontal and a 1.6 mm sheet at 2.4 mm pitch left 0.1 mm), across the whole pad:
  the first sheet starts at the proximal end of the base, the last ends at the distal end of the
  skin. The skin overhangs an open notch at the proximal end, the base one at the distal end.
  Where three sheets do not fit at 45 deg the lean drops (warning "lamella lean reduced to
  fit"); under 10 deg the core is built solid. The core is at most 6 mm high
  (`CORE_LAMELLA_MAX_MM`), a taller section thickens the base: three 14 mm sheets on the bench's
  20 mm vertebra would carry 0.3 N/mm together and fold flat at 5 N.
- `auxetic_rib`: zigzag ribs `wall_mm` thick (perpendicular; `w = t / cos lean` along X),
  straight runs meeting at kinks, neighbouring ribs mirrored, so the cells alternate between
  re-entrant bow-ties and hexagons and the end ribs kink inward. An odd cell count with the
  pitch nearest `cell_mm`; each run leans up to 35 deg, less where the bow-tie waist (vertex to
  vertex) would close under 0.8 mm; one kink on a low core, more on a tall one (runs at least
  1.5 mm high, the fewest that reach the target lean). Under 15 deg the check warns "nearly
  posts; reduced to fit".
- `buckling_post`: unchanged (posts are columns by design).

Numbers (16 x 10 mm section, 18 mm, the bench law `core_stiffness`, E 26 MPa, factor 1):

| Core | Before | After | End blocks after | Lean | Travel at 5 N |
|---|---|---|---|---|---|
| lamella, defaults | 496 N/mm (99 % blocks) | 8.7 N/mm, 5 sheets | 0 | 45 deg | 0.57 mm |
| auxetic_rib, 3 mm cells | (bulged columns) | 203 N/mm, 6 ribs | 0 | 21.9 deg | 0.02 mm |
| auxetic_rib, 4 mm cells, 22 mm | 718 N/mm | 124 N/mm | 0 | 29.6 deg | 0.04 mm |
| auxetic_rib, 6 mm cells | | 57 N/mm, 4 ribs | 0 | 35 deg | 0.09 mm |
| buckling_post, defaults | 662 N/mm | 662 N/mm | 54 % | 0 | 0.008 mm |

A rib run of 2.4 mm at 0.8 mm thickness is stubby: at the 3 mm default cell the auxetic rib is
about 2.2 times softer than a post, about 60 % of its compliance from bending; at 6 mm cells
(35 deg) it is 5.3 times softer. A bending auxetic core needs cells of 4 mm or more.

Bench: `biogripper/sim/bench.py` `core_stiffness` (sim-engineer's file) read the old profile
(`CORE_REENTRANT`, the end-block widths) and would have gone silently wrong, so I changed it to
read the template's `members`, `lean_deg` and `segments`: every sheet or rib a leaning beam
(the existing beam law; a zigzag rib's runs in series), no end blocks for these two cores
(zero-stiffness markers at the pad ends), spread over the whole pad. buckling_post is
unchanged. `tests/sim/test_bench_tread_core.py::test_lamellae_bend_and_ribs_sit_between` asserted
the defect (auxetic stiffer than the posts); it now asserts a rib under half a post and no end
blocks. For the sim-engineer to review; the committed pad_core archive (2026-10-20 09:20) predates
this geometry and needs a re-run (two of its three coupon elites are buckling_post, unchanged;
the auxetic one, 20 mm with 2 mm cells, changes).

Printability: profile on the bed (`edge_flat`) as before, so the overhangs and the skin over the
proximal notch are in-plane. Fixture `tests/fixtures/core_finger.json` (finger 0 lamella, finger
1 auxetic_rib 4 mm, 22 mm): validator error only `pad_core has status template`; compile 24 parts
81.9 g; slice ok (`f0_tip` 27.6 min 2.04 g, `f1_tip` 30.2 min 2.35 g, no support); DfM `pass`
(tips minimum thickness 0.8 mm, overhang fraction 0.000). Thumbnail re-rendered at the defaults
(`scratchpad/render/bricks/pad_core.png` in this worktree, `scripts/taxonomy.py` renderer; the
proximal notch shows as the skin standing off the base at that end).

Tests (`tests/cad/test_pad_core.py`): no vertical line through the core runs in material from
base to skin for the lamella and auxetic cores (sampled with `is_inside`, low and 20 mm
sections), while posts do; outermost member at the pad end; lamella lean 45 deg, perpendicular
gap, last sheet ending at the skin's end, core capped at 6 mm; auxetic odd cell count, kinks
alternate, kink offset over the rib width at the defaults, waist at least 0.8 mm, 35 deg at
6 mm cells, more runs on a tall section, the "nearly posts" warning; the range corners, the
defaults, watertightness and the solid fallback as before.

Press coupon (`hardware/calibration/coupons.yaml` `coupons.pad_core`): `pc_auxetic` moves from
4 mm to 6 mm cells (4 mm cells on an 18 mm pad build at a 3.44 mm pitch and 22 deg, close to the
3 mm cell). What it should show: force-travel lines in the order lamella (about 9 N/mm, 15 N
near 1.7 mm, the skin shifting distally as the sheets fold) < auxetic (about 57 N/mm, the side
faces drawing in at the bow-tie cells) < post (about 660 N/mm); the measured slopes fit
`pad_core_stiffness_law.factor` per core. The posts' Euler load is 36 N each, so within the
coupon's 15 N limit no plateau shows; seeing it needs the limit raised to about 150 N.

## 3. tip_bistable: exempt from the pitch hold-off (no geometry change)

Choice: the documented exemption, because the resting-on-the-stop behaviour follows from what the
brick is, not from a dimension a parameter could move. `TipBistableCAD` (unchanged) puts the
1.5 mm pad on the crown of an arch whose rise is 8 % of the span between the end blocks (0.74 mm
at the fixed 18 mm length; the brick has no length parameter). The crown pad stands 2.24 mm
(pad + rise) proud of the end blocks at rest and 0.76 mm (pad - rise) after the leaf inverts.
On a flat, the 4.6 x 16 mm crown pad is the only contact before and after the snap, so the tip
rocks on any pitch compliance until a block edge lands (14 to 16 deg geometrically about the
bench's hinge; the bench reaches its 20 deg stop: `on_stop_fraction` 1.0 and pitch 19.9 to
20.1 deg at snap_n 4 and 10, probed today). The brick's two parameters (snap_n, material) do not
move the blocks. A new parameter lifting the blocks to the crown would make them carry the press,
and the leaf would never snap on a flat or on cloth lying on one. That removes the brick's
function, so that geometry is not offered.

- `grammar/bricks/tip_bistable.yaml`: `bench: {pitch_holdoff: exempt, reason: ...}` (the reason
  above, short). No parameter or range change.
- `biogripper/sim/bench.py`: `pitch_holdoff_exempt(family, reg)` reads it; with
  `tips.options.pitch_hold_off.enabled` the exempt brick's cells term is computed without the
  hold-off. The sweep metrics (`fitness_f*_hold`) still show the held-off values.
- Tests: `tests/cad/test_tip_bistable_rest.py` (crown proud of the blocks by pad + rise for snap_n
  1, 4, 10 and two materials, still proud after inversion; the flag and its reason; only
  tip_bistable carries it; the brick has no parameter that moves the blocks) and
  `tests/sim/test_bench_holdoff_exempt.py` (only tip_bistable is exempt; with the hold-off on,
  its fitness equals the fitness with it off, while it sits on the stop).

What the exemption does not fix: under the current bench the bistable archive keeps the
artefact the hold-off removes for the other tips (a crown riding on its stop scores near the
others; best 0.875 in v5). The exemption keeps it from collapsing to a cost-only archive, but
its tips-bench fitness is not comparable with the flat pads. Two bench points for the
sim-engineer, not done here: (a) evaluate tip_bistable with the pitch locked (`tip_model(...,
lock_pitch=True)`, as the microspine pair) or on a pinch/cusp task, which is what the cards
claim (`blk_thumb_index_snap_pinch_for_limp_sheets`, `blk_bistable_snap_pinch_gathers_fabric_cusp`);
(b) the bench's leaf slide travel is pad + rise (2.24 mm), so in the bench the frame ends can
touch after the snap; on the printed part the crown stays 0.76 mm proud after inversion
(`2 x rise` of crown travel), so the bench overstates the flat contact after the snap.

## Orchestrator's decisions (2026-10-20 11:28)

- Merged (e0bb4d5). The pad_core archive is re-run on the redrawn cores the same day.
- Nail-scoop hinge shift (move the hinge distally by the missing relief room when only the
  relief clause fails; rescues 187 of 195 relief-only failures, changes no valid part): adopted as
  a template change for the cad-engineer before the next tip_nail_scoop re-run, with its own entry.
- tip_bistable scoring: the sim-engineer scores it with the pitch locked at the next bench
  pass (its fitness is not comparable with the flat pads under the hold-off); the bench's leaf
  travel letting the frame ends touch after the snap is listed there too.
- The sim-engineer reviews the `core_stiffness` change in `biogripper/sim/bench.py` at that pass.

## Orchestrator's note after the bench review (2026-10-20 11:46)

`core_stiffness` is right for the redrawn cores (`docs/research/2026-10-20-bistable-bench.md`): lamella
8.7 N/mm, auxetic rib 56.6 at the 6 mm coupon cells (202.6 at the 3 mm default), post 661.8. The
press coupon for the lamella core needs a PTFE film under the pad or a fit against
`core_press_nmm` at the measured friction (the one-way sheets push the skin sideways; at friction
0.6 the coupon would read 20.7 N/mm instead of 8.7): the cad-engineer adds that to the coupon
protocol in `coupons.yaml`. tip_bistable for bench.yaml version 6: the locked variant with the
printed leaf travel, `material` frozen at tpu95a until the snap law accounts for material, coupons
picked by the snap and hold cells rather than by fitness.
