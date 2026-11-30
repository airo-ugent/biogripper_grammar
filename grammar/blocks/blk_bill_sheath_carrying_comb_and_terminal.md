---
id: blk_bill_sheath_carrying_comb_and_terminal
name: Bill sheath carrying comb and terminal nail
organism: Anatidae (ducks, geese, swans); rhamphothecal lamellae reconstructed as
  ancestral in Anseriformes and vestigial in Anhimidae
structure: 'The working surfaces sit in a thin layer of skin over a flattened, blunt-tipped
  bony core: a nail at the tip of the maxilla and the fine marginal lamellae are carried
  by that same sheath rather than being skeletal parts.'
function: Gives the bird a tough contact lip to press and crop with, plus a filter
  comb along the same edge, without thickening the skeleton behind either of them.
mechanism: The stiff terminal lip takes the normal load against the substrate while
  the thin skin behind it bends, so the comb deflects locally and the lip keeps its
  shape; the two are one continuous part, so there is no joint or fastener to fail
  at the working edge. As a brick this maps to a rigid printed lip integral to a soft
  sleeve that carries the bristles and slips over the finger core, making the whole
  working face a cheap replaceable part instead of a worn-out finger. Nothing in these
  sources describes the sheath being shed or renewed, so 'replaceable' is my engineering
  mapping, not a biological claim.
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: sleeve wall thickness
  min: 1.2
  max: 3.0
  unit: mm
  note: Proposed; FDM minimum for a TPU sleeve that survives being pressed on a curved
    surface
- name: terminal lip thickness
  min: 2
  max: 5
  unit: mm
  note: Proposed; thicker than the sleeve so the lip, not the comb, bears on the substrate
- name: lip set-back from the comb
  min: 0
  max: 6
  unit: mm
  note: Proposed; 0 means the comb runs right up to the lip
- name: sleeve coverage along the finger
  min: 15
  max: 50
  unit: mm
  note: Proposed; the anatid sheath covers the whole bill, a printed sleeve only needs
    the distal working region
- name: retention feature height on the sleeve bore
  min: 0.4
  max: 1.2
  unit: mm
  note: Proposed snap ridge; sources give no attachment geometry
- name: lip to sleeve hardness contrast
  min: 3
  unit: Shore scale steps
  max: 25
  note: Proposed, e.g. 95A or PETG lip over 60-80A sleeve; the biology shows a hard
    nail in a soft sheath without stating values
references:
- doi: 10.1515/orhu-2017-0004
  arxiv: null
  title: The cranial morphometrics of the wildfowl (Anatidae)
  year: 2017
  resolved: true
- doi: 10.1371/journal.pone.0278737
  arxiv: null
  title: 'A new Paleogene fossil and a new dataset for waterfowl (Aves: Anseriformes)
    clarify phylogeny, ecological evolution, and avian evolution at the K-Pg Boundary'
  year: 2024
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
tags:
- wipe
- conform
- clean
- brush
- scrape
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: heaviest of the four cards. blk_duck_lingual_nail_hard_backed_soft_tip
  is the same hard-lip-on-soft-carrier idea and blk_replaceable_nail_lip_for_thin_card_scoop
  plus blk_soft_tpu_fingertip_with_embedded_nail already cover the replaceable and
  embedded-nail variants; blk_swappable_printed_thumb_angle_insert covers the snap-on
  mounting. What this card adds is that the library''s nail bricks and its lamellae
  bricks are separate parts in the robot but the SAME integumentary part in the bird
  - Pecsics 2017 describes the bill as covered by a thin layer of skin that bears
  both the terminal nail and the marginal lamellae - so a printed brick should carry
  lip and comb as one two-material part over a rigid core, which also protects the
  finger body from media abrasion. Musser and Clarke 2024 is cited for ''rhamphothecal
  lamellae'' as the tissue-level and ancestral character state, i.e. that the comb
  is sheath, not bone; it is a fossil and phylogeny paper and says nothing about printing.
  Krishnan 2023''s material-property framing supports the hard-tip-soft-base gradient
  being a general bill design rather than a duck quirk. Confidence is mid-range: a
  rigid-lip-plus-soft-sleeve part prints well, but an integral two-material result
  needs either a multi-material printer or a glued/press-fit assembly, which is what
  the sleeve design accepts. bio_scale_mm (the nail-plus-comb region of the sheath)
  and every parameter are my estimates; no hit in this seed gives bill dimensions
  or tissue hardness values.'
provenance:
  query: anatid bill lamellae
  seed: rz007
  source: openalex
  worker: rz007
  batch: 3
---

# Bill sheath carrying comb and terminal nail

Organism: Anatidae (ducks, geese, swans); rhamphothecal lamellae reconstructed as ancestral in Anseriformes and vestigial in Anhimidae.

Structure. The working surfaces sit in a thin layer of skin over a flattened, blunt-tipped bony core: a nail at the tip of the maxilla and the fine marginal lamellae are carried by that same sheath rather than being skeletal parts.

Function. Gives the bird a tough contact lip to press and crop with, plus a filter comb along the same edge, without thickening the skeleton behind either of them.

Mechanism. The stiff terminal lip takes the normal load against the substrate while the thin skin behind it bends, so the comb deflects locally and the lip keeps its shape; the two are one continuous part, so there is no joint or fastener to fail at the working edge. As a brick this maps to a rigid printed lip integral to a soft sleeve that carries the bristles and slips over the finger core, making the whole working face a cheap replaceable part instead of a worn-out finger. Nothing in these sources describes the sheath being shed or renewed, so 'replaceable' is my engineering mapping, not a biological claim.

Scale: organism 25 to 60 mm; proposed brick 40 to 70 mm.

References:
- The cranial morphometrics of the wildfowl (Anatidae) (2017), doi:10.1515/orhu-2017-0004
- A new Paleogene fossil and a new dataset for waterfowl (Aves: Anseriformes) clarify phylogeny, ecological evolution, and avian evolution at the K-Pg Boundary (2024), doi:10.1371/journal.pone.0278737
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171

Notes. OVERLAP: heaviest of the four cards. blk_duck_lingual_nail_hard_backed_soft_tip is the same hard-lip-on-soft-carrier idea and blk_replaceable_nail_lip_for_thin_card_scoop plus blk_soft_tpu_fingertip_with_embedded_nail already cover the replaceable and embedded-nail variants; blk_swappable_printed_thumb_angle_insert covers the snap-on mounting. What this card adds is that the library's nail bricks and its lamellae bricks are separate parts in the robot but the SAME integumentary part in the bird - Pecsics 2017 describes the bill as covered by a thin layer of skin that bears both the terminal nail and the marginal lamellae - so a printed brick should carry lip and comb as one two-material part over a rigid core, which also protects the finger body from media abrasion. Musser and Clarke 2024 is cited for 'rhamphothecal lamellae' as the tissue-level and ancestral character state, i.e. that the comb is sheath, not bone; it is a fossil and phylogeny paper and says nothing about printing. Krishnan 2023's material-property framing supports the hard-tip-soft-base gradient being a general bill design rather than a duck quirk. Confidence is mid-range: a rigid-lip-plus-soft-sleeve part prints well, but an integral two-material result needs either a multi-material printer or a glued/press-fit assembly, which is what the sleeve design accepts. bio_scale_mm (the nail-plus-comb region of the sheath) and every parameter are my estimates; no hit in this seed gives bill dimensions or tissue hardness values.
