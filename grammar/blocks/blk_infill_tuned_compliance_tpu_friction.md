---
id: blk_infill_tuned_compliance_tpu_friction
name: Infill-tuned compliance TPU friction face
organism: none - printed TPU pad face whose grip is set by internal infill stiffness
  (ball-on-disc and friction-belt specimens)
structure: One elastomer contact face whose interior fraction is chosen at slicing
  time - gyroid at 10, 50 or 100% - so outline, surface finish and filament stay fixed
  while only substrate stiffness changes. Hard, mid and soft fills occupy the same
  envelope and can be swapped per task.
function: Sets how far the face sinks into the counterface under load, trading grip
  against viscous loss and wear resistance, with no change to the printed texture.
mechanism: 'Friction tracks real contact area: at mid stiffness the skin indents locally
  and enlarges that area, peaking the coefficient, while a very soft lattice spends
  the load on viscoelastic damping and a solid face cannot conform. Measured dry mean
  coefficients were 0.465 at 100% infill (86.3 Shore A), 1.002 at 50% (75.9 Shore
  A) and 0.504 at 10% (44.3 Shore A), i.e. non-monotonic with its maximum at the intermediate
  density.'
bio_scale_mm:
- 4.0
- 120.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence:
- gyroid-infill TPU 82A ball-on-disc specimens at 10, 50 and 100% infill, Brăileanu
  2025
- cube specimens and printed belt friction faces, TPU 60A and TPU 95A filament on
  an Artillery Sidewinder X4 Plus (FDM) at 70% and 100% infill, Stoica 2025
- pin-on-disc pins, pure PLA, pure TPU and bronze-filled PLA produced by FDM, Lasch
  2025
- pin-on-disc specimens, FFF TPU + glass fibre, PLA, PETG and ABS (0.4 mm nozzle,
  0.2 mm layer, flat build, 2 perimeters, 100% rectilinear infill), Krupa 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: infill_pct
  min: 10
  max: 100
  unit: '%'
  note: 10/50/100% gyroid (Brăileanu 2025), 70/100% (Stoica 2025), 100% rectilinear
    (Krupa 2026); friction peaks at the 50% step
- name: face_durometer_shore_A
  min: 44.3
  max: 86.3
  unit: Shore A
  note: measured 44.3 +/- 1.94, 75.9 +/- 1.80, 86.3 +/- 1.92 for the 10/50/100% gyroid
    TPU 82A; Stoica's TPU 60A filament measured 63.0 Shore A, tensile 26 MPa, 950%
    elongation, tear 40 N/mm
- name: mean_cof
  min: 0.465
  max: 1.002
  unit: '-'
  note: dry ball-on-disc; 50% infill highest with mu_max 1.057, 100% infill lowest
- name: normal_load_N
  min: 5
  max: 5
  unit: N
  note: Brăileanu 2025 constant load against a 100Cr6 ball
- name: hertz_contact_pressure_MPa
  min: 231
  max: 231
  unit: MPa
  note: initial theoretical peak pressure at that 5 N load - far above any gripper
    contact pressure, so the peak-density location will shift for our loads
- name: sliding_distance_m
  min: 300
  max: 300
  unit: m
  note: Brăileanu 2025; no quantifiable mass loss at any infill density
- name: wear_rate_x1e-5_mm3_per_Nm
  min: 0.8
  max: 167
  unit: 1e-5 mm^3/(N m)
  note: 'Lasch 2025: bronze-filled PLA 0.9 and the 75/25 bronze/PLA blend 0.8 lowest,
    pure PLA 16.7e-4 = 167 highest; pure PLA also had the lowest CoF, mu about 0.24,
    rising to 0.28 for the blend'
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: 0.2 mm on a 0.4 mm nozzle, flat 0-degree build, used across all four sources
references:
- doi: 10.3390/futuretransp5040184
  arxiv: null
  title: Tribological Assessment of FFF-Printed TPU Under Dry Sliding Conditions for
    Sustainable Mobility Components
  year: 2025
  resolved: true
- doi: 10.3390/coatings15010084
  arxiv: null
  title: Experimental Research on the Tribological Behavior of Plastic Materials with
    Friction Properties, with Applications to Manipulators in the Pharmaceutical Industry
  year: 2025
  resolved: true
- doi: 10.1002/pc.70591
  arxiv: null
  title: 'Exploring the Tribological Properties of 3D Printed Polymer Composites:
    An Experimental Study'
  year: 2025
  resolved: true
- doi: 10.3390/ma19173593
  arxiv: null
  title: Tribological and Mechanical Performance of 3D-Printed Polymers for Water-Lubricated
    Sliding Bearings
  year: 2026
  resolved: true
tags:
- grasp
- adhere
- conform
- stiffen
confidence: 0.8
status: merged
restricted: false
notes: 'Overlaps pad_plain (blk_infill_graded_tpu_friction_face, blk_solid_skin_over_sparse_infill_grip_face,
  blk_foamed_tpu_infill_independent_friction), pad_tread (blk_honeycomb_pad_face_true_contact_friction)
  and pad_core (spring-array and lamella TPU pads): the mechanism is restated, and
  what this card adds is quantitative tuning data - the mu-versus-durometer curve
  with its maximum at intermediate infill, the Shore A of each step, and the wear
  half of the trade. Two practical readings: grip is not monotonic in stiffness, so
  a template should sweep infill rather than default to solid; and softest is not
  weakest, since TPU + glass fibre wore least despite the lowest hardness and modulus
  (Krupa 2026), while PLA shed flake-like abrasive debris and ABS held the most stable
  coefficient. Stoica 2025 abstract states TPU 60A gave the highest CoF at 100% infill
  with substantial wear and TPU 95A a lower CoF with exceptional wear resistance;
  its numeric CoF table was beyond the 20,000-character text file, so no value is
  quoted. Stoica duty data worth carrying into a pad-life estimate: belt face 120
  x 70 mm, 1.08 m/s, 1.3M revolutions between replacements (4 months, 2.6M cartons).
  bio_scale_mm 4-120 mm spans the 4 mm printed cube pin to the full belt friction
  face as reported. Doubt: all four sources test specimens or belts, never a gripper
  jaw, so the peak at 50% infill is a trend to re-measure at our 15-50 N grip loads.'
provenance:
  query: printed TPU surface friction
  seed: rg031b
  source: s2
  worker: rg031b
  batch: 4
---

# Infill-tuned compliance TPU friction face

Organism: none - printed TPU pad face whose grip is set by internal infill stiffness (ball-on-disc and friction-belt specimens).

Structure. One elastomer contact face whose interior fraction is chosen at slicing time - gyroid at 10, 50 or 100% - so outline, surface finish and filament stay fixed while only substrate stiffness changes. Hard, mid and soft fills occupy the same envelope and can be swapped per task.

Function. Sets how far the face sinks into the counterface under load, trading grip against viscous loss and wear resistance, with no change to the printed texture.

Mechanism. Friction tracks real contact area: at mid stiffness the skin indents locally and enlarges that area, peaking the coefficient, while a very soft lattice spends the load on viscoelastic damping and a solid face cannot conform. Measured dry mean coefficients were 0.465 at 100% infill (86.3 Shore A), 1.002 at 50% (75.9 Shore A) and 0.504 at 10% (44.3 Shore A), i.e. non-monotonic with its maximum at the intermediate density.

Scale: organism 4 to 120 mm; proposed brick 15 to 45 mm.

FDM evidence:
- gyroid-infill TPU 82A ball-on-disc specimens at 10, 50 and 100% infill, Brăileanu 2025
- cube specimens and printed belt friction faces, TPU 60A and TPU 95A filament on an Artillery Sidewinder X4 Plus (FDM) at 70% and 100% infill, Stoica 2025
- pin-on-disc pins, pure PLA, pure TPU and bronze-filled PLA produced by FDM, Lasch 2025
- pin-on-disc specimens, FFF TPU + glass fibre, PLA, PETG and ABS (0.4 mm nozzle, 0.2 mm layer, flat build, 2 perimeters, 100% rectilinear infill), Krupa 2026

References:
- Tribological Assessment of FFF-Printed TPU Under Dry Sliding Conditions for Sustainable Mobility Components (2025), doi:10.3390/futuretransp5040184
- Experimental Research on the Tribological Behavior of Plastic Materials with Friction Properties, with Applications to Manipulators in the Pharmaceutical Industry (2025), doi:10.3390/coatings15010084
- Exploring the Tribological Properties of 3D Printed Polymer Composites: An Experimental Study (2025), doi:10.1002/pc.70591
- Tribological and Mechanical Performance of 3D-Printed Polymers for Water-Lubricated Sliding Bearings (2026), doi:10.3390/ma19173593

Notes. Overlaps pad_plain (blk_infill_graded_tpu_friction_face, blk_solid_skin_over_sparse_infill_grip_face, blk_foamed_tpu_infill_independent_friction), pad_tread (blk_honeycomb_pad_face_true_contact_friction) and pad_core (spring-array and lamella TPU pads): the mechanism is restated, and what this card adds is quantitative tuning data - the mu-versus-durometer curve with its maximum at intermediate infill, the Shore A of each step, and the wear half of the trade. Two practical readings: grip is not monotonic in stiffness, so a template should sweep infill rather than default to solid; and softest is not weakest, since TPU + glass fibre wore least despite the lowest hardness and modulus (Krupa 2026), while PLA shed flake-like abrasive debris and ABS held the most stable coefficient. Stoica 2025 abstract states TPU 60A gave the highest CoF at 100% infill with substantial wear and TPU 95A a lower CoF with exceptional wear resistance; its numeric CoF table was beyond the 20,000-character text file, so no value is quoted. Stoica duty data worth carrying into a pad-life estimate: belt face 120 x 70 mm, 1.08 m/s, 1.3M revolutions between replacements (4 months, 2.6M cartons). bio_scale_mm 4-120 mm spans the 4 mm printed cube pin to the full belt friction face as reported. Doubt: all four sources test specimens or belts, never a gripper jaw, so the peak at 50% infill is a trend to re-measure at our 15-50 N grip loads.
