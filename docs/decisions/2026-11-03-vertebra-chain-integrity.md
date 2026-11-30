# 2026-11-03: the vertebra chain printed as one TPU part, and the AX-12A spool

Bricks: `vertebra` (new parameters `chain` and `bridge_mm`, a one-piece builder; the single
segment's geometry unchanged), `spool` (servo `ax12a`; centre bore from the servo entry;
`mass_servo_g`), kit servo entry `ax12a` in `hardware/servos.yaml`. Decided by the
cad-engineer (Opus) on the orchestrator's dispatch of 2026-11-03 (branch
`chain-integrity-ax12a`), from Raman's field report of 2026-10-30 17:25 in `#general`. Open to
change by Francis. Nothing was printed; the orchestrator asks for approval.

## Field evidence

Raman assembled the first printed finger (design cfd08e0de7ef, 11 TPU 95A vertebrae, tip,
return strip, printed 2026-10-16 before the link loops, `hardware/prints/2026-10-16-a.yaml`).
Gluing the strip to two segments did not hold the segments between them; long elastic bands
over brass pins were hard to fit. His photos show the segments stacked on a white root, steel
nails through the pin holes, bands hooked over pins along one side, and the distal third
twisting and folding sideways off the strip. His ask: "add some structural integrity. Maybe
with the TPU itself?" Second point: the lab drives the finger with an AX-12A; our spool, cut
for the XL330 horn (four M2 on an 8 mm circle), did not fit, and he used an orange toothed
pulley on the AX-12A horn.

## Options weighed

- **(a) One-piece chain, chosen.** Neighbouring vertebrae printed as one part, joined by thin
  TPU bridges at the joint axis. It is Raman's suggestion and the Nijs P5 proximal section (one
  TPU solid with living hinges, `assets/nijs/README.md`; the 2026-10-14 vertebra decision
  kept that as "a different brick or variant"). A finger assembles with no glue, nails, bands
  or loops: one chain part (eleven vertebrae and the tip), the root, the strip, two pins. Two
  bridges per joint, one at each side face, stiffen the joint against a sideways push and a
  twist far more than in flexion (numbers below); a central bridge would have left the twist
  free, the failure Raman saw. Costs: a broken bridge means reprinting the chain (114 min,
  14.7 g); the joint gains a small elastic return; the out-of-plane freedom of the 40 % contact
  band (thesis p. 61) is mostly gone, which the field result asks for.
- **(b) Printed `link_loop`s, two per joint, rejected.** The 2026-10-16 open question stands
  and kills them as antagonists: the pins sit 9 to 15 mm below the joint axis on seg00 to seg04,
  so a taut loop on joint 1 stretches 12.7 mm at notch closure (`loop_stretch_closed_mm`), an
  estimated 1.6 N m against the tendon's 0.2 N m. Slack retainer loops would not keep the
  segments in line, and 24 loops on 18 pins is the small-part assembly Francis stopped on
  2026-10-17 (addendum of `docs/decisions/2026-10-16-chain-joint-links.md`).
- **(c) Strip in a dorsal channel through every segment, rejected again, now on the evidence.**
  It aligns the segments but does not hold them together along the chain (they slide on the
  strip unless the tendon is pretensioned), the strip has to slide 9 to 15 mm below the axis
  as the finger curls, and every segment template would get a slot where the pin holes are.

## What changed

1. **`vertebra` parameters** (`grammar/bricks/vertebra.yaml`): `chain: {enum: [loops,
   one_piece], default: loops}` and `bridge_mm: {min: 0.8, max: 1.6, default: 0.8}`, both
   `drawn: false`. A new `ParamSpec.drawn` field (`biogripper/grammar/bricks.py`) keeps a
   parameter out of `rules.sample_params`, the parameter mutation and the per-brick archive
   genome (`search/brick_qd.ParamSpace`), so no derived design, design_id or archive changes.
   `VertebraCAD.build(p)` ignores both: the single segment, its bounding box, its bench part
   and the bench cost reference are unchanged. `check` flags `one_piece` in PETG or PLA.
2. **One-piece builder** (`biogripper/compiler/cad/vertebra.py`, `one_piece`,
   `one_piece_joints`, `bridge_stiffness_nmm_per_rad`): the run's segments (and the tip) in the
   finger frame, as one solid.
   - Print gap `ONE_PIECE_GAP_MM` = 0.5 mm across every joint plane, from the dorsal face up to
     where the notch opens wider than the gap (0.43 mm above the apex at a 60 degree joint).
   - Two bridges per joint, `bridge_mm` thick across the flexion plane, top face on the joint
     axis (the lower of the two apices, where the end faces stop touching), from the narrower
     neighbour's side face in to 0.3 mm outside the wider contact band (at least 1.2 mm wide),
     `HINGE_LEN_MM` = 2.0 mm free between 0.6 mm slots cut into both neighbours above and below.
   - The lock boss keeps the print gap to the next flank (`lock_clearance_mm` = 0.5 instead of
     0.3 mm, compiler context from `effective.segment_context`).
   - Printed on its side (`pin_axis_vertical`, the vertebra's orientation): the hinge axis is
     the build direction, so each bridge is a short vertical wall of 2 lines at 0.8 mm and bends
     along its extrusion lines, not across layers; its slots bridge 2 mm.
3. **Shared rule** (`biogripper/grammar/effective.py`): `one_piece_runs` (consecutive
   `chain: one_piece` vertebrae; the tip joins when the run ends at the last segment and the
   tip is a `pad_plain` in TPU 95A, `ONE_PIECE_TIPS`), `joint_kinds` (loops, bridge, strip,
   none) and `linked_joints(f, reg)`. `finger_part_count` counts one part per run and no tip
   when it is fused, so the validator's part count equals the compiler's. The run's joint to
   the root gets no loops: the strip's yoke on the root pin and the tendon hold it.
4. **Compiler** (`assemble.py`): a run is one part `f<i>_chain<a>` (brick `vertebra`, TPU 95A,
   exported centred on its box), its BOM row lists the members (`one_piece`), every member's
   template check still runs, `channels.json` keeps the per-segment ports with `printed_in`,
   `joints.json` gets `one_piece` per finger (centre in the finger frame, members, each joint's
   bridges with axis, band, strain at closure and stiffness at the params.yaml modulus).
   `links.chain_links` marks bridged joints and the strip-held root joint (`mark_pieces`, the
   validator's `antagonist_context` does the same).
5. **Assembly guide** (`critics/readiness.guide_template`): a one-piece chain gets a check
   step, the pins step lists the two strip anchors only, the strip step drops the loops.
6. **Render** (`scripts/assembled_render.py`): places the chain part from `joints.json`, draws
   only the pins in use, sizes servo box and horn from the spool's servo, and has `joint` and
   `spool` close-ups (`--joint`, `--tag`).

## Numbers for the bridges (estimates: E = 26 MPa, params.yaml default, not measured)

Bending strain of the outer fibre at notch closure, t theta / (2 l): 21 % at 0.8 mm and 60
degrees (10 % at the 30 degree tip joint), 42 % at 1.6 mm. TPU 95A breaks above 400 %; the
fatigue limit of a printed TPU hinge is a coupon item.

Per joint, the two bridges add 2 E w t^3 / (12 l): 5.5 N mm/rad (seg00 to seg01, w 4.95 mm)
down to 1.8 N mm/rad (seg09 to seg10, w 1.6 mm) at 0.8 mm; 2.0 N mm/rad at the tip joint. At
full closure that is 5.8 N mm at joint 1 against the tendon's 164 N mm (26 N on the 6.3 mm
moment arm, AX-12A at 1/5 stall below) and 1.9 N mm at joint 10 against 33 N mm (1.25 mm arm):
3.5 % and 5.7 %. With the XL330's 31 N on the 10 mm spool the shares are about the same. The
params.yaml vertebra joint stiffness is 40 N mm/rad (60 with the lock), a default, so the
bridges add 4 to 14 % of what the MJCF already assumes.

Against a sideways push (rotation about the flexion-face normal) the two bridges act as a
couple, 2 (E w t / l) y^2: 4,730 N mm/rad at joint 1 (y 6.8 mm), 240 N mm/rad at joint 10, 860
and 137 times their flexion stiffness. Against a twist each bridge bends in its thin direction
as a guided beam, 2 (E w t^3 / l^3) y^2: 760 and 39 N mm/rad, 138 and 22 times the flexion
stiffness; the contact faces under tendon compression add to both. The loose chain had none.

Buckling: in mid-flexion the tendon's compression runs through the bridges at the axis.
Euler, both ends clamped, 4 pi^2 E I / l^2: 54 N per bridge at joint 1, 17.5 N at joint 10 (35
N per joint). The gap closes at 52 N (joint 1) and 17 N (joint 10) before that in the straight
pose. Keep the tendon at or under 1/5 of the AX-12A's stall (26 N, below): a buckled bridge
rests on its 0.6 mm slot, so the axis would shift by up to 0.6 mm, not fail. `bridge_mm` 1.2
raises the buckling load 3.4 times.

## The AX-12A and its spool

`hardware/servos.yaml` `ax12a` (in inventory, from the e-manual
https://emanual.robotis.com/docs/en/dxl/ax/ax-12a/ and the drawing
https://emanual.robotis.com/assets/images/dxl/ax/ax-12a_dimension.png): body 32 x 50 x 40 mm,
54.6 g, gear 254:1, stall 1.5 N m at 12 V and 1.5 A, 59 rpm, input 9 to 12 V (11.1 V
recommended; `supply_v` 12 V, the only tabulated voltage), stable motion at 1/5 of stall or
less; horn 22 mm, four M2 tapped 4.0 mm deep on a 16 mm circle, horn axis 11.5 mm from the top
end. ESTIMATES: horn face 3 mm proud of the case, centre horn screw head 5.0 mm (not
dimensioned on the drawing), connector Molex 3-pin, cable exit at the bottom end.

Spool fit (`SpoolCAD.dims`, unchanged rule, new values): screw holes 2.4 mm and counterbores
4.4 mm on the 16 mm circle, so the counterbores reach 10.2 mm from the axis and need a drum
radius of 11.0 mm for the 0.8 mm wall; at 10 mm (the XL330 default) the screws would run the
full 11.5 mm. **Drum radius 11.5 mm** for the v3 finger: counterbores from the top down to the
2 mm horn flange, so M2 x 5 screws (2 mm flange, 3 mm into the 4 mm thread; M2 x 6 bottoms out);
the 27 mm flange covers the 22 mm horn face; centre bore 5.5 mm (head + 0.5 mm; the XL330 and
XM430 spools keep 4.5 mm, `actuator.centre_hole_mm`).

Tendon force on the 11.5 mm drum (nylon 0.7 mm, moment arm = drum radius): 130 N at stall,
26 N at 1/5 of stall, 78 N at the readiness margin (0.6 of stall, `critics/readiness.py`
`SERVO_MARGIN`). Break load of the 0.7 mm nylon: not in the repo; an estimate from a
monofilament tensile strength of about 600 MPa on 0.385 mm2 is 230 N straight and about 120 to
150 N at a knot (50 to 65 % knot strength). So the knot on the spool or at the anchor could
break near stall. Set the AX-12A's Torque Limit (address 34) and Max Torque (14) to 205 of
1023 (1/5 of stall, 26 N) for the bench curl, which also keeps the distal bridges below their
buckling load; a tendon pull test is a coupon item.

Kit consumers: `spool.yaml` servo enum gains `ax12a` and a `mass_servo_g` table (54.6 g in the
BOM row `f<i>_servo<k>`); `rules.SPOOL_DRAW_SERVOS` keeps derive on the two old servos (blind
stream unchanged, below); `validate.SERVO_MASS_G` and `SERVO_BODY_MM`, the compiler's servo
mass fallback and `kit.servo` know it; `hardware/calibration/params.yaml` gets a placeholder
`kp_nm_per_rad` 9.26 N m/rad (stall over the default compliance slope of 32 steps, 9.3 degrees;
the AX-12A has no position P gain) and `armature_kgm2` 0.001, both `source: default`, so the MJCF
builds; `tests/mjcf/test_calibration.py` now finds the servo mass in any brick's
`mass_servo_g`. The palm's actuator bay is XL330-sized (30 x 24 x 20 mm): an AX-12A gripper
needs another hub (Task 26), the palm warning stays.

## Root mount for the bench curl (no new geometry)

No AX-12A fixture exists in `hardware/fixtures/fixtures.yaml`. On Raman's rig (finger on the
white root block, servo beside it): bolt `f0_root` by its two M3 inserts (10 mm apart, proximal
face) to the base plate; the tendon leaves the root's proximal face 1.95 mm below the flexion
face on the mid-plane. Stand the AX-12A with its horn axis parallel to the pin axis (across the
finger) and place it so the drum's tangent runs straight into that exit: drum axis 11.85 mm
(drum radius plus half the tendon) off the exit line, at least 30 mm
proximal of the root face so the tendon does not rub on the exit edge, which is the layout of the
render (`scripts/assembled_render.py`: servo under the plate, tendon through a plate hole). The
AX-12A case takes the ROBOTIS F2 and F3 frames with M2 nuts; any printed bracket with that
pattern is a fixture task, not part of this entry.

## Identity

Every `tests/fixtures/*.json` design (9) compiled on main (5a0d843, a separate
worktree) and on this branch: 286 of 286 STLs byte-identical, every part volume, BOM, step count,
`channels.json` and `joints.json` identical. Blind stream, seed 1001, 2,000 designs: the same
design_ids (hash 6cc501b68f305bf5 on both). The first finger cfd08e0de7ef keeps its 12 looped
joints and its 16-part build.

## First finger v3: design ac1f4f7a1a4c

cfd08e0de7ef with `chain: one_piece` on every vertebra of all three fingers and
`spool: {spool_radius_mm: 11.5, servo: ax12a}`; parent cfd08e0de7ef, provenance human (the
bench finger line). Design JSON: `tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json`; build:
`build/first-finger-v3/ac1f4f7a1a4c/` on the branch's worktree (git-ignored).

- Finger 0 build: 4 printed parts (was 16): `f0_root` PLA 4.4 g, `f0_chain00` (eleven
  vertebrae and the tip) TPU 95A 15.0 g, `f0_return` TPU 3.0 g, `f0_spool0` PLA 3.1 g; 2 steel
  pins (22 and 11 mm, strip anchors on root and tip); no loops; 8 assembly steps (was 59).
  Whole design 14 parts (was 50), validator mass 112.8 g printed, 279.6 g with servos.
- Slice (`biogripper slice`, H2D): PLA plate 34 min, 8.87 g; TPU plate 159 min, 18.27 g; total
  182 min, 26.16 g. The chain alone: 114 min, 14.74 g, supports 1.44 g (estimated, 10.8 % of
  the part, under the 20 % TPU limit), on its side within the plate.
- DfM pass (watertight, chain thinnest section 1.09 mm at the 5th percentile, overhang 10.2 %
  of the surface). Readiness warn: every rule that can run passes (slice, support, dfm,
  channels, parts, inserts, masses); pending are the library freeze, the fit classes, the
  servo load (static estimate 32.4 N against the 78.3 N limit), the reach poses, the
  whole-design print time and the guide (no Qwen run).
- Renders: `docs/decisions/fig/2026-11-03-vertebra-chain-integrity-whole.png`,
  `-joint.png` (joints 1 to 3: the side slots and bridges at the apex), `-spool.png` (the
  spool's four counterbores on the 16 mm circle, the AX-12A case behind).

## Calliper checks for Raman

1. AX-12A horn bolt circle: the drawing gives 16 mm for the four M2 holes; measure the centre
   distance of two opposite holes on the lab's horn.
2. AX-12A centre horn screw head: diameter (ESTIMATE 5.0 mm, the spool's centre bore is 5.5 mm)
   and its height over the horn face (the spool's 2 mm flange sits on the horn face, so a head
   standing more than 2 mm proud lifts it).

## For the sim-engineer (not changed here)

- A one-piece joint needs a stiffness term: per joint, `joints.json`
  `fingers[i].one_piece[k].bridges[j].stiffness_nmm_per_rad` (1.8 to 5.5 N mm/rad at 0.8 mm,
  linear in E), springref 0 at the printed straight pose, added to or replacing the default 40
  (60) N mm/rad, and a hinge at `axis_z_mm` (the lower apex; `chain_links` gives the higher one
  as the loop joints' axis, up to 1 mm apart on the taper).
- The 0.5 mm gap lets a joint extend past straight until the faces touch (0.5 mm over the face
  below the axis: about 2 degrees at seg00, 6 degrees distally): a joint range lower bound.
- `body_masses` puts `f0_chain00` on `f0_spread` (spread by pitch); per-member masses would
  need a split by member volume.
- `params.yaml` `servos.ax12a`: kp and armature are placeholders; the AX-12A uses compliance
  margin and slope (protocol 1.0), not a P gain.
- `bench.yaml` and the archives are untouched: the search does not see `chain`.

## What stays open

- The root joint of a one-piece chain is held by the strip and the tendon only. If the bench
  shows the chain sliding sideways on the root, the next step is a locating tongue on
  `finger_root` (its own entry).
- Bridge fatigue, the 0.5 mm gap and slot printing in TPU, and the bridges' stiffness are a
  coupon (`hardware/calibration/coupons.yaml` does not have it yet; it belongs with the
  link-loop coupon, Task 18).
- `ONE_PIECE_TIPS` holds `pad_plain` only; other tips keep the loop rule at the tip joint.

Tests: `tests/cad/test_one_piece_chain.py` (15: the v3 design is cfd08e0de7ef with the two
changes; the chain is one valid solid with the chain's bounding box within 0.3 mm; cutting the
bridges' free length leaves the 12 members apart; bridges on the lower apex, at the side faces,
gap top over the axis; strain and stiffness formulas; the single segment ignores `chain`; the v3
compile has one chain part, no loops, two anchor pins, `joints.json` bridges and the compiler's
part count equals the validator's; the first finger keeps 12 looped joints; the sampler and the
archive genome never draw `chain` or `bridge_mm`; derived spools never take the AX-12A; the
AX-12A servo entry, spool counterbores, flange and centre bore; the XL330 spool unchanged; the
BOM servo row), `tests/mjcf/test_calibration.py` (the servo set and masses).

## Note 2026-11-09 (cad-engineer)

The lab's AX-12A has no horn (Raman, `#general` thread 1794223785.014919), so the calliper checks
above no longer apply. The spool gained `mount: shaft`, the bare-shaft interface measured on the
lab's orange pulley, and first finger v3 became design 13b4990c960c (ac1f4f7a1a4c with the shaft
mount; the TPU parts are unchanged): `docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md`.
