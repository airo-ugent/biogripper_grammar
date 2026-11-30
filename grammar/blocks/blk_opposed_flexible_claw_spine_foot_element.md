---
id: blk_opposed_flexible_claw_spine_foot_element
name: Opposed flexible claw-spine foot element
organism: Serica orientalis (Asian leaf beetle) foot, scaled to a robot foot element
structure: 'An array of claw-spine elements carried on both faces of a foot, each
  element an S-shaped compliant beam made of two hardness regions: a hard front section
  that does the catching and a softer elastic rear section that takes the deformation.
  The arrays on the two sides act in bilateral opposition, rigid tips on flexible
  roots.'
function: Holds a climbing foot against brick or grit under gravity, supplying the
  tangential force for the next step and releasing cleanly when the foot is lifted,
  without any suction or magnet.
mechanism: 'Each tip catches a microprotrusion; the inward normal force at that contact
  produces a moment that presses the tip in harder as the load grows, while the compliant
  rear decouples tangential and normal stiffness so the element can be pulled free
  instead of jamming. Bilateral opposed arrays share the load across asperities that
  are randomly distributed, and the model defines a stable-attachment criterion plus
  a safe window for frame displacement. Measured per-foot attachment: 0.62, 0.54 and
  0.61 N on 60-, 80- and 120-grit sandpaper, and 0.92 N horizontal / 0.99 N vertical
  on brick; a companion optimised claw-spine anchoring device (cable tension the dominant
  design variable) reached 38.2514 N.'
bio_scale_mm:
- 0.05
- 1.0
print_scale_mm:
- 15.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: substrate abrasive grit
  min: 60
  max: 120
  unit: grit
  note: the three sandpapers tested in the attachment-force rig
- name: attachment force on grit
  min: 0.54
  max: 0.62
  unit: N
  note: 60/80/120-grit gave 0.62/0.54/0.61 N in the stable stage
- name: attachment force on brick
  min: 0.92
  max: 0.99
  unit: N
  note: horizontal and vertical brick surfaces
- name: optimised anchoring force
  min: 0.0
  max: 38.25
  unit: N
  note: upper figure from the particle-swarm-optimised claw-spine device of Wu 2026
- name: compliant rear-section length
  min: 5.0
  max: 20.0
  unit: mm
  note: proposed for a single-material TPU print of the S-shaped soft section
- name: tip engagement depth / catchable asperity
  min: 0.2
  max: 2.0
  unit: mm
  note: proposed; the optimisation constrained the spine tip to catch a microprotrusion
    before the surface's indentation hardness was exceeded
- name: elements per side
  min: 4
  max: 16
  unit: '-'
  note: bilateral opposed arrays; the count is not stated in the text portion I read
- name: hard-to-soft section stiffness ratio
  min: null
  max: null
  unit: null
  note: the built element used two materials of different hardness; durometers were
    not in the portion I read
references:
- doi: 10.3390/biomimetics11080549
  arxiv: null
  title: Tribological Behavior and Attachment Force Regulation of Bioinspired Claw–Spines
  year: 2026
  resolved: true
- doi: 10.1155/ijae/3377692
  arxiv: null
  title: Simulation Analysis on Influential Factors of the Anchoring Force of Claw‐Spine
    Attachment Device
  year: 2026
  resolved: true
tags:
- adhere
- lock
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'The most brick-shaped card of the seed: a tendon-loaded, passively releasing
  claw-spine pad that could be printed as one part (hard hook as a thick PETG insert
  or a dense-printed TPU rib, soft S-root as thin TPU walls) and mounted on a fingertip
  that must hold on grout, brick, and a coarse cloth. Pairs naturally with the tendon/lock
  family (ratchet, jamming_string) because engagement and release are driven by cable
  tension, and with dxl_wrist for keeping the array normal to a curved wall. Not a
  duplicate of anything in the library - pad_scales is friction anisotropy, this is
  positive interlocking. Evidence caveats: I read only the first 20,000 characters
  of the Biomimetics full text (introduction and section 2), which describes the S-shaped
  two-material element and the test platform but never states how it was manufactured,
  and the truncated portion contains no millimetre dimensions; the companion paper
  is simulation plus a ground test rig. So both print-evidence lists are empty by
  the ''never infer the process'' rule, and every un-sourced number above is marked
  proposed. The Biomimetics paper also cites scale-dependent claw-spine arrays and
  orientation studies (their refs 27-28) and NASA claw-spine planetary robots (refs
  24-25) that I could not retrieve and therefore did not cite. Forces are per-element
  or per-foot with preload conditions I could not read, so treat them as order-of-magnitude.'
provenance:
  query: insect claw interlocking rough surface attachment
  seed: s114
  source: s2
  worker: s114
  batch: 1
---

# Opposed flexible claw-spine foot element

Organism: Serica orientalis (Asian leaf beetle) foot, scaled to a robot foot element.

Structure. An array of claw-spine elements carried on both faces of a foot, each element an S-shaped compliant beam made of two hardness regions: a hard front section that does the catching and a softer elastic rear section that takes the deformation. The arrays on the two sides act in bilateral opposition, rigid tips on flexible roots.

Function. Holds a climbing foot against brick or grit under gravity, supplying the tangential force for the next step and releasing cleanly when the foot is lifted, without any suction or magnet.

Mechanism. Each tip catches a microprotrusion; the inward normal force at that contact produces a moment that presses the tip in harder as the load grows, while the compliant rear decouples tangential and normal stiffness so the element can be pulled free instead of jamming. Bilateral opposed arrays share the load across asperities that are randomly distributed, and the model defines a stable-attachment criterion plus a safe window for frame displacement. Measured per-foot attachment: 0.62, 0.54 and 0.61 N on 60-, 80- and 120-grit sandpaper, and 0.92 N horizontal / 0.99 N vertical on brick; a companion optimised claw-spine anchoring device (cable tension the dominant design variable) reached 38.2514 N.

Scale: organism 0.05 to 1 mm; proposed brick 15 to 80 mm.

References:
- Tribological Behavior and Attachment Force Regulation of Bioinspired Claw–Spines (2026), doi:10.3390/biomimetics11080549
- Simulation Analysis on Influential Factors of the Anchoring Force of Claw‐Spine Attachment Device (2026), doi:10.1155/ijae/3377692

Notes. The most brick-shaped card of the seed: a tendon-loaded, passively releasing claw-spine pad that could be printed as one part (hard hook as a thick PETG insert or a dense-printed TPU rib, soft S-root as thin TPU walls) and mounted on a fingertip that must hold on grout, brick, and a coarse cloth. Pairs naturally with the tendon/lock family (ratchet, jamming_string) because engagement and release are driven by cable tension, and with dxl_wrist for keeping the array normal to a curved wall. Not a duplicate of anything in the library - pad_scales is friction anisotropy, this is positive interlocking. Evidence caveats: I read only the first 20,000 characters of the Biomimetics full text (introduction and section 2), which describes the S-shaped two-material element and the test platform but never states how it was manufactured, and the truncated portion contains no millimetre dimensions; the companion paper is simulation plus a ground test rig. So both print-evidence lists are empty by the 'never infer the process' rule, and every un-sourced number above is marked proposed. The Biomimetics paper also cites scale-dependent claw-spine arrays and orientation studies (their refs 27-28) and NASA claw-spine planetary robots (refs 24-25) that I could not retrieve and therefore did not cite. Forces are per-element or per-foot with preload conditions I could not read, so treat them as order-of-magnitude.
