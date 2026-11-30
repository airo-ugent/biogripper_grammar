---
id: blk_crossed_ply_two_stage_recruitment_sleeve
name: Crossed-ply two-stage recruitment sleeve
organism: Paracentrotus lividus (purple sea urchin), peristomial membrane
structure: A ring of flexible body wall between the shell and the masticatory lantern,
  whose collagenous dermis is three histologically distinct sublayers of crossed fibre
  arrays, made of separate fibre populations.
function: It has to carry the pull that protracts and retracts the lantern while still
  letting the mouth region flex, so a soft travel and then a firm stop is exactly
  what the animal needs.
mechanism: 'Loaded out of plane, as during lantern protraction, the crossed plies
  first give low stiffness while they rotate and unload, then switch to high stiffness
  as the fibres come into line with the load, giving a strongly nonlinear two-phase
  load-deformation curve. Because the fibre populations are separately controlled
  chemically, the animal can move that knee point rather than accept it. Decellularised
  sea cucumber collagen shows the architecture alone sets the level: removing every
  cell left the 2-D structure intact but raised the fraction of ordered fibrils and
  dramatically increased bulk stiffness.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
- host_jaw
parameters:
- name: ply angle
  min: 20.0
  max: 70.0
  unit: degrees
  note: crossed-fibre arrays; sets where the second stage starts
- name: number of plies
  min: 2.0
  max: 3.0
  unit: count
  note: three histologically distinct sublayers in the dermis
- name: ply thickness
  min: 0.3
  max: 1.2
  unit: mm
  note: one filament width to three
- name: sleeve wall thickness
  min: 1.5
  max: 5.0
  unit: mm
  note: all plies together
- name: sleeve inner diameter
  min: 15.0
  max: 40.0
  unit: mm
  note: fits over a finger root or a wrist neck
- name: sleeve length
  min: 20.0
  max: 60.0
  unit: mm
  note: covers one or two joints
- name: per-ply preload travel
  min: 2.0
  max: 10.0
  unit: mm
  note: take-up stroke that moves the knee point, the printable version of differential
    fibre-population control
- name: second-stage stiffness gain
  min: 2.0
  max: 10.0
  unit: x
  note: 2-3x from mechanical stimulation and 4-8x from ionic stimulation measured
    in echinoderm dermis
references:
- doi: 10.1080/11250009409355857
  arxiv: null
  title: Microarchitecture and mechanics of the sea-urchin peristomial membrane
  year: 1994
  resolved: true
- doi: 10.1002/adfm.77289
  arxiv: null
  title: 'Mechanically Mutable Matrices: A Hierarchical Investigation of Decellularized
    Sea Cucumber Collagen as an Adaptable Scaffold Material'
  year: 2026
  resolved: true
- doi: 10.3390/md21120610
  arxiv: null
  title: Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic?
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.75
status: verified
restricted: false
notes: 'Overlaps blk_dermal_collagen_ply_laminae, blk_layer_jammed_printed_lamina_finger,
  blk_tendon_slack_take_up_strain_stiffening and blk_regional_stiffening_patches_select_joints,
  but the organism and the geometry are new to the library (a sea urchin mutable-dermis
  ring, not a cucumber dermis). New content: a two-phase stiffness ramp that is re-settable
  by tensioning individual plies, which is the cheapest printable stiffness switch
  for a scraping task (free travel to wrap, then a hard wall so the tip does not fold
  under load). bio_scale_mm 5-20 mm is an estimate for the membrane ring around the
  lantern of a sea urchin, not a number the abstract gives; flagging that explicitly.
  print_scale_mm 20-60 mm chosen as a wrist or inter-segment sleeve on a cobot gripper.
  No source printed or built a robotic version, so both evidence lists are empty.'
provenance:
  query: sea cucumber dermis stiffness change mechanics
  seed: j025
  source: openalex
  worker: j025
  batch: 3
---

# Crossed-ply two-stage recruitment sleeve

Organism: Paracentrotus lividus (purple sea urchin), peristomial membrane.

Structure. A ring of flexible body wall between the shell and the masticatory lantern, whose collagenous dermis is three histologically distinct sublayers of crossed fibre arrays, made of separate fibre populations.

Function. It has to carry the pull that protracts and retracts the lantern while still letting the mouth region flex, so a soft travel and then a firm stop is exactly what the animal needs.

Mechanism. Loaded out of plane, as during lantern protraction, the crossed plies first give low stiffness while they rotate and unload, then switch to high stiffness as the fibres come into line with the load, giving a strongly nonlinear two-phase load-deformation curve. Because the fibre populations are separately controlled chemically, the animal can move that knee point rather than accept it. Decellularised sea cucumber collagen shows the architecture alone sets the level: removing every cell left the 2-D structure intact but raised the fraction of ordered fibrils and dramatically increased bulk stiffness.

Scale: organism 5 to 20 mm; proposed brick 20 to 60 mm.

References:
- Microarchitecture and mechanics of the sea-urchin peristomial membrane (1994), doi:10.1080/11250009409355857
- Mechanically Mutable Matrices: A Hierarchical Investigation of Decellularized Sea Cucumber Collagen as an Adaptable Scaffold Material (2026), doi:10.1002/adfm.77289
- Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic? (2023), doi:10.3390/md21120610

Notes. Overlaps blk_dermal_collagen_ply_laminae, blk_layer_jammed_printed_lamina_finger, blk_tendon_slack_take_up_strain_stiffening and blk_regional_stiffening_patches_select_joints, but the organism and the geometry are new to the library (a sea urchin mutable-dermis ring, not a cucumber dermis). New content: a two-phase stiffness ramp that is re-settable by tensioning individual plies, which is the cheapest printable stiffness switch for a scraping task (free travel to wrap, then a hard wall so the tip does not fold under load). bio_scale_mm 5-20 mm is an estimate for the membrane ring around the lantern of a sea urchin, not a number the abstract gives; flagging that explicitly. print_scale_mm 20-60 mm chosen as a wrist or inter-segment sleeve on a cobot gripper. No source printed or built a robotic version, so both evidence lists are empty.
