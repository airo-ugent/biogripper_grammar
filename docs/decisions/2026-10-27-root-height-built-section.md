# 2026-10-27: the root and the palm pocket take the built proximal face of the first segment

Bricks: `finger_root` and `palm` (their context, not their templates) on a finger whose first
segment is a `flexure` or a `dxl_joint`; `dxl_joint` gains a `proximal_section(p)` read-out (no
geometry change). No YAML range changes; no root, hub or segment template geometry changes.
Written by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-27 (open point 2 of
`docs/decisions/2026-10-26-finray-dxl-archive-rerun.md`), branch `root-height-built-section` from
main b3f9d76, started 2026-10-27 09:33 CET, no Qwen.

## What read what

`effective.finger_context["seg_h"]` was `section_mm(sp[0])[1]`, the nominal frame from parameters,
with 20 mm when that gave None. It feeds the compiled root's `seg_height_mm`
(`assemble.compile_design`), the validator's root and hub context (`brick_contexts`,
`hub_context["root_depth_mm"]`, the palm pocket of `PalmCAD`), the readiness strip ports and
`scripts/assembled_render.py`. Two more readers called `section_mm(sp[0])[1]` themselves: the palm
coupling of `rules.derive` (`_couple_palm`, root depth) and the readiness static estimate
(`readiness._finger_static`, route arm `h0 / 2 - offset_mm`). `section_mm` has no height for a
`flexure` (the template builds height = width) or a `dxl_joint` (the housing comes from the servo
model), so both read 20 mm.

## Rule

`effective.proximal_section_mm(kind, p, reg)`: the template's `proximal_section(p)` where it has
one, else `built_section_mm` (the 2026-10-26 helper: `distal_section(p)`, else `section_mm`).
`effective.first_segment_height_mm(f, reg)` takes its height for segment 0; `finger_context`,
`rules._couple_palm` and `readiness._finger_static` read it. Without segments the root keeps
20 mm (`ROOT_DEFAULT_H`). The floor stays in the templates: `ROOT_MIN_H_MM` (12 mm) in
`FingerRootCAD.dims` and `PalmCAD.dims`, with the warning "finger_root: raised to 12.0 mm for the
M3 screws". `rules._couple_palm` keeps its 20 mm floor (the template defaults the validator
checks with), so a first segment under 20 mm draws the palm as before.

| Family | Proximal height from | Root height (defaults) on main | Now |
|---|---|---|---|
| `flexure` | `built_section_mm` (`distal_section`: a prism, height = width) | 20 | 16 (width 9.45: 9.45, raised to 12 by the template) |
| `fin_ray` | `built_section_mm` (base block `base_mm` high, = `section_mm`) | 25 | 25 |
| `log_spiral` | `built_section_mm` (a prism per segment, held at 6 mm) | 18 | 18 |
| `dxl_joint` | `proximal_section`: the housing, `Y_h` x `Z_h` (XL330 axial 29.8 x 38.9, measured on the housing's last 0.6 mm; the fork, distal, is 37 x 38.9) | 20 | XL330 and XC330, axial or offset: 38.9; XM430: 51.4 |
| `vertebra` | `section_mm` (`height_mm`) | 20 | 20 |
| `rolling_contact` | `section_mm` (`cam_d_mm`) | 16 | 16 |
| `jamming_string` | `section_mm` (`bead_mm`) | 8, raised to 12 | same |

Root mass (PETG, `assemble._mass`): 3.80 g at 20 mm, 3.17 g at 16, 2.53 g at 12, 6.80 g at 38.9,
8.78 g at 51.4.

## Code change

- `biogripper/grammar/effective.py`: `proximal_section_mm`, `first_segment_height_mm`,
  `ROOT_DEFAULT_H`; `finger_context` uses them.
- `biogripper/grammar/rules.py` (`_couple_palm`) and `biogripper/critics/readiness.py`
  (`_finger_static`): the depth and the route arm from `first_segment_height_mm`.
- `biogripper/compiler/cad/dxl.py`: `DxlJointCAD.proximal_section(p)` (read-out only).
- `biogripper/compiler/cad/assemble.py`: module docstring.
  `FingerRootCAD`, `PalmCAD` and every segment template are untouched.

## A dxl_joint first segment: root and palm

The root builds at 38.9 and 51.4 mm at every range corner of `finger_root` (`base_h_mm` 10 and 30,
`base_w_mm` 18 and 25, `angle_deg` -15, 0, 15): valid solids, no exception, no `check()` message.
One corner does not hold its bounding box: at `base_h_mm` 10 and `angle_deg` +-15 a root taller
than 37.32 mm (10 / tan 15 deg) loses the whole length on one edge to the cut-back, so it builds
37.32 mm tall instead of 38.9 or 51.4, silently (open point 2). The palm builds at all 64 corners
(finger count 2 and 3, spacing 20 and 62, diameter 50 and 90, yaw 0 and 30, root width 18 and 25)
with root depth 38.9 and 51.4; `PalmCAD.check` reports where the pockets leave the disc or
overlap.

The smallest palm whose `check()` is clean, root width 18 mm, searched over yaw 0 to 30 deg,
spacing in 0.25 mm and diameter in 0.5 mm steps:

| Fingers | Root depth 20 (main for any dxl_joint) | 38.9 (XL330, XC330) | 51.4 (XM430) |
|---|---|---|---|
| 2 | spacing 21, diameter 50 | spacing 40, diameter 81 | none within 90 mm |
| 3 | spacing 27.5, diameter 55 (yaw 0) | yaw 30, spacing 36.25, diameter 85 | none within 90 mm |

So a palm under dxl_joint fingers grows from 50 to 55 mm to 81 mm (two fingers) or 85 mm (three,
turned 30 deg); an XM430 first segment no longer fits any palm in the YAML range (`diameter_mm`
max 90). On main these palms passed with 20 mm pockets under a 38.9 or 51.4 mm housing, so the
compiled root was 18.9 or 31.4 mm shorter than the servo it carries. `dxl_joint` is
`pending_drawing` and not in the blind library, so no blind draw has one.

## Identity

`compile_design` on main b3f9d76 and on the branch, sha256 of every STL, over the 9
`tests/fixtures/*.json` and the 80 designs of `experiments/archive/b3-probe-designs-2026-10-19.json`
and `-21.json` (89 designs): 2,807 of 2,860 STLs identical, 53 changed in 25 designs. Changed
parts: 28 roots, 6 palms, 19 return strips (the strip's rise and yoke follow
the root pin, `links.antagonist_context`, as on 2026-10-26). No segment, tip, mount, wrist or
spool STL changes. No design_id changes.

- Every changed root sits on a first `flexure` (28 roots): 20 mm to 6.16 to 24.57 mm built
  (7 roots under 12 mm build at 12 with the warning). `tests/fixtures/corner_scraper_finger.json`
  (951f5850a4ff): both roots 20 to 16 mm. `tests/fixtures/blind_long_return_strip.json`
  (2ea185969dba): `f1_root` 20 to 7.4, built 12 with the warning, and `f1_return`. The other 7
  fixtures, including the printed first finger `first_finger_cfd08e0de7ef.json`, are
  byte-identical.
- Palm root depth changes in 6 probe designs (20 to 15.52, 16.51, 18.86, 19.42, 22.39, 24.57 mm).
- Validator: 55 of 89 valid before and after; two invalid probe designs (-19 #12 and #22) keep
  their palm overlap error with the new depth in the message.

## Blind stream (seed 1001)

`sampler.sample_blind(2000, 1001)` before and after: 0 rejected either way; 81 of 2,000 design_ids
change, the first at draw 7. All 81 differ in the hub only (`spacing_mm` in 81, `diameter_mm` in
79): first flexures wider than 20 mm (20.02 to 24.85 mm in these 81) now couple the palm to their real depth, and the draws
consume the same random numbers, so the stream does not shift. b2: 0 values and 0 bins change,
occupancy under the pinned edges 402, 399, 399, 399, 401 before and after, quantile edges 4.82,
5.94, 7.42, 9.64. This is the what-if of 2026-10-26 (81 hub draws from draw 7). The edges are not
re-pinned; `tests/search/test_descriptors.py` passes unchanged. No arm has run.

## Coupons

Not regenerated here (no coupon has been printed; the plates regenerate with the tranche after
prereg question 27). Roots of the bench designs that change: tranche 1 `flexure_e1` (20 to 6, built
12), `flexure_e2` (20 to 24.95), `flexure_e3` (20 to 11.11, built 12); tranche 2 `fx_h04`, `fx_h06`,
`fx_h08` (20 to 16); held `dxl_joint_e1` to `e3` (20 to 38.9). The archives are segment-only (the
bench root is the MJCF box, which does not read `seg_h`) and do not change.

## Tests

New: `tests/cad/test_root_height.py` (32): the first-segment height per family (flexure 16 and
9.45, dxl_joint 38.9 for XL330 axial and offset and 51.4 for XM430, fin_ray 25 and 40, log_spiral
18, vertebra 20 and 24.5, rolling_contact 16, jamming_string 8) against the old `section_mm`
reading; the height against the built part (the dxl_joint housing); the dxl_joint proximal face
29.8 x 38.9 against the fork's 37 x 38.9; the compiled root's STL bounding box for flexure,
dxl_joint, vertebra, fin_ray and a 9 mm flexure at the 12 mm floor; the floor as a `check()`
message; the palm's `root_depth_mm` from the deepest first segment and its 12 mm floor; the palm
volume losing (depth difference) x 18.6 x 1 mm per pocket; the readiness route arm; the corner
fixture's 16 mm roots. `tests/grammar/test_root_height_derive.py` (3): `_couple_palm` spaces two
dxl_joint (38.9) or 24 mm flexure roots for their depth with a clean `PalmCAD.check`; a 16 mm
flexure draws the palm as a 20 mm vertebra does.

Updated, because they pinned the 20 mm dxl_joint root: `tests/grammar/test_validate.py::
test_servo_proximal_tendon_distal_combination` (the fixture's 78 mm palm no longer holds three
roots with a 38.9 mm XL330 root; the test now asserts the palm error, then sets yaw 30, spacing 37
and diameter 86 and asserts the design valid as before); `tests/cad/test_assemble.py::
test_compiled_parts_carry_the_template_orientations` (the one-finger dxl palm printed flange up
has its 39.5 x 18.6 mm pocket ceiling down, overhang fraction 0.105 against the test's 0.1; the
hub is held to the DfM limit `MAX_OVERHANG_FRACTION` 0.25, the other parts to 0.1 as before).

`pytest tests/cad tests/grammar tests/search tests/critics tests/kit` on the branch: 1,731 passed,
1 skipped, 0 failed (15 min 36 s); the full suite was not run.

Figure: `docs/decisions/fig/2026-10-27-root-height-flexure.png`, two six-flexure fingers on a
two-finger palm (`biogripper render still`, 64 spp), main and branch: the 20 mm root stands 4 mm
proud of the 16 mm flexure on main and is flush on the branch. No dxl_joint figure: the still
poses parts by MJCF body and leaves the dxl_joint housing and fork loose on the plate, so a render
would not show the root against the housing (open point 4).

## What remains

1. Palms under dxl_joint fingers: an XM430 first segment fits no palm in range, and three XL330
   roots need an 85 mm palm turned 30 deg. Whether the palm range grows, the dxl_joint root gets
   its own narrower mount, or `dxl_joint` stays off the first position for XM430 is a grammar
   decision for the Task 26 servo inventory, not taken here.
2. `FingerRootCAD` at `base_h_mm` 10, `angle_deg` +-15 and a height over 37.32 mm builds shorter
   than its height with no `check()` message (only a dxl_joint first segment reaches it). A
   template change (a check message or a bound on the cut-back) with its own entry.
3. The MJCF root box (`build_mjcf`, `base_w` x `base_w` x `base_h`) does not read `seg_h`; the
   bench and the sim root are unchanged. Aligning it changes the MJCF of every finger and is a
   sim-engineer change.
4. The render paths: `biogripper render still` does not pose `dxl_joint` parts, and
   `scripts/assembled_render.py` stands the finger on a bench plate, not a palm.
5. Hardware: the first printed finger (`first_finger_cfd08e0de7ef`, vertebrae) is unchanged, so
   the first-finger guide and the `hardware/` assembly notes stay as they are. The coupon plates
   above regenerate with the tranche after prereg question 27.
