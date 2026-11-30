---
id: blk_bridged_collagen_fibril_network
name: Bridged collagen-fibril network stiffener
organism: Holothuria leucospilota and Stichopus chloronotus (sea cucumbers), body-wall
  dermis
structure: Collagen fibrils 8-146 nm across (mean 49.8 nm) lie about 77 nm apart in
  a proteoglycan hydrogel, filling roughly a quarter of the tissue area. Their surfaces
  carry electron-dense arms that reach out and bridge to neighbouring fibrils, up
  to four bridges on one fibril and 67 nm long.
function: 'This is the echinoderm catch tissue: it lets a sea cucumber hold a rigid
  posture with almost no muscle work, or go limp to squeeze through a crevice. The
  stiffness of the whole body wall simply follows the stiffness of this extracellular
  network.'
mechanism: 'Bridge formation turns a loose fibril packing into continuous load-bearing
  bundles, so stiffness tracks bridge count: in one animal the dermis measured 39,
  773 and 6194 kPa in the soft, standard and stiff states, with energy dissipation
  falling from 67.5% to 6.4% as it stiffened. Tensilin performs the soft-to-standard
  step by increasing cohesion between fibrils and between subfibrils (antagonised
  by softenin), while a novel stiffening factor drives the standard-to-stiff step
  and is accompanied by water leaving the matrix. Chemically, stiffening and softening
  are two separate antagonist channels, so a robot only needs two independent control
  lines to hit any of the three states.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
- host_jaw
parameters:
- name: rod diameter
  min: 1.5
  max: 4.0
  unit: mm
  note: scaled from fibrils 8-146 nm, mean 49.8 nm; kept above 0.4 mm nozzle width
    so arm slots stay open
- name: rod centre-to-centre spacing
  min: 3.0
  max: 8.0
  unit: mm
  note: natural 76.8 +/- 54.9 nm; must exceed arm reach so bridges only engage once
    the network is compacted
- name: engaged linker arms per rod
  min: 0.5
  max: 4.0
  unit: count
  note: 0.46 +/- 0.19 cross-bridges per fibril in the standard state, maximum 4 observed
- name: linker arm reach
  min: 1.0
  max: 3.0
  unit: mm
  note: longest natural bridge 67 nm
- name: arm spacing along rod
  min: 2.0
  max: 6.0
  unit: mm
  note: arms repeat axially along the fibril; collagen D period 65-67 nm
- name: rod area fraction of network face
  min: 15.0
  max: 35.0
  unit: '%'
  note: fibrils occupied 26.5 +/- 7.1% of the measured field
- name: network panel thickness
  min: 3.0
  max: 8.0
  unit: mm
  note: one bridgeable layer; the dermis is a thin skin, tested as a 0.5 x 1 x 5 mm
    strip
- name: target stiffness ratio about the mid state
  min: 8.0
  max: 20.0
  unit: x
  note: 'measured 1/20 softening and 8x stiffening about the standard state in animal
    #1'
references:
- doi: 10.1371/journal.pone.0155673
  arxiv: null
  title: Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective
    Tissue of Sea Cucumbers
  year: 2016
  resolved: true
- doi: 10.3390/md21030140
  arxiv: null
  title: Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners
    in Catch Connective Tissue of Echinoderms
  year: 2023
  resolved: true
- doi: 10.3390/md21120610
  arxiv: null
  title: Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic?
  year: 2023
  resolved: true
- doi: 10.1371/journal.pone.0044492
  arxiv: null
  title: The Protein Precursors of Peptides That Affect the Mechanics of Connective
    Tissue and/or Muscle in the Echinoderm Apostichopus japonicus
  year: 2012
  resolved: true
- doi: 10.1038/s41598-019-45271-3
  arxiv: null
  title: 'Neuropeptide precursors and neuropeptides in the sea cucumber Apostichopus
    japonicus: a genomic, transcriptomic and proteomic analysis'
  year: 2019
  resolved: true
tags:
- stiffen
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_sea_cucumber_dermal_cross_bridge_network (same mechanism, promoted/verified)
  and partly blk_collagen_fibril_aggregation_rigidifier and blk_dermal_microfibril_tether_network.
  What this card adds is the quantitative set a template can span: the three-state
  stiffness/dissipation table (39/773/6194 kPa, 67.5/43.0/6.4%), bridge count per
  fibril and maximum bridge length, fibril area fraction, and the fact that stiffening
  and softening run as two antagonist chemical channels (tensilin vs softenin; NGIWYamide
  stiffens while holokinins soften and stichopin suppresses acetylcholine stiffening),
  which maps directly onto a two-line tendon control with a latch. No source printed
  this, so both evidence lists are empty. print_scale_mm 40-90 mm chosen as a fingertip
  backing panel wide enough to hold a 10-20 rod network at 1.5-4 mm rods; the source''s
  tested specimen was only 0.5 x 1 x 5 mm so the print is about a decade larger per
  rod than the tissue, i.e. an architecture copy, not a scale copy.'
provenance:
  query: sea cucumber dermis stiffness change mechanics
  seed: j025
  source: openalex
  worker: j025
  batch: 3
---

# Bridged collagen-fibril network stiffener

Organism: Holothuria leucospilota and Stichopus chloronotus (sea cucumbers), body-wall dermis.

Structure. Collagen fibrils 8-146 nm across (mean 49.8 nm) lie about 77 nm apart in a proteoglycan hydrogel, filling roughly a quarter of the tissue area. Their surfaces carry electron-dense arms that reach out and bridge to neighbouring fibrils, up to four bridges on one fibril and 67 nm long.

Function. This is the echinoderm catch tissue: it lets a sea cucumber hold a rigid posture with almost no muscle work, or go limp to squeeze through a crevice. The stiffness of the whole body wall simply follows the stiffness of this extracellular network.

Mechanism. Bridge formation turns a loose fibril packing into continuous load-bearing bundles, so stiffness tracks bridge count: in one animal the dermis measured 39, 773 and 6194 kPa in the soft, standard and stiff states, with energy dissipation falling from 67.5% to 6.4% as it stiffened. Tensilin performs the soft-to-standard step by increasing cohesion between fibrils and between subfibrils (antagonised by softenin), while a novel stiffening factor drives the standard-to-stiff step and is accompanied by water leaving the matrix. Chemically, stiffening and softening are two separate antagonist channels, so a robot only needs two independent control lines to hit any of the three states.

Scale: organism 0.5 to 5 mm; proposed brick 40 to 90 mm.

References:
- Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective Tissue of Sea Cucumbers (2016), doi:10.1371/journal.pone.0155673
- Possible Mechanisms of Stiffness Changes Induced by Stiffeners and Softeners in Catch Connective Tissue of Echinoderms (2023), doi:10.3390/md21030140
- Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic? (2023), doi:10.3390/md21120610
- The Protein Precursors of Peptides That Affect the Mechanics of Connective Tissue and/or Muscle in the Echinoderm Apostichopus japonicus (2012), doi:10.1371/journal.pone.0044492
- Neuropeptide precursors and neuropeptides in the sea cucumber Apostichopus japonicus: a genomic, transcriptomic and proteomic analysis (2019), doi:10.1038/s41598-019-45271-3

Notes. Overlaps blk_sea_cucumber_dermal_cross_bridge_network (same mechanism, promoted/verified) and partly blk_collagen_fibril_aggregation_rigidifier and blk_dermal_microfibril_tether_network. What this card adds is the quantitative set a template can span: the three-state stiffness/dissipation table (39/773/6194 kPa, 67.5/43.0/6.4%), bridge count per fibril and maximum bridge length, fibril area fraction, and the fact that stiffening and softening run as two antagonist chemical channels (tensilin vs softenin; NGIWYamide stiffens while holokinins soften and stichopin suppresses acetylcholine stiffening), which maps directly onto a two-line tendon control with a latch. No source printed this, so both evidence lists are empty. print_scale_mm 40-90 mm chosen as a fingertip backing panel wide enough to hold a 10-20 rod network at 1.5-4 mm rods; the source's tested specimen was only 0.5 x 1 x 5 mm so the print is about a decade larger per rod than the tissue, i.e. an architecture copy, not a scale copy.
