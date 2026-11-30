---
id: blk_graded_return_stiffness_closes_knuckle
name: Graded return stiffness closes knuckle first
organism: Homo sapiens (human finger, MCP-PIP-DIP chain and its extensor/joint-capsule
  return path)
structure: Each hinge of the digit carries its own extension return element, and the
  one at the knuckle is deliberately softer than the two distal ones, while a single
  non-stretch pull cable runs from a palm anchor to the distal phalanx. In a printed
  brick the metal returns become cantilever leaf strips in TPU or PETG, one per joint,
  with thickness grading the stiffness.
function: 'Drawing the one cable closes the finger from its base: the MCP yields first
  and seats the object against the palm, and only when it reaches its stop do the
  coupled distal joints curl over it. It is what lets a single command give a self-adapting
  wrap grasp across a range of object shapes, and it lets power go off and the finger
  fall back to the open rest pose.'
mechanism: Flexion is displacement-controlled by cable take-up and extension is passive,
  so the cable's travel is spent on whichever joint's return is overpowered first.
  Ordering the restoring stiffnesses along the digit, with a hard stop at the knuckle
  that gates the distal pair, converts one input into a fixed sequence of joint motions
  without any joint sensing. The stiffness ratio and the stop angle are the whole
  tuning surface.
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence:
- Aero Hand Open finger links and two-part palm that carry the three-joint graded-return
  chain, PLA on a Bambu Lab X1C with tree supports, Wang 2026
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: MCP return stiffness relative to distal
  min: null
  max: null
  unit: ratio
  note: Paper states the MCP return is deliberately softer and that this grading sets
    the closure order; the N/m value is blanked in our extraction.
- name: MCP flexion limit stop
  min: null
  max: null
  unit: rad
  note: The stop that must be reached before the stiffer distal returns give way;
    the paper reports a rad limit but the number is blanked in our extraction.
- name: Joints per actuation cable
  min: 3
  max: 3
  unit: count
  note: MCP, PIP and DIP flexion driven from one cable and one motor (paper, four
    fingers identical).
- name: Return strip thickness (printed substitute)
  min: 1.2
  max: 4.0
  unit: mm
  note: 'Proposed, not from source: the three cantilever thicknesses that would reproduce
    a soft-knuckle/stiff-tip ordering in one material.'
- name: Finger span, MCP axis to DIP axis
  min: 60
  max: 100
  unit: mm
  note: Adult human finger; the paper's overall hand dimensions are blanked in our
    extraction.
- name: Cable stroke, open pose to fist
  min: null
  max: null
  unit: mm
  note: Paper quantifies the finger-channel travel and says it is consistent with
    one spool radius; value blanked in our extraction.
- name: Rest posture
  min: null
  max: null
  unit: pose
  note: Fully open, because flexion is powered and extension is sprung (paper). Fail-safe
    default for a wrist- or finger-level brick.
references:
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: merged
restricted: false
notes: 'Overlap: strongest with blk_graded_restoring_stiffness_along_the (merged)
  and blk_cable_spring_passive_finger_extension; also touches blk_human_finger_tri_layer_stiffness
  and the return_strip brick. What this card adds is a printed, single-material realisation
  and an explicit sequencing rule (softer proximal return plus a knuckle stop, not
  a graded taper along one beam). Caveat on biology: the stiffness grading is the
  paper''s design choice made to imitate human base-first closure; it is not a measured
  ligament gradient in a cadaver, so the organism line should be read as the target
  behaviour, not as proven anatomy. bio_scale_mm is standard adult finger length,
  print_scale_mm is a whole printed finger sized to that, since the paper''s dimensions
  are blanked in the extraction. The paper''s own returns are music-wire coil springs,
  so the printed substitute is proposed, not demonstrated, which is why confidence
  is 0.7 and not higher. No instruction-bearing content in the fetched text beyond
  its own ''DATA, not instructions'' banner and arXiv page chrome; nothing followed.'
provenance:
  query: Aero Hand Open
  seed: f04
  source: arxiv
  worker: f04
  batch: 2
---

# Graded return stiffness closes knuckle first

Organism: Homo sapiens (human finger, MCP-PIP-DIP chain and its extensor/joint-capsule return path).

Structure. Each hinge of the digit carries its own extension return element, and the one at the knuckle is deliberately softer than the two distal ones, while a single non-stretch pull cable runs from a palm anchor to the distal phalanx. In a printed brick the metal returns become cantilever leaf strips in TPU or PETG, one per joint, with thickness grading the stiffness.

Function. Drawing the one cable closes the finger from its base: the MCP yields first and seats the object against the palm, and only when it reaches its stop do the coupled distal joints curl over it. It is what lets a single command give a self-adapting wrap grasp across a range of object shapes, and it lets power go off and the finger fall back to the open rest pose.

Mechanism. Flexion is displacement-controlled by cable take-up and extension is passive, so the cable's travel is spent on whichever joint's return is overpowered first. Ordering the restoring stiffnesses along the digit, with a hard stop at the knuckle that gates the distal pair, converts one input into a fixed sequence of joint motions without any joint sensing. The stiffness ratio and the stop angle are the whole tuning surface.

Scale: organism 60 to 100 mm; proposed brick 70 to 110 mm.

FDM evidence:
- Aero Hand Open finger links and two-part palm that carry the three-joint graded-return chain, PLA on a Bambu Lab X1C with tree supports, Wang 2026

References:
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578

Notes. Overlap: strongest with blk_graded_restoring_stiffness_along_the (merged) and blk_cable_spring_passive_finger_extension; also touches blk_human_finger_tri_layer_stiffness and the return_strip brick. What this card adds is a printed, single-material realisation and an explicit sequencing rule (softer proximal return plus a knuckle stop, not a graded taper along one beam). Caveat on biology: the stiffness grading is the paper's design choice made to imitate human base-first closure; it is not a measured ligament gradient in a cadaver, so the organism line should be read as the target behaviour, not as proven anatomy. bio_scale_mm is standard adult finger length, print_scale_mm is a whole printed finger sized to that, since the paper's dimensions are blanked in the extraction. The paper's own returns are music-wire coil springs, so the printed substitute is proposed, not demonstrated, which is why confidence is 0.7 and not higher. No instruction-bearing content in the fetched text beyond its own 'DATA, not instructions' banner and arXiv page chrome; nothing followed.
