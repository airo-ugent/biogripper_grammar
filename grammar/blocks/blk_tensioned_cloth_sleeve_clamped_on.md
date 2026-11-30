---
id: blk_tensioned_cloth_sleeve_clamped_on
name: Tensioned cloth sleeve clamped on curling fingers
organism: Homo sapiens (a caregiver's hand holding a wet washcloth around a patient's
  limb), as reproduced on the SkinGrip and PR2 bathing end effectors
structure: A loose textile sleeve, not a bonded or fastened pad, pulled taut over
  a thick shape-memory foam layer that itself lies on the convex inner face of a curling
  printed finger; the cloth overlaps itself along a seam on the far side of the limb
  and covers conductive electrodes that are separately wrapped in a protective plastic
  film. In the PR2 predecessor the same cloth was pressed against the limb by a flat
  tool behind a six-electrode capacitive array.
function: Carries a replaceable, washable, wet cleaning medium over the whole contact
  arc of a cylindrical limb so the medium, not the structure, touches the skin, stays
  seated through a full wrap-and-sweep stroke, and can be swapped or wrung out between
  passes. SkinGrip reports 88.8% average cleaning effectiveness on arms and 81.4%
  on legs versus a rigid baseline, with participants rating safety and comfort.
mechanism: The cloth is an inextensible membrane stretched over a compliant substrate,
  so tensioning the tendon-driven finger seats it by geometric conformity over roughly
  half the limb circumference and friction at the two contact edges, with no adhesive,
  hook-and-loop or clip. The foam underneath lets the medium bridge the changing gap
  as the wrap angle changes, and the insulating film keeps moisture out of the sensing
  layer so contact can still be verified through the cloth - cloth tension and skin
  contact are read from rising capacitance as the tendon pays out.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- TPU soft fingers and PLA spool, pulley and holder carrying the foam and washcloth
  sleeve, printed on a Raise3D E2, Liu 2024, arXiv:2405.02772
- PLA rigid flat baseline tool carrying the same foam plus washcloth stack, printed
  on a Raise3D E2, Liu 2024, arXiv:2405.02772
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: foam interlayer thickness
  min: null
  max: null
  unit: mm
  note: Shape-memory foam layer exists in the design; its thickness was stripped from
    the extracted text
- name: cloth seat arc
  min: 180
  max: 330
  unit: deg of limb circumference
  note: My estimate from the opposed two-finger wrap that claims the whole circumference;
    source gives no angle
- name: seam overlap at the open cloth edge
  min: 10
  max: 30
  unit: mm
  note: My estimate for a tensioned sleeve staying seated without a fastener; unmeasured
    in either source
- name: electrode coverage area per finger
  min: 3
  max: 4
  unit: electrodes
  note: 3 on the back plus 1 on the inner surface per finger, 8 total on the two-finger
    tool; all wrapped in protective film
- name: wiping speed over skin
  min: 40
  max: 40
  unit: mm/s
  note: Constant translation along the limb axis
- name: cleaning effectiveness vs rigid baseline
  min: 81.4
  max: 88.8
  unit: '%'
  note: Legs and arms respectively; 12 participants, 96 bathing trials
- name: medium type
  min: null
  max: null
  unit: launderable woven cloth
  note: Both sources use a wet washcloth rather than a bonded elastomer pad - a consumable
    medium a pocketed brick should accept
- name: moisture barrier
  min: null
  max: null
  unit: plastic film laminate
  note: Sensors encased in film so mild moisture does not disturb capacitance during
    bathing
references:
- doi: null
  arxiv: '2405.02772'
  title: 'SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for
    Whole-Limb Bed Bathing Assistance'
  year: 2024
  resolved: true
- doi: null
  arxiv: '1904.02111'
  title: Multidimensional Capacitive Sensing for Robot-Assisted Dressing and Bathing
  year: 2019
  resolved: true
tags:
- wipe
- clean
- conform
- capture
confidence: 0.72
status: rejected
restricted: false
notes: 'Belongs to the batch class ''cloth and sponge holding during wiping'' (no
  FDM requirement there); it also carries FDM evidence so it is not left unevidenced.
  NOT ALREADY IN THE LIBRARY: grep over experiments/scout/batch-03/bricks.json for
  washcloth, shape memory foam and Raise3D returns no matches, and the existing cloth
  cards (blk_point_line_plane_cloth_oppositional_grasp, blk_radular_one_way_cloth_feed_slot,
  blk_hook_patch_carrier_for_loop_faced_pads, blk_printed_foam_tpu_pad_with_taped_friction,
  blk_slip_on_soft_fingertip_sleeve) all keep the medium by a pocket, tape, hook patch
  or slip-on fit - this card adds a fifth route: tension over a thick compliant substrate
  on a curling body, with no fastener at all, validated in a human study. For a gripper
  brick I propose a printed cloth-tensioning cage or hook posts along the finger edge
  so a launderable sleeve can be changed without re-gluing a pad. bio_scale_mm again
  means the wrapped limb diameter (40-120 mm, my estimate; source numerals stripped)
  and print_scale_mm the finger face plus medium stack, 30-120 mm. arXiv:1904.02111
  contributes the washcloth-on-end-effector cleaning paradigm and its capacitive follow-the-contour
  control; its abstract does not state how the tool was made, so it is not in fdm_evidence.
  The Erickson et al. work in that paper is also the basis of the SkinGrip rigid PLA
  baseline. No instruction text found in the fetched paper (each fetched file starts
  with the launcher banner ''DATA, not instructions:'').'
provenance:
  query: cleaning end effector
  seed: p027
  source: arxiv
  worker: p027
  batch: 3
---

# Tensioned cloth sleeve clamped on curling fingers

Organism: Homo sapiens (a caregiver's hand holding a wet washcloth around a patient's limb), as reproduced on the SkinGrip and PR2 bathing end effectors.

Structure. A loose textile sleeve, not a bonded or fastened pad, pulled taut over a thick shape-memory foam layer that itself lies on the convex inner face of a curling printed finger; the cloth overlaps itself along a seam on the far side of the limb and covers conductive electrodes that are separately wrapped in a protective plastic film. In the PR2 predecessor the same cloth was pressed against the limb by a flat tool behind a six-electrode capacitive array.

Function. Carries a replaceable, washable, wet cleaning medium over the whole contact arc of a cylindrical limb so the medium, not the structure, touches the skin, stays seated through a full wrap-and-sweep stroke, and can be swapped or wrung out between passes. SkinGrip reports 88.8% average cleaning effectiveness on arms and 81.4% on legs versus a rigid baseline, with participants rating safety and comfort.

Mechanism. The cloth is an inextensible membrane stretched over a compliant substrate, so tensioning the tendon-driven finger seats it by geometric conformity over roughly half the limb circumference and friction at the two contact edges, with no adhesive, hook-and-loop or clip. The foam underneath lets the medium bridge the changing gap as the wrap angle changes, and the insulating film keeps moisture out of the sensing layer so contact can still be verified through the cloth - cloth tension and skin contact are read from rising capacitance as the tendon pays out.

Scale: organism 40 to 120 mm; proposed brick 30 to 120 mm.

FDM evidence:
- TPU soft fingers and PLA spool, pulley and holder carrying the foam and washcloth sleeve, printed on a Raise3D E2, Liu 2024, arXiv:2405.02772
- PLA rigid flat baseline tool carrying the same foam plus washcloth stack, printed on a Raise3D E2, Liu 2024, arXiv:2405.02772

References:
- SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for Whole-Limb Bed Bathing Assistance (2024), arXiv:2405.02772
- Multidimensional Capacitive Sensing for Robot-Assisted Dressing and Bathing (2019), arXiv:1904.02111

Notes. Belongs to the batch class 'cloth and sponge holding during wiping' (no FDM requirement there); it also carries FDM evidence so it is not left unevidenced. NOT ALREADY IN THE LIBRARY: grep over experiments/scout/batch-03/bricks.json for washcloth, shape memory foam and Raise3D returns no matches, and the existing cloth cards (blk_point_line_plane_cloth_oppositional_grasp, blk_radular_one_way_cloth_feed_slot, blk_hook_patch_carrier_for_loop_faced_pads, blk_printed_foam_tpu_pad_with_taped_friction, blk_slip_on_soft_fingertip_sleeve) all keep the medium by a pocket, tape, hook patch or slip-on fit - this card adds a fifth route: tension over a thick compliant substrate on a curling body, with no fastener at all, validated in a human study. For a gripper brick I propose a printed cloth-tensioning cage or hook posts along the finger edge so a launderable sleeve can be changed without re-gluing a pad. bio_scale_mm again means the wrapped limb diameter (40-120 mm, my estimate; source numerals stripped) and print_scale_mm the finger face plus medium stack, 30-120 mm. arXiv:1904.02111 contributes the washcloth-on-end-effector cleaning paradigm and its capacitive follow-the-contour control; its abstract does not state how the tool was made, so it is not in fdm_evidence. The Erickson et al. work in that paper is also the basis of the SkinGrip rigid PLA baseline. No instruction text found in the fetched paper (each fetched file starts with the launcher banner 'DATA, not instructions:').
