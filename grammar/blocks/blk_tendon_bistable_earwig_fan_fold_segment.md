---
id: blk_tendon_bistable_earwig_fan_fold_segment
name: Tendon-bistable earwig fan fold segment
organism: Dermaptera (earwigs) - hindwing anal fan, as modelled by Binder et al. 2025
structure: 'A wedge of the earwig hindwing fan: stiff anal veins radiating from a
  ring at the wing base act as bars, the pleated membrane between consecutive veins
  acts as hinges, and an elastic line runs along the fan like a tendon. Binder et
  al. model exactly this as a bar-and-hinge net with elastic tendons.'
function: It lets a wing much longer than the abdomen be collapsed into a flat stack
  in one stroke and then be held spread and load-bearing in flight, with no muscles
  inside the wing at all. For a gripper it is a segment that latches in each of two
  postures and switches between them on one tendon pull.
mechanism: The fan section has two stable states, folded and deployed, separated by
  an energy barrier. A single tendon with series elasticity supplies the pull, and
  the tendon's own stretch stores and returns the snap-through energy, so the required
  tendon stiffness band is what decides whether the section flips or simply holds
  its state. Binder et al. characterise this bistability for one tendon and for the
  whole fan section and show the tendon properties needed to transition between stable
  states once the wing geometry is upscaled to an engineering size.
bio_scale_mm:
- 3.0
- 12.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: vein bars per fan section
  min: 5
  max: 14
  unit: count
  note: proposed; the paper models 'sections' of the anal fan and does not fix a bar
    count for a brick
- name: bar (vein) length
  min: 15
  max: 60
  unit: mm
  note: proposed for a printed finger segment; no dimension in the abstract
- name: pleat sector angle between creases
  min: 8
  max: 30
  unit: deg
  note: proposed; governs how many pleats fit the folded stack
- name: hinge (crease) length
  min: 10
  max: 60
  unit: mm
  note: proposed; set by print span
- name: crease wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; thin enough for TPU/PETG to snap, thick enough to survive scraping
- name: tendon series stiffness
  min: null
  max: null
  unit: N/mm
  note: THIS is the paper's real output ('required tendon characteristics ... identified
    within a reasonable range'); the numbers are in the article body, not the abstract
    - pull them before templating
- name: snap-through (transition) force
  min: null
  max: null
  unit: N
  note: not in the abstract; the decisive parameter for a tendon-driven stiffness
    switch
- name: energy barrier between stable states
  min: null
  max: null
  unit: mJ
  note: the paper frames bistability this way; values not in the abstract
references:
- doi: 10.3390/biomimetics11010009
  arxiv: null
  title: 'Quantifying Nature''s Bistability: Simulation of Earwig Fan Folding'
  year: 2025
  resolved: true
- doi: 10.1242/bio.016527
  arxiv: null
  title: Simultaneous optimisation of earwig hindwings for flight and folding
  year: 2016
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: blk_bistable_mid_wing_four_plate_node (earwig hindwing bistability,
  but passive/structural, no tendon), blk_earwig_anal_fan_ring_fold and blk_circular_rib_base_fan_out_ring
  (same fan geometry, no switching), blk_series_elastic_tendon_tension_block / blk_muscle_tendon_series_elastic_joint
  / blk_strain_stiffening_series_elastic_tendon (series elasticity, no insect fan).
  WHAT THIS ADDS: tendon elasticity as the explicit design variable that sets the
  bistable transition, plus a stated upscaling route from wing geometry to engineering
  size - it also serves the batch class ''stiffness switching by tendon or servo'',
  which the existing earwig cards do not. Deiters 2016 is cited as the biological
  reason the two states can be held without muscles. DOUBTS: simulation only (Python/MuJoCo
  bar-and-hinge), nothing printed or physically tested in this source; abstract reports
  no geometry, force or stiffness values, so every number above is my proposal except
  where marked null. bio_scale_mm [3,12] is an inference from typical dermapteran
  fan-section size, not a reported figure. print_scale_mm 40-90 mm is my choice for
  a finger segment (the paper upscales toward space deployables, not grippers); Deiters
  is the abstract-level second reference - I saw only its abstract, not its full text.'
provenance:
  query: earwig wing folding
  seed: b006
  source: crossref
  worker: b006
  batch: 3
---

# Tendon-bistable earwig fan fold segment

Organism: Dermaptera (earwigs) - hindwing anal fan, as modelled by Binder et al. 2025.

Structure. A wedge of the earwig hindwing fan: stiff anal veins radiating from a ring at the wing base act as bars, the pleated membrane between consecutive veins acts as hinges, and an elastic line runs along the fan like a tendon. Binder et al. model exactly this as a bar-and-hinge net with elastic tendons.

Function. It lets a wing much longer than the abdomen be collapsed into a flat stack in one stroke and then be held spread and load-bearing in flight, with no muscles inside the wing at all. For a gripper it is a segment that latches in each of two postures and switches between them on one tendon pull.

Mechanism. The fan section has two stable states, folded and deployed, separated by an energy barrier. A single tendon with series elasticity supplies the pull, and the tendon's own stretch stores and returns the snap-through energy, so the required tendon stiffness band is what decides whether the section flips or simply holds its state. Binder et al. characterise this bistability for one tendon and for the whole fan section and show the tendon properties needed to transition between stable states once the wing geometry is upscaled to an engineering size.

Scale: organism 3 to 12 mm; proposed brick 40 to 90 mm.

References:
- Quantifying Nature's Bistability: Simulation of Earwig Fan Folding (2025), doi:10.3390/biomimetics11010009
- Simultaneous optimisation of earwig hindwings for flight and folding (2016), doi:10.1242/bio.016527

Notes. OVERLAP: blk_bistable_mid_wing_four_plate_node (earwig hindwing bistability, but passive/structural, no tendon), blk_earwig_anal_fan_ring_fold and blk_circular_rib_base_fan_out_ring (same fan geometry, no switching), blk_series_elastic_tendon_tension_block / blk_muscle_tendon_series_elastic_joint / blk_strain_stiffening_series_elastic_tendon (series elasticity, no insect fan). WHAT THIS ADDS: tendon elasticity as the explicit design variable that sets the bistable transition, plus a stated upscaling route from wing geometry to engineering size - it also serves the batch class 'stiffness switching by tendon or servo', which the existing earwig cards do not. Deiters 2016 is cited as the biological reason the two states can be held without muscles. DOUBTS: simulation only (Python/MuJoCo bar-and-hinge), nothing printed or physically tested in this source; abstract reports no geometry, force or stiffness values, so every number above is my proposal except where marked null. bio_scale_mm [3,12] is an inference from typical dermapteran fan-section size, not a reported figure. print_scale_mm 40-90 mm is my choice for a finger segment (the paper upscales toward space deployables, not grippers); Deiters is the abstract-level second reference - I saw only its abstract, not its full text.
