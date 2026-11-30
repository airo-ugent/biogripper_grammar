# 2026-10-14: Brick benches, stiffness laws and descriptor ranges (Task 14b)

Decided by the sim-engineer (Opus) in the Task 14b dispatch, with the orchestrator's four
rulings of the same day (geometry laws now, mean-based tip fitness on a textured plane, graded
wrist margin, full runs). Open to change by Francis; the bench numbers freeze in `prereg-v1`
(`experiments/bricks/bench.yaml`, version 2). No code was generated through Qwen.

Code: `biogripper/sim/bench.py`, `biogripper/search/brick_qd.py`,
`biogripper/compiler/mjcf/calibration.py` (`segment_stiffness`),
`biogripper/compiler/mjcf/build_mjcf.py` (`_range_deg`). Overview of the benches:
`experiments/bricks/README.md`.

## 1. Joint stiffness laws (params.yaml `joint_stiffness_law`)

Each law is k = factor x formula in N mm/rad, with lengths in mm and the modulus E in MPa from
the new `materials:` block (TPU 95A 26, PETG 2000, PLA 3500 MPa, `source: default`). Task 18
fits one scalar `factor` per family. Factor 1 where the formula is a beam law; otherwise the
factor is anchored so that the family's default brick keeps the stiffness it had in the old
per-family table (the table stays for families without a law and as the anchor record).
`source: default-law` on every factor.

| Family | Law (N mm/rad) | Factor |
|---|---|---|
| flexure | E w t^3 / (12 l); w width_mm, t hinge_mm, l hinge_len_mm | 1 |
| vertebra | E phi w t^3 / (12 p), x 1.5 for half_round_lock; phi = 0.35 + 0.65 infill_pct / 100, t wall_mm, w width_mm, p pitch_mm (the segment web); a return strip adds E_s w t_s^3 / (12 p) per joint (build_mjcf antagonist, unchanged) | 1; lock 1.5 = 60 / 40 of the old table |
| fin_ray | (n_r p / len) E w t_r^3 / (12 b); n_r rib_count, len length_mm, t_r rib_mm, b base_mm (rib span), w 20 mm (the MJCF fin width); ribs per segment in parallel | 1 |
| jamming_string | factor n_b mu (pi d^2 / 4) (b / 2); n_b bead_count, mu params.yaml segment_friction of the material, d string_mm, b bead_mm: the friction torque per bead of a string under a pretension stress, over a breakaway angle (factor = stress / angle) | 1.35336, anchored at 10 N mm/rad |
| log_spiral | factor E s^4 / (12 p); s = start_mm ratio^index (the section law), a backbone of thickness c s on a section s, factor = c^3 | 1.38493e-3 (c = 0.111), anchored at 35 N mm/rad |

The wrist keeps the table (`joint_stiffness_nmm_per_rad.wrist`, default). Values at the
family defaults (TPU 95A): flexure 7.1 (was 15), vertebra web 3.0 (4.5 with the lock; was 40;
the default return strip adds 167 at the 18 mm width and 10 mm pitch), fin_ray 3.7 (was 25).

## 2. Joint ranges (the curl axis)

`_range_deg`: `range_deg` (dxl_joint), half the `wedge_deg` (vertebra), else the template's
geometric stop: flexure 2 atan(hinge_len_mm / (2 (H - hinge_mm))) with H = height_mm.
Families with no range parameter and no geometric stop in their templates keep 30 deg per
joint (180 deg for six segments), and their curl axis collapses toward the 180 deg bins
wherever the tendon saturates the joints. Accepted.

## 3. Benches

- Segments: `build_mjcf` of a one-finger design on a welded mount: petg root, taper 1.0, six
  segments, pad_plain tip, spool (xl330_m288, 10 mm) and route at defaults. Vertebra joints are
  pins, so the vertebra bench carries the default return strip with no rest curl; the other
  families carry none (their law is their return spring). d1 tip stiffness at rest (linear
  compliance at q = 0), d2 curl at 60 % of the actuator limit, fitness 0.5 min(1, F / 31.2 N)
  + 0.3 conformity + 0.2 (1 - cost) on a fixed 30 mm cylinder.
- Tips: written in `bench.py` because `build_mjcf`'s tip is one box (no patch). Rigid sphere
  cells on a 2 mm grid from the template geometry, on a pitch hinge with the params.yaml
  vertebra joint stiffness, pressed at 5 N and dragged 50 mm. Plane run: d1 patch area,
  fitness 0.7 x fraction of patch cells above 0.5 x the mean cell force + 0.3 (1 - cost)
  (ruling 2; the 0.5 N rule of D5 capped the patch at ten cells and stays as a metric).
  Textured run on 1 mm ridges on a 4 mm grid: d2 lateral-to-normal force ratio (ruling 2; the
  plane ratio equals the family's pad_friction and stays as a metric).
- Wrists: `build_mjcf` of iso50 + wrist + palm + a minimal finger, tool axis horizontal, 300 g
  payload and 5 N at the TCP 100 mm past the hub seat (D5 load kept). Margin = min(1,
  available / needed moment) (ruling 3): needed the largest joint torque holding the loaded
  wrist straight; available the stall torque (dxl_wrist) or, for the tendon wrist, the drive's
  pull limit (stall torque / spool radius from hardware/servos.yaml) times the moment arm of
  `WristCAD.tendon_points`. The wrist brick names no servo; the drive is the spool brick's
  default (xl330_m288 on 10 mm, 52 N; bench.yaml `tendon_drive`). The MJCF tendon gear is
  scaled to the same available moment for the bend run; d2 is the bend against the load (0
  when the wrist sags).
- Print cost: CAD volume x density x fill, normalised by the heaviest corner of the parameter
  box; no slicer per candidate. Quick DfM: 5th-percentile thickness (100 rays) under the
  material's minimum wall less 0.02 mm, or overhang fraction over 0.25.

## 4. Descriptor ranges (8 x 8)

| Group | d1 | d2 |
|---|---|---|
| Segments | tip stiffness, 3e-5 to 3 N/mm, log (0.625 decade per bin) | curl, 0 to 360 deg (45 deg) |
| Tips | patch area, 0 to 256 mm^2 (32 mm^2) | lateral-to-normal on the textured plane, 0.4 to 2.0 (0.2) |
| Wrists | lateral compliance at the TCP, 0.1 to 1000 mm/N, log (0.5 decade) | bend against the load, 0 to 180 deg (22.5 deg) |

Segment and tip ranges come from 200-evaluation surveys (seed 6001) of every family with the
laws in place: segment stiffness 2e-5 to 2.6 N/mm, patch 8 to 199 mm^2, textured ratio 0.45
to 1.96. Values outside a range land in the edge bins.

## 5. Search

8 x 8 pyribs grid per family; 2,000 evaluations; first 200 uniform; then Gaussian mutation
(0.1 of each range) of uniformly chosen elites, in batches of 32 from the archive of the
previous batches (same archive for any process count); seed 6001, 6002 for the re-run after
the fits. Calibration coupons: the best elite, then greedy farthest-point in bin coordinates.
