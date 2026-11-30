---
id: blk_human_fingertip_scoop_under_wedge
name: Human fingertip scoop-under wedge
organism: Homo sapiens (human fingertip pulp and distal phalanx)
structure: A terminal segment stiffened on its back by nail and bone and ending in
  a thin, slightly upturned edge, seated on a shear-deformable soft pad. SPARK and
  Hockens-A both copy this as a distal phalanx held vertical by a stopper and spring,
  then tipped outward into an undercut once the pad is pressed against the table.
function: When a thin or flat object lies on a hard surface, the finger descends until
  the pad touches, then slides its leading edge under the object and lifts it, where
  a straight pinch would only push the sheet away. Both papers cite exactly this human
  behaviour (cards, coins, thin sheets) as the target.
mechanism: A straight-line linkage (Kempe in SPARK, offset Hoeckens in Hockens-A)
  keeps the fingertip path normal to the surface, so the reaction force of the table,
  not a sensor, drives the mode switch. A two-stage stopper with an idle stroke lets
  the descent continue past surface contact, and that surplus travel rotates the distal
  segment outward through a four-bar amplifier into the scoop pose; the compliant
  pad conforms to the sheet while the thin edge concentrates contact ahead of it.
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- Hockens-A Hand fingers (phalanges, stoppers, four-bar push links), PLA printed on
  a Bambu Lab A1 and a P1S filament printer, Guo Wang Zhang 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: distal_scoop_flap_length
  min: 35
  max: 70
  unit: mm
  note: 55 mm distal phalange in the PLA-printed Hockens-A hand; sets the undercut
    that slides under media
- name: proximal_link_length
  min: 20
  max: 80
  unit: mm
  note: SPARK Table I lists 80/40/20 mm and a 4:2:1 ratio for its three segments;
    row labels were lost in the text extraction
- name: idle_stroke_before_scoop
  min: 8
  max: 16
  unit: mm
  note: Hockens-A fingertip path stays straight for the first 16 mm, then the push
    link takes over
- name: scoop_flap_rotation
  min: 20
  max: 60
  unit: deg
  note: inward (SPARK) or outward (Hockens-A) tip rotation after the trigger; the
    numeric values sit in tables whose labels did not survive extraction
- name: leading_edge_thickness
  min: 0.4
  max: 2
  unit: mm
  note: the printed hand scoops a 0.5 mm polyethylene sheet at over 88 percent success,
    so the lip must be thinner than the media
- name: four_bar_push_link
  min: 30
  max: 70
  unit: mm
  note: 'Hockens-A scan: one link gives +0.3174 deg/mm (coarse), the other -0.62 deg/mm
    below 60 mm (fine); optimum pair lost in extraction'
- name: scoop_lip_spacer_height
  min: 1
  max: 6
  unit: mm
  note: SPARK added spacers to the fingertip purely to improve the scooping angle
- name: grasp_span_vertical_lift
  min: 0
  max: 122
  unit: mm
  note: 'measured on the printed PLA prototype: 0-122 mm linear grasping range, 87
    mm vertical lifting height'
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
- doi: null
  arxiv: '2504.20506'
  title: 'SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism
    for Vertical Passive Grasp in Environmental Constraints'
  year: 2025
  resolved: true
- doi: 10.1109/lra.2026.3677744
  arxiv: '2602.20466'
  title: 'Grasp to Act: Dexterous Grasping for Tool Use in Dynamic Settings'
  year: 2026
  resolved: true
tags:
- grasp
- capture
- reach
- conform
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: geometry variant of pad_plain (tip pad), and the passive two-state
  tip switch overlaps tip_bistable, though it latches by stopper plus spring rather
  than snap-through; a printed monolithic flexure (brick ''flexure'') could replace
  the spring-and-stopper pair, which is the interesting brick question here. print_scale_mm
  taken from the printed PLA prototype (55 mm distal phalanx, 80 mm links) rather
  than guessed. bio_scale_mm [12,25] mm is general human fingertip anatomy, NOT reported
  in these sources; the papers report the behaviour only. SPARK (2504.20506) built
  a prototype but the extracted text never names a fabrication process or material,
  so it is deliberately absent from both evidence lists. Grasp-to-Act is cited as
  the control-side companion: it models a continuous downward force standing in for
  the weight of the scooped item, plus resistive drag while scooping with a 16-DoF
  LEAP hand, i.e. the load case this tip must hold once it has the cloth; it contributes
  no printed geometry. Table row labels in both linkage papers were lost in HTML-to-text
  extraction, so every value above is real but its symbol assignment is inferred from
  surrounding prose.'
provenance:
  query: scooping grasp
  seed: s188
  source: arxiv
  worker: s188
  batch: 1
---

# Human fingertip scoop-under wedge

Organism: Homo sapiens (human fingertip pulp and distal phalanx).

Structure. A terminal segment stiffened on its back by nail and bone and ending in a thin, slightly upturned edge, seated on a shear-deformable soft pad. SPARK and Hockens-A both copy this as a distal phalanx held vertical by a stopper and spring, then tipped outward into an undercut once the pad is pressed against the table.

Function. When a thin or flat object lies on a hard surface, the finger descends until the pad touches, then slides its leading edge under the object and lifts it, where a straight pinch would only push the sheet away. Both papers cite exactly this human behaviour (cards, coins, thin sheets) as the target.

Mechanism. A straight-line linkage (Kempe in SPARK, offset Hoeckens in Hockens-A) keeps the fingertip path normal to the surface, so the reaction force of the table, not a sensor, drives the mode switch. A two-stage stopper with an idle stroke lets the descent continue past surface contact, and that surplus travel rotates the distal segment outward through a four-bar amplifier into the scoop pose; the compliant pad conforms to the sheet while the thin edge concentrates contact ahead of it.

Scale: organism 12 to 25 mm; proposed brick 40 to 90 mm.

FDM evidence:
- Hockens-A Hand fingers (phalanges, stoppers, four-bar push links), PLA printed on a Bambu Lab A1 and a P1S filament printer, Guo Wang Zhang 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535
- SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism for Vertical Passive Grasp in Environmental Constraints (2025), arXiv:2504.20506
- Grasp to Act: Dexterous Grasping for Tool Use in Dynamic Settings (2026), doi:10.1109/lra.2026.3677744

Notes. Overlap: geometry variant of pad_plain (tip pad), and the passive two-state tip switch overlaps tip_bistable, though it latches by stopper plus spring rather than snap-through; a printed monolithic flexure (brick 'flexure') could replace the spring-and-stopper pair, which is the interesting brick question here. print_scale_mm taken from the printed PLA prototype (55 mm distal phalanx, 80 mm links) rather than guessed. bio_scale_mm [12,25] mm is general human fingertip anatomy, NOT reported in these sources; the papers report the behaviour only. SPARK (2504.20506) built a prototype but the extracted text never names a fabrication process or material, so it is deliberately absent from both evidence lists. Grasp-to-Act is cited as the control-side companion: it models a continuous downward force standing in for the weight of the scooped item, plus resistive drag while scooping with a 16-DoF LEAP hand, i.e. the load case this tip must hold once it has the cloth; it contributes no printed geometry. Table row labels in both linkage papers were lost in HTML-to-text extraction, so every value above is real but its symbol assignment is inferred from surrounding prose.
