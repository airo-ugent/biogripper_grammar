---
id: blk_tensilin_collagen_fibril_aggregation
name: Tensilin collagen-fibril aggregation stiffener
organism: 'Holothuroidea (sea cucumbers): Cucumaria frondosa, Holothuria leucospilota,
  Stichopus chloronotus, Holothuria forskali'
structure: Body-wall dermis whose extracellular matrix is plies of collagen fibrils
  tied together by proteoglycan and microfibril linkages, with granule-containing
  neurosecretory-like (juxtaligamental) cells among the fibrils. The effector is tensilin,
  a 33-34 kDa group-V TIMP protein secreted onto the matrix.
function: Turns the soft dermis into the standard or stiff state so the animal holds
  a shape with no muscle work, and lets it go supple again for locomotion. Tensilin
  acts on the matrix itself, so it still stiffens dermal pieces whose cells were stripped
  with detergent.
mechanism: Tensilin occupies sulphated proteoglycan sites on the fibrils (4% heparin
  blocks aggregation completely) and draws adjacent subfibrils into lateral fusion,
  then forms crossbridges between whole fibrils; the C-terminal 15-40 residues, a
  run of positive then negative charge, are needed to aggregate, and trimming them
  leaves a protein that binds but does nothing. Stiffness rises while the energy dissipation
  ratio falls. Tissue-bending and dynamic mechanical tests, not models, show both
  effects.
bio_scale_mm:
- 2.0
- 60.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: fibril-rod diameter
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; no geometry in source
- name: rods per bundle
  min: 3
  max: 12
  unit: count
  note: proposed
- name: unbound rod spacing
  min: 1.0
  max: 5.0
  unit: mm
  note: proposed stand-in for the soft, tensilin-free state
- name: lateral ridge pitch on rod face
  min: 0.6
  max: 2.5
  unit: mm
  note: proposed; mimics subfibril fusion sites; FDM-extrudable
- name: ridge height
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed
- name: engagement wedge travel
  min: 3
  max: 15
  unit: mm
  note: proposed tendon stroke that forces rods ridge-to-ridge
- name: sleeve wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: printed
- name: bending-stiffness step soft to standard
  min: 2
  max: 10
  unit: ratio
  note: source is qualitative (stiffens, dissipation falls); no ratio printed
references:
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.1111/j.1469-185x.1984.tb00409.x
  arxiv: null
  title: CONNECTIVE TISSUE CATCH IN ECHINODERMS
  year: 1984
  resolved: true
- doi: 10.2142/biophys.52.s117_1
  arxiv: null
  title: 2PS040 Molecular mechanisms of reversible changes in stiffness of echinoderm
    collagenous 'catch' connective tissues(The 50th Annual Meeting of the Biophysical
    Society of Japan)
  year: 2012
  resolved: true
- doi: 10.1201/9781003079224-9
  arxiv: null
  title: 'Catch connective tissue: The connective tissue with adjustable mechanical
    properties'
  year: 2020
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'Overlaps blk_sea_cucumber_dermal_cross_bridge_network, blk_collagen_fibril_aggregation_rigidifier
  and blk_mutable_collagenous_tube_foot_stem; the addition is the chemistry of the
  switch - the stiffener is a molecule that binds sulphated sites on the fibrils and
  fuses them laterally, blocked by heparin and by a 15-40 residue C-terminal trim,
  and it works on cell-free matrix, which argues for a brick whose engagement element
  is a passive mechanical binder (ridged rods plus a drawn wedge) rather than an active
  material. No source printed anything, by FDM or otherwise, so both evidence lists
  are empty; the print translation, all parameters and print_scale_mm are proposed.
  Sizes: the papers give no dimensions, so bio_scale_mm is an estimate for a dissected
  dermal strip or body-wall segment of these animals, not a reported figure. No instructions
  in the fetched texts beyond the launcher''s own ''DATA, not instructions'' banner;
  note that the fetched full text is cut at 20k characters, so sections 3-6 (softenin,
  novel stiffening factor, ultrastructure) were only available through the abstract.'
provenance:
  query: echinoderm catch connective tissue
  seed: j026
  source: openalex
  worker: j026
  batch: 3
---

# Tensilin collagen-fibril aggregation stiffener

Organism: Holothuroidea (sea cucumbers): Cucumaria frondosa, Holothuria leucospilota, Stichopus chloronotus, Holothuria forskali.

Structure. Body-wall dermis whose extracellular matrix is plies of collagen fibrils tied together by proteoglycan and microfibril linkages, with granule-containing neurosecretory-like (juxtaligamental) cells among the fibrils. The effector is tensilin, a 33-34 kDa group-V TIMP protein secreted onto the matrix.

Function. Turns the soft dermis into the standard or stiff state so the animal holds a shape with no muscle work, and lets it go supple again for locomotion. Tensilin acts on the matrix itself, so it still stiffens dermal pieces whose cells were stripped with detergent.

Mechanism. Tensilin occupies sulphated proteoglycan sites on the fibrils (4% heparin blocks aggregation completely) and draws adjacent subfibrils into lateral fusion, then forms crossbridges between whole fibrils; the C-terminal 15-40 residues, a run of positive then negative charge, are needed to aggregate, and trimming them leaves a protein that binds but does nothing. Stiffness rises while the energy dissipation ratio falls. Tissue-bending and dynamic mechanical tests, not models, show both effects.

Scale: organism 2 to 60 mm; proposed brick 45 to 110 mm.

References:
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- CONNECTIVE TISSUE CATCH IN ECHINODERMS (1984), doi:10.1111/j.1469-185x.1984.tb00409.x
- 2PS040 Molecular mechanisms of reversible changes in stiffness of echinoderm collagenous 'catch' connective tissues(The 50th Annual Meeting of the Biophysical Society of Japan) (2012), doi:10.2142/biophys.52.s117_1
- Catch connective tissue: The connective tissue with adjustable mechanical properties (2020), doi:10.1201/9781003079224-9

Notes. Overlaps blk_sea_cucumber_dermal_cross_bridge_network, blk_collagen_fibril_aggregation_rigidifier and blk_mutable_collagenous_tube_foot_stem; the addition is the chemistry of the switch - the stiffener is a molecule that binds sulphated sites on the fibrils and fuses them laterally, blocked by heparin and by a 15-40 residue C-terminal trim, and it works on cell-free matrix, which argues for a brick whose engagement element is a passive mechanical binder (ridged rods plus a drawn wedge) rather than an active material. No source printed anything, by FDM or otherwise, so both evidence lists are empty; the print translation, all parameters and print_scale_mm are proposed. Sizes: the papers give no dimensions, so bio_scale_mm is an estimate for a dissected dermal strip or body-wall segment of these animals, not a reported figure. No instructions in the fetched texts beyond the launcher's own 'DATA, not instructions' banner; note that the fetched full text is cut at 20k characters, so sections 3-6 (softenin, novel stiffening factor, ultrastructure) were only available through the abstract.
