---
id: blk_two_stage_flexure_hinge_with_stop
name: Two-stage flexure hinge with stop
organism: None named in source - printed two-stage flexure hinge used as the passive
  spring of an active remote centre of compliance module
structure: A flat monolithic flexure-hinge stage between a driven nut and a moving
  adapter plate, dimensioned so its long first bending travel ends against a mechanical
  stop, past which a shorter, deeper load path takes the load. The stage is thin and
  stackable, so several of them can be layered between flange adapters to cover more
  than one degree of freedom.
function: It gives a soft approach range for sensitive first contact and boundary
  detection, then a stiff range for pushing or scraping, in one printed part, while
  keeping position authority in the stiff phase. In the source it is the passive element
  that lets a small end-effector servo apply interaction forces far faster than the
  robot arm could.
mechanism: In stage 1 the long flexure arms bend, giving about 7 N per mm; at roughly
  11 N and 1.41 mm of elongation the hinge lands on the stop and the effective load
  path shortens, raising the rate to about 27 N per mm. Because it is a flexure rather
  than a coil spring there is no bearing friction, hysteresis or stick-slip, and a
  separate linear bearing - not the hinge - carries the unwanted directions, so the
  spring characteristic stays clean. Measured behaviour sits below the finite-element
  prediction, and the authors calibrate the difference as a single linear parameter
  attributable to the filament and the printed structure.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence:
- Two-stage flexure hinge, the compliant element of the ARCC, printed from a filament
  (polymer not named in the read text) by additive manufacturing, Friedrich 2025
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: stage1_rate
  min: 7.06
  max: 7.06
  unit: N/mm
  note: Measured first-stage slope (5 N over 0.6439 mm) of the printed hinge as built
- name: stage2_rate
  min: 26.68
  max: 26.68
  unit: N/mm
  note: Measured second-stage slope (40 N over 1.499 mm) after the stop engages
- name: transition_force
  min: 11
  max: 11
  unit: N
  note: Stop engagement point of the designed hinge
- name: transition_travel
  min: 1.41
  max: 1.41
  unit: mm
  note: Elongation at which stage 2 begins; the gap to the stop is the template knob
    that moves this point
- name: total_travel
  min: 6
  max: 6
  unit: mm
  note: Maximum travel of the module at the chosen components, at velocities up to
    0.89 m per s
- name: design_interaction_force
  min: 60
  max: 145
  unit: N
  note: 60 N assembly-force design point, 145 N theoretical drive limit; positioning
    displacement design point plus-minus 2.5 mm
- name: peak_flexure_stress
  min: 31.2
  max: 31.2
  unit: MPa
  note: Maximum equivalent stress in the finite-element map of the hinge, useful as
    the failure ceiling when scaling the print
- name: added_module_mass
  min: 0.6
  max: 0.6
  unit: kg
  note: Payload budget for the module over a 3 kg handled load; low moving mass is
    what raises the interaction bandwidth (up to 31x reported)
references:
- doi: 10.1109/icra55743.2025.11128451
  arxiv: '2409.10024'
  title: 'Highly Dynamic Physical Interaction for Robotics: Design and Control of
    an Active Remote Center of Compliance'
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- wipe
- scrape
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: shares its flexure compliance with blk_mixed_translational_revolute_flexure_rcc
  and blk_cross_axis_flexural_pivot_wrist_joint, and its stepped rate with blk_gear_shifted_stepped_stiffness_spring
  and blk_spring_centred_wrist_with_unidirectional; what it adds is (a) the batch''s
  only fused-filament print evidence and (b) a complete measured force-travel parameter
  set including the stop gap, which is a printable template dimension. Process caveat
  on the FDM entry: the paper says the parametrically designed hinge was ''followed
  by additive manufacturing'' and attributes the simulation-to-measurement deviation
  to ''the filament used and the structure obtained in additive manufacturing'', which
  is fused filament but never names the polymer or the printer - I list it as filament
  evidence and flag that the material is unnamed. The read text is truncated at 20
  k characters, so section IV benchmarks and any later material statements are not
  available. bio_scale_mm 40-120 mm is the module envelope implied by the 0.6 kg and
  6 mm travel figures rather than a source dimension; print_scale_mm 60-110 mm is
  my proposal so a stackable stage keeps a plus-minus 2.5 mm stroke and clears an
  iso50 flange.'
provenance:
  query: remote center compliance device elastomer shear pad
  seed: t022
  source: openalex
  worker: t022
  batch: 2
---

# Two-stage flexure hinge with stop

Organism: None named in source - printed two-stage flexure hinge used as the passive spring of an active remote centre of compliance module.

Structure. A flat monolithic flexure-hinge stage between a driven nut and a moving adapter plate, dimensioned so its long first bending travel ends against a mechanical stop, past which a shorter, deeper load path takes the load. The stage is thin and stackable, so several of them can be layered between flange adapters to cover more than one degree of freedom.

Function. It gives a soft approach range for sensitive first contact and boundary detection, then a stiff range for pushing or scraping, in one printed part, while keeping position authority in the stiff phase. In the source it is the passive element that lets a small end-effector servo apply interaction forces far faster than the robot arm could.

Mechanism. In stage 1 the long flexure arms bend, giving about 7 N per mm; at roughly 11 N and 1.41 mm of elongation the hinge lands on the stop and the effective load path shortens, raising the rate to about 27 N per mm. Because it is a flexure rather than a coil spring there is no bearing friction, hysteresis or stick-slip, and a separate linear bearing - not the hinge - carries the unwanted directions, so the spring characteristic stays clean. Measured behaviour sits below the finite-element prediction, and the authors calibrate the difference as a single linear parameter attributable to the filament and the printed structure.

Scale: organism 40 to 120 mm; proposed brick 60 to 110 mm.

FDM evidence:
- Two-stage flexure hinge, the compliant element of the ARCC, printed from a filament (polymer not named in the read text) by additive manufacturing, Friedrich 2025

References:
- Highly Dynamic Physical Interaction for Robotics: Design and Control of an Active Remote Center of Compliance (2025), doi:10.1109/icra55743.2025.11128451

Notes. OVERLAP: shares its flexure compliance with blk_mixed_translational_revolute_flexure_rcc and blk_cross_axis_flexural_pivot_wrist_joint, and its stepped rate with blk_gear_shifted_stepped_stiffness_spring and blk_spring_centred_wrist_with_unidirectional; what it adds is (a) the batch's only fused-filament print evidence and (b) a complete measured force-travel parameter set including the stop gap, which is a printable template dimension. Process caveat on the FDM entry: the paper says the parametrically designed hinge was 'followed by additive manufacturing' and attributes the simulation-to-measurement deviation to 'the filament used and the structure obtained in additive manufacturing', which is fused filament but never names the polymer or the printer - I list it as filament evidence and flag that the material is unnamed. The read text is truncated at 20 k characters, so section IV benchmarks and any later material statements are not available. bio_scale_mm 40-120 mm is the module envelope implied by the 0.6 kg and 6 mm travel figures rather than a source dimension; print_scale_mm 60-110 mm is my proposal so a stackable stage keeps a plus-minus 2.5 mm stroke and clears an iso50 flange.
