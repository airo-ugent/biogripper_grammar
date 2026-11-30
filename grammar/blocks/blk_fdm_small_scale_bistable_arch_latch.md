---
id: blk_fdm_small_scale_bistable_arch_latch
name: FDM small-scale bistable arch latch
organism: None (engineered compliant bistable mechanism; this seed returned no biological
  source)
structure: A single printed part in which the flexible beams that carry the bistability
  are printed together with the rest of the body, so no hinge is assembled; the two
  rest shapes come from beams held in a curved, post-buckled state. Ben Salem et al.
  built such a small bistable compliant mechanism by FDM and characterised it experimentally
  and analytically.
function: 'The paper names the two jobs these structures are used for: locking (holding
  a position with no power) and negative-stiffness generation (an element in series
  that cancels part of a mechanism''s elastic stiffness). At millimetre scale the
  authors frame the work as a manufacturing-and-characterisation problem, because
  the geometry is what sets the behaviour.'
mechanism: 'Snap-through between two energy minima separated by a barrier gives the
  latch, and the same curve gives negative stiffness over the rising part of the load
  path. The transferable result is the process coupling: printing small compliant
  bistables is still difficult despite high-accuracy machines, so built-in errors
  in the thin beam sections move the snap load and the barrier height, and the paper
  confronts the measured and modelled response of an FDM part rather than assuming
  the nominal CAD geometry.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence:
- Bistable compliant mechanism prototypes characterised by experiment and model together,
  FDM (fused deposition modeling) with the filament material not stated in the abstract,
  Ben Salem 2019
other_print_evidence: []
actuation:
- passive
parameters:
- name: overall element scale
  min: 10
  max: 60
  unit: mm
  note: my proposal; the abstract stresses small-size compliant bistables as the difficult
    printing case but gives no specimen size
- name: flexure beam or arch thickness
  min: null
  max: null
  unit: mm
  note: 'the print-resolution-limited feature and the main uncertainty for a bistable:
    nominal geometry is not the as-built geometry; value not reported in the abstract'
- name: intended role
  min: null
  max: null
  unit: null
  note: locking or negative-stiffness generation, both named in the abstract
- name: snap-through load and energy barrier
  min: null
  max: null
  unit: null
  note: the quantity the experimental-analytical comparison targets; not in the abstract
- name: material
  min: null
  max: null
  unit: null
  note: FDM filament unstated; pull the paper before assigning this card to PLA, PETG
    or TPU
references:
- doi: 10.1115/detc2019-97872
  arxiv: null
  title: 'Additive Manufacturing of a Bistable Mechanism Using Fused Deposition Modeling:
    Experimental and Theoretical Characterization'
  year: 2019
  resolved: true
tags:
- lock
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Thin source: the abstract gives the process (FDM), the two functions (locking,
  negative stiffness) and the claim that small bistable compliant structures are still
  hard to print and were not finely characterised; it gives no geometry, material,
  size or load numbers, so the mechanism paragraph above is generic compliant-mechanics
  framing around what the abstract does say, and the card should be re-read against
  the conference paper before it is promoted. Overlaps blk_series_bistable_arches_with_negative
  (negative stiffness from arches in series), blk_engage_disengage_bistable_arch_lock,
  blk_impact_latched_bistable_arch_gripper and blk_bistable_snap_through_wrist_orientation;
  its only new content is FDM-specific evidence and the design-for-print caution,
  i.e. tolerance the library has no brick for. The same seed also returned ''Fabrication
  of Bistable Prestressed Curved-Beam'' (10.1109/imnc.2007.4456268, 2007), but the
  hit carries no abstract and no full text, so I did not cite it: a MEMS-scale prestressed
  curved beam is a plausible fifth reference here and worth a follow-up fetch. No
  organism, so bio_scale_mm carries a proposed device scale.'
provenance:
  query: fused deposition bistable mechanism prestressed strip
  seed: t020
  source: crossref
  worker: t020
  batch: 2
---

# FDM small-scale bistable arch latch

Organism: None (engineered compliant bistable mechanism; this seed returned no biological source).

Structure. A single printed part in which the flexible beams that carry the bistability are printed together with the rest of the body, so no hinge is assembled; the two rest shapes come from beams held in a curved, post-buckled state. Ben Salem et al. built such a small bistable compliant mechanism by FDM and characterised it experimentally and analytically.

Function. The paper names the two jobs these structures are used for: locking (holding a position with no power) and negative-stiffness generation (an element in series that cancels part of a mechanism's elastic stiffness). At millimetre scale the authors frame the work as a manufacturing-and-characterisation problem, because the geometry is what sets the behaviour.

Mechanism. Snap-through between two energy minima separated by a barrier gives the latch, and the same curve gives negative stiffness over the rising part of the load path. The transferable result is the process coupling: printing small compliant bistables is still difficult despite high-accuracy machines, so built-in errors in the thin beam sections move the snap load and the barrier height, and the paper confronts the measured and modelled response of an FDM part rather than assuming the nominal CAD geometry.

Scale: organism 10 to 60 mm; proposed brick 10 to 60 mm.

FDM evidence:
- Bistable compliant mechanism prototypes characterised by experiment and model together, FDM (fused deposition modeling) with the filament material not stated in the abstract, Ben Salem 2019

References:
- Additive Manufacturing of a Bistable Mechanism Using Fused Deposition Modeling: Experimental and Theoretical Characterization (2019), doi:10.1115/detc2019-97872

Notes. Thin source: the abstract gives the process (FDM), the two functions (locking, negative stiffness) and the claim that small bistable compliant structures are still hard to print and were not finely characterised; it gives no geometry, material, size or load numbers, so the mechanism paragraph above is generic compliant-mechanics framing around what the abstract does say, and the card should be re-read against the conference paper before it is promoted. Overlaps blk_series_bistable_arches_with_negative (negative stiffness from arches in series), blk_engage_disengage_bistable_arch_lock, blk_impact_latched_bistable_arch_gripper and blk_bistable_snap_through_wrist_orientation; its only new content is FDM-specific evidence and the design-for-print caution, i.e. tolerance the library has no brick for. The same seed also returned 'Fabrication of Bistable Prestressed Curved-Beam' (10.1109/imnc.2007.4456268, 2007), but the hit carries no abstract and no full text, so I did not cite it: a MEMS-scale prestressed curved beam is a plausible fifth reference here and worth a follow-up fetch. No organism, so bio_scale_mm carries a proposed device scale.
