# 2026-10-14: Tilt-stiffness laws for the passive wrists, and a geometry-dependent waterbomb plateau

Decided by the sim-engineer (Opus) in the follow-up to
`docs/decisions/2026-10-14-batch1-brick-benches.md` (open point 1: the 500 N mm/rad
placeholder made every passive wrist alike, coverage 0.031 and 0.016 at 200 evaluations).
Conventions: `docs/decisions/2026-10-14-brick-benches.md` (a law per family, one scalar factor
that Task 18 fits). Templates and geometry: `docs/decisions/2026-10-14-passive-wrist-templates.md`.
Open to change by Francis. No code went through Qwen; CPU MuJoCo only.

Code: `biogripper/compiler/mjcf/calibration.py` (`cross_pivot_stiffness_nmm`, `waterbomb_ring`,
`CalibParams.passive_wrist_stiffness`, `CalibParams.waterbomb_plateau_n`, `wrist_axial_law(family, p)`),
`biogripper/compiler/mjcf/build_mjcf.py` (`passive_wrist`, `axial_plateau`). Parameters:
`hardware/calibration/params.yaml` (`joint_stiffness_law.wrist_cross_flexure`,
`joint_stiffness_law.wrist_waterbomb`, `wrist_axial_force.wrist_waterbomb.plateau_law`), all
`source: default`. Coupons: `hardware/calibration/coupons.yaml` (predictions and fit targets
updated). Tests: `tests/mjcf/test_calibration.py`, `tests/mjcf/test_build_mjcf.py`.

## 1. `wrist_cross_flexure`: one cross-axis flexural pivot per hinge

k = factor x 1 / (C22 - C12^2 / C11) N mm/rad, with E the modulus of `material` (params.yaml
`materials`: PETG 2000, PLA 3500, TPU 95A 26 MPa) and, over a half-blade of length l =
`blade_len_mm` / 2 with x measured from the crossing,

- t(x) = `blade_t_mm` (`taper` + (1 - `taper`) x / l) (the template's linear taper, root to crossing),
- EI(x) = E `blade_w_mm` t(x)^3 / 12,
- C11 = int x^2 / EI dx, C12 = int x / EI dx, C22 = int 1 / EI dx (48-point Gauss-Legendre).

At `taper` 1 this is 8 E I / L with I = w t^3 / 12 and L = `blade_len_mm`.

Derivation and why it is not the 2 E I / L of coupons.yaml. The template prints the two blades
as one X, joined at the crossing (`WristCrossFlexureCAD._blades` fuses both prisms, 90 deg).
Assumptions: Euler-Bernoulli blades, small rotation, blades inextensible, no axial load. Then
the crossing cannot move (each blade's lower half fixes its component along that blade) and the
hub foot turns about the crossing. The crossing turns by half the pivot angle (symmetry), so
each of the four half-blades is clamped at its root and turned by theta / 2 at the crossing
with no transverse motion; its end stiffness is 1 / (C22 - C12^2 / C11) (4 E I / l when
uniform) and the four together give the pivot that same value. For separate blades crossing at
their midpoints (the classical crossed-strip pivot) the same analysis gives E I / L per blade,
2 E I / L for the pivot: the small-rotation result of Wittrick (1948, "The theory of
symmetrical crossed flexure hinges", Aeronautical Quarterly 1) and Haringx (1949, "The
cross-spring pivot as a constructional element", Applied Scientific Research A1). The "cross-axis
correction" for our part is therefore the joined crossing, a factor 4 at taper 1. The joined
crossing is what the flexure literature calls a cartwheel hinge (Cosandier, Henein, Richard and
Rubbert 2017, The Art of Flexure Mechanism Design, EPFL Press); I derived the formula here and
did not check it against that book's table in this dispatch. Jensen and Howell (2002, "The
modeling of cross-axis flexural pivots", Mechanism and Machine Theory 37(5)) give a
pseudo-rigid-body model of the same family for large rotation; this law does not use it.

`axes: 2`: the two blade sets are identical and act on different axes (w_j0 about y, w_j1
about x), so each hinge gets its own pivot's k (the same number). The MJCF keeps both hinges
in one body at the mount side; the axial offset between the pivots (G + 6 mm) is not modelled.

| Case (PETG unless named) | k, N mm/rad |
|---|---|
| defaults (t 1.2, w 8, L 20, taper 1) | 921.6 (was the 500 placeholder; 2 E I / L gave 230.4) |
| coupon cf1_t08 (t 0.8) | 273.1 |
| coupon cf1_t20 (t 2.0) | 4266.7 |
| t 2.0, taper 0.4 | 561.8 |
| defaults in PLA / TPU 95A | 1612.8 / 12.0 |
| stiffest corner (PLA, t 2.5, w 15, L 10) | 54687.5 |
| softest corner (TPU, t 0.8, w 4, L 40) | 0.89 |

## 2. `wrist_waterbomb`: plate-and-hinge ring

Panel geometry as `WristWaterbombCAD.geometry` (a test keeps them equal): slant height
h_s = H / sqrt(1 - (tan tau / tan(pi / n))^2), upper side b_u = b - 2 h_s tan tau, mid width
b_m = (b + b_u) / 2, mid-height apothem r_m = (b + b_u) / (4 tan(pi / n)); n `panels`, H
`height_mm`, b `base_mm`, tau `taper_deg`, d `protrusion_mm`, c `crease_mm`, f `facet_mm`,
E of `material` (TPU 95A).

- Creases: hinges of thickness c over the template's 1.2 mm crease band (`CREASE_BAND_MM`),
  E c^3 / (12 x 1.2) N mm/rad per mm of crease. Each panel compresses like its midline chevron
  (vertex C pushed d inward at mid-height): a slant compression dq turns the bottom and top edge
  creases (lengths b, b_u) by dq / (2 d) and the horizontal crease through C (length b_m) by
  dq / d, so k_c = (E c^3 / 14.4) ((b + b_u) / (4 d^2) + b_m / d^2) N/mm.
- Facets: plates of thickness f and width b_m; with free creases the axial force F bends each
  chevron arm (length h_s / 2) under F d y / (h_s / 2), so k_f = 3 E (b_m f^3 / 12) / (2 d^2 (h_s / 2)).
- Panel: creases and facets in series, k_p = 1 / (1 / k_c + 1 / k_f).
- Ring: axial n k_p N/mm; tilt about any transverse axis k = factor x n k_p r_m^2 / 2 N mm/rad
  (each panel's midline at r_m cos phi from the axis, sum of cos^2 = n / 2 for n >= 3). Both
  hinges get this k.

Assumptions: rigid-facet chevron kinematics at the midline over the full panel width, so the
ring-corner vertices move with the fold (the softest reading; with the corners held on the
frustum the linear stiffness would be far higher and the onset would be a buckling event);
slant and axial compression taken equal (the frustum leans 4 deg at the defaults); creases and
facets in series; no corner-crease or diagonal-crease energy; no axial preload; linear (the
law gives the tilt spring about the rest pose, not the post-buckled plateau).

At the defaults (n 4, H 32.5, b 40, tau 4, d 3, c 0.54, f 1.5): b_u 35.44 mm, r_m 18.86 mm, k_c
1.787 N/mm, k_f 2.822 N/mm, k_p 1.094 N/mm, ring axial 4.38 N/mm, tilt 778.6 N mm/rad (was the
500 placeholder). Check against the source: its 20 N module reaches the plateau at strain 0.1 of
32.5 mm, an onset slope of 6.15 N/mm; the law's 4.38 N/mm is 29 % below it.

| Case | Tilt k, N mm/rad | Plateau, N |
|---|---|---|
| defaults (wb_default) | 778.6 | 20.0 |
| wb_d225_t3 (d 2.25, taper 3) | 1448.8 | 15.2 |
| wb_crease043 (c 0.43) | 486.5 | 12.5 |
| wb_p3 (3 panels) | 194.8 | 15.0 |
| d 4.5 | 346.0 | 30.0 |
| c 1.1, f 2.0 | 3298.9 | 84.7 |

## 3. Waterbomb axial plateau from the geometry

F_p = `plateau_n` x S(p at d_ref) / S(reference) x (d / d_ref)^a, with S = n k_p (the ring's
plate-and-hinge axial stiffness above), the reference module the source's 20 N module (the YAML
defaults, `plateau_law.reference`, d_ref 3.0 mm) and a = `plateau_law.protrusion_exponent` =
ln(20 / 15) / ln(3.0 / 2.25) = 1.0 from the source's two TPU modules (Ni 2025, arXiv
2503.01481). So crease, facet, panels, base, height and taper act through the crease and facet
mechanics at a fixed protrusion, and the protrusion through the measured pair. The onset, end
and stop strains, the densification ratio and the damping stay the params.yaml constants; the
slide's onset slope stays F_p / (onset strain x H). The law reproduces 20.0 N and 15.2 N for
the two source modules (the taper difference 4 vs 3 deg adds 1.5 %).

Caveats, numbers only:
- The card (`grammar/blocks/blk_constant_force_tapered_waterbomb_panel.md`) says a larger
  protrusion and a larger taper lower the force, yet pairs 15 N with (2.25 mm, 3 deg) and 20 N
  with (3.0 mm, 4 deg), the larger protrusion and taper giving the larger force. One of the two
  statements is wrong. The law follows the measured pair (a = +1); the held-out coupon
  wb_d225_t3 tests it. Someone with the paper should check the pairing.
- The linear tilt law falls with d (k_c and k_f go as 1 / d^2); the plateau rises with d.
- The source varied only d and taper in TPU (c 0.54, f 1.5 held). Over the 128 corners of
  the parameter box (including those the template's `check` rejects) the law gives 2.5 to
  178 N plateau and 9.1 to 18,289 N mm/rad tilt; the 200-evaluation elites span 13.5 to
  46 N, above the source's 20 N at thick creases (c / f 0.6 to 0.65).
- The plateau is a metric of the bench (`axial_plateau_n`), not a descriptor: the wrist
  archive's d1 and d2 (lateral compliance, bend under the D5 load) do not see it, so it cannot
  separate waterbombs in the archive unless the wrist descriptors change (a D5 change for the
  orchestrator and Francis before `prereg-v1`).

## 4. Fallback

`CalibParams.passive_wrist_stiffness(family, p)`: the law in `joint_stiffness_law.<family>`,
else a `joint_stiffness_nmm_per_rad.<family>` table entry, else `PASSIVE_WRIST_K_NMM` (500 N
mm/rad, now in calibration.py) with a `UserWarning`. Both batch-1 passive wrists take the law.

## 5. What the coupons fit

- `wrist_cross_flexure` moment_angle: `joint_stiffness_law.wrist_cross_flexure.factor`, one
  scalar over cf1_t08 and cf1_t20, cf1_t12 held out (prediction 922 N mm/rad); cf2_default
  checks that the two hinges carry the same k and the coupling. A factor near 0.25 would mean
  the joined crossing does not act as a clamp (separate-strip behaviour); print voids and
  orientation (Domerg 2024) lower it as well.
- `wrist_waterbomb` force_compression: `plateau_n`, `onset_strain`, `end_strain` and
  `plateau_law.protrusion_exponent` over wb_default, wb_crease043 and wb_p3, wb_d225_t3 held
  out; the tilt run with the 100 mm lever fits `joint_stiffness_law.wrist_waterbomb.factor`.
- Acceptance as for every coupon: held-out error under 20 %, reported as fitted value, RMSE in
  N, held-out error in %.

## 6. 200-evaluation runs (seed 6001, scratch folder, not committed)

Same seed, same bench (`experiments/bricks/bench.yaml` version 3), same invalid counts (the
constraints did not change).

| Brick | Placeholder: elites, coverage, QD score, best | Laws: elites, coverage, QD score, best |
|---|---|---|
| wrist_cross_flexure | 2, 0.031, 0.84, 0.479 | 11, 0.172, 6.63, 0.950 |
| wrist_waterbomb | 1, 0.016, 0.33, 0.334 | 6, 0.094, 3.42, 0.879 |

- Cross flexure: d1 3.1 to 468 mm/N over 6 bins; d2 6 to 43 deg over 2 bins. Elites with
  margin 1 (they hold the D5 load off their stops) are single-axis PLA or PETG pivots with t
  1.5 to 2.5 mm; TPU blades sit at d1 200 to 470 mm/N with margin 0.01 to 0.03.
- Waterbomb: d1 6.1 to 362 mm/N over 5 bins; d2 9 to 30 deg (the 30 deg stop is fixed). The
  three elites with margin 0.88 to 1 have c 0.99 to 1.07 mm and d 2.2 to 2.6 mm.
- Defaults: cross flexure d1 32.2 mm/N (was 59.4), d2 30.0 deg, margin 0.344 (was 0.187),
  fitness 0.454 (was 0.344); waterbomb d1 31.5 mm/N (was 49.0), d2 30.0 deg, margin 0.321 (was
  0.206), fitness 0.406 (was 0.325). Both defaults still rest on their stops under the D5 load
  (0.48 and 0.41 N m available against 1.40 and 1.27 N m needed).

The committed 2,000-evaluation archives in `experiments/bricks/` do not include the passive
wrists; their full runs wait for the orchestrator (and, for the waterbomb, for the coupon's
plateau, coupons.yaml).
