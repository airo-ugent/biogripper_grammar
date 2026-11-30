---
id: blk_rotational_layer_jamming_printed_finger
name: Rotational layer jamming printed finger
organism: No organism cited; the sandwich-jamming relative is sized to human IP and
  MCP finger joints
structure: A soft finger whose body contains an integrated set of layers that jam
  by rotating against each other rather than by being squeezed normal to their faces,
  all inside an outer chamber that is evacuated. The layers are printed inside the
  finger body in one step and the sealing chamber is cast over them in a second step.
function: Keeps a bending finger soft to conform, then rigid enough to carry a load
  through a moving arm, which is the case that ordinary layer jamming loses as the
  layers slide out of each other.
mechanism: Conventional layer jamming stiffens less as travel grows because the flat
  layers slip; rotating the layers engages their edges, so the stack locks at larger
  deformations. The gripper has a main framework plus three identical variable-stiffness
  fingers, and held 360 g while the arm accelerated up to 7 m/s^2. The stiffened finger
  also stops the object drifting during high-speed motion, i.e. it buys grasp robustness
  rather than peak stiffness.
bio_scale_mm:
- 40.0
- 100.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Soft finger body with jamming layers printed directly by multimaterial 3D printing,
  outer vacuum chamber by mould casting, process not stated as filament, Zhu et al.
  2023
actuation:
- vacuum
- pneumatic
parameters:
- name: number of fingers
  min: 3
  max: 3
  unit: count
  note: framework plus three identical variable-stiffness fingers
- name: maximum grasped mass
  min: 360
  max: 360
  unit: g
  note: mounted on a robotic arm
- name: maximum robust arm acceleration
  min: 7
  max: 7
  unit: m/s^2
  note: 'the headline claim: stiffness during motion, not static hold'
- name: layer rotation engagement angle
  min: null
  max: null
  unit: deg
  note: not in abstract; this is the parameter that makes the mechanism rotational
- name: fabrication steps
  min: 2
  max: 2
  unit: count
  note: print body with layers, then cast outer chamber - the sealing problem for
    a printed jamming brick
- name: chamber wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; governs achievable vacuum and the brick's bend radius
references:
- doi: 10.1089/soro.2022.0232
  arxiv: null
  title: A Variable Stiffness Soft Gripper Based on Rotational Layer Jamming
  year: 2023
  resolved: true
tags:
- stiffen
- grasp
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: same family as cross-layer jamming finger body above and as jamming_string;
  it earns its own card for two things those lack - a rotational (edge-engaging) layer
  geometry that fights the slip-driven loss of stiffening, and an explicit two-step
  build (print the layers into the body, cast the sealing chamber) that is the practical
  recipe for any vacuum jamming brick here. SCALING: bio_scale_mm is assigned human
  finger scale, not source-reported; print_scale_mm is one printed finger, 30-90 mm,
  which is what a segment-plus-chamber brick would be. DOUBTS: abstract only, no open-access
  text in this batch, so layer pitch, rotation travel and vacuum level are unknown;
  ''multimaterial 3D printing'' is not identified as filament and is therefore recorded
  under other_print_evidence, not fdm_evidence; the bending route (pneumatic network
  or tendon) is not stated, pneumatic is the likely one from the soft-finger wording.
  INSTRUCTIONS IN TEXT: none.'
provenance:
  query: fibre jamming variable stiffness finger
  seed: s034
  source: s2
  worker: s034
  batch: 1
---

# Rotational layer jamming printed finger

Organism: No organism cited; the sandwich-jamming relative is sized to human IP and MCP finger joints.

Structure. A soft finger whose body contains an integrated set of layers that jam by rotating against each other rather than by being squeezed normal to their faces, all inside an outer chamber that is evacuated. The layers are printed inside the finger body in one step and the sealing chamber is cast over them in a second step.

Function. Keeps a bending finger soft to conform, then rigid enough to carry a load through a moving arm, which is the case that ordinary layer jamming loses as the layers slide out of each other.

Mechanism. Conventional layer jamming stiffens less as travel grows because the flat layers slip; rotating the layers engages their edges, so the stack locks at larger deformations. The gripper has a main framework plus three identical variable-stiffness fingers, and held 360 g while the arm accelerated up to 7 m/s^2. The stiffened finger also stops the object drifting during high-speed motion, i.e. it buys grasp robustness rather than peak stiffness.

Scale: organism 40 to 100 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- Soft finger body with jamming layers printed directly by multimaterial 3D printing, outer vacuum chamber by mould casting, process not stated as filament, Zhu et al. 2023

References:
- A Variable Stiffness Soft Gripper Based on Rotational Layer Jamming (2023), doi:10.1089/soro.2022.0232

Notes. OVERLAP: same family as cross-layer jamming finger body above and as jamming_string; it earns its own card for two things those lack - a rotational (edge-engaging) layer geometry that fights the slip-driven loss of stiffening, and an explicit two-step build (print the layers into the body, cast the sealing chamber) that is the practical recipe for any vacuum jamming brick here. SCALING: bio_scale_mm is assigned human finger scale, not source-reported; print_scale_mm is one printed finger, 30-90 mm, which is what a segment-plus-chamber brick would be. DOUBTS: abstract only, no open-access text in this batch, so layer pitch, rotation travel and vacuum level are unknown; 'multimaterial 3D printing' is not identified as filament and is therefore recorded under other_print_evidence, not fdm_evidence; the bending route (pneumatic network or tendon) is not stated, pneumatic is the likely one from the soft-finger wording. INSTRUCTIONS IN TEXT: none.
