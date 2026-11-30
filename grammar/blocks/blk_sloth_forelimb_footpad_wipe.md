---
id: blk_sloth_forelimb_footpad_wipe
name: Sloth forelimb footpad wipe
organism: captive sloths (Bradypus and Choloepus; Meritt observations as reviewed
  by Gilmore et al.)
structure: A broad, fur-covered volar footpad on the forelimb, sitting behind the
  claw tips on the same digit set. Gilmore et al. record captive sloths brushing food
  off the face and nose with a forelimb footpad, and Carder et al. code foot-to-object
  contact as ending when the hand or foot claws return to their rest position.
function: Wipes the face and nose clean where the claw alone would dig in, and carries
  loosened material away from the body within the same grooming bout.
mechanism: Contact is made by the whole pad, so load spreads over a large conformable
  area and the wiped surface follows the pad's curvature instead of the reverse. The
  pile lying over the pad traps loosened particles and liquid and releases them away
  from the surface on the return stroke. Compliance is structural - soft tissue plus
  hair pile - so pressure stays uniform with no active control.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_face_width_mm
  min: 25
  max: 55
  unit: mm
  note: estimate from a 4-5.7 kg sloth forefoot; no dimension reported
- name: pad_thickness_mm
  min: 4
  max: 12
  unit: mm
  note: compliant layer needed to conform to a curved face or concave surface
- name: pile_height_mm
  min: 2
  max: 12
  unit: mm
  note: hair lying over the pad that carries debris away; sloth guard-hair widths
    0.16-0.4 mm reported, pile length not
- name: pad_curvature_radius_mm
  min: 15
  max: 60
  unit: mm
  note: convex wipe face matching concave cleaning targets; estimated
- name: pad_setback_angle_deg
  min: 20
  max: 60
  unit: deg
  note: how far the pad face is set back from the claw tips so the claw leads on a
    scrape and the pad leads on a wipe; estimated
references:
- doi: 10.1590/s0100-879x2001000100002
  arxiv: null
  title: 'Sloth biology: an update on their physiological ecology, behavior and role
    as vectors of arthropods and arboviruses'
  year: 2001
  resolved: true
- doi: 10.3390/ani8110216
  arxiv: null
  title: The Impact of 'Selfie' Tourism on the Behaviour and Welfare of Brown-Throated
    Three-Toed Sloths
  year: 2018
  resolved: true
tags:
- wipe
- conform
- brush
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps pad_plain and pad_bristle. Its value is the pairing: the same digit
  carries a hard curved rake and a soft fur-faced pad, and the animal switches between
  them by which part leads the stroke - a two-material fingertip brick rather than
  two tools. Only behavioural evidence (Gilmore''s grooming paragraph); no printed
  analogue in these hits, no dimensions reported, so print_scale_mm [30, 60] is my
  own fingertip-pad choice and every parameter but none is source-measured. Confidence
  is lower than the claw rake because the pad''s function here depends on the hair
  pile, which is a scaled-up bristle field rather than a printed texture.'
provenance:
  query: sloth claw grooming
  seed: s080
  source: openalex
  worker: s080
  batch: 1
---

# Sloth forelimb footpad wipe

Organism: captive sloths (Bradypus and Choloepus; Meritt observations as reviewed by Gilmore et al.).

Structure. A broad, fur-covered volar footpad on the forelimb, sitting behind the claw tips on the same digit set. Gilmore et al. record captive sloths brushing food off the face and nose with a forelimb footpad, and Carder et al. code foot-to-object contact as ending when the hand or foot claws return to their rest position.

Function. Wipes the face and nose clean where the claw alone would dig in, and carries loosened material away from the body within the same grooming bout.

Mechanism. Contact is made by the whole pad, so load spreads over a large conformable area and the wiped surface follows the pad's curvature instead of the reverse. The pile lying over the pad traps loosened particles and liquid and releases them away from the surface on the return stroke. Compliance is structural - soft tissue plus hair pile - so pressure stays uniform with no active control.

Scale: organism 40 to 90 mm; proposed brick 30 to 60 mm.

References:
- Sloth biology: an update on their physiological ecology, behavior and role as vectors of arthropods and arboviruses (2001), doi:10.1590/s0100-879x2001000100002
- The Impact of 'Selfie' Tourism on the Behaviour and Welfare of Brown-Throated Three-Toed Sloths (2018), doi:10.3390/ani8110216

Notes. Overlaps pad_plain and pad_bristle. Its value is the pairing: the same digit carries a hard curved rake and a soft fur-faced pad, and the animal switches between them by which part leads the stroke - a two-material fingertip brick rather than two tools. Only behavioural evidence (Gilmore's grooming paragraph); no printed analogue in these hits, no dimensions reported, so print_scale_mm [30, 60] is my own fingertip-pad choice and every parameter but none is source-measured. Confidence is lower than the claw rake because the pad's function here depends on the hair pile, which is a scaled-up bristle field rather than a printed texture.
