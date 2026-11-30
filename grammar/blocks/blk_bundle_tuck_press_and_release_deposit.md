---
id: blk_bundle_tuck_press_and_release_deposit
name: Bundle tuck press-and-release deposit
organism: Taeniopygia guttata (zebra finch), nesting male; tucking recorded in Passeriformes
  generally
structure: The bill closes along its whole length over a slack bundle of fine strands
  (cotton, coir, shredded stem), the keratin tomia and the soft tongue pressing the
  bundle against the palate rather than pinching it at the tip. Head and neck then
  drive the bundle forward into the wall or lining of the nest.
function: 'It converts a carried load into built structure: loose material brought
  in from the ground is deposited and packed into the wall or cup instead of being
  dragged back out. It is the step that lets one grip, not several, place a whole
  mouthful of fine media.'
mechanism: Hold is friction distributed along a long pinch, so strands can feed a
  little inside the grip while the load is pushed forward, and the grip need not be
  the strongest the bill can make. Pushing the bundle past the tip bends the strands
  so they store elastic energy; opening the bill on the far side of the wall lets
  them spring back and stay wedged. The hold therefore has to be releasable under
  axial push, which is the opposite requirement from a grip that must not slip.
bio_scale_mm:
- 8.0
- 14.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- tendon
- passive
parameters:
- name: pinch face length along the grip
  min: 15
  max: 60
  unit: mm
  note: proposed print range; long friction pinch, not a tip pinch. Sources give no
    dimension.
- name: bundle diameter held (gape capacity)
  min: 5
  max: 30
  unit: mm
  note: proposed; set by the media wad or folded cloth the gripper must carry and
    release.
- name: release aperture when open
  min: 2
  max: 12
  unit: mm
  note: proposed; enough for spring-back strands or a cloth edge to slip out under
    forward push.
- name: tomial ridge pitch across the pinch face
  min: 0.8
  max: 3
  unit: mm
  note: proposed; cross-ridges grip the bundle without stripping individual fibres,
    cf. zebra finch carrying of cotton string (Sugasawa fig. 1b).
- name: ridge height on the grip face
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed; printable in TPU, keep low so the face still conforms to a wad.
- name: press stroke (head/neck thrust analogue)
  min: 20
  max: 80
  unit: mm
  note: proposed; the deposit needs travel past the tip, so the pad overhangs its
    mount.
references:
- doi: 10.1098/rspb.2020.3184
  arxiv: null
  title: Object manipulation without hands
  year: 2021
  resolved: true
- doi: 10.1093/icb/icaa108
  arxiv: null
  title: Neural circuits underlying nest building in male zebra finches.
  year: 2020
  resolved: true
- doi: 10.1111/1749-4877.12744
  arxiv: null
  title: Nest complexity correlates with larger brain size but smaller body mass across
    bird species.
  year: 2023
  resolved: true
tags:
- grasp
- conform
- capture
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Edwards 2020 separates material carrying, deposition, tucking and tugging
  as distinct motor actions (c-fos in LS, AMV, ASt and cerebellar folia track each),
  which is the evidence that placing material is a primitive in its own right, not
  the tail of the carry. Li 2023 is cited only for framing (nest-structure complexity
  as a measure of ability to work material into shape); it contributes no geometry.
  Overlap: complements blk_beak_pinch_and_draw_fibre_stripping (draw-through, keeps
  holding) and blk_point_line_plane_cloth_oppositional_grasp (holds cloth, does not
  release it); the press-then-release deposit step is in neither, and blk_gather_lip_and_absorbent_wiper_body
  is the nearest wiping-side relative. Also relevant to blk_bill_made_tuck_stitch_fastener,
  whose tuck is a stitch rather than a bulk deposit. bio_scale_mm is my estimate for
  a whole zebra finch bill; no cited source reports bill dimensions. Doubt: Sugasawa''s
  text is truncated at 20k characters, so I have the grip and sensing sections but
  not the closing robotics section, and I found no printed bill analogue there or
  elsewhere in this seed. Print scale chosen as a TPU fingertip pad on one phalanx
  so the pinch face is replaceable, because Sugasawa reports bill-trimmed chickens
  cutting foraging rate by 80 percent, i.e. this grip face is wear-limited and should
  be a consumable brick.'
provenance:
  query: bird beak manipulation nest material
  seed: m012
  source: s2
  worker: m012
  batch: 3
---

# Bundle tuck press-and-release deposit

Organism: Taeniopygia guttata (zebra finch), nesting male; tucking recorded in Passeriformes generally.

Structure. The bill closes along its whole length over a slack bundle of fine strands (cotton, coir, shredded stem), the keratin tomia and the soft tongue pressing the bundle against the palate rather than pinching it at the tip. Head and neck then drive the bundle forward into the wall or lining of the nest.

Function. It converts a carried load into built structure: loose material brought in from the ground is deposited and packed into the wall or cup instead of being dragged back out. It is the step that lets one grip, not several, place a whole mouthful of fine media.

Mechanism. Hold is friction distributed along a long pinch, so strands can feed a little inside the grip while the load is pushed forward, and the grip need not be the strongest the bill can make. Pushing the bundle past the tip bends the strands so they store elastic energy; opening the bill on the far side of the wall lets them spring back and stay wedged. The hold therefore has to be releasable under axial push, which is the opposite requirement from a grip that must not slip.

Scale: organism 8 to 14 mm; proposed brick 40 to 90 mm.

References:
- Object manipulation without hands (2021), doi:10.1098/rspb.2020.3184
- Neural circuits underlying nest building in male zebra finches. (2020), doi:10.1093/icb/icaa108
- Nest complexity correlates with larger brain size but smaller body mass across bird species. (2023), doi:10.1111/1749-4877.12744

Notes. Edwards 2020 separates material carrying, deposition, tucking and tugging as distinct motor actions (c-fos in LS, AMV, ASt and cerebellar folia track each), which is the evidence that placing material is a primitive in its own right, not the tail of the carry. Li 2023 is cited only for framing (nest-structure complexity as a measure of ability to work material into shape); it contributes no geometry. Overlap: complements blk_beak_pinch_and_draw_fibre_stripping (draw-through, keeps holding) and blk_point_line_plane_cloth_oppositional_grasp (holds cloth, does not release it); the press-then-release deposit step is in neither, and blk_gather_lip_and_absorbent_wiper_body is the nearest wiping-side relative. Also relevant to blk_bill_made_tuck_stitch_fastener, whose tuck is a stitch rather than a bulk deposit. bio_scale_mm is my estimate for a whole zebra finch bill; no cited source reports bill dimensions. Doubt: Sugasawa's text is truncated at 20k characters, so I have the grip and sensing sections but not the closing robotics section, and I found no printed bill analogue there or elsewhere in this seed. Print scale chosen as a TPU fingertip pad on one phalanx so the pinch face is replaceable, because Sugasawa reports bill-trimmed chickens cutting foraging rate by 80 percent, i.e. this grip face is wear-limited and should be a consumable brick.
