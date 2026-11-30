# 2026-10-20: MJCF and benches for rolling_contact, wrist_buckle_ring and pad_microspine

Decided by the sim-engineer (Opus) on the orchestrator's dispatch of 2026-10-20 00:00 (night,
CPU only), answering the MJCF and bench sections of the three template decisions of 2026-10-19
(`2026-10-19-rolling_contact-template.md`, `2026-10-19-wrist_buckle_ring-template.md`,
`2026-10-19-pad_microspine-template.md`). Conventions: `2026-10-14-brick-benches.md`. Open to
change by Francis; the numbers freeze with `experiments/bricks/bench.yaml` (now version 4) in
`prereg-v1`. No code went through Qwen.

The earlier families' benches are unchanged: the first two evaluated rows of each committed
archive's `evals.csv`, re-run with this code, match to 4e-5 (relative; fin_ray and
jamming_string to the CSV's six decimals), except flexure, which gives the same numbers as an
export of HEAD 53b796c but not its archive (eval 0: curl 84.4 deg against 118.7 deg). The
flexure archive (08b420e, 2026-10-14) predates 8fd6292 ("MJCF flexure height from the template
rule") and is stale; a re-run is the orchestrator's call.

## 1. rolling_contact in the MJCF (`_Builder.rolling`)

- Exact model (default, `build_mjcf(..., rolling_model="two_hinge")`): the proximal block is
  body `f{i}_seg{j}`; body `f{i}_seg{j}_c` (the line of centres, no mass) turns on hinge
  `f{i}_j{j}_c1` at the proximal cam centre c1; body `f{i}_seg{j}_dist` (the distal block)
  turns on hinge `f{i}_j{j}_c2` at the distal cam centre c2 = c1 + (R1 + R2) along the finger.
  Equality `f{i}_j{j}_roll`: q2 = (R1 / R2) q1 (`joint_model()["coupling"]`), so the distal cam
  rolls without slip and the flexion is theta = q1 + q2. Limit [-5 deg, `range_deg`] x
  R2 / (R1 + R2) on q1 only; the equality bounds q2. Coupling as stiff as the joint limits
  (solref 0.002 1).
- Fallback `rolling_model="single_hinge"`: one hinge `f{i}_j{j}_c` on the contact line at
  mid-module, range [-5 deg, `range_deg`]; its distal-end error at the stop is the template's
  `single_hinge_error_mm` (2.1 mm at the defaults, test).
- Neighbour joint: hinge `f{i}_j{j}` at the module's proximal face only after a segment that is
  neither the finger root nor another module, with that segment's range and stiffness (a
  vertebra's half-notch, as the template decision asks); after the flat root face or another
  module's flat end, none (stiff in flexion).
- Stiffness: the module has no law; it takes the table value through `segment_stiffness`:
  params.yaml `joint_stiffness_nmm_per_rad.rolling_contact.tpu95a.default` 50 N mm/rad
  (`source: default`), the code fallback it had been using, now an explicit entry (the template
  decision expects the bands to add near zero and leaves the value to the coupon). It is split so that the flexion sees it: k1 = k2 = k / (s1^2 + s2^2), s1 = R2 / (R1 + R2),
  s2 = R1 / (R1 + R2) (k1 q1^2 + k2 q2^2 = k theta^2); damping, the return-strip bending term
  and the rest curl the same way. Blocks PETG (density and segment friction).
- Geometry: two boxes (proximal z 0 to L/2, distal from the contact line to L), section
  `width_mm` x `cam_d_mm`; tendon sites at 0.2 L and 0.8 L of the module, as for any segment.
- Checks (`tests/mjcf/test_rolling_contact_mjcf.py`): chain length at rest exact; the distal
  face centre at the stop within 0.5 mm of the CAD rolling law for the defaults, cam_ratio 0.75
  and cam_d 18 / 90 deg; under the spool each cam turns by its share (half and half for equal
  cams) within 0.5 deg; the fixture's neighbour joints.

## 2. wrist_buckle_ring in the MJCF (`_Builder.buckle_branches`)

- params.yaml `joint_stiffness_law.wrist_buckle_ring`: `factor` 1 and `post_buckle_ratio` 0.1,
  both `source: default`. The card gives no post-buckling stiffness ("a much lower stiffness");
  0.1 is a placeholder for the moment-angle coupon to fit, as `factor` is.
- `CalibParams.buckle_ring_law(p)`: `WristBuckleRingCAD.buckle_model(p, E_tpu95a, factor)` for
  the stiff branch k_s and the buckling moment M_th, k_c = `post_buckle_ratio` x k_s.
- Each tilt hinge `w_j{j}`: joint stiffness k_s; fixed tendon `w_buckle{j}` on it with deadband
  [-q_th, q_th] (q_th = M_th / k_s) and stiffness -(k_s - k_c). Moment k_s q below q_th,
  M_th + k_c (q - q_th) above; net stiffness never negative; no snap-through hysteresis
  (unloading follows the loading curve). Passive springs only, the waterbomb's construction.
- The placeholder warning is gone for this brick (`passive_wrist_stiffness` finds the law).

## 3. wrist_buckle_ring on the wrist bench

- As the passive wrists. The margin reads the spring moment at the stop from the model's
  passive forces (`passive_moment`), so the knee counts: at the defaults 0.487 N m against the
  1.19 N m holding torque of the D5 load, margin 0.41. For the linear passive wrists the value
  is k x stop as before.
- `wrists.tilt_curve`: the moment-angle curve of `w_j0`, gravity off, 15 moment levels (eight
  from 0 to 0.9 M_th, seven from M_th + 15 % of the soft span to M_hi = min(3 M_th, M_th +
  0.8 k_c (stop - q_th))), each ramped and held over 600 steps, with a rig damper
  2 sqrt(sqrt(k_s k_c) I) on the hinge for the run (its own damping, 1 N mm s/rad, leaves the
  300 g payload ringing). Knee: crossing of the lines fitted to the first and last five points.
  Defaults: knee 0.378 N m against M_th 0.369 N m (2.5 %); slopes 2.964 and 0.297 N m/rad against
  2.961 and 0.296.
- Metrics also: `buckled_under_load` (holding torque above M_th; true at the defaults) and
  `bend_static_deg`, the law's static bend under the D5 holding torque. The load run's bend
  (d2) is the group's 1.5 s snapshot after a step load, which rings on an underdamped hinge
  and can overshoot past the knee (tilt 5 deg, beam 1.6 mm: 1.77 deg in the snapshot against
  0.79 deg static); d2 keeps the group rule for comparability.

## 4. pad_microspine on the tips bench (`_spine_cells`, `tips.both_ways`)

- Spines from `PadMicrospineCAD.geometry` (rows, spines across, the template's drops). One
  contact cell per spine: a sphere of radius 0.4 mm (the 0.8 mm land, or the 0.8 mm wire) whose
  lowest point is `protrusion_mm` under the face and `protrusion_mm` tan(rake) proximal of the
  root centre. Each cell is a body on its own hinge about y at the root centre: the blade root
  bending in the drag plane, k = E t b^3 / (4 hp) N mm/rad (the decision's tip stiffness
  E t b^3 / (4 hp^3) times hp^2), E of TPU 95A, t `hinge_mm` (the 3 mm post for steel), b the
  root length, hp the printed height (the wire taken as rigid inside the post). The blade
  tapers from b to the land, so this is an upper estimate. Damping params.yaml (default),
  armature 4 k dt^2. Range from 45 deg past upright toward distal to flat on the face.
- The flat face: 2 mm cells at the face, touching only when the spines lie flat.
- params.yaml `pad_friction.pad_microspine` 0.6 (`source: default`, the TPU 95A pads' value;
  the tip had fallen back to the code's 0.8).
- Runs: plane and textured distal-first (as every tip; d1 and the fitness from the plane run),
  plane and textured proximal-first (surface features run into the throats, the slip of a cloth
  pulled distally out of the grip; d2 is the textured ratio of this run), and the textured pair
  again with the pad welded to the slide. The pad body is not symmetric about its pitch hinge
  (the spines sit at the distal end and the proximal face rocks onto the plane), so with the
  hinge free the two directions differ at rake 0 too (textured 0.20 at rake 0 with the
  0.8 friction); welded, rake 0 gives 1.00 both ways on the plane and the ridges.
  `anisotropy_spines` (welded) is therefore the spine signal; `anisotropy_textured` and
  `anisotropy_plane` are the free-pitch values.
- Defaults: patch 20 mm^2 (ten spine cells), plane ratio 0.60 both ways, textured ratio 2.16
  distal-first and 1.17 proximal-first welded (anisotropy 0.54); rake 30 0.61, rake 60 0.93,
  protrusion 6 mm 1.00 (the tips ride on the ridge tops). In MuJoCo the raked spines resist
  more distal-first, when the tips trail; the hook into the throat is not a contact MuJoCo can
  form, so the proximal-first value is a lower bound and the drag coupon on microfibre and
  sponge decides.

## 5. Archives (seed 6001, 2,000 evaluations, 15 processes)

| Family | Invalid | Elites | Coverage | QD score | Best | Coupon cells | Wall s |
|---|---|---|---|---|---|---|---|
| rolling_contact | 59 | 4 | 0.062 | 3.73 | 0.988 | (2,5) (2,7) (2,6) | 412.8 |
| pad_microspine | 207 | 21 | 0.328 | 19.70 | 0.959 | (1,0) (0,7) (2,4) | 140.2 |
| wrist_buckle_ring | 82 | 9 | 0.141 | 5.87 | 0.914 | (2,0) (1,1) (3,1) | 294.9 |

- rolling_contact: every valid module has a tip stiffness of 0.58e-3 to 1.63e-3 N/mm, one log
  bin (the table stiffness is the same for every module; only the lengths move it); curl 185 to
  542 deg over four bins. Invalid: 58 pitches too short for the cams (`check()`), one DfM.
- pad_microspine: patch 12 to 87 mm^2 (d1 bins 0 to 2: ten spine cells at most 2 mm apart fill
  few grid cells), textured ratio proximal-first 0.38 to 7.6. Fitness is near 0.959 wherever all
  spines share the load. Invalid: DfM blade walls under 0.8 mm.
- wrist_buckle_ring: the D5 holding torque (1.19 N m) exceeds the buckling moment of most rings,
  so the bend under the load is at the 30 deg stop for half of them (median 30.0 deg); the best
  elites are tilt 5 deg rings (sharp switch, high threshold). Invalid: modules too narrow at the
  apex (13) and DfM ring walls.

## Open points

- rolling_contact: one stiffness for every module makes the tip-stiffness axis collapse into
  one bin; a band law (pretension, band bending over the cams) or the coupon's fit is needed
  before the archive spreads along d1.
- wrist_buckle_ring: the post-buckling ratio and the snap hysteresis need the coupon; the D5
  load buckles the default ring, so its archive is mostly ranked by where the knee sits.
- pad_microspine: the bench gives no hook contact; whether proximal-first engagement exists on
  cloth is the coupon's question.
