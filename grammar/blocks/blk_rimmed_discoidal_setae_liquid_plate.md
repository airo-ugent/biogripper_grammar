---
id: blk_rimmed_discoidal_setae_liquid_plate
name: Rimmed discoidal setae liquid plate
organism: Chrysochus chinensis and Diabrotica virgifera virgifera (leaf beetles, Chrysomelidae);
  disco-setae of Coccinellidae
structure: 'Male-specific setae whose rigid shaft ends in a flat circular or oval
  plate: in C. chinensis the discoidal plate measures 63.65 square microns against
  41.16 for the spatulate and 7.59 for the pointed seta, its ventral face is dished,
  and its rim stands 200-400 nm proud of the centre. In Diabrotica the male patch
  on tarsomere 1 of the fore- and midlegs mixes long spatular setae with discoid-oval
  terminals and short mushroom-shaped setae with circular terminals, and in Harmonia
  these discs cover about 40 percent of the foreleg tarsomere area and 30 percent
  of the midleg.'
function: It gives the largest single-seta contact and the highest attachment force
  on smooth waxy leaves, and lets a male hold a smooth curved elytron while mating
  - a low, conformal, releasable grip on a slippery convex shell.
mechanism: 'The proud rim stops the secretion from spreading radially, so the dished
  plate keeps a 200-400 nm liquid film and gains both capillary suction and the thin-film
  intermolecular term over a plate nearly eight times the area of a pointed tip. Plate
  size is tuned to the counter-surface, bigger discs where the surface is smooth and
  smaller where it is furred with microtrichia, and the plate is only useful because
  the shaft under it is soft enough to conform. For a brick this reads as an array
  of shallow-dished, rimmed disc heads in a soft matrix: charge it with the cleaning
  fluid already on the surface and it holds smooth tile, bottle or plate, then releases
  on a peel.'
bio_scale_mm:
- 0.003
- 0.009
print_scale_mm:
- 10.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: terminal plate area
  min: 7.59
  max: 63.65
  unit: um2
  note: pointed through discoidal setae of Chrysochus chinensis, SEM image analysis
- name: equivalent plate diameter
  min: 0.0031
  max: 0.009
  unit: mm
  note: computed from the plate areas above
- name: rim height above plate centre
  min: 0.0002
  max: 0.0004
  unit: mm
  note: AFM topography of the discoidal terminal
- name: held fluid film thickness
  min: 0.0002
  max: 0.0004
  unit: mm
  note: the film the rim gathers and keeps
- name: printed disc head diameter
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed at FDM resolution; no printed version in the sources
- name: printed rim height
  min: 0.2
  max: 0.4
  unit: mm
  note: proposed 1000x the bio rim, one layer wall at 0.2 mm nozzle
- name: areal coverage of the pad by disc elements
  min: 30
  max: 40
  unit: '%'
  note: share of tarsomere area covered by disco-setae in male Harmonia axyridis
- name: counter-surface water contact angle
  min: 90.6
  max: 92.4
  unit: deg
  note: female Harmonia elytra, n=10; hydrophobic and thin-film friendly
references:
- doi: 10.18474/jes24-06
  arxiv: null
  title: 'Two- and Three-Dimensional Ultrastructures of the Micron-Scale Adhesive
    Setae of a Leaf Beetle Chrysochus chinensis (Coleoptera: Chrysomelidae)'
  year: 2024
  resolved: true
- doi: 10.1016/j.jinsphys.2025.104835
  arxiv: null
  title: Sexual dimorphism of tarsal structures and attachment forces in Diabrotica
    virgifera virgifera LeConte (Coleoptera, Chrysomelidae, Galerucinae).
  year: 2025
  resolved: true
- doi: 10.1002/jmor.70041
  arxiv: null
  title: Sexual Dimorphism of Tarsal Attachment Devices and Their Relation to Mating
    in Coccinellidae
  year: 2025
  resolved: true
- doi: 10.1016/j.asd.2020.100998
  arxiv: null
  title: Crucial role of framework with cytoskeletal actin filaments for shaping microstructure
    of footpad setae in the ladybird beetle, Harmonia axyridis.
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- conform
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: heaviest of the five. blk_oil_retaining_mushroom_microstructure,
  blk_low_friction_shearing_mushroom_array, blk_necked_mushroom_contact_tilt_tolerance
  and blk_air_entrapping_underwater_mushroom_array already cover the mushroom-head
  idea, and blk_hinged_microspine_array_in_soft_pad covers individually sprung elements.
  The parts those cards do not carry are (a) the raised rim around a dished centre,
  which is a liquid-gathering geometry rather than a plain mushroom cap, and (b) the
  substrate-tuning rule that disc area shrinks when the counterpart is hairy, which
  justifies a graded two-zone disc face. Kimura 2020 supports the shaft-plus-socket
  construction (each seta independently mounted, some with a neuron, four tip types
  on tarsomeres 1-2 of Harmonia). bio_scale_mm is the plate equivalent diameter, the
  reported functional unit in these papers. print_scale_mm 10-25 mm chosen as a replaceable
  fingertip disc-face; no printed version exists in the sources, so it is my proposal
  at a 0.2 mm nozzle. Rim and dish are near the FDM limit; expect stair-stepping to
  blunt them, which is why confidence is 0.4 and not higher. No FDM evidence in this
  seed.'
provenance:
  query: beetle tarsal setae wet adhesion
  seed: g012
  source: s2
  worker: g012
  batch: 3
---

# Rimmed discoidal setae liquid plate

Organism: Chrysochus chinensis and Diabrotica virgifera virgifera (leaf beetles, Chrysomelidae); disco-setae of Coccinellidae.

Structure. Male-specific setae whose rigid shaft ends in a flat circular or oval plate: in C. chinensis the discoidal plate measures 63.65 square microns against 41.16 for the spatulate and 7.59 for the pointed seta, its ventral face is dished, and its rim stands 200-400 nm proud of the centre. In Diabrotica the male patch on tarsomere 1 of the fore- and midlegs mixes long spatular setae with discoid-oval terminals and short mushroom-shaped setae with circular terminals, and in Harmonia these discs cover about 40 percent of the foreleg tarsomere area and 30 percent of the midleg.

Function. It gives the largest single-seta contact and the highest attachment force on smooth waxy leaves, and lets a male hold a smooth curved elytron while mating - a low, conformal, releasable grip on a slippery convex shell.

Mechanism. The proud rim stops the secretion from spreading radially, so the dished plate keeps a 200-400 nm liquid film and gains both capillary suction and the thin-film intermolecular term over a plate nearly eight times the area of a pointed tip. Plate size is tuned to the counter-surface, bigger discs where the surface is smooth and smaller where it is furred with microtrichia, and the plate is only useful because the shaft under it is soft enough to conform. For a brick this reads as an array of shallow-dished, rimmed disc heads in a soft matrix: charge it with the cleaning fluid already on the surface and it holds smooth tile, bottle or plate, then releases on a peel.

Scale: organism 0.003 to 0.009 mm; proposed brick 10 to 25 mm.

References:
- Two- and Three-Dimensional Ultrastructures of the Micron-Scale Adhesive Setae of a Leaf Beetle Chrysochus chinensis (Coleoptera: Chrysomelidae) (2024), doi:10.18474/jes24-06
- Sexual dimorphism of tarsal structures and attachment forces in Diabrotica virgifera virgifera LeConte (Coleoptera, Chrysomelidae, Galerucinae). (2025), doi:10.1016/j.jinsphys.2025.104835
- Sexual Dimorphism of Tarsal Attachment Devices and Their Relation to Mating in Coccinellidae (2025), doi:10.1002/jmor.70041
- Crucial role of framework with cytoskeletal actin filaments for shaping microstructure of footpad setae in the ladybird beetle, Harmonia axyridis. (2020), doi:10.1016/j.asd.2020.100998

Notes. Overlap: heaviest of the five. blk_oil_retaining_mushroom_microstructure, blk_low_friction_shearing_mushroom_array, blk_necked_mushroom_contact_tilt_tolerance and blk_air_entrapping_underwater_mushroom_array already cover the mushroom-head idea, and blk_hinged_microspine_array_in_soft_pad covers individually sprung elements. The parts those cards do not carry are (a) the raised rim around a dished centre, which is a liquid-gathering geometry rather than a plain mushroom cap, and (b) the substrate-tuning rule that disc area shrinks when the counterpart is hairy, which justifies a graded two-zone disc face. Kimura 2020 supports the shaft-plus-socket construction (each seta independently mounted, some with a neuron, four tip types on tarsomeres 1-2 of Harmonia). bio_scale_mm is the plate equivalent diameter, the reported functional unit in these papers. print_scale_mm 10-25 mm chosen as a replaceable fingertip disc-face; no printed version exists in the sources, so it is my proposal at a 0.2 mm nozzle. Rim and dish are near the FDM limit; expect stair-stepping to blunt them, which is why confidence is 0.4 and not higher. No FDM evidence in this seed.
