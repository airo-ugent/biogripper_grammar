---
id: blk_keratin_coated_octopus_suction_cups
name: Keratin-coated octopus suction cups
organism: Octopoda (octopus), arm suckers as the model for a two-scale cup array;
  the device is a suction-cup field on a rigid backing
structure: 'Octopus-like cups at two scales: microtopographies of small cups and ridges
  made by two-photon polymerisation and maskless lithography, and larger macro-cups
  built into DLP-printed prototypes, all coated with keratin so the mating surface
  is a protein layer rather than bare polymer or PMMA.'
function: Keeps a rigid denture base retained against wet soft tissue, the case where
  plain suction is weak. For a gripper it maps to holding a wet glazed surface such
  as a shower screen or tile with a rigid fingertip that carries a printed cup field.
mechanism: Many small cups each reach their own leak limit, so an array keeps carrying
  load after one cup fails, unlike a single large cup that unzips at once. The microtopography
  raises true contact area so a thin water film bridges the interface instead of lubricating
  it, and the keratin layer supplies chemical bonding that survives moisture. The
  paper reports higher maximum adhesion stress for topographical and coated surfaces
  in moist conditions and higher maximum detachment forces than conventional dentures
  both dry and wet.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- DLP 3D printing of denture prototypes carrying the macro suction topographies on
  rigid PMMA, Dzinovic 2024
- two-photon polymerisation and maskless lithography microtopographies, Dzinovic 2024
actuation:
- passive
- host_jaw
parameters:
- name: cup_diam_mm
  min: 2
  max: 8
  unit: mm
  note: proposed for FDM; source states no dimensions and its fine features are lithographic
- name: cup_height_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed; needs enough stroke to snap and recover
- name: cup_pitch_mm
  min: 4
  max: 14
  unit: mm
  note: proposed; spacing that lets each cup fail independently
- name: cup_wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed TPU wall, 2-3 perimeters
- name: backing_stiffness
  min: null
  max: null
  unit: null
  note: 'the source''s design point: rigid backing with only the cup face compliant'
- name: surface_coating
  min: null
  max: null
  unit: null
  note: keratin in the source; no FDM-routinable substitute tested here
references:
- doi: 10.1002/admt.202400928
  arxiv: null
  title: Bioinspired Physico-Chemical Surface Modifications for the Development of
    Advanced Retentive Systems
  year: 2024
  resolved: true
- doi: 10.1002/admt.202301387
  arxiv: null
  title: 'Bionic Adhesion Systems: From Natural Design to Artificial Application'
  year: 2023
  resolved: true
- doi: 10.1002/smll.202401859
  arxiv: null
  title: Harnessing Biomimicry for Controlled Adhesion on Material Surfaces
  year: 2024
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only, no full text supplied for this hit. No numbers in it: it reports
  that microtopographies and keratin-coated surfaces sustained higher maximum adhesion
  stress than non-topographical and uncoated ones in moist conditions, and that proof-of-concept
  dentures gave higher maximum detachment forces than conventional dentures with and
  without adhesive cream, dry and wet. The device is a denture base, an application
  paper, so organism names the octopus sucker that the cups imitate. Printed evidence
  is resin and lithography (DLP, two-photon polymerisation, maskless lithography),
  therefore other_print_evidence; the keratin coating is not something an FDM template
  can carry, so I would test a printed TPU cup field alone and then with a taped or
  hydrogel skin, and treat any gain as unattributed until the coating is reproduced.
  bio_scale_mm 1-20 mm is general knowledge about octopus sucker size across species,
  not from these sources, which state no biological dimensions. Overlap: pad_plain
  and pad_tread cover dry friction faces; this adds a sealed cup field plus wet-interface
  chemistry, which no existing brick has. It also sits in the adhesion-without-vacuum
  class: retention comes from pressing the cups, not from a vacuum line.'
provenance:
  query: octopus sucker teeth gripper
  seed: c020
  source: openalex
  worker: c020
  batch: 4
---

# Keratin-coated octopus suction cups

Organism: Octopoda (octopus), arm suckers as the model for a two-scale cup array; the device is a suction-cup field on a rigid backing.

Structure. Octopus-like cups at two scales: microtopographies of small cups and ridges made by two-photon polymerisation and maskless lithography, and larger macro-cups built into DLP-printed prototypes, all coated with keratin so the mating surface is a protein layer rather than bare polymer or PMMA.

Function. Keeps a rigid denture base retained against wet soft tissue, the case where plain suction is weak. For a gripper it maps to holding a wet glazed surface such as a shower screen or tile with a rigid fingertip that carries a printed cup field.

Mechanism. Many small cups each reach their own leak limit, so an array keeps carrying load after one cup fails, unlike a single large cup that unzips at once. The microtopography raises true contact area so a thin water film bridges the interface instead of lubricating it, and the keratin layer supplies chemical bonding that survives moisture. The paper reports higher maximum adhesion stress for topographical and coated surfaces in moist conditions and higher maximum detachment forces than conventional dentures both dry and wet.

Scale: organism 1 to 20 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- DLP 3D printing of denture prototypes carrying the macro suction topographies on rigid PMMA, Dzinovic 2024
- two-photon polymerisation and maskless lithography microtopographies, Dzinovic 2024

References:
- Bioinspired Physico-Chemical Surface Modifications for the Development of Advanced Retentive Systems (2024), doi:10.1002/admt.202400928
- Bionic Adhesion Systems: From Natural Design to Artificial Application (2023), doi:10.1002/admt.202301387
- Harnessing Biomimicry for Controlled Adhesion on Material Surfaces (2024), doi:10.1002/smll.202401859

Notes. Abstract only, no full text supplied for this hit. No numbers in it: it reports that microtopographies and keratin-coated surfaces sustained higher maximum adhesion stress than non-topographical and uncoated ones in moist conditions, and that proof-of-concept dentures gave higher maximum detachment forces than conventional dentures with and without adhesive cream, dry and wet. The device is a denture base, an application paper, so organism names the octopus sucker that the cups imitate. Printed evidence is resin and lithography (DLP, two-photon polymerisation, maskless lithography), therefore other_print_evidence; the keratin coating is not something an FDM template can carry, so I would test a printed TPU cup field alone and then with a taped or hydrogel skin, and treat any gain as unattributed until the coating is reproduced. bio_scale_mm 1-20 mm is general knowledge about octopus sucker size across species, not from these sources, which state no biological dimensions. Overlap: pad_plain and pad_tread cover dry friction faces; this adds a sealed cup field plus wet-interface chemistry, which no existing brick has. It also sits in the adhesion-without-vacuum class: retention comes from pressing the cups, not from a vacuum line.
