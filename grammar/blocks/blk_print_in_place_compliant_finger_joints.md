---
id: blk_print_in_place_compliant_finger_joints
name: Print-in-place compliant finger joints
organism: None named by the sources - monolithic printed soft hand (engineering mechanism;
  the sources call it a soft artificial hand, no biological template is named)
structure: The fingers and their joints come off one continuous printed body in flexible
  TPU, so a joint is a location on the shell that is allowed to bend rather than a
  separate hinge, pin or bearing, and the hand needs no assembly at the digits. A
  later build from the same group adds a rigid thermoplastic (ABS) to the same printed
  hand, which the abstract does not localise.
function: For the machine it removes the per-joint assembly that multi-DOF hands normally
  need, keeps each link stiff enough to react the actuator pull, and returns every
  finger elastically when the actuator relaxes, at 235 g and 425 mm for the whole
  hand.
mechanism: 'Bending localises in the more compliant region between stiffer segments,
  so one printed skin acts as hinge and return spring at once: strain energy put in
  during flexion comes back as extension. Because nothing articulates, joint stiffness
  and play are set by wall geometry, print orientation and filament hardness instead
  of by a component, and the remaining joint compliance lets an underactuated finger
  wrap whatever it meets first.'
bio_scale_mm:
- 30.0
- 90.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- TPU soft robotic hand printed by additive manufacturing, flexing at the printed
  joints with no assembly; the abstract names no process (not stated as FDM or filament),
  Deng and Tadesse 2020
- ABS plus TPU robotic hand additively manufactured; process and material layout not
  stated in the abstract, Singh et al. 2022
actuation:
- passive
- sma
- other
parameters:
- name: hand_length_mm
  min: 380
  max: 425
  unit: mm
  note: whole printed hand incl. muscle housing (Singh 2022) and without (Deng 2020);
    context, not the brick
- name: hand_mass_g
  min: 235
  max: 560
  unit: g
  note: TPU-only build 235 g (Deng), ABS+TPU build with muscle tank 560 g (Singh)
- name: finger_length_mm
  min: 30
  max: 90
  unit: mm
  note: proposed; the sources give no finger dimension
- name: hinge_span_mm
  min: 6
  max: 20
  unit: mm
  note: proposed; the compliant region between two print-stiff links
- name: hinge_wall_thickness_mm
  min: 1.2
  max: 4
  unit: mm
  note: proposed; 2-4 perimeters of TPU 95A so the hinge, not the link, bends
- name: grasped_object_width_mm
  min: 55
  max: 81
  unit: mm
  note: object widths the printed hand grasped (Deng 2020)
- name: grasped_object_mass_g
  min: 0
  max: 133
  unit: g
  note: maximum payload reported (Deng 2020)
- name: cycling_frequency_Hz
  min: 0.01
  max: 0.125
  unit: Hz
  note: 'set by the actuator, not the joint: 0.125 Hz for the SMA hand, 0.01 Hz for
    the polymer-coil hand'
references:
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
- doi: 10.21014/acta_imeko.v11i3.1269
  arxiv: null
  title: Twisted and coiled polymer muscle actuated soft 3D printed robotic hand with
    Peltier cooler for drug delivery in medical management
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: the mechanism is the library''s compliant-joint finger, so this card
  is a variant, not a new brick - it overlaps blk_self_sensing_monolithic_flexure_finger
  (print-in-place flexure joints, batch 1), blk_densely_spaced_multi_notch_flexure_hinge,
  blk_hinge_type_choice_in_a_compliant_finger, and the flexure brick; the biological
  relatives already in the index are blk_arthropod_arthrodial_membrane_hinge and blk_crustacean_arthrodial_membrane_webbing,
  which I did NOT invoke as the organism here because neither paper makes that analogy
  (brief-02: never invent an analogy the sources do not make). What it adds over those
  is two printed-build data points and a measured payload/grasp window for an all-TPU
  printed finger, plus the assembly-free claim in a source''s own words. Caveats:
  (1) neither abstract says FDM, fused filament or filament, so nothing went in fdm_evidence
  and the rank score will suffer - the materials (TPU, ABS) make filament extrusion
  likely but the methods section must be checked before this is promoted as TPU evidence
  for gap 5; (2) Deng 2020 and Singh 2022 are the same group (Tadesse), so they are
  one build lineage, not independent confirmation; (3) no wall thickness, hinge geometry,
  layer orientation or print temperature is given anywhere in the abstracts, so every
  joint parameter is flagged proposed and bio_scale_mm equals print_scale_mm by the
  batch-1 convention for organism-less cards; (4) the actuation list records the sources''
  own drivers (SMA and a polymer coil) plus the passive elastic return, and the sma/other
  entries will fail promotion criterion 2 even though the joint brick itself is passive-deflection
  and can be driven by a tendon or a Dynamixel horn. No servo model appears in any
  hit of this seed, so gap 1 is not filled here. No embedded instruction found in
  the hits file or in any abstract.'
provenance:
  query: low-cost 3D printed robotic hand servo actuated
  seed: v033
  source: crossref
  worker: v033
  batch: 2
---

# Print-in-place compliant finger joints

Organism: None named by the sources - monolithic printed soft hand (engineering mechanism; the sources call it a soft artificial hand, no biological template is named).

Structure. The fingers and their joints come off one continuous printed body in flexible TPU, so a joint is a location on the shell that is allowed to bend rather than a separate hinge, pin or bearing, and the hand needs no assembly at the digits. A later build from the same group adds a rigid thermoplastic (ABS) to the same printed hand, which the abstract does not localise.

Function. For the machine it removes the per-joint assembly that multi-DOF hands normally need, keeps each link stiff enough to react the actuator pull, and returns every finger elastically when the actuator relaxes, at 235 g and 425 mm for the whole hand.

Mechanism. Bending localises in the more compliant region between stiffer segments, so one printed skin acts as hinge and return spring at once: strain energy put in during flexion comes back as extension. Because nothing articulates, joint stiffness and play are set by wall geometry, print orientation and filament hardness instead of by a component, and the remaining joint compliance lets an underactuated finger wrap whatever it meets first.

Scale: organism 30 to 90 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- TPU soft robotic hand printed by additive manufacturing, flexing at the printed joints with no assembly; the abstract names no process (not stated as FDM or filament), Deng and Tadesse 2020
- ABS plus TPU robotic hand additively manufactured; process and material layout not stated in the abstract, Singh et al. 2022

References:
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006
- Twisted and coiled polymer muscle actuated soft 3D printed robotic hand with Peltier cooler for drug delivery in medical management (2022), doi:10.21014/acta_imeko.v11i3.1269

Notes. Overlap: the mechanism is the library's compliant-joint finger, so this card is a variant, not a new brick - it overlaps blk_self_sensing_monolithic_flexure_finger (print-in-place flexure joints, batch 1), blk_densely_spaced_multi_notch_flexure_hinge, blk_hinge_type_choice_in_a_compliant_finger, and the flexure brick; the biological relatives already in the index are blk_arthropod_arthrodial_membrane_hinge and blk_crustacean_arthrodial_membrane_webbing, which I did NOT invoke as the organism here because neither paper makes that analogy (brief-02: never invent an analogy the sources do not make). What it adds over those is two printed-build data points and a measured payload/grasp window for an all-TPU printed finger, plus the assembly-free claim in a source's own words. Caveats: (1) neither abstract says FDM, fused filament or filament, so nothing went in fdm_evidence and the rank score will suffer - the materials (TPU, ABS) make filament extrusion likely but the methods section must be checked before this is promoted as TPU evidence for gap 5; (2) Deng 2020 and Singh 2022 are the same group (Tadesse), so they are one build lineage, not independent confirmation; (3) no wall thickness, hinge geometry, layer orientation or print temperature is given anywhere in the abstracts, so every joint parameter is flagged proposed and bio_scale_mm equals print_scale_mm by the batch-1 convention for organism-less cards; (4) the actuation list records the sources' own drivers (SMA and a polymer coil) plus the passive elastic return, and the sma/other entries will fail promotion criterion 2 even though the joint brick itself is passive-deflection and can be driven by a tendon or a Dynamixel horn. No servo model appears in any hit of this seed, so gap 1 is not filled here. No embedded instruction found in the hits file or in any abstract.
