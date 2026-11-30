---
id: blk_tiltable_femoral_spine_with_soft_hinge
name: Tiltable femoral spine with soft hinge
organism: 'Mantispa styriaca (mantis lacewing, Mantispidae, Neuroptera) subbasal spine,
  plus tiltable anteroventral femoral spines of Mantodea (Sphodromantis lineola, Gongylus
  gongylodes). Body part: spine row on the femoral carina.'
structure: One large spine, bent at its base, sits mid-way along an anteroventral
  ridge of the femur, and its proximal-facing side is covered by a soft resilin-dominated
  pad that runs down from the femur base and onto the spine itself. The distal-facing
  side of the same spine, thickened at the base, and its tip are heavily sclerotised,
  and the ridge it stands on is set in hard cuticle in front and tougher-chitin cuticle
  behind.
function: The spine row catches prey and stops it pulling back out, while the tilt
  lets individual spines swing aside under a struggling catch instead of breaking.
  Prey preference is reflected in how the rows are arranged and how many spines can
  tilt.
mechanism: 'The spine is an asymmetric cantilever: one side of its root is soft and
  the other stiff, so it hinges easily under load applied from one direction and behaves
  as a rigid hook under load from the other. That gives direction-dependent resistance
  with no actuation - pull the catch away from the tip and the spines engage hard,
  push it toward the base and they fold. Optical maps of cuticle autofluorescence
  show the stiffness change as a micro-gradient within a single spine, which is exactly
  what a graded print wall could copy.'
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hinge web thickness at spine root
  min: 0.4
  max: 1.5
  unit: mm
  note: my print choice; Busse 2021 reports only the presence of a soft pad on the
    proximal face, not its thickness
- name: soft-side share of the spine base
  min: 0.1
  max: 0.4
  unit: fraction
  note: 'asymmetry only: the proximal face is resilin-dominated while the distal face
    is sclerotised ''especially at the base'' (Busse 2021)'
- name: stiff-face extent from tip
  min: 0.5
  max: 1.0
  unit: fraction of spine length
  note: tip and distal face sclerotised (Busse 2021); no boundary position quantified,
    so sweep the whole range
- name: soft pad run along the parent member
  min: 0.33
  max: 0.5
  unit: fraction of segment length
  note: 'the one quantified extent in the sources: dorsobasal pad about a third of
    the femur length, ventrobasal pad about a half, running onto the spine (Busse
    2021)'
- name: spine height
  min: 1.5
  max: 6
  unit: mm
  note: print value; the tiltable versus non-tiltable size contrast in Zeimet 2025
    is shown only against a 6 mm scale bar
- name: tiltable rows per member
  min: 1
  max: 2
  unit: count
  note: Zeimet 2025 distinguishes tiltable and non-tiltable classes within the anteroventral
    femoral row set
- name: tilt angle under load
  min: null
  max: null
  unit: deg
  note: not quantified in either source; measure on the first print rather than carry
    a bio number
- name: spine spacing
  min: 1.5
  max: 6
  unit: mm
  note: print choice tied to the smallest object to be caught; Zeimet 2025 notes G.
    gongylodes spines retain prey as small as Drosophila
references:
- doi: 10.1007/s00435-021-00524-6
  arxiv: null
  title: 'Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta:
    Neuroptera)'
  year: 2021
  resolved: true
- doi: 10.1038/s41598-025-06427-6
  arxiv: null
  title: Morphology and material composition of raptorial foreleg cuticles in praying
    mantises Gongylus gongylodes and Sphodromantis lineola
  year: 2025
  resolved: true
tags:
- grasp
- lock
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: this overlaps the promoted brick blk_hinged_microspine_array_in_soft_pad
  and blk_hinged_microspine_carrier_array (caterpillar and cockroach leg spines) and
  blk_squirrel_claw_asperity_hook_lock. What it adds is a reference set naming the
  hinge as UNILATERAL - soft pad on the proximal face, sclerotised distal face and
  tip, spine bent at the base - plus the documented coexistence of tiltable and non-tiltable
  rows on the same member (Zeimet 2025, where tiltability correlates with prey type).
  That is a parameter, not just a compliant root. Also relevant to blk_filefish_reversed_hook_spine_skin
  for reversed hooks. DOUBTS: neither source printed or robotically reproduced the
  spine, so both evidence lists are empty and the two-sided hinge has to be demonstrated
  on one test print (single-material TPU with a thin web on one side, or TPU body
  with a printed PETG/PLA back strip). Busse 2021''s material map is a qualitative
  autofluorescence assessment, stated as such in the paper. INSTRUCTIONS IN FETCHED
  TEXT: none.'
provenance:
  query: praying mantis raptorial foreleg
  seed: b003
  source: openalex
  worker: b003
  batch: 3
---

# Tiltable femoral spine with soft hinge

Organism: Mantispa styriaca (mantis lacewing, Mantispidae, Neuroptera) subbasal spine, plus tiltable anteroventral femoral spines of Mantodea (Sphodromantis lineola, Gongylus gongylodes). Body part: spine row on the femoral carina..

Structure. One large spine, bent at its base, sits mid-way along an anteroventral ridge of the femur, and its proximal-facing side is covered by a soft resilin-dominated pad that runs down from the femur base and onto the spine itself. The distal-facing side of the same spine, thickened at the base, and its tip are heavily sclerotised, and the ridge it stands on is set in hard cuticle in front and tougher-chitin cuticle behind.

Function. The spine row catches prey and stops it pulling back out, while the tilt lets individual spines swing aside under a struggling catch instead of breaking. Prey preference is reflected in how the rows are arranged and how many spines can tilt.

Mechanism. The spine is an asymmetric cantilever: one side of its root is soft and the other stiff, so it hinges easily under load applied from one direction and behaves as a rigid hook under load from the other. That gives direction-dependent resistance with no actuation - pull the catch away from the tip and the spines engage hard, push it toward the base and they fold. Optical maps of cuticle autofluorescence show the stiffness change as a micro-gradient within a single spine, which is exactly what a graded print wall could copy.

Scale: organism 2 to 12 mm; proposed brick 15 to 50 mm.

References:
- Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta: Neuroptera) (2021), doi:10.1007/s00435-021-00524-6
- Morphology and material composition of raptorial foreleg cuticles in praying mantises Gongylus gongylodes and Sphodromantis lineola (2025), doi:10.1038/s41598-025-06427-6

Notes. OVERLAP: this overlaps the promoted brick blk_hinged_microspine_array_in_soft_pad and blk_hinged_microspine_carrier_array (caterpillar and cockroach leg spines) and blk_squirrel_claw_asperity_hook_lock. What it adds is a reference set naming the hinge as UNILATERAL - soft pad on the proximal face, sclerotised distal face and tip, spine bent at the base - plus the documented coexistence of tiltable and non-tiltable rows on the same member (Zeimet 2025, where tiltability correlates with prey type). That is a parameter, not just a compliant root. Also relevant to blk_filefish_reversed_hook_spine_skin for reversed hooks. DOUBTS: neither source printed or robotically reproduced the spine, so both evidence lists are empty and the two-sided hinge has to be demonstrated on one test print (single-material TPU with a thin web on one side, or TPU body with a printed PETG/PLA back strip). Busse 2021's material map is a qualitative autofluorescence assessment, stated as such in the paper. INSTRUCTIONS IN FETCHED TEXT: none.
