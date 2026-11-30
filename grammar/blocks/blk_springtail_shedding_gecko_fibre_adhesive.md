---
id: blk_springtail_shedding_gecko_fibre_adhesive
name: Springtail-shedding gecko fibre adhesive
organism: Collembola (springtail) cuticular microstructures, combined with Gekko spp.
  toe setae
structure: 'A single elastomeric micro-fibre array printed in one pass by two-photon
  polymerisation in a custom aliphatic urethane-acrylate resin: the fibres carry a
  side-surface texture that repels liquid, a top-surface texture that also repels
  liquid, and adhesive tips, in one continuous part. A companion design in the same
  study blends octopus-like cup tips with gecko-like fibrils.'
function: For the springtail it keeps water and contaminants off the cuticle whichever
  way it is pressed into a liquid; in the device it adds strong reversible adhesion
  on wet and dry surfaces including skin, so the same pad holds while damp.
mechanism: The micro-texture holds a composite solid-liquid-air interface that keeps
  liquid out of the contact zone, so no capillary bridge can flood and wipe out the
  dry adhesive tips, while the split fibrillar tips keep real contact area high under
  preload. Detachment stays directional because the fibres still fail by peel rather
  than uniform separation.
bio_scale_mm:
- 0.1
- 20.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Two-photon-polymerisation 3D printing of a springtail- and gecko-inspired hybrid
  micro-fibre adhesive and of an octopus- and gecko-inspired hybrid adhesive, in a
  custom aliphatic urethane-acrylate elastomer - Dayan 2021
actuation:
- passive
- host_jaw
parameters:
- name: fibre_height_um
  min: null
  max: null
  unit: um
  note: not reported in the abstract; the gecko analogue is the 110 um seta of Zhou
    2013
- name: fibre_pitch_um
  min: null
  max: null
  unit: um
  note: not reported; two-photon prints sit in the few-micron band, orders of magnitude
    below any FDM nozzle
- name: tip_geometry
  min: null
  max: null
  unit: none
  note: fibril tip versus suction cup; the source's point is that one print carries
    both
- name: repellency_surface
  min: null
  max: null
  unit: none
  note: side-surface and top-surface liquid super-repellency are reported as separate
    features of the same array
- name: service_state
  min: null
  max: null
  unit: none
  note: wet and dry adhesion, per the source; relevant to a gripper that wipes wet
    curved surfaces
references:
- doi: 10.1002/adma.202103826
  arxiv: null
  title: 3D Printing of Elastomeric Bioinspired Complex Adhesive Microstructures
  year: 2021
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.1
status: verified
restricted: false
notes: 'Abstract-only hit (no text_file supplied), so no dimensions, forces, pressures
  or contact angles can be reported; the abstract states multifunctional side-surface
  and top-surface liquid super-repellency together with strong reversible adhesion
  for the springtail-gecko design, and strong reversible adhesion on wet and dry surfaces
  such as skin for the octopus-gecko design, both made by two-photon-polymerisation
  printing in a custom aliphatic urethane-acrylate elastomer, with prior shape complexity
  limited by moulding. bio_scale_mm is not from this source: I set 0.1 mm at the gecko
  seta length quoted elsewhere in this seed (Zhou 2013) and 20 mm at the toe pad,
  because Dayan 2021 gives no anatomical size. print_scale_mm 10-40 mm is my proposal
  for a fingertip wet-adhesion insert; the printed parts in the source are laboratory
  samples and no size is given. This card earns its place only as a boundary note
  on the batch: nothing about a sub-100 um fibre is printable by fused filament, so
  the FDM route to wet adhesion is either a printed mould plus cast skin or the suction-cup
  family, and confidence is deliberately near zero. The seed''s only FDM statement
  is the review-level one recorded on card 1, and none of this card''s sources mention
  filament. No existing brick in the library carries a wet-adhesion mechanism, so
  no overlap to declare, though the gecko-fibril half duplicates card 1 and the cup
  half sits outside this seed.'
provenance:
  query: 3D printed gecko-inspired adhesive
  seed: g006
  source: openalex
  worker: g006
  batch: 4
---

# Springtail-shedding gecko fibre adhesive

Organism: Collembola (springtail) cuticular microstructures, combined with Gekko spp. toe setae.

Structure. A single elastomeric micro-fibre array printed in one pass by two-photon polymerisation in a custom aliphatic urethane-acrylate resin: the fibres carry a side-surface texture that repels liquid, a top-surface texture that also repels liquid, and adhesive tips, in one continuous part. A companion design in the same study blends octopus-like cup tips with gecko-like fibrils.

Function. For the springtail it keeps water and contaminants off the cuticle whichever way it is pressed into a liquid; in the device it adds strong reversible adhesion on wet and dry surfaces including skin, so the same pad holds while damp.

Mechanism. The micro-texture holds a composite solid-liquid-air interface that keeps liquid out of the contact zone, so no capillary bridge can flood and wipe out the dry adhesive tips, while the split fibrillar tips keep real contact area high under preload. Detachment stays directional because the fibres still fail by peel rather than uniform separation.

Scale: organism 0.1 to 20 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- Two-photon-polymerisation 3D printing of a springtail- and gecko-inspired hybrid micro-fibre adhesive and of an octopus- and gecko-inspired hybrid adhesive, in a custom aliphatic urethane-acrylate elastomer - Dayan 2021

References:
- 3D Printing of Elastomeric Bioinspired Complex Adhesive Microstructures (2021), doi:10.1002/adma.202103826

Notes. Abstract-only hit (no text_file supplied), so no dimensions, forces, pressures or contact angles can be reported; the abstract states multifunctional side-surface and top-surface liquid super-repellency together with strong reversible adhesion for the springtail-gecko design, and strong reversible adhesion on wet and dry surfaces such as skin for the octopus-gecko design, both made by two-photon-polymerisation printing in a custom aliphatic urethane-acrylate elastomer, with prior shape complexity limited by moulding. bio_scale_mm is not from this source: I set 0.1 mm at the gecko seta length quoted elsewhere in this seed (Zhou 2013) and 20 mm at the toe pad, because Dayan 2021 gives no anatomical size. print_scale_mm 10-40 mm is my proposal for a fingertip wet-adhesion insert; the printed parts in the source are laboratory samples and no size is given. This card earns its place only as a boundary note on the batch: nothing about a sub-100 um fibre is printable by fused filament, so the FDM route to wet adhesion is either a printed mould plus cast skin or the suction-cup family, and confidence is deliberately near zero. The seed's only FDM statement is the review-level one recorded on card 1, and none of this card's sources mention filament. No existing brick in the library carries a wet-adhesion mechanism, so no overlap to declare, though the gecko-fibril half duplicates card 1 and the cup half sits outside this seed.
