---
id: blk_monolithic_tpu_parallel_chain_flexure
name: Monolithic TPU parallel chain flexure joints
organism: None named by the source - engineered soft parallel robot (no organism in
  the abstract)
structure: Three closed kinematic chains tie a fixed base to a moving platform, and
  each chain is designed as a single printed piece in thermoplastic polyurethane.
  Active soft links and passive links sit in the same print, the passive links carrying
  flexure hinges.
function: The closed chains give the platform three translational degrees of freedom
  in x, y and z with more control of overall stiffness and payload than a serial elastomeric
  arm. Because the chain is one printed part, its joints have no bearings, pins or
  assembly clearance to take up slack.
mechanism: Tendon-driven soft actuators pull the active links; the flexure hinges
  in the passive links are the only members that allow relative motion, so all bending
  localises in printed TPU webs instead of at a rotating interface. Closing the loop
  means the three chains share load, which raises lateral stiffness while the platform
  still conforms to a curved surface.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Robot prototype 3D printed in thermoplastic polyurethane (TPU), single-piece kinematic
  chains with integrated flexure hinges, actuated by three tendon-driven soft actuators
  (Garcia 2021); the abstract does not state the printing process
actuation:
- tendon
parameters:
- name: closed chains per platform
  min: 3
  max: 3
  unit: count
  note: 'from the source: three closed kinematic chains giving 3 DOF in x, y, z'
- name: flexure hinge thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: my proposal, not in the source; below about one TPU web of a few perimeters
    the hinge has little fatigue margin in cyclic grip loading
- name: flexure hinge out-of-plane width
  min: 6
  max: 20
  unit: mm
  note: my proposal; the main lever on hinge bending and torsional stiffness
- name: chain link length
  min: 30
  max: 90
  unit: mm
  note: my proposal for a cobot-finger chain; the source gives no dimensions
- name: perimeter count across the hinge section
  min: 2
  max: 5
  unit: count
  note: my proposal; in an extruded TPU flexure the perimeters, not the infill, carry
    the bending strain
- name: layer height
  min: 0.1
  max: 0.3
  unit: mm
  note: my proposal; the source reports no print settings. Interlayer bonding governs
    hinge life, so the hinge plane should sit in the print plane
references:
- doi: 10.1109/southeastcon45413.2021.9401902
  arxiv: null
  title: Development of Novel Three-Dimensional Soft Parallel Robot
  year: 2021
  resolved: true
tags:
- grasp
- conform
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'No organism: the source is an engineered soft parallel robot, and I record
  no biological analogy it does not make. bio_scale_mm is therefore the printed prototype''s
  chain scale, which the abstract does not give - it is my estimate, flagged as such;
  print_scale_mm is my proposal for a finger-length closed chain (40-110 mm) that
  a Dynamixel-class horn could drive, inside the library''s 5-150 mm band. The abstract
  never states the printing process, so the TPU print goes to other_print_evidence
  rather than fdm_evidence, even though TPU is an extruded filament; a fused-filament
  claim needs the full text. Overlaps: this is a printed TPU monolithic flexure-joint
  chain, so it sits alongside blk_hybrid_compliant_revolute_flexure_joint, blk_densely_spaced_multi_notch_flexure_hinge
  and blk_corner_fillet_compliant_flexure_hinge, and the `flexure` brick; what it
  adds for gap 5 of the brief is a TPU single-piece print of a closed chain whose
  passive joints are flexure hinges, plus the tendon actuation route the promotion
  criteria prefer. Weaker than the library''s rolling-contact cards for task fit:
  it is a wrist/platform mechanism, not a fingertip. No numbers for stiffness, payload
  or fatigue are in the abstract, so a curator wanting the promised TPU stiffness
  evidence must fetch the full text.'
provenance:
  query: TPU flexure hinge rolling contact joint printed
  seed: t013
  source: s2
  worker: t013
  batch: 2
---

# Monolithic TPU parallel chain flexure joints

Organism: None named by the source - engineered soft parallel robot (no organism in the abstract).

Structure. Three closed kinematic chains tie a fixed base to a moving platform, and each chain is designed as a single printed piece in thermoplastic polyurethane. Active soft links and passive links sit in the same print, the passive links carrying flexure hinges.

Function. The closed chains give the platform three translational degrees of freedom in x, y and z with more control of overall stiffness and payload than a serial elastomeric arm. Because the chain is one printed part, its joints have no bearings, pins or assembly clearance to take up slack.

Mechanism. Tendon-driven soft actuators pull the active links; the flexure hinges in the passive links are the only members that allow relative motion, so all bending localises in printed TPU webs instead of at a rotating interface. Closing the loop means the three chains share load, which raises lateral stiffness while the platform still conforms to a curved surface.

Scale: organism 30 to 120 mm; proposed brick 40 to 110 mm.

Other print evidence (not FDM):
- Robot prototype 3D printed in thermoplastic polyurethane (TPU), single-piece kinematic chains with integrated flexure hinges, actuated by three tendon-driven soft actuators (Garcia 2021); the abstract does not state the printing process

References:
- Development of Novel Three-Dimensional Soft Parallel Robot (2021), doi:10.1109/southeastcon45413.2021.9401902

Notes. No organism: the source is an engineered soft parallel robot, and I record no biological analogy it does not make. bio_scale_mm is therefore the printed prototype's chain scale, which the abstract does not give - it is my estimate, flagged as such; print_scale_mm is my proposal for a finger-length closed chain (40-110 mm) that a Dynamixel-class horn could drive, inside the library's 5-150 mm band. The abstract never states the printing process, so the TPU print goes to other_print_evidence rather than fdm_evidence, even though TPU is an extruded filament; a fused-filament claim needs the full text. Overlaps: this is a printed TPU monolithic flexure-joint chain, so it sits alongside blk_hybrid_compliant_revolute_flexure_joint, blk_densely_spaced_multi_notch_flexure_hinge and blk_corner_fillet_compliant_flexure_hinge, and the `flexure` brick; what it adds for gap 5 of the brief is a TPU single-piece print of a closed chain whose passive joints are flexure hinges, plus the tendon actuation route the promotion criteria prefer. Weaker than the library's rolling-contact cards for task fit: it is a wrist/platform mechanism, not a fingertip. No numbers for stiffness, payload or fatigue are in the abstract, so a curator wanting the promised TPU stiffness evidence must fetch the full text.
