---
id: blk_print_in_place_notched_tarsal_chain
name: Print-in-place notched tarsal chain
organism: Insect tarsus (source names insect tarsus only; the library's comparable
  printed chain is hornet tarsus, Vespidae)
structure: Five links joined by compliant notch joints cut into the wall at each joint
  line, printed as one TPU part with no assembly. A single cord runs the length of
  the chain and terminates distally; adhesive pads can be applied to the outer face
  of the links.
function: The animal's tarsal chain positions the pretarsus and its pads onto a surface
  and then unloads them. The printed chain curls around objects of different shape
  and size and springs back open when cord tension is released, and with pads added
  it holds on by adhesion as well as by wrap.
mechanism: 'Cord tension bends the notch joints in sequence so the chain wraps; the
  notched walls store the strain and are the return spring, so no elastic element
  is added. Because compliance comes from notch geometry rather than from a spring
  or a second material, the chain scales: the three printed sizes keep the same behaviour
  while covering different object weights and diameters.'
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence:
- Print-in-place one-piece five-segment tendon gripper (PiPTen), TPU, three sizes
  printed and compared by grasped object weight and size, Paderon 2025
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: notch-jointed links per chain
  min: 5
  max: 5
  unit: count
  note: five segments linked by compliant notch joints
- name: printed size variants
  min: 3
  max: 3
  unit: count
  note: three sizes evaluated; the abstract gives no dimensions, which is why the
    print scale below is a proposal
- name: notch joint wall thickness
  min: null
  max: null
  unit: null
  note: the parameter that sets both bending stiffness and the return force; value
    not in the abstract
- name: pad coverage on outer link faces
  min: null
  max: null
  unit: null
  note: adhesive pads are reported as an add-on that firm up the grasp, not sized
references:
- doi: 10.1109/robio66223.2025.11376158
  arxiv: null
  title: Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile
    Object Grasping
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
- lock
confidence: 0.9
status: merged
restricted: false
notes: 'Overlaps blk_hornet_tarsal_chain_with_sawtooth_pads (parked) and the flexure
  family''s blk_monolithic_tpu_tendon_finger and blk_printed_tpu_monolithic_flexure_finger.
  It is a second, independent insect-tarsus tendon chain and it carries what the parked
  hornet brick lacks: an explicit print-in-place TPU build at three scales with a
  grasp test at each. The scale ranges are my proposals, not source measurements -
  only the abstract was available for this hit, and neither bio nor print dimensions
  are reported in it.'
provenance:
  query: multistable 3D printed mechanism gripper tendon
  seed: j036
  source: s2
  worker: j036
  batch: 3
---

# Print-in-place notched tarsal chain

Organism: Insect tarsus (source names insect tarsus only; the library's comparable printed chain is hornet tarsus, Vespidae).

Structure. Five links joined by compliant notch joints cut into the wall at each joint line, printed as one TPU part with no assembly. A single cord runs the length of the chain and terminates distally; adhesive pads can be applied to the outer face of the links.

Function. The animal's tarsal chain positions the pretarsus and its pads onto a surface and then unloads them. The printed chain curls around objects of different shape and size and springs back open when cord tension is released, and with pads added it holds on by adhesion as well as by wrap.

Mechanism. Cord tension bends the notch joints in sequence so the chain wraps; the notched walls store the strain and are the return spring, so no elastic element is added. Because compliance comes from notch geometry rather than from a spring or a second material, the chain scales: the three printed sizes keep the same behaviour while covering different object weights and diameters.

Scale: organism 2 to 20 mm; proposed brick 40 to 140 mm.

FDM evidence:
- Print-in-place one-piece five-segment tendon gripper (PiPTen), TPU, three sizes printed and compared by grasped object weight and size, Paderon 2025

References:
- Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile Object Grasping (2025), doi:10.1109/robio66223.2025.11376158

Notes. Overlaps blk_hornet_tarsal_chain_with_sawtooth_pads (parked) and the flexure family's blk_monolithic_tpu_tendon_finger and blk_printed_tpu_monolithic_flexure_finger. It is a second, independent insect-tarsus tendon chain and it carries what the parked hornet brick lacks: an explicit print-in-place TPU build at three scales with a grasp test at each. The scale ranges are my proposals, not source measurements - only the abstract was available for this hit, and neither bio nor print dimensions are reported in it.
