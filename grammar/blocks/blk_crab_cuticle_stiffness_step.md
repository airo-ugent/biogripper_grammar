---
id: blk_crab_cuticle_stiffness_step
name: Crab cuticle stiffness step
organism: Pachygrapsus crassipes (lined crab); decapod crustacean cuticle generally
structure: 'The limb wall is a four-layer laminate: a thin mineralised epicuticle
  at the surface, a dense exocuticle and a thicker softer endocuticle as the load-bearing
  pair, and a non-mineralised inner membrane. Both load-bearing layers are chitin-protein
  lamellae stacked in a Bouligand twisted-plywood helix and pierced by vertical pore
  canals that make a honeycomb; at a joint the mineral stops and only uncalcified
  arthrodial membrane remains.'
function: One material system gives a crushing-resistant claw, a light stiff walking
  leg and a soft bending hinge at every joint, with hardness concentrated exactly
  where the animal works, and it is rebuilt whole at each moult.
mechanism: 'Stiffness tracks mineral content and lamellar stacking density, so the
  exocuticle is harder and stiffer than the endocuticle and the two differ by more
  than an order of magnitude across their interface, a step rather than a ramp, which
  is what deflects and arrests a crack. Rotating the fibre direction ply by ply keeps
  the laminate from splitting along one orientation, and the ductile pore-canal tubules
  neck in through-thickness tension to stitch the plies together. Laterally the same
  rule is dialled per region: a claw exocuticle is 3 to 4 times harder than a walking-leg
  one because it is more mineralised, and some crabs harden the working tip further
  by tanning it (dark, low-porosity stone-crab tips) or by adding bromine-rich mineral,
  giving about an order of magnitude more fracture resistance than a calcified tip.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: hard-skin layer thickness
  min: 0.4
  max: 2.4
  unit: mm
  note: 'printed exocuticle analogue: perimeter count and dense infill; not sized
    in source'
- name: soft-core layer thickness
  min: 1.0
  max: 6.0
  unit: mm
  note: printed endocuticle analogue; not sized in source
- name: skin-to-core stiffness ratio
  min: 10
  max: 12
  unit: ratio
  note: 'source: abrupt change in hardness and stiffness of more than an order of
    magnitude across the exocuticle-endocuticle interface'
- name: regional hardness factor (claw vs leg)
  min: 3
  max: 4
  unit: ratio
  note: 'source: crab claw exocuticle 3 to 4 times harder than walking-leg exocuticle,
    from greater mineral content'
- name: tip hardening gain
  min: 2
  max: 10
  unit: ratio
  note: 'source: tanned pigmented tips harder and tougher; bromine-rich tips give
    an order of magnitude more fracture resistance than calcified tips'
- name: Bouligand ply rotation
  min: 7
  max: 30
  unit: deg per printed layer
  note: helicoidal stacking is stated; the per-ply angle is my print knob set by the
    layer-rotation angle in the slicer
- name: hinge window width (uncalcified)
  min: 2
  max: 10
  unit: mm
  note: 'printed arthrodial-membrane analogue: strip with no hard skin'
- name: pore-canal cell pitch
  min: 0.6
  max: 3.0
  unit: mm
  note: honeycomb of through-thickness canals is stated; spacing is my estimate
references:
- doi: 10.1016/j.msec.2015.10.033
  arxiv: null
  title: Structure and mechanical properties of selected protective systems in marine
    organisms
  year: 2016
  resolved: true
tags:
- stiffen
- conform
- grasp
- scrape
confidence: 0.68
status: rejected
restricted: false
notes: 'Overlap: ''Crustacean arthrodial membrane webbing'' already carries the unmineralised
  hinge, and the graded-wall idea is close to ''Lamellated graded contact stack'',
  ''Modulus-graded fingertip skin stack'', ''Graded multi-material compliant finger
  link'', ''Human finger tri-layer stiffness gradient'' and ''Curvature-graded armor
  tile thickness''. The distinct content is a step rather than a ramp (more than 10x
  across one interface, deliberately placed to break cracks) plus regional and tip-level
  dialling (3 to 4x claw over leg, tanned or brominated tips at about 10x fracture
  resistance) - a design rule for where to put stiffness in a one-part finger, not
  another gradient curve. Honest limits: this is a stiffness *gradient/step*, switched
  by which region is mineralised, not a switch a print can throw in service; the print
  analogue is a toolchange (PETG or PLA skin on a TPU core) or, on a single extruder,
  infill density, which realistically buys 3 to 5x and not the 10x the biology reports.
  The Bouligand ply angle, layer thicknesses and cell pitch are mine; the review gives
  no cuticle dimensions for this species (it also reports the cuticle as brittle and
  prone to delamination, which a printed laminate should be checked against). Primary
  source is the review''s ref [133] (Chen, Lin, McKittrick & Meyers, Acta Biomater.
  4 (2008) 587-596, crab exoskeletons), not read here. No print evidence in the text.'
provenance:
  query: Structure and mechanical properties of selected protective systems in marine
    organisms
  seed: h03
  source: human
  worker: h03
  batch: 2
---

# Crab cuticle stiffness step

Organism: Pachygrapsus crassipes (lined crab); decapod crustacean cuticle generally.

Structure. The limb wall is a four-layer laminate: a thin mineralised epicuticle at the surface, a dense exocuticle and a thicker softer endocuticle as the load-bearing pair, and a non-mineralised inner membrane. Both load-bearing layers are chitin-protein lamellae stacked in a Bouligand twisted-plywood helix and pierced by vertical pore canals that make a honeycomb; at a joint the mineral stops and only uncalcified arthrodial membrane remains.

Function. One material system gives a crushing-resistant claw, a light stiff walking leg and a soft bending hinge at every joint, with hardness concentrated exactly where the animal works, and it is rebuilt whole at each moult.

Mechanism. Stiffness tracks mineral content and lamellar stacking density, so the exocuticle is harder and stiffer than the endocuticle and the two differ by more than an order of magnitude across their interface, a step rather than a ramp, which is what deflects and arrests a crack. Rotating the fibre direction ply by ply keeps the laminate from splitting along one orientation, and the ductile pore-canal tubules neck in through-thickness tension to stitch the plies together. Laterally the same rule is dialled per region: a claw exocuticle is 3 to 4 times harder than a walking-leg one because it is more mineralised, and some crabs harden the working tip further by tanning it (dark, low-porosity stone-crab tips) or by adding bromine-rich mineral, giving about an order of magnitude more fracture resistance than a calcified tip.

Scale: organism 5 to 40 mm; proposed brick 10 to 40 mm.

References:
- Structure and mechanical properties of selected protective systems in marine organisms (2016), doi:10.1016/j.msec.2015.10.033

Notes. Overlap: 'Crustacean arthrodial membrane webbing' already carries the unmineralised hinge, and the graded-wall idea is close to 'Lamellated graded contact stack', 'Modulus-graded fingertip skin stack', 'Graded multi-material compliant finger link', 'Human finger tri-layer stiffness gradient' and 'Curvature-graded armor tile thickness'. The distinct content is a step rather than a ramp (more than 10x across one interface, deliberately placed to break cracks) plus regional and tip-level dialling (3 to 4x claw over leg, tanned or brominated tips at about 10x fracture resistance) - a design rule for where to put stiffness in a one-part finger, not another gradient curve. Honest limits: this is a stiffness *gradient/step*, switched by which region is mineralised, not a switch a print can throw in service; the print analogue is a toolchange (PETG or PLA skin on a TPU core) or, on a single extruder, infill density, which realistically buys 3 to 5x and not the 10x the biology reports. The Bouligand ply angle, layer thicknesses and cell pitch are mine; the review gives no cuticle dimensions for this species (it also reports the cuticle as brittle and prone to delamination, which a printed laminate should be checked against). Primary source is the review's ref [133] (Chen, Lin, McKittrick & Meyers, Acta Biomater. 4 (2008) 587-596, crab exoskeletons), not read here. No print evidence in the text.
