---
id: blk_pressure_stiffened_printed_tpu_brush
name: Pressure-stiffened printed TPU brush spine
organism: None reported (FDM-printed TPU 95A soft pneumatic bending actuator with
  an internal chamber)
structure: An actuator printed entirely from 95A TPU by fused filament deposition,
  with a pneumatic chamber inside the beam so that inflation bends it; contact force
  was measured at three points along its length under three bending conditions. For
  a brush brick the same printed chamber sits behind the bristle bed instead of a
  solid backing.
function: Input pressure from 0 to 58 psi sets both the bend and the contact force,
  and the source states that stiffness follows from the increase in total contacting
  force at different bending deformations, so one part can be compliant on the out-stroke
  and firm on the scrub stroke. That is the pressure-driven normal load a wiping or
  scraping stroke needs, without a tendon path or a second material.
mechanism: 'Inflating the internal chamber loads thin printed walls asymmetrically,
  curving the beam, and the same internal pressure hardens the structure against the
  surface it presses, which is stiffness switching rather than extra deflection. The
  build note is blunt: several print setups were run by trial and error to stop air
  leaking, so pore-tight layer closure is the binding manufacturing constraint on
  a FDM version. In a brush, pressure pushes the bristle bed into the surface and
  the bristle geometry itself stays passive.'
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Soft pneumatic bending actuator with internal chamber, TPU 95A, entirely FDM printed,
  with multiple print-setup trials to prevent air leakage, Wichiramala 2023
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: input pressure
  min: 0.0
  max: 58.0
  unit: psi
  note: about 0-4.0 bar; the whole stiffness-switching range in the source
- name: material hardness
  min: 95.0
  max: 95.0
  unit: Shore A
  note: TPU 95A as printed
- name: contact points sampled along the beam
  min: 3.0
  max: 3.0
  unit: count
  note: force mapped at three longitudinal positions under three bending conditions
- name: bending conditions tested
  min: 3.0
  max: 3.0
  unit: count
  note: vertical and horizontal contact force measured for each
- name: chamber wall thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract; it is the air-tightness and the burst-strength parameter
    at once, so it must be read out of the paper
- name: layer height and shell count
  min: null
  max: null
  unit: mm
  note: not in the abstract; the leak-prevention result lives here
- name: bristle-bed deflection at working pressure
  min: null
  max: null
  unit: mm
  note: my proposed template variable, not a source measurement
references:
- doi: 10.1109/tencon58879.2023.10322351
  arxiv: null
  title: 'Soft Pneumatic Actuator from 3D-Printed TPU: Fabrication and Grasping Force
    Characterization'
  year: 2023
  resolved: true
- doi: 10.1109/access.2026.3697215
  arxiv: null
  title: Spatial Stiffness Tuning in Monolithic FDM-Printed TPU Enhances Locomotion
    in Soft Crawling Robots
  year: 2026
  resolved: true
tags:
- brush
- stiffen
- wipe
- scrape
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: the batch''s stiffness-switching class (blk_balanced_two_tendon_stiffness_control,
  blk_servo_current_stiffness_probe_finger, blk_buckling_honeycomb_bimodal_stiffness,
  blk_antagonistic_bowden_cable_stiffness_co) - this is the third switching route
  available to a printed brick, pressure instead of tendon or servo current. It also
  touches pad_plain''s blk_printed_foam_tpu_pad_with_taped_friction as a compliant
  tip body. I rate it below the foam-graded card deliberately: an air tether fights
  the reach target for difficult-to-get-at spots, and the source itself needed trial-and-error
  printing to hold air, so a FDM brush that must survive wet scrubbing at a few bar
  is the riskiest brick in this seed. The cheaper alternative that keeps the same
  benefit is the monolithic graded-Shore TPU route of the first card (second reference
  here), which needs no tether; I suggest the curator treat this card as a comparator
  for that one, not a promotion candidate. No organism in any source, so bio_scale_mm
  equals print_scale_mm as a flagged placeholder and is NOT a biological dimension.
  Abstract only (no text_file for this hit), so no chamber geometry, pressures-versus-force
  curves or dimensions were reachable; every null parameter is a read-the-paper task,
  not a design value.'
provenance:
  query: FDM printed TPU bristle brush stiffness
  seed: p007
  source: s2
  worker: p007
  batch: 3
---

# Pressure-stiffened printed TPU brush spine

Organism: None reported (FDM-printed TPU 95A soft pneumatic bending actuator with an internal chamber).

Structure. An actuator printed entirely from 95A TPU by fused filament deposition, with a pneumatic chamber inside the beam so that inflation bends it; contact force was measured at three points along its length under three bending conditions. For a brush brick the same printed chamber sits behind the bristle bed instead of a solid backing.

Function. Input pressure from 0 to 58 psi sets both the bend and the contact force, and the source states that stiffness follows from the increase in total contacting force at different bending deformations, so one part can be compliant on the out-stroke and firm on the scrub stroke. That is the pressure-driven normal load a wiping or scraping stroke needs, without a tendon path or a second material.

Mechanism. Inflating the internal chamber loads thin printed walls asymmetrically, curving the beam, and the same internal pressure hardens the structure against the surface it presses, which is stiffness switching rather than extra deflection. The build note is blunt: several print setups were run by trial and error to stop air leaking, so pore-tight layer closure is the binding manufacturing constraint on a FDM version. In a brush, pressure pushes the bristle bed into the surface and the bristle geometry itself stays passive.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Soft pneumatic bending actuator with internal chamber, TPU 95A, entirely FDM printed, with multiple print-setup trials to prevent air leakage, Wichiramala 2023

References:
- Soft Pneumatic Actuator from 3D-Printed TPU: Fabrication and Grasping Force Characterization (2023), doi:10.1109/tencon58879.2023.10322351
- Spatial Stiffness Tuning in Monolithic FDM-Printed TPU Enhances Locomotion in Soft Crawling Robots (2026), doi:10.1109/access.2026.3697215

Notes. OVERLAP: the batch's stiffness-switching class (blk_balanced_two_tendon_stiffness_control, blk_servo_current_stiffness_probe_finger, blk_buckling_honeycomb_bimodal_stiffness, blk_antagonistic_bowden_cable_stiffness_co) - this is the third switching route available to a printed brick, pressure instead of tendon or servo current. It also touches pad_plain's blk_printed_foam_tpu_pad_with_taped_friction as a compliant tip body. I rate it below the foam-graded card deliberately: an air tether fights the reach target for difficult-to-get-at spots, and the source itself needed trial-and-error printing to hold air, so a FDM brush that must survive wet scrubbing at a few bar is the riskiest brick in this seed. The cheaper alternative that keeps the same benefit is the monolithic graded-Shore TPU route of the first card (second reference here), which needs no tether; I suggest the curator treat this card as a comparator for that one, not a promotion candidate. No organism in any source, so bio_scale_mm equals print_scale_mm as a flagged placeholder and is NOT a biological dimension. Abstract only (no text_file for this hit), so no chamber geometry, pressures-versus-force curves or dimensions were reachable; every null parameter is a read-the-paper task, not a design value.
