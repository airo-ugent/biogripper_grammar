---
id: blk_beak_shape_matched_to_handled_material
name: Beak shape matched to handled material
organism: Aves (5924 species, global nest-material database; weavers Ploceidae as
  the fine-strand case)
structure: 'The bill as a manipulator whose shape variables are the ones that touch
  the material: depth, lateral compression, tip taper and the curvature of the closed
  gripping faces. Species that handle thin flexible building materials and species
  that handle bulky or stiff ones differ systematically in that shape.'
function: Beak morphology, together with diet and access to materials, predicts which
  nest materials a species uses above chance and with 68-97% accuracy, so the tool
  geometry and the medium are coupled. The bird's job is to seize a strand, hold it
  against a draw, and lay it where placed, and the bill shape sets which of those
  it can do.
mechanism: Two contacts matter. Gripping a thin strand needs a small radius of curvature
  at the tip so both jaw walls land on the strand within a small gape, and contact
  pressure concentrates on it; holding a bulk medium (a cloth face, a foam block)
  needs a low-curvature, wide face so the same force spreads and the medium is pinched
  as a fold rather than cut. A ratio of face curvature to medium thickness below about
  one is the dividing line, which makes the media face a swappable element on one
  finger shell rather than one compromise tip.
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: face_contact_radius_mm
  min: 1
  max: 14
  unit: mm
  note: Proposed; small for a strand or loop-pile edge, large and near-flat for a
    bulk sponge
- name: gape_to_media_ratio
  min: 0.4
  max: 1.0
  unit: '-'
  note: Proposed; closed gape over medium thickness, below one means both faces contact
    the medium, the source's implicit condition
- name: strand_diameter_mm
  min: 0.2
  max: 6.0
  unit: mm
  note: Proposed; the thin building materials the fine-strand bills serve, read across
    to thread, tape edge and cord
- name: face_width_mm
  min: 6
  max: 35
  unit: mm
  note: Proposed; width of the broad face for a bulk medium
- name: face_ridge_pitch_mm
  min: 0.4
  max: 3.0
  unit: mm
  note: Proposed; ridge spacing that holds a damp cloth without puncturing it
- name: face_hardness_shore_a
  min: 30
  max: 95
  unit: Shore A
  note: Proposed span for the swappable face, soft face for sponge, stiff for a wet
    cloth
references:
- doi: 10.1098/rstb.2022.0147
  arxiv: null
  title: Beak shape and nest material use in birds
  year: 2023
  resolved: true
- doi: 10.1126/science.adn2573
  arxiv: null
  title: Architectural traditions in the structures built by cooperative weaver birds
  year: 2024
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: nearest is blk_beak_gape_gauge_for_media_sizing (zebra finch), which
  sizes media by gape; this card generalises it to a cross-taxon shape-to-material
  rule and turns it into a swappable-face template, so it is a family argument rather
  than a new grip. The Sheard 2023 result is explicitly correlative and mostly driven
  by phylogenetic signal and sampling bias, which the abstract states, so the mechanism
  here (curvature-to-thickness ratio deciding grip versus cut-off) is my inference
  and the card is a design rule, not a measured one: hence the low confidence. Tello-Ramos
  2024 is cited only for the supporting point that form varies repeatably among groups
  at fixed function, which argues for parameterising the face rather than optimising
  it; its fetched text was a repository record with the abstract only. All sizes are
  proposed print values; no source in this seed gives bill dimensions.'
provenance:
  query: weaver bird nest building beak
  seed: m013
  source: s2
  worker: m013
  batch: 3
---

# Beak shape matched to handled material

Organism: Aves (5924 species, global nest-material database; weavers Ploceidae as the fine-strand case).

Structure. The bill as a manipulator whose shape variables are the ones that touch the material: depth, lateral compression, tip taper and the curvature of the closed gripping faces. Species that handle thin flexible building materials and species that handle bulky or stiff ones differ systematically in that shape.

Function. Beak morphology, together with diet and access to materials, predicts which nest materials a species uses above chance and with 68-97% accuracy, so the tool geometry and the medium are coupled. The bird's job is to seize a strand, hold it against a draw, and lay it where placed, and the bill shape sets which of those it can do.

Mechanism. Two contacts matter. Gripping a thin strand needs a small radius of curvature at the tip so both jaw walls land on the strand within a small gape, and contact pressure concentrates on it; holding a bulk medium (a cloth face, a foam block) needs a low-curvature, wide face so the same force spreads and the medium is pinched as a fold rather than cut. A ratio of face curvature to medium thickness below about one is the dividing line, which makes the media face a swappable element on one finger shell rather than one compromise tip.

Scale: organism 5 to 30 mm; proposed brick 15 to 50 mm.

References:
- Beak shape and nest material use in birds (2023), doi:10.1098/rstb.2022.0147
- Architectural traditions in the structures built by cooperative weaver birds (2024), doi:10.1126/science.adn2573

Notes. Overlap: nearest is blk_beak_gape_gauge_for_media_sizing (zebra finch), which sizes media by gape; this card generalises it to a cross-taxon shape-to-material rule and turns it into a swappable-face template, so it is a family argument rather than a new grip. The Sheard 2023 result is explicitly correlative and mostly driven by phylogenetic signal and sampling bias, which the abstract states, so the mechanism here (curvature-to-thickness ratio deciding grip versus cut-off) is my inference and the card is a design rule, not a measured one: hence the low confidence. Tello-Ramos 2024 is cited only for the supporting point that form varies repeatably among groups at fixed function, which argues for parameterising the face rather than optimising it; its fetched text was a repository record with the abstract only. All sizes are proposed print values; no source in this seed gives bill dimensions.
