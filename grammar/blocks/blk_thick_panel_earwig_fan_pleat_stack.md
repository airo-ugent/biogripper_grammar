---
id: blk_thick_panel_earwig_fan_pleat_stack
name: Thick-panel earwig fan pleat stack
organism: Dermaptera (earwig) hindwing crease pattern, rebuilt as a thick-panel pattern
  by Kitajima et al. 2024
structure: 'The earwig''s radial pleat pattern: alternating mountain and valley creases
  fanning out from the anal ring, here carried by facets that have real thickness,
  each crease displaced off the facet mid-surface so neighbouring thick panels clear
  one another through the fold.'
function: In the insect it packs dozens of membrane pleats into a thin stack under
  the short forewings. In a printed brick it lets a semi-rigid panel fold flat and
  deploy repeatably instead of jamming at the apices, which is the failure mode of
  every zero-thickness origami gripper panel.
mechanism: 'A zero-thickness crease pattern develops self-interference as soon as
  facets are thick. Kitajima et al. give a thickness accommodation for the earwig
  pattern in two folding modes, one per mountain/valley line assignment: the crease
  lines are offset (and facet corners resolved) so rotation about the shifted axis
  keeps the thick material clear, and they check the result by building a model out
  of thick material and observing its deployment. The geometry is generated from the
  earwig crease pattern by an algorithmic design tool, so pleat count and assignment
  are tunable rather than copied.'
bio_scale_mm:
- 5.0
- 15.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: facet (panel) thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; the whole point of the paper - thickness must be accommodated, not
    ignored
- name: crease offset from facet mid-surface
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed as half the facet thickness plus clearance; the paper's accommodation
    quantity, value not in the abstract
- name: pleats per fan
  min: 6
  max: 16
  unit: count
  note: proposed; earwig fans carry many radial pleats, print resolution is the limit
- name: mountain/valley assignment mode
  min: 1
  max: 2
  unit: mode
  note: the paper solves the interference separately for each of the two folding modes
    - a template should ship both variants
- name: full fold angle per crease
  min: 120
  max: 180
  unit: deg
  note: proposed; deployed flat to fully collapsed
- name: panel span (long edge)
  min: 30
  max: 80
  unit: mm
  note: proposed fingertip-to-finger skin size
references:
- doi: 10.21203/rs.3.rs-4839626/v1
  arxiv: null
  title: Thickness Accommodation in Earwig Fan Folding
  year: 2024
  resolved: true
- doi: 10.3390/biomimetics11010009
  arxiv: null
  title: 'Quantifying Nature''s Bistability: Simulation of Earwig Fan Folding'
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- wipe
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: blk_monolithic_thickness_tiered_origami_fold (organism ''none (spatially
  programmed stiffness anisotropy)'' - generic thick-panel tiering; this card adds
  the earwig radial-pleat crease pattern and a per-crease mountain/valley solution),
  blk_petg_miura_thin_fold_panel_chain (PETG folded panel, but Miura and ''thin-fold'',
  i.e. it does not solve thickness), blk_earwig_anal_fan_ring_fold (biology, zero-thickness).
  WHAT THIS ADDS: the interference fix that a 1-4 mm printed facet actually needs,
  in both crease assignments. EVIDENCE: the preprint says a model was made ''of thick
  materials'' to verify deployment but does not say it was printed, so it is in NEITHER
  evidence list - recording it would be inferring the process. Binder 2025 is cited
  because its upscaled fan geometry is the size at which thickness interference bites;
  I chose 30-80 mm print scale as a fingertip/finger panel, and [5,15] mm bio scale
  is inferred from earwig hindwing size (the abstract gives none). CAUTION: Research
  Square v1 preprint, not evidently peer-reviewed - verify the accommodation construction
  before it becomes a template; also confirm it is not a duplicate of the thickness-tiered
  brick once that brick''s full card text is available (bricks.json carries only id/name/organism/status,
  no references).'
provenance:
  query: earwig wing folding
  seed: b006
  source: crossref
  worker: b006
  batch: 3
---

# Thick-panel earwig fan pleat stack

Organism: Dermaptera (earwig) hindwing crease pattern, rebuilt as a thick-panel pattern by Kitajima et al. 2024.

Structure. The earwig's radial pleat pattern: alternating mountain and valley creases fanning out from the anal ring, here carried by facets that have real thickness, each crease displaced off the facet mid-surface so neighbouring thick panels clear one another through the fold.

Function. In the insect it packs dozens of membrane pleats into a thin stack under the short forewings. In a printed brick it lets a semi-rigid panel fold flat and deploy repeatably instead of jamming at the apices, which is the failure mode of every zero-thickness origami gripper panel.

Mechanism. A zero-thickness crease pattern develops self-interference as soon as facets are thick. Kitajima et al. give a thickness accommodation for the earwig pattern in two folding modes, one per mountain/valley line assignment: the crease lines are offset (and facet corners resolved) so rotation about the shifted axis keeps the thick material clear, and they check the result by building a model out of thick material and observing its deployment. The geometry is generated from the earwig crease pattern by an algorithmic design tool, so pleat count and assignment are tunable rather than copied.

Scale: organism 5 to 15 mm; proposed brick 30 to 80 mm.

References:
- Thickness Accommodation in Earwig Fan Folding (2024), doi:10.21203/rs.3.rs-4839626/v1
- Quantifying Nature's Bistability: Simulation of Earwig Fan Folding (2025), doi:10.3390/biomimetics11010009

Notes. OVERLAP: blk_monolithic_thickness_tiered_origami_fold (organism 'none (spatially programmed stiffness anisotropy)' - generic thick-panel tiering; this card adds the earwig radial-pleat crease pattern and a per-crease mountain/valley solution), blk_petg_miura_thin_fold_panel_chain (PETG folded panel, but Miura and 'thin-fold', i.e. it does not solve thickness), blk_earwig_anal_fan_ring_fold (biology, zero-thickness). WHAT THIS ADDS: the interference fix that a 1-4 mm printed facet actually needs, in both crease assignments. EVIDENCE: the preprint says a model was made 'of thick materials' to verify deployment but does not say it was printed, so it is in NEITHER evidence list - recording it would be inferring the process. Binder 2025 is cited because its upscaled fan geometry is the size at which thickness interference bites; I chose 30-80 mm print scale as a fingertip/finger panel, and [5,15] mm bio scale is inferred from earwig hindwing size (the abstract gives none). CAUTION: Research Square v1 preprint, not evidently peer-reviewed - verify the accommodation construction before it becomes a template; also confirm it is not a duplicate of the thickness-tiered brick once that brick's full card text is available (bricks.json carries only id/name/organism/status, no references).
