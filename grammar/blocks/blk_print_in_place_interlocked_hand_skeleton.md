---
id: blk_print_in_place_interlocked_hand_skeleton
name: Print-in-place interlocked hand skeleton
organism: 'Homo sapiens (hand skeleton: 27 bones, 15 movable finger joints; fingers
  contain bone and tendon but no muscle)'
structure: Bones, pin bosses and ball-socket heads of an entire hand drawn as a single
  interlocked model, with the wrist connecting part printed into it and cable channels
  running through the bones, so every articulation comes off the printer already hinged.
function: It reproduces all fifteen human finger joints and their motion ranges in
  a 150 g, 6-DOF hand driven by six small actuators, and is ready to use the moment
  printing finishes - no assembly, no joint adjustment, no shims, which is exactly
  what a swappable gripper brick needs.
mechanism: 'Nested clearance volumes print as loose pivots: a pin captured inside
  its boss, a ball inside its socket, formed around each other in one build. The rigid
  printed endoskeleton carries the load while cables through printed guides act as
  tendons, and because the DIP and PIP of a finger always move together (anatomy constraint
  Type II), one cable closes a finger. A monolithic TPU print reaches the same zero-assembly
  goal without pivots at all, by making the hinge a thin flexing web that needs no
  separate part.'
bio_scale_mm:
- 23.25
- 86.85
print_scale_mm:
- 45.0
- 140.0
fdm_evidence:
- articulated hand endoskeleton printed as one interlocked ready-to-use model, carbon-fibre
  material on a Markforged Mark X, paper names Fused Deposition Modeling, Tian et
  al. 2017
other_print_evidence:
- soft hand that flexes at its printed joints and needs no assembly, TPU, additive
  process not named in the abstract, Deng & Tadesse 2020
- prosthetic hand phalanges with personalised soft printed joints and low-friction
  tendon routing, PLA, process not named, Dunai et al. 2020
- five-finger linkage prosthetic hand structure, ABS on a UP BOX+ printer, process
  word absent, Abdul Wahit et al. 2020
actuation:
- tendon
- servo
- passive
- sma
parameters:
- name: movable joints per printed hand
  min: 14
  max: 15
  unit: count
  note: 14 finger joints excluding the wrist (Wahit); 15 movable joints in the human
    hand (Tian)
- name: joints per finger
  min: 2
  max: 3
  unit: count
  note: thumb two, other fingers three
- name: hand DOF
  min: 6
  max: 6
  unit: count
  note: 6 DOFs driven by 6 actuators against 21 local DOFs of the human hand
- name: DIP motion range
  min: 0
  max: 90
  unit: deg
  note: Type I anatomical constraint quoted by Tian 2017
- name: phalanx length to print
  min: 23.25
  max: 39.6
  unit: mm
  note: adult bone lengths adopted by Wahit 2020 for the same anthropomorphic scale
- name: print layer height
  min: 0.254
  max: 254
  unit: mm
  note: 0.254 mm extruded ABS layers (Yoshikawa 2022); entered as the practical floor
    for forming a pivot in place, max left loose
- name: graspable object width
  min: 55
  max: 81
  unit: mm
  note: monolithic TPU hand with printed flexing joints (Deng & Tadesse 2020)
- name: hand mass budget
  min: 150
  max: 300
  unit: g
  note: 150 g printed cable-driven hand; 300 g was the ceiling with actuators (not
    geometric, constrains wall and infill choices)
references:
- doi: 10.3389/frobt.2017.00065
  arxiv: null
  title: The Making of a 3D-Printed, Cable-Driven, Single-Model, Lightweight Humanoid
    Robotic Hand
  year: 2017
  resolved: true
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
- doi: 10.3390/s21010137
  arxiv: null
  title: Human Hand Anatomy-Based Prosthetic Hand
  year: 2020
  resolved: true
- doi: 10.3390/s20154174
  arxiv: null
  title: 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic
    Application
  year: 2020
  resolved: true
tags:
- grasp
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'No existing brick covers forming a joint during the print: nearest are blk_monolithic_compliant_jointed_soft_finger
  and blk_self_sensing_monolithic_flexure_finger_joint, both of which hinge by material
  compliance, whereas this brick is a rigid bone with a captured pin or ball formed
  in place, and the TPU case is kept as the compliant alternative. Tian 2017 also
  reports an interlock between fingers and thumb that turns one pull into a grasp
  synergy, but gives no geometry, so it is noted rather than parameterised. bio_scale_mm
  is taken from the human bone lengths the sources adopt (Wahit Table 2), because
  the sources give joint counts and ranges but no sizes. print_scale_mm 45-140 mm
  spans a single print-in-place finger up to a finger plus palm stub standing vertically
  on a bed. Confidence is deliberately moderate: the nested clearance needed for a
  printable loose pivot is never quantified in these sources, so the first print is
  a clearance sweep; the compliant-web variant is the safer route. Dunai 2020 adds
  printed soft joints that raise finger DOF and report very low tendon friction, useful
  for the cable channels in the same brick.'
provenance:
  query: linkage-driven prosthetic finger 3D printed servo
  seed: k015
  source: openalex
  worker: k015
  batch: 2
---

# Print-in-place interlocked hand skeleton

Organism: Homo sapiens (hand skeleton: 27 bones, 15 movable finger joints; fingers contain bone and tendon but no muscle).

Structure. Bones, pin bosses and ball-socket heads of an entire hand drawn as a single interlocked model, with the wrist connecting part printed into it and cable channels running through the bones, so every articulation comes off the printer already hinged.

Function. It reproduces all fifteen human finger joints and their motion ranges in a 150 g, 6-DOF hand driven by six small actuators, and is ready to use the moment printing finishes - no assembly, no joint adjustment, no shims, which is exactly what a swappable gripper brick needs.

Mechanism. Nested clearance volumes print as loose pivots: a pin captured inside its boss, a ball inside its socket, formed around each other in one build. The rigid printed endoskeleton carries the load while cables through printed guides act as tendons, and because the DIP and PIP of a finger always move together (anatomy constraint Type II), one cable closes a finger. A monolithic TPU print reaches the same zero-assembly goal without pivots at all, by making the hinge a thin flexing web that needs no separate part.

Scale: organism 23.25 to 86.85 mm; proposed brick 45 to 140 mm.

FDM evidence:
- articulated hand endoskeleton printed as one interlocked ready-to-use model, carbon-fibre material on a Markforged Mark X, paper names Fused Deposition Modeling, Tian et al. 2017

Other print evidence (not FDM):
- soft hand that flexes at its printed joints and needs no assembly, TPU, additive process not named in the abstract, Deng & Tadesse 2020
- prosthetic hand phalanges with personalised soft printed joints and low-friction tendon routing, PLA, process not named, Dunai et al. 2020
- five-finger linkage prosthetic hand structure, ABS on a UP BOX+ printer, process word absent, Abdul Wahit et al. 2020

References:
- The Making of a 3D-Printed, Cable-Driven, Single-Model, Lightweight Humanoid Robotic Hand (2017), doi:10.3389/frobt.2017.00065
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006
- Human Hand Anatomy-Based Prosthetic Hand (2020), doi:10.3390/s21010137
- 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic Application (2020), doi:10.3390/s20154174

Notes. No existing brick covers forming a joint during the print: nearest are blk_monolithic_compliant_jointed_soft_finger and blk_self_sensing_monolithic_flexure_finger_joint, both of which hinge by material compliance, whereas this brick is a rigid bone with a captured pin or ball formed in place, and the TPU case is kept as the compliant alternative. Tian 2017 also reports an interlock between fingers and thumb that turns one pull into a grasp synergy, but gives no geometry, so it is noted rather than parameterised. bio_scale_mm is taken from the human bone lengths the sources adopt (Wahit Table 2), because the sources give joint counts and ranges but no sizes. print_scale_mm 45-140 mm spans a single print-in-place finger up to a finger plus palm stub standing vertically on a bed. Confidence is deliberately moderate: the nested clearance needed for a printable loose pivot is never quantified in these sources, so the first print is a clearance sweep; the compliant-web variant is the safer route. Dunai 2020 adds printed soft joints that raise finger DOF and report very low tendon friction, useful for the cable channels in the same brick.
