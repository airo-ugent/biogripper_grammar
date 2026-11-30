---
id: blk_claw_role_is_assigned_not_inherited
name: Claw role is assigned, not inherited
organism: Homarus americanus and Homarus gammarus (Homaridae), the paired chelipeds
  and their closer muscles
structure: Neither the placement nor the handedness of the crusher claw is genetically
  fixed. At stage 4 the two closer muscles are nearly symmetric, both containing short-
  and long-sarcomere fibres in the same regional pattern, and one only becomes a cutter
  by stage 6 while the other converts to a crusher around stages 13 to 15, the change
  tracking the loss of the ability of the claws to reverse roles rather than the external
  appearance.
function: One part type serves either role, and an animal can even end up with two
  crushers, as in the bilaterally crusher-bearing lobsters and in the regenerated
  pair where the former nipper side grew back a full crusher. For a gripper kit this
  argues for a single mirrored finger blank that becomes the coarse wrap finger or
  the fine force clamp finger depending on the tip it carries.
mechanism: 'Both blanks start identical and the role is committed in use, through
  the load path the working claw keeps, so the difference between the two fingers
  of a chela pair is an insert-scale difference and not a different part. A printed
  version keeps the two blanks identical apart from a mirror plane and assigns the
  role at the tip: a ribbed crusher face on one, a smooth compliant anvil or a bristle-tuft
  carrier on the other, so four copies of one part build a cloth clamp, a two-rib-face
  sponge clamp, or a wrap finger paired with a clamp finger. The same blank then re-tasks
  between the cloth, sponge and brush media without changing the finger or the tendon
  routing.'
bio_scale_mm:
- 11.0
- 92.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- servo
- passive
parameters:
- name: mirror-identical blanks per gripper
  min: 2
  max: 4
  unit: count
  note: proposal; the point of the brick is one part in two roles
- name: blank length
  min: 60
  max: 110
  unit: mm
  note: proposal for a cobot finger
- name: tip insert pocket width
  min: 8
  max: 16
  unit: mm
  note: proposal
- name: insert snap engagement
  min: 0.3
  max: 1.0
  unit: mm
  note: proposal for TPU 95A on a PETG blank
- name: role variants per blank
  min: 2
  max: 3
  unit: count
  note: crusher face, compliant anvil, bristle-tuft carrier
- name: pivot offset from the clamp face
  min: 8
  max: 25
  unit: mm
  note: proposal; short offset gives the force-biased crusher, long offset the excursion-biased
    cutter
- name: cloth stack thickness held
  min: 3
  max: 10
  unit: mm
  note: proposal from eight plies of about 0.4 mm microfibre; the brief gives no thickness
references:
- doi: 10.2307/1540774
  arxiv: null
  title: DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS.
    III. TRANSFORMATION TO DIMORPHIC MUSCLES IN JUVENILES.
  year: 1978
  resolved: true
- doi: 10.1002/jez.1402070104
  arxiv: null
  title: Physiological asymmetry in the bilateral crusher claws of a lobster
  year: 1979
  resolved: true
- doi: 10.1007/bf02161860
  arxiv: null
  title: The regeneration of two »crusher-claws« following the amputation of the normal
    asymmetrical chelæ of the lobster (homarus americanus)
  year: 1906
  resolved: true
- doi: 10.1002/neu.480231006
  arxiv: null
  title: 'Claw asymmetry in lobsters: case study in developmental neuroethology.'
  year: 1992
  resolved: true
tags:
- grasp
- wrap
- wipe
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Strongest printable claim in the seed and the most mechanical: one mirrored
  part, several roles. Overlap: blk_modular_palm_with_adjustable_digit_bases, blk_swappable_printed_thumb_angle_insert
  and blk_rotatable_thumb_with_swap_in_base already cover swap-in tip angles, and
  the finger_root family is where the curator will want to place this; the new content
  is the biological warrant that the two fingers of one pair may be identical parts
  assigned different roles, which those bricks do not carry. The Govind and Lang 1979
  and Govind 1992 hits are cited from their titles only (empty abstracts); the bilateral-crusher
  statement rests on the title plus Emmel 1906, where a nipper-side cheliped regenerated
  as a full crusher. Not made a card of its own: the autotomy-and-regrow evidence
  in Emmel 1906 (both chelipeds autotomously removed, complete claws regrown) restates
  blk_autotomy_plane_sacrificial_breakage and the autotomy plane is only the method
  in that paper, so a releasable-tip variant belongs there rather than here. bio_scale_mm
  is carapace length as reported (11 to 13 mm juveniles to 92 mm at three years, Wickins
  1986); the abstracts give no chela length, and the stage numbers 4, 6, 13 to 15
  are moult stages, not sizes.'
provenance:
  query: lobster crusher pincer claw morphology
  seed: m024
  source: s2
  worker: m024
  batch: 3
---

# Claw role is assigned, not inherited

Organism: Homarus americanus and Homarus gammarus (Homaridae), the paired chelipeds and their closer muscles.

Structure. Neither the placement nor the handedness of the crusher claw is genetically fixed. At stage 4 the two closer muscles are nearly symmetric, both containing short- and long-sarcomere fibres in the same regional pattern, and one only becomes a cutter by stage 6 while the other converts to a crusher around stages 13 to 15, the change tracking the loss of the ability of the claws to reverse roles rather than the external appearance.

Function. One part type serves either role, and an animal can even end up with two crushers, as in the bilaterally crusher-bearing lobsters and in the regenerated pair where the former nipper side grew back a full crusher. For a gripper kit this argues for a single mirrored finger blank that becomes the coarse wrap finger or the fine force clamp finger depending on the tip it carries.

Mechanism. Both blanks start identical and the role is committed in use, through the load path the working claw keeps, so the difference between the two fingers of a chela pair is an insert-scale difference and not a different part. A printed version keeps the two blanks identical apart from a mirror plane and assigns the role at the tip: a ribbed crusher face on one, a smooth compliant anvil or a bristle-tuft carrier on the other, so four copies of one part build a cloth clamp, a two-rib-face sponge clamp, or a wrap finger paired with a clamp finger. The same blank then re-tasks between the cloth, sponge and brush media without changing the finger or the tendon routing.

Scale: organism 11 to 92 mm; proposed brick 60 to 110 mm.

References:
- DEVELOPMENT OF THE DIMORPHIC CLAW CLOSER MUSCLES OF THE LOBSTER HOMARUS AMERICANUS. III. TRANSFORMATION TO DIMORPHIC MUSCLES IN JUVENILES. (1978), doi:10.2307/1540774
- Physiological asymmetry in the bilateral crusher claws of a lobster (1979), doi:10.1002/jez.1402070104
- The regeneration of two »crusher-claws« following the amputation of the normal asymmetrical chelæ of the lobster (homarus americanus) (1906), doi:10.1007/bf02161860
- Claw asymmetry in lobsters: case study in developmental neuroethology. (1992), doi:10.1002/neu.480231006

Notes. Strongest printable claim in the seed and the most mechanical: one mirrored part, several roles. Overlap: blk_modular_palm_with_adjustable_digit_bases, blk_swappable_printed_thumb_angle_insert and blk_rotatable_thumb_with_swap_in_base already cover swap-in tip angles, and the finger_root family is where the curator will want to place this; the new content is the biological warrant that the two fingers of one pair may be identical parts assigned different roles, which those bricks do not carry. The Govind and Lang 1979 and Govind 1992 hits are cited from their titles only (empty abstracts); the bilateral-crusher statement rests on the title plus Emmel 1906, where a nipper-side cheliped regenerated as a full crusher. Not made a card of its own: the autotomy-and-regrow evidence in Emmel 1906 (both chelipeds autotomously removed, complete claws regrown) restates blk_autotomy_plane_sacrificial_breakage and the autotomy plane is only the method in that paper, so a releasable-tip variant belongs there rather than here. bio_scale_mm is carapace length as reported (11 to 13 mm juveniles to 92 mm at three years, Wickins 1986); the abstracts give no chela length, and the stage numbers 4, 6, 13 to 15 are moult stages, not sizes.
