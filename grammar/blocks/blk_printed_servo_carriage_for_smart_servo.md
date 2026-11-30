---
id: blk_printed_servo_carriage_for_smart_servo
name: Printed servo carriage for smart-servo joints
organism: 'none surveyed (engineered joint mount: Dynamixel smart servos held in 3D-printed
  brackets bolted to aluminium extrusion framing)'
structure: Per-joint printed brackets that clamp a smart servo into the structural
  frame and carry the joint output, on a machine whose manipulator and sensing payload
  were assembled from off-the-shelf parts plus 3D printed components. The servos are
  addressed over one UART serial link through a converter under an open-source library,
  and the same bus drives a nodding sensor head.
function: Makes a multi-DoF manipulator and an actuated scanning payload reconfigurable
  and replicable without custom fabrication, which is the source's stated route to
  cheap field robots.
mechanism: 'The actuator is the joint: each smart servo reports its own encoder position
  and current, so the printed part carries no sensing and only fixes relative pose
  and resists torque. One serial bus daisy-chains the joints and the scanning head,
  so a printed carriage can move to a different joint position without rewiring. Reconfiguration
  comes from the bracket being the only custom part, since swapping it lets the same
  servo stack serve a gripper, an arm link or a sensor actuator.'
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- MARIA three-DoF manipulator and soil-sampling tool parts described only as 3D printed
  components, material and process unstated in the text available to me, Iqbal 2020
actuation:
- servo
- passive
parameters:
- name: servos per printed carriage
  min: 1
  max: 1
  unit: count
  note: one smart servo per joint in the source manipulator
- name: manipulator DoF on carriage stack
  min: 3
  max: 3
  unit: count
  note: the source's three degree-of-freedom Dynamixel manipulator
- name: servo body envelope in carriage pocket
  min: 25
  max: 45
  unit: mm
  note: NOT in the source - my proposed clearance band for an XM/XL-class smart servo
    body; measure the actual servo before freezing a template
- name: bore-to-axis distance in bracket
  min: 8
  max: 30
  unit: mm
  note: NOT in the source - the offset between where the servo body sits and where
    its horn axis lands, which is the defining joint-brick parameter
- name: frame clamp pitch
  min: 15
  max: 40
  unit: mm
  note: NOT in the source - proposed band for bolting to slotted extrusion framing
- name: devices on one serial bus
  min: 2
  max: 5
  unit: count
  note: the source runs arm servos and the actuated LiDAR over one UART converter,
    which is what lets a carriage move between joints
references:
- doi: 10.3390/electronics9091550
  arxiv: null
  title: Development of a Multi-Purpose Autonomous Differential Drive Mobile Robot
    for Plant Phenotyping and Soil Sensing
  year: 2020
  resolved: true
- doi: 10.1109/icca69928.2026.11617996
  arxiv: null
  title: Design and Experimental Evaluation of a Robotic Gripper for Object Stiffness
    Estimation Via Motor Torque Analysis
  year: 2026
  resolved: true
tags:
- lock
- reach
confidence: 0.55
status: rejected
restricted: false
notes: 'This is the direct hit for the seed query ''3D printed gripper Dynamixel XM430
  servo mount''. The papers confirm the practice, Dynamixel smart servos with printed
  brackets and printed PLA fingers, but publish no mount geometry, so every dimension
  here is my proposed template span and is labelled NOT in the source. I deliberately
  assert no horn bolt pattern, thread size or part number, because none of that appears
  in the text I read. fdm_evidence is left empty on purpose: Iqbal 2020 says only
  ''3D printed components'' without naming filament or material in the portion available,
  and the rule forbids inferring the process, so the claim sits in other_print_evidence
  instead; the PLA fingers I need for the mount argument are already carried on the
  Muratkanov card, which is why that reference appears here as a second source. Overlaps
  library bricks dxl_joint, dxl_wrist, dg2f_tip, iso50, rm49 and rq85_finger (family
  mount) and card blk_joint_cartridge_with_band_and_encoder (bricks.json:2446); it
  earns its place only as a reference holding printed-integration evidence and the
  reconfiguration argument, and it may deserve a merge into dxl_joint at promotion
  time. Iqbal 2020''s full text was truncated at about 20k characters, inside section
  2.2 on the ROS framework, so the manipulator subsection that would have carried
  mount detail was not available to me.'
provenance:
  query: 3D printed gripper Dynamixel XM430 servo mount
  seed: v018
  source: s2
  worker: v018
  batch: 2
---

# Printed servo carriage for smart-servo joints

Organism: none surveyed (engineered joint mount: Dynamixel smart servos held in 3D-printed brackets bolted to aluminium extrusion framing).

Structure. Per-joint printed brackets that clamp a smart servo into the structural frame and carry the joint output, on a machine whose manipulator and sensing payload were assembled from off-the-shelf parts plus 3D printed components. The servos are addressed over one UART serial link through a converter under an open-source library, and the same bus drives a nodding sensor head.

Function. Makes a multi-DoF manipulator and an actuated scanning payload reconfigurable and replicable without custom fabrication, which is the source's stated route to cheap field robots.

Mechanism. The actuator is the joint: each smart servo reports its own encoder position and current, so the printed part carries no sensing and only fixes relative pose and resists torque. One serial bus daisy-chains the joints and the scanning head, so a printed carriage can move to a different joint position without rewiring. Reconfiguration comes from the bracket being the only custom part, since swapping it lets the same servo stack serve a gripper, an arm link or a sensor actuator.

Scale: organism 30 to 60 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- MARIA three-DoF manipulator and soil-sampling tool parts described only as 3D printed components, material and process unstated in the text available to me, Iqbal 2020

References:
- Development of a Multi-Purpose Autonomous Differential Drive Mobile Robot for Plant Phenotyping and Soil Sensing (2020), doi:10.3390/electronics9091550
- Design and Experimental Evaluation of a Robotic Gripper for Object Stiffness Estimation Via Motor Torque Analysis (2026), doi:10.1109/icca69928.2026.11617996

Notes. This is the direct hit for the seed query '3D printed gripper Dynamixel XM430 servo mount'. The papers confirm the practice, Dynamixel smart servos with printed brackets and printed PLA fingers, but publish no mount geometry, so every dimension here is my proposed template span and is labelled NOT in the source. I deliberately assert no horn bolt pattern, thread size or part number, because none of that appears in the text I read. fdm_evidence is left empty on purpose: Iqbal 2020 says only '3D printed components' without naming filament or material in the portion available, and the rule forbids inferring the process, so the claim sits in other_print_evidence instead; the PLA fingers I need for the mount argument are already carried on the Muratkanov card, which is why that reference appears here as a second source. Overlaps library bricks dxl_joint, dxl_wrist, dg2f_tip, iso50, rm49 and rq85_finger (family mount) and card blk_joint_cartridge_with_band_and_encoder (bricks.json:2446); it earns its place only as a reference holding printed-integration evidence and the reconfiguration argument, and it may deserve a merge into dxl_joint at promotion time. Iqbal 2020's full text was truncated at about 20k characters, inside section 2.2 on the ROS framework, so the manipulator subsection that would have carried mount detail was not available to me.
