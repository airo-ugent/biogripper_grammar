---
id: blk_monolithic_tpu_tendon_finger
name: Monolithic TPU tendon finger
organism: Mammalia (three-joint digit with compliant interphalangeal joints; stated
  by the source only as bio-inspired)
structure: A whole three-joint finger printed as one monolithic thermoplastic polyurethane
  piece with its tendon path inside it, no assembly; three such fingers mounted radially
  on a robotic arm platform and pulled by fishing-line tendons.
function: Wraps and passively conforms to cylinders, spheres, cubes and irregular
  objects under a single pull, for lightweight manipulation without per-joint control
  or sensors.
mechanism: One servo tensions the fishing-line tendons of the three fingers, and the
  printed joint webs bend in sequence under that pull, so the finger takes the object's
  shape instead of a fixed profile. Hyperelastic finite-element models (Mooney-Rivlin)
  of the monolith give the whole-finger bending under 1 N tendon tension and the stress
  concentration at each joint under 0.1 N, which makes joint-web thickness the single
  knob linking servo torque to bend angle. Eliminating assembly removes the joints
  and adhesive bonds that otherwise fail first, at the cost of any independent joint
  control.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence:
- monolithic three-joint tendon-driven soft gripper finger, TPU, FDM, Lee 2026
- monolithic low-cost prosthetic hand fingers with an embedded metamaterial force
  sensor, TPU90, FDM, Hamdan 2024
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: tendon tension, full-finger bending test
  min: 1.0
  max: 1.0
  unit: N
  note: Lee 2026 FEA load case for overall bending
- name: tendon tension, individual joint test
  min: 0.1
  max: 0.1
  unit: N
  note: Lee 2026 per-joint stress-distribution load case
- name: joints per monolithic finger
  min: 3
  max: 3
  unit: count
- name: fingers driven by one servo
  min: 1
  max: 3
  unit: count
  note: three fingers in a radial gripper actuated by a single servo through fishing-line
    tendons (Lee 2026)
- name: fingers per gripper
  min: 3
  max: 5
  unit: count
  note: three-finger radial on the arm platform (Lee 2026); five-finger monolithic
    print (Hamdan 2024)
- name: constitutive model of the print
  min: null
  max: null
  unit: null
  note: Mooney-Rivlin hyperelastic TPU used for the FEA in Lee 2026
- name: assembly steps
  min: 0
  max: 0
  unit: count
  note: monolithic single-piece print, stated to remove assembly and its failure points
references:
- doi: 10.1109/icmre69538.2026.11533947
  arxiv: null
  title: Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight
    Manipulation
  year: 2026
  resolved: true
- doi: 10.1109/aset60340.2024.10708741
  arxiv: null
  title: 'Innovating Accessibility: Development of a Low-Cost 3D Printed Soft Robotic
    Prosthetic Hand with Integrated Metamaterial for Enhanced Sensory Feedback'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: closest are ''Cable-underactuated soft bending finger'', ''Monolithic
  compliant-jointed soft finger'', ''Antagonistic dual-tendon underactuated finger''
  and ''Bifurcated tendon wrap cascade''; the distinctive claims kept here are the
  1 N / 0.1 N hyperelastic load cases, the one-servo-three-finger radial count, and
  that the print is intentionally sensor-free. Hamdan 2024 is joined here only because
  it prints the same monolithic TPU90 tendon finger concept with an embedded metamaterial
  force sensor, which overlaps ''Self-sensing monolithic flexure finger joint'' and
  the library brick pad_pocket (Hall taxel pocket) - it is a sensing variant, and
  its abstract gives no lattice geometry, so it is not a separate card. Neither abstract
  states a finger length, joint diameter or web thickness: bio_scale_mm is the mammalian
  digit being imitated (estimated) and print_scale_mm 50-90 mm is my proposal for
  a one-piece printed finger brick on a cobot gripper. Both are 2024-2026 IEEE conference
  items whose full text I did not have, so the FEA has not been checked against experiment.'
provenance:
  query: InMoov hand MG996R servo tendon printed
  seed: v024
  source: s2
  worker: v024
  batch: 2
---

# Monolithic TPU tendon finger

Organism: Mammalia (three-joint digit with compliant interphalangeal joints; stated by the source only as bio-inspired).

Structure. A whole three-joint finger printed as one monolithic thermoplastic polyurethane piece with its tendon path inside it, no assembly; three such fingers mounted radially on a robotic arm platform and pulled by fishing-line tendons.

Function. Wraps and passively conforms to cylinders, spheres, cubes and irregular objects under a single pull, for lightweight manipulation without per-joint control or sensors.

Mechanism. One servo tensions the fishing-line tendons of the three fingers, and the printed joint webs bend in sequence under that pull, so the finger takes the object's shape instead of a fixed profile. Hyperelastic finite-element models (Mooney-Rivlin) of the monolith give the whole-finger bending under 1 N tendon tension and the stress concentration at each joint under 0.1 N, which makes joint-web thickness the single knob linking servo torque to bend angle. Eliminating assembly removes the joints and adhesive bonds that otherwise fail first, at the cost of any independent joint control.

Scale: organism 70 to 110 mm; proposed brick 50 to 90 mm.

FDM evidence:
- monolithic three-joint tendon-driven soft gripper finger, TPU, FDM, Lee 2026
- monolithic low-cost prosthetic hand fingers with an embedded metamaterial force sensor, TPU90, FDM, Hamdan 2024

References:
- Design and Characterization of a Tendon-Driven Soft Robotic Gripper for Lightweight Manipulation (2026), doi:10.1109/icmre69538.2026.11533947
- Innovating Accessibility: Development of a Low-Cost 3D Printed Soft Robotic Prosthetic Hand with Integrated Metamaterial for Enhanced Sensory Feedback (2024), doi:10.1109/aset60340.2024.10708741

Notes. Overlap: closest are 'Cable-underactuated soft bending finger', 'Monolithic compliant-jointed soft finger', 'Antagonistic dual-tendon underactuated finger' and 'Bifurcated tendon wrap cascade'; the distinctive claims kept here are the 1 N / 0.1 N hyperelastic load cases, the one-servo-three-finger radial count, and that the print is intentionally sensor-free. Hamdan 2024 is joined here only because it prints the same monolithic TPU90 tendon finger concept with an embedded metamaterial force sensor, which overlaps 'Self-sensing monolithic flexure finger joint' and the library brick pad_pocket (Hall taxel pocket) - it is a sensing variant, and its abstract gives no lattice geometry, so it is not a separate card. Neither abstract states a finger length, joint diameter or web thickness: bio_scale_mm is the mammalian digit being imitated (estimated) and print_scale_mm 50-90 mm is my proposal for a one-piece printed finger brick on a cobot gripper. Both are 2024-2026 IEEE conference items whose full text I did not have, so the FEA has not been checked against experiment.
