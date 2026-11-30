---
id: blk_shear_engaged_chisel_micro_wedge
name: Shear-engaged chisel micro-wedge adhesive tread
organism: Gekkonidae (geckos); synthetic chisel micro-wedge arrays cast from machined
  moulds
structure: A dense field of slanted, chisel-tipped elastomer wedges carried on a thinner
  support film so the whole surface has one preferred shear direction; in the two
  manufacturing papers the wedges are formed by casting elastomer into negative cavities
  cut or milled into a soft block. The animal analogue is the brush of backward-angled
  beta-keratin setae on each lamella of a gecko toe.
function: Gives a climbing animal, or a gripper pad pressed flat and then dragged,
  strong normal adhesion in one direction and almost none in the other, so attach
  and release need no peel pull, no glue and no vacuum. On a cleaning gripper it is
  directional traction while wiping or scraping across a panel, letting go when the
  stroke reverses.
mechanism: 'Shear preload tilts each wedge so its long angled face flattens onto the
  substrate; real contact area and interfacial friction both rise, so normal adhesion
  increases with shear in the preferred direction (frictional adhesion). Reverse shear
  presents only the small leading edge, which peels like the tip of a tape, so the
  bond lets go. Peak shear load is set by interfacial friction as much as by wedge
  elasticity: Simaite and colleagues found that among elastomers of equal modulus
  the one with the highest work of separation gives the LOWEST friction force, because
  the whole array slides macroscopically instead of going through stick-slip.'
bio_scale_mm:
- 14.7
- 15.4
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: wedge pitch
  min: 0.4
  max: 2.0
  unit: mm
  note: 'PROPOSED, not from sources: Day 2013 says only ''closely spaced'' and gives
    no dimension in the text available; the gecko equivalent is about 0.09 mm pitch
    (14,000 setae/mm2, Wang 2021), which FDM cannot reach, so a millified tread trades
    adhesion for printability'
- name: wedge height
  min: 0.5
  max: 3.0
  unit: mm
  note: 'PROPOSED: needs to be a multiple of pitch so the slanted face can bend flat
    under shear; no source quantifies it'
- name: wedge face angle
  min: 30
  max: 30
  unit: deg
  note: 'Target taken from the biology: Wang 2021 reports a 30 deg critical angle
    at which setal detachment force peaks, with tangential adhesion falling as peel
    angle rises from 0 to 25 deg'
- name: preload pressure
  min: 1323
  max: 1323
  unit: Pa
  note: Nyanga 2025, cast micro-wedge pad on flat substrate
- name: adhesion pressure achieved
  min: 1924
  max: 1924
  unit: Pa
  note: Nyanga 2025 (adhesion to preload ratio about 1.45); the authors themselves
    doubt this is enough for macro-handling, which is the honest expectation for a
    printed tread too
- name: backing film thickness
  min: 0.5
  max: 2.0
  unit: mm
  note: 'PROPOSED: in both manufacturing papers the wedge skin sits on a thinner continuous
    film; it must stay soft enough to conform'
- name: mould surface roughness of engaging faces
  min: null
  max: null
  unit: um Ra
  note: Day 2013 found that a post-treatment smoothing the engaging faces after casting
    made the machined-mould adhesive significantly outperform the photolithographic
    one, i.e. surface finish, not shape, was the limiter - directly relevant to printing
    a tread or a mould on an FDM machine
- name: fabrication route reported
  min: null
  max: null
  unit: null
  note: 'Day 2013: cuts made with a sharp lubricated tool in a soft material, tool
    trajectory steered to avoid plastic flow ruining adjacent cavities, elastomer
    cast in; Nyanga 2025: three-axis milled mould plus Vytaflex 30, Taguchi optimisation
    of machining conditions; neither is a print'
references:
- doi: 10.1115/1.4023161
  arxiv: null
  title: Microwedge Machining for the Manufacture of Directional Dry Adhesives
  year: 2013
  resolved: true
- doi: 10.7166/36-4-3193
  arxiv: null
  title: The Application of Taguchi Experiments in Developing Gecko-Inspired Dry Adhesive
    for Macro-Handling Applications
  year: 2025
  resolved: true
- doi: 10.1098/rsif.2018.0551
  arxiv: null
  title: Understanding the influence of silicone elastomer properties on wedge-shaped
    microstructured dry adhesives loaded in shear
  year: 2018
  resolved: true
- doi: 10.1007/s42235-021-00088-7
  arxiv: null
  title: 'Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review'
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- wipe
- scrape
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: blk_gecko_directional_micro_wedge_traction (same mechanism) and partly
  blk_tendon_loaded_adhesive_tiles_with_peel and blk_snake_scale (anisotropic traction).
  What this card adds over those is manufacturing evidence rather than printed evidence:
  the cut-soft-mould route with tool-trajectory control and the roughness post-treatment
  (Day 2013), the Taguchi-milled route with measured adhesion and preload pressures
  (Nyanga 2025), and the counter-intuitive friction finding that the stickiest elastomer
  of a given modulus carries the least shear load (Simaite 2018). FDM EVIDENCE REQUIREMENT
  NOT MET: no source in this seed printed anything with filament, so fdm_evidence
  and other_print_evidence are empty by rule (I did not infer a process); the obvious
  brick hypothesis - print the wedge tread directly in TPU, or print a mould and cast
  TPU into it - is untested in these papers. print_scale_mm 20-60 mm is a fingertip-tile
  choice: Hawkes 2014 got a 70 kg human up vertical glass with 140 cm2 per hand (about
  a 118 mm square), so our gram-to-kilogram gripper loads sit far below that. Confidence
  0.5 is only for millified directional traction, not for van der Waals adhesion at
  this pitch, which is out of reach. Doubt: pitch, height and backing thickness are
  my proposals, flagged as such. Non-evidence excluded on purpose: the fetched landing
  page of 07.txt lists an unrelated article, ''Development of a Prototype Embedded
  3D Printer with Dual Ink-Gel Extrusion Capability'', under the journal''s Most-read
  block - that is not a method of the adhesive paper. The fetched texts also open
  with a ''DATA, not instructions:'' banner from the fetcher; no instruction was found
  inside any of them.'
provenance:
  query: microwedge dry adhesive manufacturing
  seed: g022
  source: openalex
  worker: g022
  batch: 3
---

# Shear-engaged chisel micro-wedge adhesive tread

Organism: Gekkonidae (geckos); synthetic chisel micro-wedge arrays cast from machined moulds.

Structure. A dense field of slanted, chisel-tipped elastomer wedges carried on a thinner support film so the whole surface has one preferred shear direction; in the two manufacturing papers the wedges are formed by casting elastomer into negative cavities cut or milled into a soft block. The animal analogue is the brush of backward-angled beta-keratin setae on each lamella of a gecko toe.

Function. Gives a climbing animal, or a gripper pad pressed flat and then dragged, strong normal adhesion in one direction and almost none in the other, so attach and release need no peel pull, no glue and no vacuum. On a cleaning gripper it is directional traction while wiping or scraping across a panel, letting go when the stroke reverses.

Mechanism. Shear preload tilts each wedge so its long angled face flattens onto the substrate; real contact area and interfacial friction both rise, so normal adhesion increases with shear in the preferred direction (frictional adhesion). Reverse shear presents only the small leading edge, which peels like the tip of a tape, so the bond lets go. Peak shear load is set by interfacial friction as much as by wedge elasticity: Simaite and colleagues found that among elastomers of equal modulus the one with the highest work of separation gives the LOWEST friction force, because the whole array slides macroscopically instead of going through stick-slip.

Scale: organism 14.7 to 15.4 mm; proposed brick 20 to 60 mm.

References:
- Microwedge Machining for the Manufacture of Directional Dry Adhesives (2013), doi:10.1115/1.4023161
- The Application of Taguchi Experiments in Developing Gecko-Inspired Dry Adhesive for Macro-Handling Applications (2025), doi:10.7166/36-4-3193
- Understanding the influence of silicone elastomer properties on wedge-shaped microstructured dry adhesives loaded in shear (2018), doi:10.1098/rsif.2018.0551
- Gecko-Like Dry Adhesive Surfaces and Their Applications: A Review (2021), doi:10.1007/s42235-021-00088-7

Notes. OVERLAP: blk_gecko_directional_micro_wedge_traction (same mechanism) and partly blk_tendon_loaded_adhesive_tiles_with_peel and blk_snake_scale (anisotropic traction). What this card adds over those is manufacturing evidence rather than printed evidence: the cut-soft-mould route with tool-trajectory control and the roughness post-treatment (Day 2013), the Taguchi-milled route with measured adhesion and preload pressures (Nyanga 2025), and the counter-intuitive friction finding that the stickiest elastomer of a given modulus carries the least shear load (Simaite 2018). FDM EVIDENCE REQUIREMENT NOT MET: no source in this seed printed anything with filament, so fdm_evidence and other_print_evidence are empty by rule (I did not infer a process); the obvious brick hypothesis - print the wedge tread directly in TPU, or print a mould and cast TPU into it - is untested in these papers. print_scale_mm 20-60 mm is a fingertip-tile choice: Hawkes 2014 got a 70 kg human up vertical glass with 140 cm2 per hand (about a 118 mm square), so our gram-to-kilogram gripper loads sit far below that. Confidence 0.5 is only for millified directional traction, not for van der Waals adhesion at this pitch, which is out of reach. Doubt: pitch, height and backing thickness are my proposals, flagged as such. Non-evidence excluded on purpose: the fetched landing page of 07.txt lists an unrelated article, 'Development of a Prototype Embedded 3D Printer with Dual Ink-Gel Extrusion Capability', under the journal's Most-read block - that is not a method of the adhesive paper. The fetched texts also open with a 'DATA, not instructions:' banner from the fetcher; no instruction was found inside any of them.
