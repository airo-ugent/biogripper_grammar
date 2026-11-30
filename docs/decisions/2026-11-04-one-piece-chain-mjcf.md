# 2026-11-04: the one-piece vertebra chain in the MJCF, and the AX-12A servo values

Owner: sim-engineer (Opus), on the orchestrator's dispatch of 2026-11-04, for the section "For the
sim-engineer" of `docs/decisions/2026-11-03-vertebra-chain-integrity.md`. Branch `sim-v3-silence`,
written 2026-11-04 09:16 CET. CPU only, no Qwen, no geometry code changed (the MJCF calls the
compiler's own functions in `compiler/cad/vertebra.py` and `links.py` read-only).

## What changed in `biogripper/compiler/mjcf/build_mjcf.py`

- `one_piece_bridges(f, reg, modulus_mpa)`: per bridged joint, the entry the compiler writes to
  `joints.json` `fingers[i].one_piece[k].bridges[n]`, computed with the same functions and
  inputs (`effective.segment_context`, `links.segment_length`, `effective.tip_section_mm`,
  `vertebra.one_piece_joints`, `bridge_stiffness_nmm_per_rad` at params.yaml
  `materials.tpu95a.modulus_mpa`), so the MJCF needs no compile folder; a test pins it equal to
  the `joints.json` of a v3 compile, key by key. Plus `ext_stop_deg`.
- Joint stiffness: the bridges' 2 E w t^3 / (12 l) is **added** to the vertebra law, with
  springref 0 (the printed straight pose; with a rest curl the joint's one springref is the
  stiffness-weighted mean). Why added, not replacing: the two bridges are springs in parallel
  with whatever else resists the joint; the law term (`joint_stiffness_law.vertebra`, the
  segment web, `source: default-law`) is not a loop term (the MJCF never modelled the link loops'
  stiffness), so removing it would remove something the bridges do not replace. For this chain
  the law gives 5.2 to 10.0 N mm/rad (the half-round lock factor 1.5 on joints 0 to 5), not the
  table's 40 (60) N mm/rad, which applies only to a vertebra without the law. Both terms stay
  `default` until the bridge coupon (Task 18).
- Hinge: at the bridges' axis, joint `pos` x = H/2 + `axis_z_mm` in the distal segment's frame
  (the CAD chain frame has z = 0 on the flexion face). The run's root joint `f{i}_j0` (no
  bridges; strip and tendon hold it) turns about segment 0's proximal apex, the same contact
  rule, with the law's stiffness only.
- Flexor sites of one-piece segments at the CAD channel (`one_piece_channels`,
  `VertebraCAD.geometry` `z_ch`, 1.95 mm under the flexion face) instead of `route.offset_mm`
  (3 mm) under it. Not asked for, but required: with the hinge moved and the sites left at
  3 mm, the distal moment arms fell to 0.2 mm (CAD 1.25 mm).
- Extension stop: lower range bound -2 atan(gap / 2r), gap 0.5 mm (`ONE_PIECE_GAP_MM`), r the
  smaller neighbour's height minus the axis depth (the dorsal faces close the print gap there),
  instead of `LOWER_DEG` = -5 deg. The root joint keeps -5 deg (its faces are two parts, no
  print gap).
- Masses: `body_masses` keeps a part named `f<i>_chain<a>` under its own key; the builder splits
  it over the run's members by the volume of each member built as a single part
  (`one_piece_member_volumes`: `VertebraCAD.build` on the compiler's context, the fused tip on
  its tip context; the sum is 19,920 mm^3 against the chain's 19,560 mm^3, 1.8 % over, the print
  gaps and slots less the bridges). Before, the chain part fell into `f<i>_spread` and was spread
  over the segments by pitch, with nothing on the tip.
- `planar_path_length` takes the hinge offsets (`x_hinge`), for the tension strip's rest length.
- The tip stays welded to the last segment; the tip joint's bridges (2.0 N mm/rad) have no MJCF
  joint, as for every other tip.

## v3 finger 0 (ac1f4f7a1a4c), MJCF at the defaults

| Joint | Law N mm/rad | Bridges N mm/rad | Total | Hinge x mm (from centre line) | Extension stop deg | Flexor arm mm, MJCF / CAD |
|---|---|---|---|---|---|---|
| j0 (root) | 8.26 | none | 8.26 | 4.01 (seg00 apex) | -5.00 | 6.29 / 6.29 |
| j1 | 8.45 | 5.49 | 13.94 | 2.76 | -2.08 | 6.70 / 6.29 |
| j2 | 8.30 | 4.99 | 13.29 | 2.53 | -2.32 | 5.73 / 5.32 |
| j3 | 8.70 | 4.49 | 13.20 | 1.97 | -2.72 | 5.01 / 4.63 |
| j4 | 8.73 | 3.99 | 12.73 | 2.07 | -3.04 | 3.72 / 3.33 |
| j5 | 10.03 | 3.49 | 13.52 | 1.18 | -4.22 | 2.84 / 2.47 |
| j6 | 6.99 | 3.11 | 10.09 | 1.50 | -4.62 | 1.57 / 1.25 |
| j7 | 6.81 | 2.73 | 9.54 | 0.85 | -5.84 | 1.50 / 1.25 |
| j8 | 6.74 | 2.44 | 9.18 | 0.80 | -5.96 | 1.27 / 1.25 |
| j9 | 5.99 | 2.11 | 8.10 | 0.80 | -5.96 | 1.25 / 1.25 |
| j10 | 5.24 | 1.78 | 7.02 | 0.80 | -5.96 | 1.25 / 1.25 |

- The bridges are 25 to 39 % of each bridged joint's total (the 2026-11-03 entry's "4 to 14 %" was
  against the 40 (60) N mm/rad table, which this chain does not use).
- The remaining flexor-arm difference (0.02 to 0.41 mm, MJCF larger) is the MJCF's centre-line
  stacking of tapered bodies (the CAD aligns the flexion faces), pre-existing and not changed.
- Body masses from the v3 compile (g): chain 15.0 split as seg00 4.26, seg01 3.14, seg02 2.39,
  seg03 1.65, seg04 1.14, seg05 0.60, seg06 0.37, seg07 0.24, seg08 0.19, seg09 0.17, seg10 0.15,
  tip 0.71 (by pitch before: 2.27 on seg00 down to 0.83 on seg10, tip 0); the 3.04 g return strip
  is still spread by pitch.

## Identity for loop-chain designs

sha256 of the `build_mjcf` XML before (e64066f, the MJCF code of a328eca) and after, for the 9
`tests/fixtures/*.json` and the 80 b3-probe designs
(`experiments/archive/b3-probe-designs-2026-10-19.json` and `-21.json`), each at the defaults and
with `strip_model="tension", spool_mode="position"`, plus cfd08e0de7ef with its compiled part
masses (`compile_masses` of a fresh compile) in both modes: 180 of 180 byte-identical (after the
params.yaml change below as well). None of these designs has `chain: one_piece`.

## `hardware/calibration/params.yaml` `servos.ax12a`

| Key | Before (2026-11-03) | Now | Source and what stays an estimate |
|---|---|---|---|
| `kp_nm_per_rad` | 9.26, default (placeholder) | **9.16, derived** | Protocol 1.0 compliance curve (e-manual control table, https://emanual.robotis.com/docs/en/dxl/ax/ax-12a/#control-table: margin 1, slope 32, Torque Limit 1023, Punch 32 by default); one step 300 deg / 1023 = 0.2933 deg (https://emanual.robotis.com/docs/en/dxl/ax/ax-12a/#specifications); kp = (Torque Limit / 1023) x 1.5 N m / (32 x 0.2933 deg). ESTIMATE: reading the slope from the goal position and the linear stand-in (no margin dead band of 0.29 deg, no Punch). Scales with the Torque Limit: 1.835 N m/rad at 205 |
| `armature_kgm2` | 0.001, default | **0.0013, default** | 254^2 (gear ratio, #specifications) x J_rotor; J_rotor 2e-8 kg m^2 is an ESTIMATE (ROBOTIS publishes none). Used on `dxl_joint` bodies only; the spool's position actuator has no rotor term |

Stall 1.5 N m at 12 V, 59 rpm and 54.6 g stay in `hardware/servos.yaml` (datasheet). The e-manual
pages were not re-read online in this dispatch (no web access); the values are those cited in
`hardware/servos.yaml` (read 2026-11-03) and the control table's documented defaults. A
step-response fit (Task 18) replaces both.

## Tests

`tests/mjcf/test_one_piece_chain_mjcf.py` (9): bridges equal the compiler's `joints.json`; the
extension stops (2.08 deg at j1, 5.96 deg distally, monotone); every v3 joint's stiffness is law
plus bridges, the hinge at the axis, springref 0, the root joint at segment 0's apex with the law
alone; the loop-chain first finger has no bridge, no joint `pos`, -5 deg stops; the chain mass
split conserves the mass and is tapered; `body_masses` keeps the chain part whole;
`planar_path_length` about an offset hinge; the flexor arms follow the CAD channel and axis
within 0.45 mm; the AX-12A kp and armature.

## Open

- Bridge stiffness, the law and the 0.5 mm gap's stop are `default` values until the bridge
  coupon (Task 18, not yet in `hardware/calibration/coupons.yaml`).
- The MJCF's centre-line stacking of tapered segments (0.4 mm on the proximal flexor arms here)
  applies to every finger; aligning the flexion faces would move body positions of every tapered
  design and is a separate change.
- The fused tip's joint (seg10 to tip) is welded in the MJCF.
