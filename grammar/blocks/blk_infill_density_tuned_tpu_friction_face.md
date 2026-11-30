---
id: blk_infill_density_tuned_tpu_friction_face
name: Infill-density tuned TPU friction face
organism: none (FFF-printed sliding contact facing / fingertip pad whose grip is set
  by the infill architecture under a solid skin)
structure: A printed contact pad that is a thin solid skin over a lattice (gyroid,
  or cubic/honeycomb sinusoidal-strut lattices) whose relative density the slicer
  sets, so one TPU part can be printed nearly hollow, mid-density or fully dense.
  The friction face is the shell plus the cells just below it, which decide how far
  the surface can indent under load.
function: For the machine element studied it carries a dry sliding contact while shedding
  mass; for a gripper it is a way to dial grip and compliance per brick without changing
  filament. Measured friction peaked at intermediate density, so the pad is tuned
  where stiffness and conformability balance.
mechanism: The stiffness of the substrate beneath the contact sets the real area of
  contact. A very compliant 10% lattice dissipates by viscoelastic damping and stays
  smooth, a fully dense body resists indentation, and the intermediate 50% case lets
  the surface locally indent, raising the shear force to a peak mean coefficient of
  1.002. Because the effect is geometric, the same spool yields a low-grip (dense)
  or high-grip (mid-density) facing, and none of the infill settings lost quantifiable
  mass over 300 m of sliding.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- TPU 82A ball-on-disc specimens with gyroid infill at 10/50/100% density, fused filament
  fabrication (FFF), Brăileanu 2025
- Face-centred-cubic and honeycomb lattice specimens in TPU, additively manufactured
  by fused deposition (FDM), Zhang 2022
- Elastic polymer (PDMS-like) and TPU showcase samples printed by FDM (filament grade
  not named), Nježić 2024
other_print_evidence:
- Elastic polymer samples also made by SLA, Nježić 2024
- PLA, tough PLA, stainless-steel-powder-filled PLA (approx. 80% powder as printed
  in the abstract), PETG and carbon-fibre-filled PETG specimens, process stated only
  as 3D printing, Stoimenov 2024
- TPU and HIPS specimens measured for sliding friction, rolling friction and restitution,
  process stated only as 3D printed, Kotseva 2024
actuation:
- passive
- host_jaw
parameters:
- name: infill_density
  min: 10
  max: 100
  unit: '%'
  note: gyroid, TPU 82A; mean friction coefficient is non-monotonic with density and
    peaks at 50% (Brăileanu 2025)
- name: shore_hardness
  min: 44.3
  max: 86.3
  unit: Shore A
  note: 10% infill 44.3 +/- 1.94, 50% 75.9 +/- 1.80, 100% 86.3 +/- 1.92 (Brăileanu
    2025)
- name: friction_coefficient_mean
  min: 0.465
  max: 1.002
  unit: '-'
  note: 'dry ball-on-disc: 100% infill 0.465, 50% 1.002 (peak), 10% 0.504; mu_max
    1.057 (Brăileanu 2025)'
- name: normal_load
  min: 5
  max: 5
  unit: N
  note: 100Cr6 spherical counter-body, initial theoretical Hertz peak pressure 231
    MPa, 300 m sliding distance (Brăileanu 2025)
- name: static_kinetic_cof_jump
  min: null
  max: null
  unit: '-'
  note: stick-slip jump (static minus kinetic COF) reported against normal load for
    PLA/tough PLA/SteelFill vs PETG/CarbonFil on steel, dry and with SAE 15W40 oil;
    numeric values are not in the abstract read here (Stoimenov 2024)
- name: low_shear_tangential_stress
  min: 0.208
  max: 0.216
  unit: N/m^2
  note: model value for a printed soft elastic polymer at printing velocities 0.9-1.2
    mm/s, coefficient of friction 0.09-0.16 (Nježić 2024)
- name: lattice_strut_curvature
  min: 0.25
  max: 0.25
  unit: '-'
  note: sinusoidal struts of curvature 0.25 in 45 deg/135 deg arrangement raised specific
    energy absorption 64% and 190% over basic face-centred cubic TPU; honeycomb variants
    +354/603/548%; strut-distance gradient +107% (Zhang 2022)
- name: lattice_height
  min: null
  max: null
  unit: mm
  note: reducing lattice height resists buckling destabilisation; absolute heights
    not in the abstract read (Zhang 2022)
references:
- doi: 10.3390/futuretransp5040184
  arxiv: null
  title: Tribological Assessment of FFF-Printed TPU Under Dry Sliding Conditions for
    Sustainable Mobility Components
  year: 2025
  resolved: true
- doi: 10.1590/1980-5373-mr-2022-0060
  arxiv: null
  title: Compression Behavior of 3D Printed Polymer TPU Cubic Lattice Structure
  year: 2022
  resolved: true
- doi: 10.24874/ti.1546.08.23.10
  arxiv: null
  title: Static and Kinetic Friction of 3D Printed Polymers and Composites
  year: 2024
  resolved: true
- doi: 10.1109/icarcv63323.2024.10821655
  arxiv: null
  title: Tribological Processes in TPU and HIPS 3D Printing Materials
  year: 2024
  resolved: true
- doi: 10.3233/thc-240209
  arxiv: null
  title: Analytical model of friction at low shear rates for soft materials in 3D
    printing
  year: 2024
  resolved: true
tags:
- grasp
- conform
- adhere
- wipe
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: this restates the friction lever of pad_plain (blk_infill_graded_tpu_friction_face,
  blk_solid_skin_over_sparse_infill_grip_face, blk_foamed_tpu_infill_independent_friction)
  and of pad_tread (blk_honeycomb_pad_face_true_contact_friction). What is new is
  quantitative: TPU 82A mu = 0.465 (100%), 1.002 (50%), 0.504 (10%) at 5 N / 231 MPa
  Hertz / 300 m, with hardness 44.3/75.9/86.3 Shore A, and the non-monotonic peak
  - a template should not simply maximise density on a friction face, and no quantifiable
  mass loss occurred at any density. Stick-slip (Stoimenov 2024) is included as a
  caution: the static-to-kinetic drop is what makes a pad hold then release, and it
  changes with normal load and with oil, so a wiping brick that meets lubricated surfaces
  needs its own mu measured, not borrowed from TPU-on-steel. SCALES: bio_scale_mm
  is a placeholder - no organism exists and none of these sources states the specimen
  footprint; print_scale_mm 10-40 mm follows the existing pad_plain/pad_tread footprint
  (8-30 and 10-40 mm) rather than the papers. Cross-check not citable here: Martoredjo
  2019 (TU Delft thesis, resolver uuid 771662cd-7146-437d-8094-3d172e11b905, no DOI
  or arXiv id in the hit) printed FDM TPU 95A pillars and lines on a flat rigid surface
  with thickness d, tip thickness D, wavelength and curvature, and found static COF
  rising with d, rising with wavelength only up to the point where feature density
  falls off, higher for counter-directed curvature (wave and circular patterns) and
  falling with increasing normal load; its best fingertip pattern moved about 70%
  more blocks in the Box and Blocks Test than the original rigid 3D-printed fingertip.
  Doubt: the peak mu 1.002 is TPU 82A on 100Cr6 in a ball-on-disc, not on a cleaning
  soiled surface or on a curved workpiece, so treat it as an upper bound to be re-measured
  on the brick.'
provenance:
  query: TPU friction coefficient 3D printed
  seed: rg031a
  source: openalex
  worker: rg031a
  batch: 4
---

# Infill-density tuned TPU friction face

Organism: none (FFF-printed sliding contact facing / fingertip pad whose grip is set by the infill architecture under a solid skin).

Structure. A printed contact pad that is a thin solid skin over a lattice (gyroid, or cubic/honeycomb sinusoidal-strut lattices) whose relative density the slicer sets, so one TPU part can be printed nearly hollow, mid-density or fully dense. The friction face is the shell plus the cells just below it, which decide how far the surface can indent under load.

Function. For the machine element studied it carries a dry sliding contact while shedding mass; for a gripper it is a way to dial grip and compliance per brick without changing filament. Measured friction peaked at intermediate density, so the pad is tuned where stiffness and conformability balance.

Mechanism. The stiffness of the substrate beneath the contact sets the real area of contact. A very compliant 10% lattice dissipates by viscoelastic damping and stays smooth, a fully dense body resists indentation, and the intermediate 50% case lets the surface locally indent, raising the shear force to a peak mean coefficient of 1.002. Because the effect is geometric, the same spool yields a low-grip (dense) or high-grip (mid-density) facing, and none of the infill settings lost quantifiable mass over 300 m of sliding.

Scale: organism 5 to 40 mm; proposed brick 10 to 40 mm.

FDM evidence:
- TPU 82A ball-on-disc specimens with gyroid infill at 10/50/100% density, fused filament fabrication (FFF), Brăileanu 2025
- Face-centred-cubic and honeycomb lattice specimens in TPU, additively manufactured by fused deposition (FDM), Zhang 2022
- Elastic polymer (PDMS-like) and TPU showcase samples printed by FDM (filament grade not named), Nježić 2024

Other print evidence (not FDM):
- Elastic polymer samples also made by SLA, Nježić 2024
- PLA, tough PLA, stainless-steel-powder-filled PLA (approx. 80% powder as printed in the abstract), PETG and carbon-fibre-filled PETG specimens, process stated only as 3D printing, Stoimenov 2024
- TPU and HIPS specimens measured for sliding friction, rolling friction and restitution, process stated only as 3D printed, Kotseva 2024

References:
- Tribological Assessment of FFF-Printed TPU Under Dry Sliding Conditions for Sustainable Mobility Components (2025), doi:10.3390/futuretransp5040184
- Compression Behavior of 3D Printed Polymer TPU Cubic Lattice Structure (2022), doi:10.1590/1980-5373-mr-2022-0060
- Static and Kinetic Friction of 3D Printed Polymers and Composites (2024), doi:10.24874/ti.1546.08.23.10
- Tribological Processes in TPU and HIPS 3D Printing Materials (2024), doi:10.1109/icarcv63323.2024.10821655
- Analytical model of friction at low shear rates for soft materials in 3D printing (2024), doi:10.3233/thc-240209

Notes. OVERLAP: this restates the friction lever of pad_plain (blk_infill_graded_tpu_friction_face, blk_solid_skin_over_sparse_infill_grip_face, blk_foamed_tpu_infill_independent_friction) and of pad_tread (blk_honeycomb_pad_face_true_contact_friction). What is new is quantitative: TPU 82A mu = 0.465 (100%), 1.002 (50%), 0.504 (10%) at 5 N / 231 MPa Hertz / 300 m, with hardness 44.3/75.9/86.3 Shore A, and the non-monotonic peak - a template should not simply maximise density on a friction face, and no quantifiable mass loss occurred at any density. Stick-slip (Stoimenov 2024) is included as a caution: the static-to-kinetic drop is what makes a pad hold then release, and it changes with normal load and with oil, so a wiping brick that meets lubricated surfaces needs its own mu measured, not borrowed from TPU-on-steel. SCALES: bio_scale_mm is a placeholder - no organism exists and none of these sources states the specimen footprint; print_scale_mm 10-40 mm follows the existing pad_plain/pad_tread footprint (8-30 and 10-40 mm) rather than the papers. Cross-check not citable here: Martoredjo 2019 (TU Delft thesis, resolver uuid 771662cd-7146-437d-8094-3d172e11b905, no DOI or arXiv id in the hit) printed FDM TPU 95A pillars and lines on a flat rigid surface with thickness d, tip thickness D, wavelength and curvature, and found static COF rising with d, rising with wavelength only up to the point where feature density falls off, higher for counter-directed curvature (wave and circular patterns) and falling with increasing normal load; its best fingertip pattern moved about 70% more blocks in the Box and Blocks Test than the original rigid 3D-printed fingertip. Doubt: the peak mu 1.002 is TPU 82A on 100Cr6 in a ball-on-disc, not on a cleaning soiled surface or on a curved workpiece, so treat it as an upper bound to be re-measured on the brick.
