---
id: blk_wrinkled_epidermis_over_a_bendable_xylem
name: Wrinkled epidermis over a bendable xylem post
organism: Mimosa pudica L. pulvinus epidermis and xylem bundle (Fabaceae)
structure: 'Song et al.''s live imaging separates two parts of the bending joint:
  a slender xylem bundle that is stiff along its length yet bendable in cross-section,
  and a slack epidermis carrying tiny surface wrinkles that give it spare area.'
function: The skin must accept large surface-area change as the flank swells and shrinks
  without tearing, while the core carries compression and fixes the neutral axis of
  the bend; the wrinkle field also modifies the surface where the organ contacts other
  tissue.
mechanism: On internal pressurisation the epidermis first unfolds its wrinkles rather
  than stretching the wall, so a small pressure buys a large shape change and the
  surface smooths out as the organ inflates. The xylem post resists shortening, so
  curvature stays local and the motion is recoverable. For a brick this is a thin
  TPU skin with a printed wrinkle or crease field over an off-centre rod bundle acting
  as a compression post.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- passive
parameters:
- name: wrinkle amplitude
  min: 0.05
  max: 0.4
  unit: mm
  note: source says tiny wrinkles, gives no size; proposed for FDM
- name: wrinkle pitch
  min: 0.3
  max: 2.0
  unit: mm
  note: proposed
- name: reserved area fraction
  min: 1.05
  max: 1.4
  unit: ratio
  note: developed skin area over projected area; proposed from the expandable-epidermis
    claim
- name: skin thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed
- name: core rod count
  min: 1
  max: 7
  unit: count
  note: xylem bundle as a rod bundle; proposed
- name: core offset from neutral axis
  min: 0.1
  max: 0.45
  unit: fraction of section height
  note: proposed
- name: operating pressure
  min: 5
  max: 120
  unit: kPa
  note: proposed
- name: recoverable bend
  min: 20
  max: 110
  unit: deg
  note: proposed
references:
- doi: 10.1038/srep06466
  arxiv: null
  title: Real-time imaging of pulvinus bending in Mimosa pudica
  year: 2014
  resolved: true
tags:
- conform
- wipe
- reach
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Two transferable halves: a reserved-area wrinkle skin that unfolds to conform
  on a curved surface without straining the polymer, and an off-centre stiff rod bundle
  as the compression post. Overlap: blk_octopus_sucker_soft_wrinkle_wet_pad uses wrinkles
  for wet contact, animal not plant. No source here printed or built a version, and
  the wrinkle geometry in Song et al. is an observation on the plant with no dimensions
  in the abstract, so all ranges are proposals; bio_scale_mm estimated.'
provenance:
  query: Mimosa pudica pulvinus
  seed: b019
  source: crossref
  worker: b019
  batch: 3
---

# Wrinkled epidermis over a bendable xylem post

Organism: Mimosa pudica L. pulvinus epidermis and xylem bundle (Fabaceae).

Structure. Song et al.'s live imaging separates two parts of the bending joint: a slender xylem bundle that is stiff along its length yet bendable in cross-section, and a slack epidermis carrying tiny surface wrinkles that give it spare area.

Function. The skin must accept large surface-area change as the flank swells and shrinks without tearing, while the core carries compression and fixes the neutral axis of the bend; the wrinkle field also modifies the surface where the organ contacts other tissue.

Mechanism. On internal pressurisation the epidermis first unfolds its wrinkles rather than stretching the wall, so a small pressure buys a large shape change and the surface smooths out as the organ inflates. The xylem post resists shortening, so curvature stays local and the motion is recoverable. For a brick this is a thin TPU skin with a printed wrinkle or crease field over an off-centre rod bundle acting as a compression post.

Scale: organism 0.5 to 4 mm; proposed brick 25 to 80 mm.

References:
- Real-time imaging of pulvinus bending in Mimosa pudica (2014), doi:10.1038/srep06466

Notes. Two transferable halves: a reserved-area wrinkle skin that unfolds to conform on a curved surface without straining the polymer, and an off-centre stiff rod bundle as the compression post. Overlap: blk_octopus_sucker_soft_wrinkle_wet_pad uses wrinkles for wet contact, animal not plant. No source here printed or built a version, and the wrinkle geometry in Song et al. is an observation on the plant with no dimensions in the abstract, so all ranges are proposals; bio_scale_mm estimated.
