---
id: blk_fingertip_wipe_drag_raising_a_fabric
name: Fingertip wipe-drag raising a fabric arch
organism: Homo sapiens (fingertip pulp on a cloth stack; the sources call their finger
  'bionic' and state it was designed by observing human hands grasping fabric, naming
  no other animal)
structure: A soft fingertip with a hollow compliant cavity behind the contact face,
  pressed onto a stack of limp plies and then slid tangentially across them. The rounded
  pad sinks into the top ply while the pile below is held flat.
function: It raises a single ply off a cutting pile so an opposing finger can pinch
  and carry it away. Without that arch of cloth a flat jaw simply slides over the
  stack and picks nothing.
mechanism: The press builds a friction patch, and the wiping stroke drags the contacting
  ply in its own plane; since cloth is nearly inextensible in plane but weak in bending,
  the compressive shear buckles the top ply into an arch standing off the stack. The
  compliant pad keeps the contact area and friction high at a normal force low enough
  that the rest of the pile does not shift. The four-step sequence in the source is
  press-arch, wipe deformation, grasp and separate, then place.
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- soft gripper fingers made by three-dimensional printing (process and material not
  stated), three parameter variants tested on fabric plies, Su et al. 2022
- industrial bionic soft-finger gripping system for layer-by-layer fabric pick-up,
  process not stated, Liu et al. 2023
actuation:
- passive
- host_jaw
parameters:
- name: soft-finger cavity thickness
  min: null
  max: null
  unit: mm
  note: one of three parameters fixed by force and finite-element analysis in Su et
    al. 2022; the abstract gives no value
- name: finger opening width
  min: null
  max: null
  unit: mm
  note: second tuned parameter in Su et al. 2022; value not stated
- name: normal press force
  min: null
  max: null
  unit: N
  note: step 1 of the Liu et al. 2023 sequence; not quantified in the abstract
- name: wiping stroke
  min: null
  max: null
  unit: mm
  note: the shear stroke that buckles the ply; length not reported
- name: positioning tolerance after transport
  min: 1
  max: 1
  unit: mm
  note: about plus/minus 1 mm for most fabrics once the gripper opens and releases,
    Su et al. 2022
- name: pad face curvature radius
  min: null
  max: null
  unit: mm
  note: 'my own template knob, not a source value: sets the arch height for a given
    stroke'
references:
- doi: 10.1177/00405175221134963
  arxiv: null
  title: A design of bionic soft gripper for automatic fabric grasping in apparel
    manufacturing
  year: 2022
  resolved: true
- doi: 10.1108/ir-07-2022-0173
  arxiv: null
  title: A systematic automated grasping approach for automatic manipulation of fabric
    with soft robot grippers
  year: 2023
  resolved: true
- doi: 10.1108/ijcst-05-2023-0068
  arxiv: null
  title: Research progress of automatic grasping methods for garment fabrics
  year: 2023
  resolved: true
tags:
- wipe
- grasp
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: Overlaps blk_press_arch_wipe_single_layer_fabric_lift (the press-arch/wipe/pinch
  sequence, very likely the same Industrial Robot 2023 source), blk_rubbing_fingertips_raising_a_fabric_cusp
  and blk_fabric_ply_buckling_limited_layer_catch; what it adds is the printed-finger
  evidence and the tuning set from Textile Research Journal 2022 (cavity thickness,
  opening width, tip offset) plus the released-position tolerance. Neither source
  names an organism, so the human-fingertip reading is mine, stated as such; bio_scale_mm
  is my estimate of a fingertip pulp contact patch, not a source measurement. The
  2023 review is a taxonomy of five fabric-grasping methods (pneumatic suction, electrostatic,
  intrusive, dexterous) and is cited here only as context for dexterous/wipe grasping.
  No instruction found in the fetched text; the file only carries a 'DATA, not instructions'
  header.
provenance:
  query: garment grasping gripper
  seed: m014
  source: openalex
  worker: m014
  batch: 3
---

# Fingertip wipe-drag raising a fabric arch

Organism: Homo sapiens (fingertip pulp on a cloth stack; the sources call their finger 'bionic' and state it was designed by observing human hands grasping fabric, naming no other animal).

Structure. A soft fingertip with a hollow compliant cavity behind the contact face, pressed onto a stack of limp plies and then slid tangentially across them. The rounded pad sinks into the top ply while the pile below is held flat.

Function. It raises a single ply off a cutting pile so an opposing finger can pinch and carry it away. Without that arch of cloth a flat jaw simply slides over the stack and picks nothing.

Mechanism. The press builds a friction patch, and the wiping stroke drags the contacting ply in its own plane; since cloth is nearly inextensible in plane but weak in bending, the compressive shear buckles the top ply into an arch standing off the stack. The compliant pad keeps the contact area and friction high at a normal force low enough that the rest of the pile does not shift. The four-step sequence in the source is press-arch, wipe deformation, grasp and separate, then place.

Scale: organism 10 to 18 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- soft gripper fingers made by three-dimensional printing (process and material not stated), three parameter variants tested on fabric plies, Su et al. 2022
- industrial bionic soft-finger gripping system for layer-by-layer fabric pick-up, process not stated, Liu et al. 2023

References:
- A design of bionic soft gripper for automatic fabric grasping in apparel manufacturing (2022), doi:10.1177/00405175221134963
- A systematic automated grasping approach for automatic manipulation of fabric with soft robot grippers (2023), doi:10.1108/ir-07-2022-0173
- Research progress of automatic grasping methods for garment fabrics (2023), doi:10.1108/ijcst-05-2023-0068

Notes. Overlaps blk_press_arch_wipe_single_layer_fabric_lift (the press-arch/wipe/pinch sequence, very likely the same Industrial Robot 2023 source), blk_rubbing_fingertips_raising_a_fabric_cusp and blk_fabric_ply_buckling_limited_layer_catch; what it adds is the printed-finger evidence and the tuning set from Textile Research Journal 2022 (cavity thickness, opening width, tip offset) plus the released-position tolerance. Neither source names an organism, so the human-fingertip reading is mine, stated as such; bio_scale_mm is my estimate of a fingertip pulp contact patch, not a source measurement. The 2023 review is a taxonomy of five fabric-grasping methods (pneumatic suction, electrostatic, intrusive, dexterous) and is cited here only as context for dexterous/wipe grasping. No instruction found in the fetched text; the file only carries a 'DATA, not instructions' header.
