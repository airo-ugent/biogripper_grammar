---
id: blk_blister_sweep_by_a_wedge_edge
name: Blister sweep by a wedge edge
organism: 'none — laboratory cleaning tool: leading edge of a wedge-tipped AFM cantilever
  dragging a fluid-filled blister sideways under a 2D membrane'
structure: 'The functional unit is not the tool but the trapped pocket: a 1 µm-wide
  blister of contaminant or fluid wedged between a 2D sheet and its substrate, or
  liquid-like debris caught between stacked h-BN layers, with a hard leading edge
  (8 µm wedge or a clipped-tip cantilever) parked against its upstream side.'
function: Sweeping the blister sideways relocates trapped contamination to a free
  edge, flattening the sheet onto the substrate so the interface becomes uniform again.
  In the source this shows up as removed blisters in tapping-mode height maps, fewer
  wrinkles, narrower exciton emission, and metal contacts that pass uniform photocurrent
  instead of a speckle pattern.
mechanism: 'As the edge drives the blister, the fluid inside it is pressurised at
  the leading edge and that pressure peels the sheet ahead of the blade, so the elastic
  cost of bending the sheet and the adhesion energy of the interface set a threshold
  force: F ≈ 2a·G_A for a blister of radius a. The numbers come out at roughly 2 µN
  to move a 1 µm wide MoS2 blister on SiO2 (G_A ~480 mJ/m²) and roughly 0.5 µN on
  MoS2-h-BN (G_A ~136 mJ/m²), and the source uses them to size its cantilever. A pointy
  tip overruns that threshold locally and rips the sheet where a wide wedge stays
  under it: blisters and wrinkles visibly disappear after a single 102.5 nN pass on
  a monolayer, rising to 1.84 µN where a stiffer h-BN encapsulation layer resists.'
bio_scale_mm:
- 0.001
- 0.03
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pocket_width_mm
  min: 0.001
  max: 20
  unit: mm
  note: source sizes a 1 µm wide blister; the printed analogue is a trapped grit or
    water pocket lifting a gasket, label or liner, 0.5-20 mm
- name: adhesion_energy_mJ_per_m2
  min: 136
  max: 480
  unit: mJ/m²
  note: 'values the source borrows for its force estimate: MoS2-h-BN 136, MoS2 on
    SiO2 480'
- name: push_force_threshold
  min: 0.5
  max: 2
  unit: µN
  note: source estimate F ≈ 2a·G_A for a 1 µm wide blister; scales linearly with pocket
    width and with adhesion energy
- name: normal_force_used
  min: 0.0272
  max: 1.84
  unit: µN
  note: '27.2, 89.7 and 102.5 nN on monolayers, 1.84 µN where an h-BN encapsulation
    layer is stiffer: harder lid needs a harder push'
- name: drag_distance_mm
  min: 0.015
  max: 40
  unit: mm
  note: source drags contaminants to the edge of a 30 µm scan box; printed stroke
    to the nearest free edge of a surface
- name: gap_closure_nm
  min: 1.4
  max: 1.4
  unit: nm
  note: apparent WS2 thickness fell 4.8 -> 3.4 nm once the interfacial debris was
    swept, i.e. a measurable proxy for how much contamination sat under a film
- name: rake_angle_deg
  min: 10
  max: 45
  unit: deg
  note: not stated numerically in the source; printed wedge lip angle, borrowing the
    10-45 deg window of tip_nail_scoop as a template start
references:
- doi: null
  arxiv: '2604.11595'
  title: Pt-wedge squeegee cleaning of two-dimensional materials and heterostructures
  year: 2026
  resolved: true
tags:
- clean
- scrape
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Second, separable mechanism from the same single usable hit; organism is none
  by the application-paper rule. Proposed brick, stated here rather than in the mechanism
  field to keep that field to three sentences: a wedge lip that rides under the lifted
  edge of a liner, gasket or label on a curved surface and drags the debris pocket
  out to the free edge, where a flat blade would only ride over it. NO FDM EVIDENCE
  anywhere in either seed hit (fused filament, FFF and filament printer all absent),
  so fdm_evidence and other_print_evidence are both empty here - this card describes
  a physics, not a printed build - and it fails the class gate ''FDM evidence decides''.
  All forces quoted are nano- and micronewtons, the largest being 1.84 µN on the h-BN
  encapsulated stack; a cobot fingertip delivers newtons, so the threshold law F ≈
  2a·G_A is the transferable part (sweep force should scale with pocket width and
  interface adhesion), not the magnitude. other_print_evidence is empty on purpose:
  the FIB-deposited blade belongs to the companion blade card and is not this mechanism.
  Overlap: closest brick is tip_nail_scoop (nail-backed slanted peeling lip, protrusion_mm
  0.5-6, yield_deg 0-30), whose sources already cover scooping under a thin sheet
  - this card adds a quantitative force threshold that scales with defect width, which
  tip_nail_scoop has no parameter for. Lowest confidence of the three cards: the effect
  is demonstrated only on atomically thin flakes at nN-uN loads, and at gripper scale
  lifting a millimetre-thick liner is governed by bending stiffness rather than by
  blister pressurisation.'
provenance:
  query: squeegee
  seed: k004
  source: arxiv
  worker: k004
  batch: 4
---

# Blister sweep by a wedge edge

Organism: none — laboratory cleaning tool: leading edge of a wedge-tipped AFM cantilever dragging a fluid-filled blister sideways under a 2D membrane.

Structure. The functional unit is not the tool but the trapped pocket: a 1 µm-wide blister of contaminant or fluid wedged between a 2D sheet and its substrate, or liquid-like debris caught between stacked h-BN layers, with a hard leading edge (8 µm wedge or a clipped-tip cantilever) parked against its upstream side.

Function. Sweeping the blister sideways relocates trapped contamination to a free edge, flattening the sheet onto the substrate so the interface becomes uniform again. In the source this shows up as removed blisters in tapping-mode height maps, fewer wrinkles, narrower exciton emission, and metal contacts that pass uniform photocurrent instead of a speckle pattern.

Mechanism. As the edge drives the blister, the fluid inside it is pressurised at the leading edge and that pressure peels the sheet ahead of the blade, so the elastic cost of bending the sheet and the adhesion energy of the interface set a threshold force: F ≈ 2a·G_A for a blister of radius a. The numbers come out at roughly 2 µN to move a 1 µm wide MoS2 blister on SiO2 (G_A ~480 mJ/m²) and roughly 0.5 µN on MoS2-h-BN (G_A ~136 mJ/m²), and the source uses them to size its cantilever. A pointy tip overruns that threshold locally and rips the sheet where a wide wedge stays under it: blisters and wrinkles visibly disappear after a single 102.5 nN pass on a monolayer, rising to 1.84 µN where a stiffer h-BN encapsulation layer resists.

Scale: organism 0.001 to 0.03 mm; proposed brick 10 to 30 mm.

References:
- Pt-wedge squeegee cleaning of two-dimensional materials and heterostructures (2026), arXiv:2604.11595

Notes. Second, separable mechanism from the same single usable hit; organism is none by the application-paper rule. Proposed brick, stated here rather than in the mechanism field to keep that field to three sentences: a wedge lip that rides under the lifted edge of a liner, gasket or label on a curved surface and drags the debris pocket out to the free edge, where a flat blade would only ride over it. NO FDM EVIDENCE anywhere in either seed hit (fused filament, FFF and filament printer all absent), so fdm_evidence and other_print_evidence are both empty here - this card describes a physics, not a printed build - and it fails the class gate 'FDM evidence decides'. All forces quoted are nano- and micronewtons, the largest being 1.84 µN on the h-BN encapsulated stack; a cobot fingertip delivers newtons, so the threshold law F ≈ 2a·G_A is the transferable part (sweep force should scale with pocket width and interface adhesion), not the magnitude. other_print_evidence is empty on purpose: the FIB-deposited blade belongs to the companion blade card and is not this mechanism. Overlap: closest brick is tip_nail_scoop (nail-backed slanted peeling lip, protrusion_mm 0.5-6, yield_deg 0-30), whose sources already cover scooping under a thin sheet - this card adds a quantitative force threshold that scales with defect width, which tip_nail_scoop has no parameter for. Lowest confidence of the three cards: the effect is demonstrated only on atomically thin flakes at nN-uN loads, and at gripper scale lifting a millimetre-thick liner is governed by bending stiffness rather than by blister pressurisation.
