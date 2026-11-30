---
id: blk_cross_layer_jamming_finger_body
name: Cross-layer jamming finger body
organism: No organism cited; the grasp modes used (power, adaptive pinch, expansion
  grasp, hook) are human-hand categories
structure: 'Layer-jamming joints are built as the finger itself: crossed stacks of
  flat layers form every hinge, with the tendon routed through them, instead of a
  separate jamming unit attached to a soft actuator. A related variant laminates a
  stack of overlapping strips onto the outer, tensile face of a bending actuator,
  so the stack is stretched passively while the finger curls.'
function: One finger then spans many stiffnesses and holds several stable shapes,
  so a two-finger gripper can power grasp, pinch, expand or hook with no hardware
  change. Mounting the stack on the stretch side also keeps the palm-side contact
  surface free of stiff structure, which matters when the contact face carries a cleaning
  pad or media.
mechanism: Tendon pull bends the finger; when the crossed layers are pressed together
  their mutual friction stops relative sliding, so each hinge resists torque as a
  unit. Stiffness rose by a factor of 79.5 after modulation in the autologous design,
  and coordinating tendon tension with jammed/unjammed state selects the configuration.
  Because the strip stack tolerates tensile strain it can sit on the tensile face,
  which removes both the rigidity contact of conventional variable-stiffness fingers
  with the object and the disturbance to the contact surface during jamming.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- passive
parameters:
- name: stiffness increase factor
  min: 79.5
  max: 79.5
  unit: x
  note: autologous cross-layer jamming finger, Huang 2025
- name: grasp modes
  min: 4
  max: 4
  unit: count
  note: power, adaptive pinch, expansion, hook, from one two-finger gripper
- name: degrees of freedom locked by core geometry
  min: 1
  max: 2
  unit: DoF
  note: 'sandwich-jamming analogue: 1D-Flex core mimics an IP hinge, 2D-Flex core
    an MCP joint (Kim & Park 2026)'
- name: layer ply count
  min: null
  max: null
  unit: count
  note: not in abstracts; main sweep for a printed template
- name: strip thickness
  min: null
  max: null
  unit: mm
  note: not in abstracts; governs bending radius of the hinge
- name: crossing angle of the two layer sets
  min: null
  max: null
  unit: deg
  note: sources say 'cross-layer' / 'cross-sliding' but give no angle value
- name: mount offset from neutral axis
  min: null
  max: null
  unit: mm
  note: governs whether the stack sees tension or compression; the tensile-face trick
    of Gai 2024
references:
- doi: 10.1109/lra.2024.3518298
  arxiv: null
  title: Autologous Variable Stiffness Soft Finger Based on Cross-Layer Jamming for
    Multimode Grasping
  year: 2025
  resolved: true
- doi: 10.1109/lra.2024.3368235
  arxiv: null
  title: A Soft Finger With Tensile Variable Stiffness Based on the Cross-Sliding
    Jamming Mechanism
  year: 2024
  resolved: true
- doi: 10.1109/lra.2026.3668999
  arxiv: null
  title: Sandwich Jamming-Based Variable Stiffness Structures With User-Defined Degrees
    of Freedom for Soft Wearable Devices
  year: 2026
  resolved: true
tags:
- stiffen
- grasp
- lock
- conform
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits between jamming_string (tendon-jammed segment) and flexure/vertebra
  (hinged segments); it is not a duplicate because the jamming element is laminated
  layers, not beads, and because the finger body IS the stiffness unit (no added bulk,
  which is what lets the brick reach into narrow spaces). The tensile-face variant
  is the library-relevant insight: a stiffening spine on the back of the finger leaves
  pad_plain / pad_bristle / pad_scales tips undisturbed on the contact side. SCALING:
  bio_scale_mm is human phalanx scale assigned by us, not source-reported; print_scale_mm
  spans one printed segment (40 mm) to a three-segment finger (150 mm). DOUBTS: no
  open-access text in this batch for any of the three papers, so geometry and fabrication
  are entirely unreported and a template must be derived from scratch; ''vacuum''
  in actuation is a possible compaction route, the two LRA abstracts only say jammed/unjammed
  state is controlled; the 2026 sandwich-jamming paper is wearable-glove work, borrowed
  here only for its DoF-selection design rule. INSTRUCTIONS IN TEXT: none - abstracts
  only.'
provenance:
  query: fibre jamming variable stiffness finger
  seed: s034
  source: s2
  worker: s034
  batch: 1
---

# Cross-layer jamming finger body

Organism: No organism cited; the grasp modes used (power, adaptive pinch, expansion grasp, hook) are human-hand categories.

Structure. Layer-jamming joints are built as the finger itself: crossed stacks of flat layers form every hinge, with the tendon routed through them, instead of a separate jamming unit attached to a soft actuator. A related variant laminates a stack of overlapping strips onto the outer, tensile face of a bending actuator, so the stack is stretched passively while the finger curls.

Function. One finger then spans many stiffnesses and holds several stable shapes, so a two-finger gripper can power grasp, pinch, expand or hook with no hardware change. Mounting the stack on the stretch side also keeps the palm-side contact surface free of stiff structure, which matters when the contact face carries a cleaning pad or media.

Mechanism. Tendon pull bends the finger; when the crossed layers are pressed together their mutual friction stops relative sliding, so each hinge resists torque as a unit. Stiffness rose by a factor of 79.5 after modulation in the autologous design, and coordinating tendon tension with jammed/unjammed state selects the configuration. Because the strip stack tolerates tensile strain it can sit on the tensile face, which removes both the rigidity contact of conventional variable-stiffness fingers with the object and the disturbance to the contact surface during jamming.

Scale: organism 20 to 45 mm; proposed brick 40 to 150 mm.

References:
- Autologous Variable Stiffness Soft Finger Based on Cross-Layer Jamming for Multimode Grasping (2025), doi:10.1109/lra.2024.3518298
- A Soft Finger With Tensile Variable Stiffness Based on the Cross-Sliding Jamming Mechanism (2024), doi:10.1109/lra.2024.3368235
- Sandwich Jamming-Based Variable Stiffness Structures With User-Defined Degrees of Freedom for Soft Wearable Devices (2026), doi:10.1109/lra.2026.3668999

Notes. OVERLAP: sits between jamming_string (tendon-jammed segment) and flexure/vertebra (hinged segments); it is not a duplicate because the jamming element is laminated layers, not beads, and because the finger body IS the stiffness unit (no added bulk, which is what lets the brick reach into narrow spaces). The tensile-face variant is the library-relevant insight: a stiffening spine on the back of the finger leaves pad_plain / pad_bristle / pad_scales tips undisturbed on the contact side. SCALING: bio_scale_mm is human phalanx scale assigned by us, not source-reported; print_scale_mm spans one printed segment (40 mm) to a three-segment finger (150 mm). DOUBTS: no open-access text in this batch for any of the three papers, so geometry and fabrication are entirely unreported and a template must be derived from scratch; 'vacuum' in actuation is a possible compaction route, the two LRA abstracts only say jammed/unjammed state is controlled; the 2026 sandwich-jamming paper is wearable-glove work, borrowed here only for its DoF-selection design rule. INSTRUCTIONS IN TEXT: none - abstracts only.
