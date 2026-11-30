# 2026-10-14: Benches for the batch-1 bricks (tip_nail_scoop, wrist_cross_flexure, wrist_waterbomb)

Decided by the sim-engineer (Opus) in the Task 14b follow-up dispatch (/scout-bricks step 6),
answering the open questions of `docs/decisions/2026-10-14-tip-nail-scoop-template.md` (1) and
`docs/decisions/2026-10-14-passive-wrist-templates.md` (1). Conventions:
`docs/decisions/2026-10-14-brick-benches.md`. Open to change by Francis; the numbers freeze with
`experiments/bricks/bench.yaml` (now version 3) in `prereg-v1`. No code went through Qwen.

The version-2 families give the same fitness and descriptors to the last digit at their
defaults (vertebra, flexure, dxl_joint, pad_plain, pad_scales, tip_bistable, wrist, dxl_wrist,
checked against the HEAD bench), so their committed archives stand.

## 1. tip_nail_scoop in the tips bench

- Plane and textured runs as every tip. Cells from `compiler/cad/nail_geometry.py`: the pad
  face (width `max(width, nail_width + 2.4)`), the 45 deg nose ramp, and the blade cells over
  the nail width, `pad_mm` under the pad face. The one-way hinge is rigid in these two runs.
- Scoop run (`bench.scoop_model`): the tip as `build_mjcf` builds it (`_Builder.nail_tip`: pad
  box, wedge mesh, hinge `f0_nail_yield`), so the bench and the task scenes share one model.
  Pose: the coupon's pinch, distal end down, contact face toward the closing direction, leaning
  35 deg. Pushed 2 + 12 mm along the table at 1 N, then lifted 10 mm. The sheet is the M1
  cloth of `sim/tasks.py` (20 x 20 cm, 2 mm, mass and friction from params.yaml `media`, no
  bending stiffness). Its leading 20 mm (one task-cloth cell) is a flap hinged to the rest,
  with a round 1 mm edge (the task cloth's vertex radius). Score: the lift fraction, the
  flap front's rise after the lift over 10 mm, in [0, 1].
- Fitness for this family: 0.35 cells + 0.35 lift fraction + 0.3 (1 - cost)
  (`fitness_by_family`). d1 and d2 as the other tips.
- Why not a shallow (spatula) angle: in no pose of the parameter box is the edge the lowest
  point at a shallow angle. Contact face up, it needs tan(lean from the table) >
  (H - pad_mm - edge_mm) / protrusion_mm (3.1 at the defaults, 72 deg). Contact face down, it
  needs tan > pad_mm / (protrusion_mm + ramp) (31 deg at the defaults). In the pinch pose the
  edge leads while tan(lean from vertical) < protrusion_mm / (H - pad_mm - edge_mm) (17.9 deg
  at the defaults). The flap only climbs the contact face when tan(lean) beats the
  cloth-on-nail friction (MuJoCo takes the larger, 0.6: 31 deg). 35 deg satisfies that, and
  every design whose edge leads at 35 deg gets under the cloth.
- Defaults (18 mm, protrusion 2, pad 3, edge 0.8, wedge 25, PETG): patch 36.0 mm^2, textured
  ratio 0.578, plane ratio 0.568, cells above half the mean 1.00, edge clearance -1.92 mm (the
  pad's dorsal corner lands first), cloth pushed 4.8 mm, lift fraction 0.00, cost 0.212,
  fitness 0.586. Protrusion 5, pad 4, length 24: edge clearance > 0 and lift fraction > 0.9.
- Limits: rigid cloth flap (no buckling, no fibres); the flap edge must climb the face, so the
  result is close to binary (0 or 1); the MJCF pad is a box (no ramp), so a cloth that rides
  past the nail meets the pad face as a step; one lean, one speed, one press force.

## 2. Passive wrists in the wrist bench

- Told apart by having no `w_act_*` or `w_dxl` actuator. The scene and the D5 load are the
  same as for the active wrists. d1 is the lateral compliance at the TCP. d2 is the bend
  under the load (the deflection after 1.5 s, sum of the tilt hinges, capped by the stops),
  where the active wrists report the bend they reach against the load.
- Margin = min(1, k x stop angle / holding torque) per tilt hinge; 1 when the load does not
  drive the wrist onto its stop.
- Tilt stiffness stays on the existing path: params.yaml `joint_stiffness_nmm_per_rad.<family>`
  when fitted, else `PASSIVE_WRIST_K_NMM` 500 N mm/rad. With that placeholder, d1 depends only
  on the depth and d2 on `range_deg`. Every passive wrist sits on its stop under the D5 load:
  0.26 N m at the 30 deg stop against 1.27 to 1.40 N m needed.
- Defaults: cross flexure d1 59.4 mm/N, d2 30.0 deg, margin 0.187, cost 0.288, fitness 0.344;
  waterbomb d1 49.0 mm/N, d2 30.0 deg, margin 0.206, cost 0.396, fitness 0.325.
- Cost and quick DfM per printed piece (`bench._pieces`) in the material and orientation that
  `part_materials` and `part_orientations` give (disks PETG, ring TPU, nail PETG or PLA).

## 3. The waterbomb's axial slide

- `build_mjcf` adds slide `w_axial` (axis toward the mount, q the compression) when the brick
  YAML's `mjcf:` hook says `axial: plateau` (set in `grammar/bricks/wrist_waterbomb.yaml`;
  `wrist_cross_flexure` has none).
- Force law, from passive springs only: joint stiffness k = F_p / q_on; fixed tendon
  `w_axial_plateau` with deadband springlength [-1 m, q_on] and stiffness -k, which cancels
  the joint spring above q_on (net stiffness 0 on the plateau, never negative); fixed tendon
  `w_axial_densify` with deadband [-1 m, q_d] and stiffness r k. So R = k q up to q_on, F_p to
  q_d, F_p + r k (q - q_d) beyond, with a hard stop at the stop strain. MuJoCo 3.15.0 accepts
  the two-value springlength and the negative tendon stiffness; tests read the law back and
  push the hub to the onset and densification equilibria.
- Parameters: params.yaml `wrist_axial_force.wrist_waterbomb`, all `source: default`. Plateau
  20 N, onset strain 0.1, end strain 0.6 (the source's 20 N module, Ni 2025), densify ratio 1,
  stop strain 0.75 (a guess), damping 20 N s/m. The force_compression coupon of
  `hardware/calibration/coupons.yaml` fits plateau, onset and end.
- Limits: an exactly flat plateau (the coupon's band is not modelled); one constant for every
  parameter set (the plateau does not depend on crease, protrusion or panels until a law is
  fitted from the four coupons); the densification slope equals the onset slope; no
  hysteresis or rate dependence beyond the damping; tension is linear at the onset slope.
- `build_mjcf` now excludes the mount and `w_seg0` pair for every wrist. Under compression the
  wrist body moves into the mount face, and with the mount welded to the world (standalone
  models, benches) MuJoCo's parent filter does not apply. On an arm flange the filter does
  the same.

## 4. 200-evaluation runs (seed 6001, not committed)

The committed archives in `experiments/bricks/` are the 2,000-evaluation D5 runs. The
200-evaluation runs of this dispatch went to a scratch folder so they would not pass for
them, and the waterbomb may not enter an archive before its coupon shows the plateau
(coupons.yaml).

| Brick | Invalid | Elites | Coverage | QD score | Best | Notes |
|---|---|---|---|---|---|---|
| tip_nail_scoop | 40 / 200 | 14 | 0.219 | 8.28 | 0.963 | 3 elites lift the cloth (lift fraction 1.0, protrusion 4.3 to 5.8 mm, all in the 32 to 64 mm^2 patch bin); invalid: `check` of yield_deg without enough pad, DfM skin |
| wrist_cross_flexure | 68 / 200 | 2 | 0.031 | 0.84 | 0.479 | d2 = range_deg (both on the stop); invalid: crossing under 0.8 mm |
| wrist_waterbomb | 105 / 200 | 1 | 0.016 | 0.33 | 0.334 | every valid design in one cell (placeholder stiffness, 30 deg stop); invalid: ring corners outside the disks |

About 0.5 s per evaluation on one core (16 processes: 11 to 14 s per run).

## Open

1. A tilt-stiffness law for the passive wrists (`joint_stiffness_law`, `default-law`). The
   cross flexure's 2 E I / L per pivot from coupons.yaml (230 N mm/rad at 1.2 mm PETG) would
   make `blade_t_mm`, `blade_w_mm` and `material` move d1; without it the wrist archives
   collapse to a few cells.
2. Whether passive wrists keep the D5 load. At any plausible stiffness they rest on their
   stops under 300 g plus 5 N at 100 mm.
3. coupons.yaml still says the tips bench lacks tip_nail_scoop and the waterbomb lacks a slide;
   left unchanged in this dispatch (it has no `sim` field convention).
