---
id: blk_series_bistable_arches_with_negative
name: Series bistable arches with negative stiffness
organism: none (engineered bistable wrist orthosis; abstracted from human wrist flexion/extension)
structure: A wearable band of five identical bistable compliant units in series, each
  unit a curved beam network whose flexible links were modelled with a 4-joint pseudo-rigid-body
  model. The assembly weighed 27 g and was customised to a synthetic arm by LiDAR
  scanning of the wrist.
function: 'No organism: it resists involuntary tremor motion at the wrist while still
  allowing voluntary movement, cutting tremor power by up to 87.11 % in tests on the
  arm model. Small disturbances are stopped, larger deliberate loads pass through.'
mechanism: Each unit is very stiff at its two stable states and has negative stiffness
  through the snap-through transition, producing a force-stroke curve with a peak
  between two steep flanks. A tremor displacement of about 1 mm per unit stays on
  the steep flank and is resisted elastically, while a voluntary load above the transition
  peak snaps units over smoothly at low effort. The inverse design sizes the transition
  peak at roughly twice the expected tremor force so the user can still move but the
  tremor cannot.
bio_scale_mm:
- 4.0
- 20.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Bistable units in ABS, described as 3D printed but the process is not named in the
  text available (fabrication section beyond the excerpt), Mohammadi 2025
actuation:
- passive
parameters:
- name: units_in_series
  min: 1
  max: 5
  unit: count
  note: orthosis used five identical bistable units so total band stretch is shared
    out
- name: snap_stroke_per_unit_mm
  min: 4
  max: 6
  unit: mm
  note: 4 mm stroke per unit for an average 20 mm wrist motion; 6 mm in the worked
    10 N tremor example
- name: band_stretch_mm
  min: 20
  max: 30
  unit: mm
  note: 20 mm average voluntary stretch of the orthosis at the wrist, 30 mm in the
    worked example
- name: tremor_force_N
  min: null
  max: 10
  unit: N
  note: hypothetical design case uses +/-10 N maximum tremor force; real PD/ET forces
    are not given
- name: transition_peak_force_over_tremor_force
  min: 2.0
  max: 2.0
  unit: ratio
  note: 'target rule: transition force about twice the tremor force for safety margin'
- name: attenuated_displacement_per_unit_mm
  min: 0.15
  max: 0.2
  unit: mm
  note: residual per-unit tremor displacement for an 80 % attenuation target
- name: transition_energy_J
  min: null
  max: 150
  unit: J
  note: upper end of the simulated design space; configurations near 150 J are unusable
    because the wearer cannot move
- name: device_mass_g
  min: 27
  max: 27
  unit: g
  note: mass of the five-unit ABS orthosis
references:
- doi: 10.1016/j.jmbbm.2025.107006
  arxiv: null
  title: 3D-printed programmable bistable mechanisms for customized wearable devices
    in tremor attenuation
  year: 2025
  resolved: true
tags:
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: this is a stiffness-switching mechanism used for lock-and-hold, so
  it overlaps the class boundary; the existing lock bricks jamming_string (granular/beaded
  jamming) and intervertebral (boss-and-recess) achieve high stiffness by contact,
  whereas this one does it with curved-beam snap-through and is fully resettable with
  no media, no tendon and no power. For this gripper the interesting behaviour is
  the threshold: a fingertip or wrist mount that is rigid under normal wiping loads
  but yields and snaps instead of overstressing the finger or the workpiece above
  a set force. print_scale_mm [30,80] proposed as an in-series chain of 2-4 units
  as a finger or wrist element, sized so the total available stroke matches the 10-20
  mm travel of a cobot finger; the unit geometry itself is not dimensioned in the
  excerpt. bio_scale_mm [4,20] is not a biological size - it is the per-unit snap
  stroke to the full band stretch that the source reports. CAUTION: I could only read
  the first 20k characters, which cut off before Section 3 (fabrication), so I cannot
  confirm FDM - ABS plus 4D printing makes fused filament likely but the source does
  not say it here, so it is filed under other_print_evidence and needs checking in
  the paper''s own words. Simulation plus arm-model tests only; nothing was used as
  a gripper.'
provenance:
  query: bistable compliant mechanism gripper 3D printed
  seed: s030
  source: s2
  worker: s030
  batch: 1
---

# Series bistable arches with negative stiffness

Organism: none (engineered bistable wrist orthosis; abstracted from human wrist flexion/extension).

Structure. A wearable band of five identical bistable compliant units in series, each unit a curved beam network whose flexible links were modelled with a 4-joint pseudo-rigid-body model. The assembly weighed 27 g and was customised to a synthetic arm by LiDAR scanning of the wrist.

Function. No organism: it resists involuntary tremor motion at the wrist while still allowing voluntary movement, cutting tremor power by up to 87.11 % in tests on the arm model. Small disturbances are stopped, larger deliberate loads pass through.

Mechanism. Each unit is very stiff at its two stable states and has negative stiffness through the snap-through transition, producing a force-stroke curve with a peak between two steep flanks. A tremor displacement of about 1 mm per unit stays on the steep flank and is resisted elastically, while a voluntary load above the transition peak snaps units over smoothly at low effort. The inverse design sizes the transition peak at roughly twice the expected tremor force so the user can still move but the tremor cannot.

Scale: organism 4 to 20 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Bistable units in ABS, described as 3D printed but the process is not named in the text available (fabrication section beyond the excerpt), Mohammadi 2025

References:
- 3D-printed programmable bistable mechanisms for customized wearable devices in tremor attenuation (2025), doi:10.1016/j.jmbbm.2025.107006

Notes. OVERLAP: this is a stiffness-switching mechanism used for lock-and-hold, so it overlaps the class boundary; the existing lock bricks jamming_string (granular/beaded jamming) and intervertebral (boss-and-recess) achieve high stiffness by contact, whereas this one does it with curved-beam snap-through and is fully resettable with no media, no tendon and no power. For this gripper the interesting behaviour is the threshold: a fingertip or wrist mount that is rigid under normal wiping loads but yields and snaps instead of overstressing the finger or the workpiece above a set force. print_scale_mm [30,80] proposed as an in-series chain of 2-4 units as a finger or wrist element, sized so the total available stroke matches the 10-20 mm travel of a cobot finger; the unit geometry itself is not dimensioned in the excerpt. bio_scale_mm [4,20] is not a biological size - it is the per-unit snap stroke to the full band stretch that the source reports. CAUTION: I could only read the first 20k characters, which cut off before Section 3 (fabrication), so I cannot confirm FDM - ABS plus 4D printing makes fused filament likely but the source does not say it here, so it is filed under other_print_evidence and needs checking in the paper's own words. Simulation plus arm-model tests only; nothing was used as a gripper.
