# Media and instrument models against the spec and the fixtures file (2026-10-20)

Sim-engineer, dispatched 2026-10-20 03:30 (night, CPU only, at most 12 processes, no GPU, no Qwen).
Designs: fixture `a460bbd39fbb` (`tests/fixtures/vertebral_3finger.json`) and control
`ee87183ac012` (`tests/sim/data/rq85_pinch_control.json`, 2F-85 with one vertebra and a
`pad_plain` tip per jaw); poses 0 to 4 of every pair; 480 trials. MuJoCo 3.15, Newton, 1 ms. Data:
`experiments/sim/2026-10-20-media-models/` (`E/` below; files and keys in `E/README.md`, the
summary per variant in `E/table.md`), scripts `scripts/media_models.py`,
`scripts/media_models_phases.py`, `scripts/media_table.py`. Every protocol default is unchanged;
everything new is an option that travels with the task.

## Short answer

1. Geometry: the code matches the spec and `hardware/fixtures/fixtures.yaml` for I1 to I4 and
   M3. Two differences: the media cloth is 2 mm thick in the code (vertex radius 1 mm) against the
   0.7 mm layer of the fixtures file, and the brush spans 292.5 mm against 300 mm. Both are fixed
   behind `tasks.MEDIA_GEOMETRY` "twin" (default "placeholder"), with one test per medium.
2. Sponge (M3 only; M4 is the brush): success, held state, weight share and hold margin agree
   between the collision grids 6 x 5 x 3, 11 x 8 x 4 and 21 x 15 x 7 in all 10 trials per grid
   pair, in both orientations. The peak force does not converge once the sponge is grasped:
   596, 617 and 71 N on the one held pose. In the protocol orientation neither design grasps the
   sponge at any grid, and the reason is placement, not the mesh.
3. M1 regression: with priority contact the cloth's 1 mm vertex spheres become rigid balls. The
   2F-85 tips stop on them, press the cloth into the table (16 to 21 N) and ride up over it (tip
   height 3.1 to 4.3 mm) instead of reaching under it. The 22 to 61 N peak comes in the lift, in
   5 of 5 trials. With averaged contact the tips sink through the cloth to the table and push the
   table with 17.7 to 18.5 N, which the media peak does not count. The held-vertex rule calls 2
   carried cloths lost. No setting measures the spec's cloth grasp without an artefact. The
   closest is priority 1 with the weight-share held rule, read with the peak force flagged.
4. Instruments: the "wider gap" holds for the fixture on I2, I3 and I4 and for the control on
   I2. The fixture opens 32 mm, the control 81 mm (lowest 20 mm of the hand at rest). The
   control's 0 of 5 on I1, I3 and I4 has other causes: it grasps too high (I1, I3, fixed by
   `deep_gap`, 5 of 5 each), or 27 mm below the spatula blade (I4, 5 of 5 with the tips 10 mm
   below the blade top). `deep_gap` changes nothing for the fixture.

## 1. Media and instrument table

Spec 6.1, `hardware/fixtures/fixtures.yaml` (Task 19, version 1), the plan's Task 19 text (not
binding where it differs from the spec), and the models as built (`E/media-table.json`, read off
the compiled MuJoCo scene by `scripts/media_table.py`). Masses of the cloth and sponge come from
`hardware/calibration/params.yaml` `media:` under both geometries (`source: default`).

| Pair | Spec 6.1 | fixtures.yaml | Plan Task 19 text | Code, placeholder (default) | Twin | Match |
|---|---|---|---|---|---|---|
| I1 tube | 30 x 115 mm, 15 g | 30 x 115 mm, 15 g, PP | same | rigid cylinder 30 x 115 mm, 15 g | same | yes |
| I2 dish | 90 x 15 mm, 20 g | 90 x 15 mm, 20 g, PS | same, limit 30 N | rigid cylinder 90 x 15 mm, 20 g, limit 20 N | same | yes (limit: plan 30 N, code 20 N) |
| I3 bottle | 60 x 140 mm, 90 g, limit 60 N | same, HDPE/PP ballasted | same | rigid cylinder 60 x 140 mm, 90 g | same | yes |
| I4 spatula | 200 mm | 12 x 200 x 3 mm, 30 g, blocks 40 x 20 x 30 mm at +-80 mm | 200 x 25 x 2 mm, 40 g | rigid box 12 x 200 x 3 mm, 30 g | same (reads the file) | yes with the file; plan differs, file says measure |
| M1 cloth | 20 x 20 cm flat | side 200 mm, 12 g, layer 0.7 mm | 200 x 200 x 1 mm, 20 g | 2D flex 11 x 11 (20 mm), radius 1 mm: 202 x 202 x 2 mm, 12 g | radius 0.35 mm: 200.7 x 200.7 x 0.7 mm, 12 g | thickness: no (fixed in twin) |
| M2 cloth | the same, dropped from 30 cm | hung 10 to 30 cm over the plate, released | seeded settled drop | the M1 sheet hung 10 to 30 cm, 1.5 s settle (seed 3000 + pose) | same with the 0.7 mm sheet | yes (drop as the file describes) |
| M3 sponge | 10 x 7 x 3 cm | 100 x 70 x 30 mm, 12 g, 100 mm along x | 15 g | 3D flex trilinear (8 nodes), 6 x 5 x 3 vertices (20 x 17.5 x 15 mm), radius 1 mm, 12 g, E 50 kPa, nu 0.1 | same | yes |
| M4 brush | 25 mm handle, 30 cm | handle 25 mm, 300 mm, head 40 x 60 x 25 mm, 60 g | handle 25 x 300 plus head, 80 g | capsule 25 mm + box head, 292.5 mm overall, 60 g | 300.0 mm (handle cylinder 227.5 mm) | length: no (fixed in twin) |

Contact model per object (`E/media-table.json`; gripper geoms carry MuJoCo's default solref
0.02 1 and solimp 0.9 0.95 0.001, pad friction 0.6 `pad_plain`, segment friction 0.6 TPU, from
`params.yaml`):

| Object | Rule | solref, solimp of the object | Effective in a gripper contact | Friction, source |
|---|---|---|---|---|
| I1 to I4, M4 (rigid) | averaged (priority 0) | 0.02 1; 0.9 0.95 0.001 | 0.02 s (both sides the default) | `object_friction` 0.5, default; the pair takes the maximum, 0.6 |
| M1, M2 cloth | priority 1 (`MEDIA_CONTACT_PRIORITY`, 2026-10-17) | 0.002 1; 0.99 0.999 0.0001 (`tasks.SOFT`, Task 5) | the cloth's 0.002 s (averaged: 0.011 s) | `cloth_friction` 0.6, default |
| M3 sponge | priority 1 | as the cloth | the sponge's 0.002 s | `sponge_friction` 0.8, default |

Grids: cloth 11 x 11 vertices at 20 mm (the 2026-10-14 choice for cost, 1.4 ms per step, against
12.6 ms at 21 x 21); sponge 90 collision vertices on 8 trilinear nodes. The pad's lesson (the
collision grid sets where a trilinear flex can touch, not how it deforms) applies to the sponge.

Fixes (`biogripper/sim/tasks.py`): `MEDIA_GEOMETRY` ("placeholder" default, "twin") and
`with_media_geometry(task, which)` read the fixture entries of `fixtures.yaml` (I1 to I4, M1 to
M4). The twin differs from the placeholder in the cloth radius (0.35 mm) and the brush handle
(227.5 mm). The I4 supports now come from the object (`support_size`, `support_y`; placeholder
values unchanged). `crumpled_cloth` caches per cloth geometry. Tests:
`tests/sim/test_media_models.py` (the twin of each of I1 to I4 and M1 to M4 builds at the
`fixtures.yaml` values; the defaults are unchanged).

Twin results (`E/twin.jsonl`): the brush length changes nothing. Control M4 is 0 of 5 under both
geometries, peaks 19.6 to 24.8 against 19.5 to 24.9 N, weight share 0.44 to 0.48. The
0.7 mm cloth does not fix M1: control 0 of 5 by the vertex rule, 4 of 5 by the weight share,
peaks 18.9 to 41.2 N. On M2, peaks rise to 43.4 to 215.7 N. The fixture's M2 goes from 1 of 5 to
3 of 5.

## 2. Sponge (M3) convergence

The spec's sponge pair is M3; M4 is the brush, a rigid body. Three collision grids at the
trilinear dof, both designs, 5 poses (`E/sponge.jsonl`, `E/sponge_rot.jsonl`). "Agree" means the
same success and a peak within 10 % on the same pose (`scripts/media_models.py converge`).

| Orientation | Grid (vertices) | Control: successes, held (protocol / weight share) | Control peak N, min-max | Fixture | s per trial, control / fixture | Agree with next finer |
|---|---|---|---|---|---|---|
| protocol (100 mm along x) | 6 x 5 x 3 (default) | 0, 0 / 0 | 15.1-18.2 | 0, no contact | 2.5 / 3.9 | 10/10 |
| | 11 x 8 x 4 (10 mm) | 0, 0 / 0 | 15.3-17.8 | 0, no contact | 2.9 / 4.3 | 8/10 |
| | 21 x 15 x 7 (5 mm) | 0, 0 / 0 | 16.1-19.4 | 0, no contact | 5.5 / 6.9 | - |
| turned (70 mm along x; diagnosis) | 5 x 6 x 3 | 1, 1 / 1 (pose 0, margin 17 N) | 15.7-595.8 | 0, no contact | 2.7 / 3.8 | 10/10 |
| | 8 x 11 x 4 | 1, 1 / 1 (pose 0, margin 16 N) | 15.9-617.3 | 0, no contact | 3.3 / 4.3 | 8/10 |
| | 15 x 21 x 7 | 1, 1 / 1 (pose 0, margin 16 N) | 17.5-70.7 | 0, no contact | 6.5 / 7.1 | - |

The quadratic dof (27 nodes) at 6 x 5 x 3 and 11 x 8 x 4 gives 0 of 5 and peaks of 16.7 to 17.6 N
at 6.2 to 7.8 s per trial (`E/sponge_dof.jsonl`). The two disagreements against the trilinear
6 x 5 x 3 are peaks only (15.1 against 17.6 N). All 20 quadratic trials raise `mjWARN_INERTIA`
(an ill-conditioned flex stiffness, as the 2026-10-17 pad report found for the full 3D dof); no
trilinear trial raises a warning (`diag.warnings`). The mass rule and pressure threshold change no
sponge outcome (`E/sponge_rules.jsonl`, `E/sponge_rot_rules.jsonl`).

Verdict. The outcome converges: success, held state and margin are the same at all three grids
on all 10 trials of each grid pair, in both orientations. The peak force converges between 6 x 5 x 3
and 11 x 8 x 4 (10 of 10 within 10 %) but not to 21 x 15 x 7: 8 of 10 agree. The two that differ
are 2 to 4 N on the unheld poses and 617 against 71 N on the one held pose. The held pose's peak
is a transient at the end of the close, when the jaws squeeze a 70 mm block that can deform only
as one trilinear element. The 5 mm grid spreads it over 91 contacts against 17 and 34. As a damage
proxy the sponge's peak force is grid-dependent once the sponge is held; the 10 mm grid costs 1.2
times the default per trial, the 5 mm grid 2.2 times.

Why no grasp (`scripts/media_models_phases.py sponge g6x5x3 control M3`). At yaw 0 the 2F-85 jaw
line runs along world x, across the sponge's 100 mm side. The control's lowest 20 mm open to
81 mm (`E/gap.json`). The hand stops on the sponge's top (lowest point 30.9 mm, top 30 mm), the
tips push it down (6 N in the arrive, 16 to 17 N cloth-on-table in the close) and the lift leaves
it behind (weight share 0). Turned so that the 70 mm side lies across the jaws, the control
holds it at yaw 0 (pose 0) at every grid. At yaw 15 and 30 degrees the sponge's extent along
the jaw line is 46.7 to 55.3 mm per side against 40.6 mm, so it fails again. The fixture's tips
never touch the sponge: the hub stands on its top. Turning the sponge on the plate is a
fixture-mounting change (`fixtures.yaml` M3 `mounting`) for the registrar, not a mesh question.

## 3. Cloth (M1, M2)

The held and threshold rules now have one code path for the wipe pad and the media
(`biogripper/sim/protocol.py`):
- `held_set` takes the vertices within 8 mm of a gripper contact above a force threshold.
- `contact_min_n` gives that threshold: "contact" (default), 0.05 N per contact for coverage and
  any force for the held set; "pressure", 0.05 N per 1 cm2 of vertex area
  (`tasks.media_vertex_area`), which is 0.05 N on the 10 mm pad grid and 0.2 N on the 20 mm cloth.
- `weight_share` is the vertical part of the full gripper-on-object contact force over the weight.
- `held_rule`: `PAD_HELD_RULE` for the pad, `MEDIA_HELD_RULE` (or `obj["media_held"]`) for the
  cloth and sponge. Under "mass" a flex medium is held when the gripper carries at least half its
  weight, averaged over the last 0.2 s of the hold.

Every brush-pass and pick-and-place trial now reports `medium_support`. The pressure threshold
in the wipe (coverage contacts and the sheet's held set) was only in the 2026-10-20 study script
before; it is now in the protocol as an option.

M1 and M2, 5 poses each (`E/cloth.jsonl`, `E/cloth_split.jsonl`). Successes / held, peak N, and
the weight share at the end of the hold:

| Setting | Control M1 | Control M2 | Fixture M1 | Fixture M2 |
|---|---|---|---|---|
| averaged contact (`media_priority` 0) | 2, 1.1-3.4, 0.00-0.91 | 0, 3.3-13.4, 0.78-1.00 | 0, 0 (no contact) | 1, 3.4-5.8 |
| priority (protocol default) | 0, 22.4-60.8, 0.00-0.98 | 0, 33.3-62.9, 1.00 (5 of 5) | 0, 0 | 1, 5.7-46.6 |
| priority + pressure threshold | 0 | 1 | 0 | 1 |
| priority + weight-share rule | 2 | 5 | 0 | 4 |
| priority + both | 2 | 5 | 0 | 4 |
| averaged + both | 3 | 5 | 0 | 2 |

The averaged and priority rows reproduce the 2026-10-17 table
(`experiments/sim/2026-10-17-pad-size/media-priority-*.json`) in successes and peak ranges. The
pressure threshold alone changes 1 of the 40 outcomes (control M2 pose 3). With the weight-share rule it only
changes which vertices the margin test tracks. The weight-share rule is the change that matters.
The vertex rule calls carried cloths lost: the control's M2 under priority has a weight share of
1.00 in 5 of 5 while the held vertices drift 19 to 77 mm in the hand (`E/cloth.jsonl`, `diag`).
This is the same failure as the pad folded in four (2026-10-20 sheet study).

Per-phase forces, control M1, 5 poses (`scripts/media_models_phases.py cloth prio0,prio1 control M1`):

| Phase | Averaged contact | Priority contact |
|---|---|---|
| arrive (hand at grasp depth, open): gripper on cloth | 0.2-0.7 N | 2.0-12.2 N |
| close: fingertip site height over the table | -0.5 to -0.1 mm (through the cloth) | 3.1 to 4.3 mm (on top of the 2 mm cloth) |
| close: gripper on table | 17.7-18.5 N | 0 N |
| close: cloth on table / gripper on cloth | 1.1-2.2 / 1.1-2.2 N | 16.0-21.4 / 17.6-21.3 N |
| lift: gripper on cloth (the trial's peak, 3 of 5 / 5 of 5 here) | 0.1-3.4 N | 22.4-60.8 N |
| end of hold: weight share | 0.90, 0.71, 0, 0, 0.91 | 0, 0.98, 0, 0.83, 0 |
| held vertices' drift at the end of the hold | 12.1-73.6 mm (2 under 20 mm) | 24.2-98.7 mm (0 under 20 mm) |

The regression, step by step:
1. The cloth is a grid of 1 mm-radius collision spheres at 20 mm. The descent guard counts the
   cloth (`ENV_GEOMS` plus `MEDIA_FLEX` at 1 N), so the hand stops with its lowest point 1.6 to
   1.9 mm over the table, on the spheres.
2. Averaged (0.011 s time constant), the 2F-85 tips sink through the spheres as they close and
   travel down to the table. They push the table with 18 N, which the media peak (gripper on
   cloth only) does not count, and pinch a fold of the cloth between the tips with 1 to 2 N.
3. Under priority (0.002 s, solimp 0.99 to 0.999) the spheres do not give. The closing tips press
   the cloth into the table with 16 to 21 N and ride up onto it (3.1 to 4.3 mm). In the lift the
   jaws close on what is left between them and the peak comes there (22 to 61 N).
4. The held set is the vertices under the pressing tips, not a pinched fold, so it drifts 24 to
   99 mm. That is 0 of 5 by the vertex rule, while 2 of 5 cloths are still carried (weight share
   0.98 and 0.83).
5. The pad's press grasp (`media_grasp` {"rule": "press"}: tips aimed at the table, the guard on
   the cloth at 10 N, the hand yielding to the table) does not change this. The spheres hold the
   tips at 1.8 to 2.4 mm in the arrive (12 to 18 N on the cloth); M1 is 0 of 5 by vertices and 3
   of 5 by weight share, peaks 21.6 to 61.0 N (`E/cloth_press.jsonl`).
6. The 0.7 mm twin cloth behaves the same way (close: 18.9 to 29.1 N pressing, tips 1.3 to
   2.5 mm).

The fixture never touches M1: at the grasp depth its lowest point is 3.3 mm over the table,
and in the close its tips curl up to 42 to 128 mm.

Which setting measures the spec's grasp ("pick, lift, hold"; success when the cloth stays within
2 cm of its grasp frame):
- Held state: the weight share. "Lifted and held" is a question of whether the gripper carries
  the cloth. A flex cloth has no grasp frame, and the 8 mm vertex set tracks a different part of
  it under each contact model. The weight-share rule gives the control 2 (priority) or 3
  (averaged) of 5 on M1 and 5 of 5 on M2.
- Contact: priority. Under averaged contact the fingers pass through the cloth into the table, so
  the grasp it scores is a pinch of a cloth the fingers have penetrated.
- Peak force: not a damage measure for the cloth under either model. Priority reads 22 to 63 N
  from squeezing stiff vertex spheres; averaged hides the 18 N on the table.

So the closest is priority with the weight-share rule, with the cloth's peak force flagged and
left out of any score. The thickness and grid of a cloth that tips can reach under are open: it
would need vertices far smaller than the 20 mm grid, or a contact softer than the cloth's own.

## 4. Instruments (I1 to I4)

Opening at rest (`E/gap.json`, `scripts/media_models.py gap`): the smallest radial distance of a
gripper collision point from the fingertip-gap centre, per depth band above the hand's lowest
point, and the smallest |x| across the jaw line at yaw 0.

| Design | Lowest 20 mm: radius / opening | Lowest 40 mm | Lowest 60 mm | Smallest |x| at yaw 0, lowest 20 mm |
|---|---|---|---|---|
| fixture | 16.0 mm / 32 mm | 15.3 / 30.6 mm | 12.6 / 25.2 mm | 5.0 mm |
| control | 40.6 mm / 81.2 mm | 32.6 / 65.2 mm | 32.6 / 65.2 mm | 40.6 mm |

The placement rule (`protocol.plan_depth`) keeps every gripper point over the object's footprint
above the object's top. So an object wider than the opening stops the hand on its top, the
fingers close over it, and nothing is lifted.

I1 to I4, both designs, placement `default` and `deep_gap` (g* searched again: fixture 0.547 both,
control 0.141 and 0.188; `E/calib.json`). Successes, peak N, hold margin N (`E/instr.jsonl`,
`E/instr_blade.jsonl`):

| Pair (size across the grasp) | Fixture default | Fixture deep_gap | Control default | Control deep_gap | Cause (`scripts/media_models_phases.py instr ...`) |
|---|---|---|---|---|---|
| I1 tube, 30 mm | 0, 10.4-11.5 | 0, same | 0, 28.9-30.2 | 5, 34.1-34.9, margin 11 | Fixture: fits (5 mm clearance per side), grasps 37 mm below the top, carries it (weight share 0.99), loses it in the brush phase (3 N at the far end; 3.45 N per finger, the 4 N slip of the probe diagnosis). The deep placement does not go deeper, because the hub over the tube limits it. Control: default grasps at 61 mm, 61 mm above the brush point, and twists out; deep_gap grasps at 32 mm and holds. |
| I2 dish, 90 mm | 0, 0 | 0, 0 | 0, 17.6-17.7 | 0, 22.4-22.6 | Wider than both openings (91 mm needed): fixture tips 25 mm inside the rim, the hand sits on the dish; control 81 mm, the jaws close over the rim and press the dish into the table (23.7 N), lifted 0 of 5. |
| I3 bottle, 60 mm | 0, 0 | 0, 0 | 0, 28.5-30.5 | 5, 30.9-32.2, margin 14 | Fixture: 61 mm needed against 32 mm, tips 10 mm inside, hand on the cap. Control: fits; default grasps 48 mm below the top and loses it in the brush phase; deep_gap grasps 70 mm below the top and holds. |
| I4 spatula, 12 mm blade along y | 0, 0 | 0, 0 | 0, 44.4-89.4 | 0, 77.3-98.8 | Fixture: two fingers' inner edges at |x| 5.0 mm lie over the 6 mm half-width, the hand stops 2.5 mm over the blade. Control: fits, but the depth rule puts the tips 3 mm over the table, 27 mm below the blade between its supports; the jaws close on air, push the table with 26.8 to 33.0 N, scoop the blade on the lift and lose it in the brush phase. With the tips 10 mm below the blade top: 5 of 5, peaks 31.3-45.3 N, margins 8-26 N; 20 mm below: 0 of 5. |

So "I2 to I4 need a wider gap" is true for the fixture on I2, I3 and I4. On I4 the fixture needs
more than 13 mm clear across the jaw line at the blade, against its 10 mm. For the control it is
true only for I2 (91 mm against 81 mm). The control's 0 of 5 on I1, I3 and I4 comes from where
the rule places the grasp along the object's height. That is also why the fixture fails on I1,
the one instrument it fits: it is carried, then lost to the brush moment.

Should the instrument placement follow `deep_gap`? The instrument rule already centres the
fingertip gap on the object axis, so `deep_gap` adds only the 100 mm engagement. That turns the
control's I1 and I3 from 0 to 5 of 5 each and leaves I2, I4 and every fixture result unchanged.
Taken together with the probe, where the same option also moves the control's g* from 0.141 to
0.188, it is consistent to adopt it for both or neither. For I4 neither placement is right: the
tip gap is measured from the table, while the blade lies 30 mm up on its supports. A rule that
measures it from the supports' top (or uses a 10 mm engagement for the blade) is a separate item.

## 5. Options for the experiment-registrar (none adopted; defaults unchanged)

| Option | Where | Effect here |
|---|---|---|
| `MEDIA_GEOMETRY` "twin" | `tasks.py`, `with_media_geometry` | 0.7 mm cloth, 300 mm brush; M1/M2/M4 numbers above |
| `MEDIA_HELD_RULE` "mass" (`obj["media_held"]`) | `protocol.py` | control M2 0 to 5 of 5, M1 0 to 2 of 5, fixture M2 1 to 4 of 5 |
| `CONTACT_THRESHOLD` "pressure" (`obj["contact_threshold"]`), wipe and media | `protocol.py` | media: 1 of 40 outcomes changes under the vertex rule (control M2 pose 3), none under the mass rule; the wipe: as the 2026-10-20 sheet study |
| `media_priority` 0 or 1 per task | `tasks.py` | section 3; the default stays 1 (2026-10-17) |
| `media_grasp` {"rule": "press"} on the cloth | `protocol.py` | no gain on M1 (section 3) |
| `placement` "deep_gap" for brush pass and pick and place | `protocol.py` `placement` | control I1, I3 0 to 5 of 5 each |
| `placement` {"engage_m": e} (diagnosis) | `protocol.py` | I4 control 5 of 5 at 10 mm, 0 at 20 mm |
| `sponge_grid`, `sponge_dof` | `tasks.py` | section 2; 6 x 5 x 3 trilinear stays |
| the M3 sponge turned 90 degrees on the plate | `fixtures.yaml` M3 mounting (script-only diagnosis here) | control M3 0 to 1 of 5 (yaw 0 only) |

## What stays open

1. The cloth's contact: no setting lets fingertips reach under a stiff 0.7 to 2 mm sheet on a
   20 mm vertex grid. A finer cloth grid (12.6 ms per step at 21 x 21, 2026-10-14) was not run in
   this dispatch.
2. The I4 depth rule (tip gap from the table, not from the supports) and the I2 width (91 mm)
   against every design in the comparison.
3. `params.yaml` values are unchanged: cloth, sponge and object friction, sponge modulus and
   masses are `source: default` until the Task 18 coupons. The M2 drop cache key carries the
   cloth geometry but not the `params.yaml` values: after a friction fit, clear `build/sim_cache/`.
4. The 2F-85 control pushes the table with 17 to 33 N when its tips close at table level (M1
   averaged, I4, M4). No media or instrument peak counts this.

## Not run

Every planned set ran. Not run: a finer cloth grid; the sponge at other moduli; M4 grasp points
other than the handle centre. M4 fails for both designs: the control carries the brush at its
handle centre and the head end sinks to the table (weight share 0.44 to 0.48), and the fixture's
hub stands on the handle.

## Reproduce

Commands in `E/README.md`. Tests: `tests/sim/test_media_models.py` (twin values per medium,
defaults, options, thresholds, held set, one pick-and-place trial under the mass rule).
`uv run pytest tests/sim tests/mjcf tests/critics tests/search -q`: 277 passed.
