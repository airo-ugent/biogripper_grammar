---
id: blk_cavity_free_muscular_hydrostat_body
name: Cavity-free muscular hydrostat body
organism: 'Muscular hydrostats: Octopoda arms and tentacles, Elephantidae trunks,
  mammal and lizard tongues'
structure: A solid organ that is itself a tightly packed three-dimensional array of
  fibre sets, with no fluid-filled cavity inside it. Neighbouring sets run at right
  angles to one another, with circular and longitudinal fibres in the same wall.
function: It lets the animal lengthen, shorten, bend, twist and stiffen the same segment
  without any rigid bone or joint to antagonise the muscles. One architecture serves
  arms, tentacles, fins, suckers, mantles, tongues and trunks.
mechanism: Fibres shorten against an essentially incompressible tissue mass, so activating
  one direction forces extension in the others and the shape follows whichever set
  is fired. Antagonism comes from the fibre geometry rather than from paired muscles
  across a hinge, and co-activating several sets raises whole-segment stiffness.
bio_scale_mm:
- 10.0
- 120.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- tendon
- passive
parameters:
- name: fibre-set directions in the wall
  min: 2
  max: 3
  unit: sets
  note: orthogonal plus circular sets named in both abstracts; count is my reading
    of the wording
- name: volume change during shape change
  min: 0
  max: 0
  unit: '%'
  note: incompressibility implied by the hydrostat definition, not a measured figure
- name: packing density of fibre layer versus matrix
  min: null
  max: null
  unit: fraction
  note: source says only 'tightly packed'; no number
- name: angle between adjacent fibre layers
  min: null
  max: null
  unit: deg
  note: not in the abstracts; needs Kier & Smith 1985 or Liang 2006 full text
- name: printed segment length
  min: 30
  max: 90
  unit: mm
  note: proposed; neither abstract gives dimensions
- name: printed segment diameter
  min: 10
  max: 40
  unit: mm
  note: proposed
references:
- doi: 10.1093/oso/9780199632688.003.0009
  arxiv: null
  title: Hydrostatic skeletons and muscular hydrostats
  year: 1992
  resolved: true
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity'
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wrap
- reach
confidence: 0.65
status: parked
restricted: false
notes: 'Heavy overlap with blk_elephant_trunk_muscular_hydrostat, blk_octopus_arm_muscular_hydrostat
  and the fibre layouts of blk_crossed_helical_fibre_wrap_magic_angle / blk_crossed_helical_fibre_expansion_sleeve.
  What this card adds is a different grounding reference (Kier 1992) plus the comparative
  statement that a muscular hydrostat has NO fluid cavity, i.e. a printed brick can
  be a solid layered soft body with no bladder to seal and no leak path, which is
  the failure mode of the pneumatic versions. Kier 1992 is a book-chapter abstract:
  no dimensions, no print report, so bio_scale_mm is my own estimate for one working
  segment of the named appendages and print_scale_mm is chosen as a wrist-to-proximal-finger
  element a cobot finger can carry. Actuation is derived from the mechanism (muscle
  contraction replaced by pressure or cable equivalents), not stated by the source.
  No embedded instructions in the data.'
provenance:
  query: muscular hydrostats tongues trunks tentacles
  seed: z015
  source: crossref
  worker: z015
  batch: 2
---

# Cavity-free muscular hydrostat body

Organism: Muscular hydrostats: Octopoda arms and tentacles, Elephantidae trunks, mammal and lizard tongues.

Structure. A solid organ that is itself a tightly packed three-dimensional array of fibre sets, with no fluid-filled cavity inside it. Neighbouring sets run at right angles to one another, with circular and longitudinal fibres in the same wall.

Function. It lets the animal lengthen, shorten, bend, twist and stiffen the same segment without any rigid bone or joint to antagonise the muscles. One architecture serves arms, tentacles, fins, suckers, mantles, tongues and trunks.

Mechanism. Fibres shorten against an essentially incompressible tissue mass, so activating one direction forces extension in the others and the shape follows whichever set is fired. Antagonism comes from the fibre geometry rather than from paired muscles across a hinge, and co-activating several sets raises whole-segment stiffness.

Scale: organism 10 to 120 mm; proposed brick 30 to 90 mm.

References:
- Hydrostatic skeletons and muscular hydrostats (1992), doi:10.1093/oso/9780199632688.003.0009
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity (2025), doi:10.1093/icb/icaf080

Notes. Heavy overlap with blk_elephant_trunk_muscular_hydrostat, blk_octopus_arm_muscular_hydrostat and the fibre layouts of blk_crossed_helical_fibre_wrap_magic_angle / blk_crossed_helical_fibre_expansion_sleeve. What this card adds is a different grounding reference (Kier 1992) plus the comparative statement that a muscular hydrostat has NO fluid cavity, i.e. a printed brick can be a solid layered soft body with no bladder to seal and no leak path, which is the failure mode of the pneumatic versions. Kier 1992 is a book-chapter abstract: no dimensions, no print report, so bio_scale_mm is my own estimate for one working segment of the named appendages and print_scale_mm is chosen as a wrist-to-proximal-finger element a cobot finger can carry. Actuation is derived from the mechanism (muscle contraction replaced by pressure or cable equivalents), not stated by the source. No embedded instructions in the data.
