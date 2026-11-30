---
id: blk_tarsal_pad_inset_for_printed_finger
name: Tarsal pad inset for printed finger
organism: Insecta tarsus (the source names no species or family; the multi-segmented
  tarsus with terminal adhesive pads is a class-level insect design, and the pad identification
  is my own reading)
structure: A one-piece finger of five segments joined by compliant notch hinges that
  localise bending, printed in TPU and pulled by a tendon, with adhesive pads attached
  on its outer surface. Three sizes of the same finger geometry were printed.
function: In an insect the tarsus and its pads put friction and adhesion on the substrate
  at the end of a leg so the animal can hold on; in the printed finger the pads raise
  adhesion so objects are held firmly, and the segmented compliant body lets one finger
  wrap shapes across a wide size range.
mechanism: Tendon pull bends the segments at the notch hinges and the elastic strain
  energy stored in the TPU returns the finger when the tendon is released, so the
  part rebounds without a spring. Because the compliance is printed rather than assembled,
  the same geometry works scaled up or down, and the surface pads add normal-direction
  adhesion so sustained shear is carried at the interface instead of by joint stiffness.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 'PiPTen: one-piece print-in-place tendon-actuated gripper in TPU, five segments
  with compliant notch joints, adhesive pads added on the surface, printed in three
  sizes, Paderon et al. 2025 (the abstract says only ''3D-printed using thermoplastic
  polyurethane (TPU)'' and never names the process, so per the no-inference rule it
  is not in fdm_evidence even though print-in-place TPU is material extrusion in practice;
  the curator may reclassify)'
actuation:
- tendon
- passive
parameters:
- name: segments per finger
  min: 5
  max: 5
  unit: count
  note: the printed finger is five segments linked by notch joints
- name: notch hinge geometry
  min: null
  max: null
  unit: mm
  note: the compliant notch joint is where bending occurs; no width, depth or radius
    reaches the abstract
- name: printed finger size series
  min: 3
  max: 3
  unit: sizes
  note: three sizes were printed and compared by object weight and size; the values
    are not given in the abstract and are the main thing to recover before this is
    templated
- name: pad attachment per segment
  min: null
  max: null
  unit: null
  note: '''attaching adhesive pads on its surface'' - the source gives no pad material,
    footprint or coverage, and does not say whether pads are printed, stuck or pressed
    in'
- name: scale factor between finger sizes
  min: null
  max: null
  unit: '-'
  note: the source claims the compliant design scales, which is the interesting measurement
    we could reproduce cheaply; no ratio is reported in the abstract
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
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the library already has the biology side of this in force - blk_beetle_hairy_tarsal_adhesive_pad
  (bricks.json:794), blk_ladybird_beetle_tarsal_setae_pad (:2612), blk_insect_claw_frictional_self_lock_on
  (:2456), plus blk_compliant_insect_tarsal_wrist, blk_zoned_directional_tarsal_pads
  and blk_claw_seta_hybrid_tarsal_tip - and the print side in blk_assembly_free_printed_tpu_finger_joints
  (:4766), blk_monolithic_tpu_tendon_finger (:6578) and blk_kirigami_cut_pattern_finger_shell.
  Its contribution is a 2025 print-in-place insect-tarsus finger that states pads
  added to a printed TPU finger increase holding, and a size-scaling claim. Honest
  limits: the abstract names no species, so this card is weak zoology grounding and
  should not be promoted for the m-class without a real tarsus citation; it carries
  no FDM word at all, so the mechanism class requirement is met by the sibling cards
  in this file, not by it. bio_scale_mm [0.5, 5.0] is my order-of-magnitude estimate
  for an insect tarsomere with its pad region from general insect morphology, not
  a source figure; print_scale_mm 40-120 mm is my proposal spanning a small finger
  through a cobot-scale finger. No fetched full text existed for this seed, so no
  embedded instruction banner was seen.'
provenance:
  query: TPU microstructured pad friction 3D printed gripper
  seed: g009
  source: s2
  worker: g009
  batch: 3
---

# Tarsal pad inset for printed finger

Organism: Insecta tarsus (the source names no species or family; the multi-segmented tarsus with terminal adhesive pads is a class-level insect design, and the pad identification is my own reading).

Structure. A one-piece finger of five segments joined by compliant notch hinges that localise bending, printed in TPU and pulled by a tendon, with adhesive pads attached on its outer surface. Three sizes of the same finger geometry were printed.

Function. In an insect the tarsus and its pads put friction and adhesion on the substrate at the end of a leg so the animal can hold on; in the printed finger the pads raise adhesion so objects are held firmly, and the segmented compliant body lets one finger wrap shapes across a wide size range.

Mechanism. Tendon pull bends the segments at the notch hinges and the elastic strain energy stored in the TPU returns the finger when the tendon is released, so the part rebounds without a spring. Because the compliance is printed rather than assembled, the same geometry works scaled up or down, and the surface pads add normal-direction adhesion so sustained shear is carried at the interface instead of by joint stiffness.

Scale: organism 0.5 to 5 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- PiPTen: one-piece print-in-place tendon-actuated gripper in TPU, five segments with compliant notch joints, adhesive pads added on the surface, printed in three sizes, Paderon et al. 2025 (the abstract says only '3D-printed using thermoplastic polyurethane (TPU)' and never names the process, so per the no-inference rule it is not in fdm_evidence even though print-in-place TPU is material extrusion in practice; the curator may reclassify)

References:
- Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile Object Grasping (2025), doi:10.1109/robio66223.2025.11376158

Notes. Overlap: the library already has the biology side of this in force - blk_beetle_hairy_tarsal_adhesive_pad (bricks.json:794), blk_ladybird_beetle_tarsal_setae_pad (:2612), blk_insect_claw_frictional_self_lock_on (:2456), plus blk_compliant_insect_tarsal_wrist, blk_zoned_directional_tarsal_pads and blk_claw_seta_hybrid_tarsal_tip - and the print side in blk_assembly_free_printed_tpu_finger_joints (:4766), blk_monolithic_tpu_tendon_finger (:6578) and blk_kirigami_cut_pattern_finger_shell. Its contribution is a 2025 print-in-place insect-tarsus finger that states pads added to a printed TPU finger increase holding, and a size-scaling claim. Honest limits: the abstract names no species, so this card is weak zoology grounding and should not be promoted for the m-class without a real tarsus citation; it carries no FDM word at all, so the mechanism class requirement is met by the sibling cards in this file, not by it. bio_scale_mm [0.5, 5.0] is my order-of-magnitude estimate for an insect tarsomere with its pad region from general insect morphology, not a source figure; print_scale_mm 40-120 mm is my proposal spanning a small finger through a cobot-scale finger. No fetched full text existed for this seed, so no embedded instruction banner was seen.
