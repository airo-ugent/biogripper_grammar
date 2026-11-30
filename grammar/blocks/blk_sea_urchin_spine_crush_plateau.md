---
id: blk_sea_urchin_spine_crush_plateau
name: Sea urchin spine crush plateau
organism: Heterocentrotus mammillatus and Paracentrotus lividus (sea urchins, Echinoidea)
structure: A spine is a tube whose wall is built from about twenty plates radiating
  around a central core, of magnesium-substituted calcite (MgxCa1-xCO3 with 0.02 to
  0.15 Mg) containing 30 to 50 nm nanocrystals glued by amino-acid layers a few hundred
  nanometres thick. Porosity rises from about 10 per cent at the outer surface and
  at the dense growth rings to about 60 per cent in the medullary core.
function: 'The spines keep predators off the test at low mass and are regenerated
  when lost. Under a bite they do not snap clean off: they crush progressively, and
  they break preferentially at the magnesium-richer base, leaving a fragment in the
  attacker''s mouth.'
mechanism: In compression the dense outer sheath carries load to a peak stress, then
  the porous core collapses cell by cell at a nearly constant force, so the force-displacement
  curve looks like a classical cellular solid rather than a monolithic ceramic. Stiffness
  therefore switches at a designed load, high before yield and low across the plateau,
  and rises again once the core densifies. Grading mineral content along the length
  moves the failure plane to where the animal wants it.
bio_scale_mm:
- 10.0
- 300.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: radial plate count
  min: 8
  max: 20
  unit: count
  note: review's SEM fracture surface of P. lividus shows 20 plates radiating from
    a central core
- name: sheath porosity
  min: 5
  max: 12
  unit: '%'
  note: 'source: about 10% at the surface and in the growth rings'
- name: core porosity
  min: 40
  max: 60
  unit: '%'
  note: 'source: about 60% in the medullary core'
- name: spine diameter
  min: 3
  max: 10
  unit: mm
  note: 'source: up to 1 cm in diameter'
- name: spine length
  min: 20
  max: 300
  unit: mm
  note: 'source: up to 30 cm'
- name: length to diameter ratio
  min: 5
  max: 30
  unit: ratio
  note: implied by the reported length and diameter limits
- name: sheath-to-total radius ratio
  min: 0.08
  max: 0.3
  unit: ratio
  note: not in source; printed knob that sets peak force
- name: magnesium substitution x
  min: 0.02
  max: 0.15
  unit: ratio
  note: source range; printed analogue is a filament or infill change along the length,
    highest at the base where the spine is designed to break
references:
- doi: 10.1016/j.msec.2015.10.033
  arxiv: null
  title: Structure and mechanical properties of selected protective systems in marine
    organisms
  year: 2016
  resolved: true
tags:
- brush
- conform
- capture
- stiffen
confidence: 0.78
status: rejected
restricted: false
notes: 'Overlap: ''Sea urchin spine field'' (same animal, array-level), ''Urchin spine
  catch apparatus ligament'' and ''Urchin spine joint postural lock'' and ''Agitation-set
  spine ligament catch'' (neural/mutable-collagen stiffening, a different route to
  the same end), ''Autotomy plane sacrificial breakage zones'' (the basal break plane),
  ''Heel-pad compartmented lattice'', ''Buckling planta adaptive finger'', ''Graded
  spongy bone impact layer''. New here and not carried by those bricks: the quantified
  wall gradient (10% to 60% porosity), the ~20 radial plates around a hollow core,
  and the magnesium-driven basal failure plane, which together give a printable force-limiter:
  a bristle or segment that is stiff until a set load, then holds a plateau so a cleaning
  brush cannot damage the surface or strip itself. This is the only card of the batch
  whose organism dimensions are actually reported by the source. Values trace to the
  review''s refs [163] (Presser et al., J. Bionic Eng. 6 (2009) 203-213) and [164]-[167]
  (mesocrystal/nanocrystal papers), not read here. Note [163] measures the plateau
  in compression on dead spines; no live stiffness control is claimed. No print evidence
  in the text; the plateau in a print comes from lattice buckling in TPU or from thin-wall
  crushing in PETG/PLA.'
provenance:
  query: Structure and mechanical properties of selected protective systems in marine
    organisms
  seed: h03
  source: human
  worker: h03
  batch: 2
---

# Sea urchin spine crush plateau

Organism: Heterocentrotus mammillatus and Paracentrotus lividus (sea urchins, Echinoidea).

Structure. A spine is a tube whose wall is built from about twenty plates radiating around a central core, of magnesium-substituted calcite (MgxCa1-xCO3 with 0.02 to 0.15 Mg) containing 30 to 50 nm nanocrystals glued by amino-acid layers a few hundred nanometres thick. Porosity rises from about 10 per cent at the outer surface and at the dense growth rings to about 60 per cent in the medullary core.

Function. The spines keep predators off the test at low mass and are regenerated when lost. Under a bite they do not snap clean off: they crush progressively, and they break preferentially at the magnesium-richer base, leaving a fragment in the attacker's mouth.

Mechanism. In compression the dense outer sheath carries load to a peak stress, then the porous core collapses cell by cell at a nearly constant force, so the force-displacement curve looks like a classical cellular solid rather than a monolithic ceramic. Stiffness therefore switches at a designed load, high before yield and low across the plateau, and rises again once the core densifies. Grading mineral content along the length moves the failure plane to where the animal wants it.

Scale: organism 10 to 300 mm; proposed brick 12 to 45 mm.

References:
- Structure and mechanical properties of selected protective systems in marine organisms (2016), doi:10.1016/j.msec.2015.10.033

Notes. Overlap: 'Sea urchin spine field' (same animal, array-level), 'Urchin spine catch apparatus ligament' and 'Urchin spine joint postural lock' and 'Agitation-set spine ligament catch' (neural/mutable-collagen stiffening, a different route to the same end), 'Autotomy plane sacrificial breakage zones' (the basal break plane), 'Heel-pad compartmented lattice', 'Buckling planta adaptive finger', 'Graded spongy bone impact layer'. New here and not carried by those bricks: the quantified wall gradient (10% to 60% porosity), the ~20 radial plates around a hollow core, and the magnesium-driven basal failure plane, which together give a printable force-limiter: a bristle or segment that is stiff until a set load, then holds a plateau so a cleaning brush cannot damage the surface or strip itself. This is the only card of the batch whose organism dimensions are actually reported by the source. Values trace to the review's refs [163] (Presser et al., J. Bionic Eng. 6 (2009) 203-213) and [164]-[167] (mesocrystal/nanocrystal papers), not read here. Note [163] measures the plateau in compression on dead spines; no live stiffness control is claimed. No print evidence in the text; the plateau in a print comes from lattice buckling in TPU or from thin-wall crushing in PETG/PLA.
