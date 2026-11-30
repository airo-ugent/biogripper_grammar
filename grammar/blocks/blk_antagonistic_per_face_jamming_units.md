---
id: blk_antagonistic_per_face_jamming_units
name: Antagonistic per-face jamming units finger
organism: Vertebrata (abstracted agonist-antagonist muscle pair across a limb joint;
  the co-contraction stiffening strategy of Homo sapiens fingers)
structure: Two separate jamming stacks, one on each face of a single finger, each
  paired with its own bending actuator, so each direction of bend has its own independent
  stiffening element instead of one sleeve around the whole finger.
function: 'It lets the finger pick which degree of freedom is locked: one face can
  be held stiff while the other stays compliant, giving four distinct motion/stiffness
  states in a two-DoF finger and letting the same digit be soft for placing and rigid
  for pushing or scraping.'
mechanism: 'Pressurising one actuator bends the finger and simultaneously loads the
  lamina stack on that face, so bending and locking come from one input; the opposite-face
  stack stays untensioned and free to shear. Because the two stacks sit either side
  of the neutral axis, the arrangement behaves like antagonistic co-contraction: whichever
  line is driven fixes that direction of bend. The source reports a two-DoF finger
  with an integrated layer-jamming unit in each of its top and bottom actuators, with
  controlled bending angle and stiffness.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Two-DoF finger printed in one pass on an Objet350 Connex with a layer-jamming unit
  integrated into each of the two pneumatic actuators, no separate casting, Zhu 2018
actuation:
- pneumatic
parameters:
- name: jamming units per finger
  min: 2
  max: 2
  unit: count
  note: 'from source: one per actuator, top and bottom'
- name: independently switchable stiffness channels
  min: 1
  max: 2
  unit: count
  note: from source (two actuators, four achieved motions)
- name: distance of each stack from neutral axis
  min: 1.5
  max: 8
  unit: mm
  note: proposed; sets how strongly the stack is compressed per degree of bend
- name: finger length
  min: 40
  max: 90
  unit: mm
  note: proposed cobot-finger scale; source gives none
- name: finger thickness
  min: 10
  max: 30
  unit: mm
  note: proposed, must house two stacks plus two actuator walls
- name: bend angle range
  min: 0
  max: 90
  unit: degrees
  note: source reports bending-angle experiments, values not in the abstract
- name: locked:free stiffness ratio
  min: null
  max: null
  unit: ratio
  note: not quantified in the abstract, only 'increased with the aid of the layer
    jamming mechanism'
- name: achieved discrete motion states
  min: 4
  max: 4
  unit: count
  note: 'from source: four finger motions reported'
references:
- doi: 10.1109/mecatronics.2018.8495838
  arxiv: null
  title: A 3D printed Two DoF Soft Robotic Finger With Variable Stiffness
  year: 2018
  resolved: true
tags:
- stiffen
- lock
- grasp
- conform
- reach
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: the antagonistic-stiffness idea is already carried by blk_antagonistic_co_contraction_finger,
  blk_balanced_two_tendon_stiffness_control, blk_regional_stiffening_patches_select
  and blk_elephant_trunk_active_envelope_stiffness, and the joint-selective locking
  by blk_bird_tendon_lock. The new content is narrow but real: a printed embodiment
  where the two antagonistic stiffening elements are frictional jamming stacks rather
  than tensioned cables, so stiffness switching and bending share one input. Split
  from the first card because the mechanism being claimed is the per-DoF arrangement,
  not the lamina stack. Same caveats as the first card: abstract only, prototype size
  not reported, no FDM evidence anywhere in this seed''s hits, and no source-driven
  tendon or servo actuation. bio_scale_mm equals print_scale_mm by the same ''no organism
  reported'' convention flagged in the first card. Confidence lower than the first
  card because the two-stack layout in one finger is the part I could not check in
  a full text.'
provenance:
  query: tendon-actuated mechanical layer jamming without vacuum 3D printed
  seed: j011
  source: s2
  worker: j011
  batch: 3
---

# Antagonistic per-face jamming units finger

Organism: Vertebrata (abstracted agonist-antagonist muscle pair across a limb joint; the co-contraction stiffening strategy of Homo sapiens fingers).

Structure. Two separate jamming stacks, one on each face of a single finger, each paired with its own bending actuator, so each direction of bend has its own independent stiffening element instead of one sleeve around the whole finger.

Function. It lets the finger pick which degree of freedom is locked: one face can be held stiff while the other stays compliant, giving four distinct motion/stiffness states in a two-DoF finger and letting the same digit be soft for placing and rigid for pushing or scraping.

Mechanism. Pressurising one actuator bends the finger and simultaneously loads the lamina stack on that face, so bending and locking come from one input; the opposite-face stack stays untensioned and free to shear. Because the two stacks sit either side of the neutral axis, the arrangement behaves like antagonistic co-contraction: whichever line is driven fixes that direction of bend. The source reports a two-DoF finger with an integrated layer-jamming unit in each of its top and bottom actuators, with controlled bending angle and stiffness.

Scale: organism 40 to 90 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Two-DoF finger printed in one pass on an Objet350 Connex with a layer-jamming unit integrated into each of the two pneumatic actuators, no separate casting, Zhu 2018

References:
- A 3D printed Two DoF Soft Robotic Finger With Variable Stiffness (2018), doi:10.1109/mecatronics.2018.8495838

Notes. OVERLAP: the antagonistic-stiffness idea is already carried by blk_antagonistic_co_contraction_finger, blk_balanced_two_tendon_stiffness_control, blk_regional_stiffening_patches_select and blk_elephant_trunk_active_envelope_stiffness, and the joint-selective locking by blk_bird_tendon_lock. The new content is narrow but real: a printed embodiment where the two antagonistic stiffening elements are frictional jamming stacks rather than tensioned cables, so stiffness switching and bending share one input. Split from the first card because the mechanism being claimed is the per-DoF arrangement, not the lamina stack. Same caveats as the first card: abstract only, prototype size not reported, no FDM evidence anywhere in this seed's hits, and no source-driven tendon or servo actuation. bio_scale_mm equals print_scale_mm by the same 'no organism reported' convention flagged in the first card. Confidence lower than the first card because the two-stack layout in one finger is the part I could not check in a full text.
