---
id: blk_bend_and_shorten_cable_joint_column
name: Bend-and-shorten cable joint column
organism: Octopoda and Elephantidae hydrostatic arm (analogy proposed by this scout;
  Tang 2025 attributes its inspiration to origami, not to an animal)
structure: 'A stack of identical origami joint modules threaded by an internal cable
  set, which Tang calls a cable-supported embedded structure rather than a solid core
  with cables strapped outside it. Gong 2025 builds the same idea with a rigid origami
  skeleton carrying flexible gasbag backbones, and both stack modules to length: five
  for Tang''s continuum demonstrator, two for its wrist orthosis, six for Gong''s
  hyper-redundant arm.'
function: A hydrostatic arm with a non-stretchable sheath does not only curve, it
  shortens while curving, which is how an octopus draws load toward the body or a
  trunk pulls an object in. Tang's module gives the same two actions on one skeleton,
  bending and contraction, where a conventional non-stretchable continuum robot has
  only bending.
mechanism: 'Each module rotates only about its facet lines, so off-axis cable tension
  tilts the stack into an arc while axial cable tension folds the modules closed and
  shortens the whole column; the paper reports 33.87% maximum contraction and a 95.71
  degree bending angle. Module count is the design knob rather than the module shape:
  five modules made the arm, and the same two modules made a wrist with 76.45 degrees
  of flexion-extension and 53.66 degrees of radial-ulnar deviation. Gong adds the
  stiffness dimension by driving extension, contraction and bending from separate
  sources, so a co-contracted column holds load against gravity while an unloaded
  one stays passive and conformable.'
bio_scale_mm:
- 45.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- pneumatic
- passive
parameters:
- name: joint modules per column
  min: 2
  max: 5
  unit: count
  note: two modules form Tang 2025's wrist orthosis, five its continuum demonstrator;
    Gong 2025 uses six, and Tang notes that adding joints changes how many fingers
    a gripper built on the module can carry
- name: maximum contraction
  min: 0
  max: 33.87
  unit: '%'
  note: of column length, no-load case in Tang 2025; load state reported separately
    but not quantified in the abstract
- name: maximum bending angle
  min: 0
  max: 95.71
  unit: deg
  note: Tang 2025, five-module column
- name: wrist flexion-extension curvature
  min: 0
  max: 76.45
  unit: deg
  note: two-module column used as a wrist (Tang 2025)
- name: wrist radial-ulnar deviation curvature
  min: 0
  max: 53.66
  unit: deg
  note: same two-module column about the second axis (Tang 2025)
- name: module outer diameter
  min: null
  max: null
  unit: null
  note: no physical size in the abstract; must be pulled from the full text before
    any drawing (Wiley OA pdf at doi 10.1002/aisy.202500520)
- name: cable offset from neutral axis
  min: null
  max: null
  unit: null
  note: Tang 2025 predicts deformation from cable contraction and joint parameters,
    so this offset sets the bend-per-tension slope; value not in the abstract
- name: deploy to fold ratio
  min: null
  max: null
  unit: ratio
  note: Gong 2025 reports a large deploy/fold ratio and a large stiffness range without
    numbers in the abstract
references:
- doi: 10.1002/aisy.202500520
  arxiv: null
  title: An Origami‐Inspired Cable‐Driven Continuum Robot
  year: 2025
  resolved: true
- doi: 10.1109/tmrb.2025.3527713
  arxiv: null
  title: A Novel Deployable and Stiffness-Variable Homecare Hyper-Redundant Robot
    Based on the Origami Mechanism
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'The biological framing is mine, not the source''s: Tang 2025 motivates itself
  with origami and with the limits of non-stretchable-skeleton continuum robots, and
  I am reading that non-stretchable sheath as the hydrostatic-arm constraint. If the
  curator wants strict bio-anchoring, treat this as an origami card and drop the organism
  claim. Overlaps blk_log_spiral (octopus trunk and elephant trunk bending chain)
  by adding the contraction degree of freedom that log_spiral does not carry, and
  overlaps the batch-0 beaded-string and brittle-star segment bricks on the module-stack
  idea; it also feeds the palm hub, since Tang states finger count follows joint count.
  bio_scale_mm is a guess: neither source reports a physical module size in the abstract,
  so 45-120 mm is scaled from a two-module column wrapping a human wrist and is not
  evidence. Confidence is low because both papers are abstract-only here, both rely
  at least partly on gasbag or pneumatic action, and the purely cable-driven version
  is the one worth a brick. Two follow-ups the curator should price in: Tang is open
  access at the Wiley pdfdirect link and would give the missing module dimensions
  and cable offsets, and Gong''s variable-stiffness claim probably deserves its own
  stiffness-switching card if the full text quantifies the stiffness range.'
provenance:
  query: origami wrist joint robot
  seed: s150
  source: s2
  worker: s150
  batch: 1
---

# Bend-and-shorten cable joint column

Organism: Octopoda and Elephantidae hydrostatic arm (analogy proposed by this scout; Tang 2025 attributes its inspiration to origami, not to an animal).

Structure. A stack of identical origami joint modules threaded by an internal cable set, which Tang calls a cable-supported embedded structure rather than a solid core with cables strapped outside it. Gong 2025 builds the same idea with a rigid origami skeleton carrying flexible gasbag backbones, and both stack modules to length: five for Tang's continuum demonstrator, two for its wrist orthosis, six for Gong's hyper-redundant arm.

Function. A hydrostatic arm with a non-stretchable sheath does not only curve, it shortens while curving, which is how an octopus draws load toward the body or a trunk pulls an object in. Tang's module gives the same two actions on one skeleton, bending and contraction, where a conventional non-stretchable continuum robot has only bending.

Mechanism. Each module rotates only about its facet lines, so off-axis cable tension tilts the stack into an arc while axial cable tension folds the modules closed and shortens the whole column; the paper reports 33.87% maximum contraction and a 95.71 degree bending angle. Module count is the design knob rather than the module shape: five modules made the arm, and the same two modules made a wrist with 76.45 degrees of flexion-extension and 53.66 degrees of radial-ulnar deviation. Gong adds the stiffness dimension by driving extension, contraction and bending from separate sources, so a co-contracted column holds load against gravity while an unloaded one stays passive and conformable.

Scale: organism 45 to 120 mm; proposed brick 40 to 120 mm.

References:
- An Origami‐Inspired Cable‐Driven Continuum Robot (2025), doi:10.1002/aisy.202500520
- A Novel Deployable and Stiffness-Variable Homecare Hyper-Redundant Robot Based on the Origami Mechanism (2025), doi:10.1109/tmrb.2025.3527713

Notes. The biological framing is mine, not the source's: Tang 2025 motivates itself with origami and with the limits of non-stretchable-skeleton continuum robots, and I am reading that non-stretchable sheath as the hydrostatic-arm constraint. If the curator wants strict bio-anchoring, treat this as an origami card and drop the organism claim. Overlaps blk_log_spiral (octopus trunk and elephant trunk bending chain) by adding the contraction degree of freedom that log_spiral does not carry, and overlaps the batch-0 beaded-string and brittle-star segment bricks on the module-stack idea; it also feeds the palm hub, since Tang states finger count follows joint count. bio_scale_mm is a guess: neither source reports a physical module size in the abstract, so 45-120 mm is scaled from a two-module column wrapping a human wrist and is not evidence. Confidence is low because both papers are abstract-only here, both rely at least partly on gasbag or pneumatic action, and the purely cable-driven version is the one worth a brick. Two follow-ups the curator should price in: Tang is open access at the Wiley pdfdirect link and would give the missing module dimensions and cable offsets, and Gong's variable-stiffness claim probably deserves its own stiffness-switching card if the full text quantifies the stiffness range.
