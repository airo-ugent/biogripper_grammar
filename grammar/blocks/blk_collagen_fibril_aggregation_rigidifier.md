---
id: blk_collagen_fibril_aggregation_rigidifier
name: Collagen-fibril aggregation rigidifier
organism: Mammalia (human and rabbit degenerated nucleus pulposus)
structure: 'The fibrillar collagen network inside the gel matrix of the disc: thin
  dispersed fibrils in healthy tissue, aggregated bundles with extra cross-bridges
  where collagen I is abnormally deposited, alongside a switch from collagen II to
  collagen I.'
function: Keeping fibrils dispersed and properly hydrated preserves the tissue's mechanical
  properties, so the joint stays compliant and load-spreading. Where fibrils aggregate
  and cross-link, the tissue becomes rigid and stops withstanding circumferential
  load.
mechanism: 'Stiffness rises with the amount, packing and cross-linking of the fibril
  phase as the hydrated gel phase thins, until the stiff phase percolates and takes
  the load path. In a puncture-induced degeneration model, mesenchymal stromal cells
  suppressed the abnormal collagen I deposition (through the profibrotic mediators
  MMP12 and HSP47), reduced the aggregation and preserved the disc''s mechanical properties.
  A brick copy is a soft TPU matrix holding add-in stiff fibre bundles with printable
  ties between them: engaging ties is the cross-bridge analogue, percolating the stiff
  phase and raising bending stiffness, and removing them returns compliance.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 10.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: bundle_dia_mm
  min: 0.4
  max: 2.5
  unit: mm
  note: printed rod or inserted filament diameter, the aggregated-fibril bundle analogue;
    proposed
- name: bundle_areal_density
  min: 2
  max: 20
  unit: per cm^2
  note: how crowded the stiff bundles are in the section - the aggregation knob
- name: tie_count
  min: 0
  max: 12
  unit: null
  note: printable ties (cross-bridge analogue) linking neighbouring bundles in one
    joint; zero ties = fully compliant
- name: tie_spacing_mm
  min: 2
  max: 15
  unit: mm
  note: spacing of ties along a bundle
- name: matrix_infill_pct
  min: 0
  max: 80
  unit: '%'
  note: soft TPU matrix void fraction, standing in for the hydrated gel phase; Guarino
    2012 ties porous-gel stiffness to pore size and gel density
- name: bundle_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: circumferential versus axial, the annulus texture; no angle given in these
    sources
references:
- doi: 10.1002/stem.1717
  arxiv: null
  title: Mesenchymal Stem Cells Reduce Intervertebral Disc Fibrosis and Facilitate
    Repair
  year: 2014
  resolved: true
- doi: 10.3389/fcell.2021.780749
  arxiv: null
  title: Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral
    Disc Regeneration
  year: 2022
  resolved: true
- doi: 10.3390/polym4031590
  arxiv: null
  title: Hydrogel-Based Platforms for the Regeneration of Osteochondral Tissue and
    Intervertebral Disc
  year: 2012
  resolved: true
tags:
- stiffen
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card of the seed and written so the curator can reject it cheaply.
  Both biology sources state the aggregation-and-cross-linking-to-rigidity link at
  tissue level (Leung 2014 abstract only - its PDF was not fetched; Bach 2022 full
  text for the collagen II-to-I switch, increased cross-bridges, ''less pressurized
  and more rigid tissue'' and lost circumferential load capacity) but neither gives
  geometry, modulus or fibril dimensions, so every number here is proposed and the
  printed copy (ties between stiff bundles as a cross-bridge analogue, engaged by
  tendon) is my abstraction, not a mechanism anyone has built or measured. Guarino
  2012 is cited only for porous-gel stiffness following pore size and gel density.
  Functionally it duplicates what bricks jamming_string and ratchet already deliver
  (passive hold under tendon load); the only new affordance is discrete add-and-remove
  ties as a serviceable stiffness calibration knob on a fingertip pad. Overlap with
  the fluid-core cards is real too - loss of core pressurization and gain of fibril
  stiffness are two faces of the same degeneration in these sources - so merging cards
  2, 3 and 5 into one variable-stiffness disc family may be the right call. Seed-level
  doubt: this OpenAlex query mostly returned regenerative-medicine and cell-signalling
  literature, which is why three of the five cards lean on one review.'
provenance:
  query: vertebrate intervertebral disc stiffness bending
  seed: s048
  source: openalex
  worker: s048
  batch: 1
---

# Collagen-fibril aggregation rigidifier

Organism: Mammalia (human and rabbit degenerated nucleus pulposus).

Structure. The fibrillar collagen network inside the gel matrix of the disc: thin dispersed fibrils in healthy tissue, aggregated bundles with extra cross-bridges where collagen I is abnormally deposited, alongside a switch from collagen II to collagen I.

Function. Keeping fibrils dispersed and properly hydrated preserves the tissue's mechanical properties, so the joint stays compliant and load-spreading. Where fibrils aggregate and cross-link, the tissue becomes rigid and stops withstanding circumferential load.

Mechanism. Stiffness rises with the amount, packing and cross-linking of the fibril phase as the hydrated gel phase thins, until the stiff phase percolates and takes the load path. In a puncture-induced degeneration model, mesenchymal stromal cells suppressed the abnormal collagen I deposition (through the profibrotic mediators MMP12 and HSP47), reduced the aggregation and preserved the disc's mechanical properties. A brick copy is a soft TPU matrix holding add-in stiff fibre bundles with printable ties between them: engaging ties is the cross-bridge analogue, percolating the stiff phase and raising bending stiffness, and removing them returns compliance.

Scale: organism 5 to 40 mm; proposed brick 10 to 35 mm.

References:
- Mesenchymal Stem Cells Reduce Intervertebral Disc Fibrosis and Facilitate Repair (2014), doi:10.1002/stem.1717
- Notochordal Cell-Based Treatment Strategies and Their Potential in Intervertebral Disc Regeneration (2022), doi:10.3389/fcell.2021.780749
- Hydrogel-Based Platforms for the Regeneration of Osteochondral Tissue and Intervertebral Disc (2012), doi:10.3390/polym4031590

Notes. Weakest card of the seed and written so the curator can reject it cheaply. Both biology sources state the aggregation-and-cross-linking-to-rigidity link at tissue level (Leung 2014 abstract only - its PDF was not fetched; Bach 2022 full text for the collagen II-to-I switch, increased cross-bridges, 'less pressurized and more rigid tissue' and lost circumferential load capacity) but neither gives geometry, modulus or fibril dimensions, so every number here is proposed and the printed copy (ties between stiff bundles as a cross-bridge analogue, engaged by tendon) is my abstraction, not a mechanism anyone has built or measured. Guarino 2012 is cited only for porous-gel stiffness following pore size and gel density. Functionally it duplicates what bricks jamming_string and ratchet already deliver (passive hold under tendon load); the only new affordance is discrete add-and-remove ties as a serviceable stiffness calibration knob on a fingertip pad. Overlap with the fluid-core cards is real too - loss of core pressurization and gain of fibril stiffness are two faces of the same degeneration in these sources - so merging cards 2, 3 and 5 into one variable-stiffness disc family may be the right call. Seed-level doubt: this OpenAlex query mostly returned regenerative-medicine and cell-signalling literature, which is why three of the five cards lean on one review.
