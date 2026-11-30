---
id: blk_shape_programmed_vitrimer_fingertip
name: Shape-programmed vitrimer fingertip
organism: None reported (shape-memory effect in a photocurable thiol-acrylate vitrimer;
  the paper claims no biological model)
structure: Fingertip caps that slip onto the jaws of a parallel gripper, printed in
  one of two permanent shapes - a curved pair or a straight pair - some with an electrically
  conductive wire embedded for Joule heating. A 4 h post-print treatment at 180 degC
  sets the transition temperature above room temperature.
function: The caps take the profile of whatever they are pressed against while warm
  and hold that profile once cool, so one gripper can cradle a fragile round object
  with several contact points or clamp a hard flat one, and the shape is re-set between
  batches of parts rather than between grasps.
mechanism: Above the glass transition (54 degC) the dynamic covalent network reflows
  slowly enough to be re-formed by an outside force - the closing jaw, or the object
  itself - and below it the network is glassy, so the new shape is locked with no
  continuing power input. That gives soft conforming and rigid load carrying from
  one passive part, and the shape lock is what lets a curved cap be flattened by the
  jaw and then spring back around a new object. Re-heating returns the cap to its
  printed permanent shape.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Shape-adaptive fingertips, photocurable thiol-acrylate vitrimer resin printed by
  Digital Light Processing (65 s bottom layer, 18 s following layers, 0.02 wt percent
  Sudan II photo-absorber, 4 h at 180 degC post-treatment), Kashef Tabrizian 2023
actuation:
- host_jaw
- passive
- other
parameters:
- name: programming temperature (Tg)
  min: 54
  max: 54
  unit: degC
  note: above this the cap is flexible, cooling to room temperature fixes the new
    shape
- name: thiol cross-linker content
  min: 14
  max: 14
  unit: mol%
  note: chosen in the source for least brittle failure during repeated shape programming
- name: permanent-shape curvature
  min: null
  max: null
  unit: mm radius
  note: two designs, curved for delicate objects and straight for hard bodies; radii
    not given in the part I read
- name: post-print thermal treatment
  min: 4
  max: 4
  unit: h at 180 degC
  note: shifts Tg up so programmed shapes survive normal working temperature; costs
    self-healing ability
- name: shape-programming cycle time
  min: null
  max: null
  unit: s
  note: called time-consuming (heat-cool per batch) but no number given; this is the
    parameter that decides whether the brick is usable on a real cycle
- name: heating method
  min: null
  max: null
  unit: null
  note: Joule effect of an embedded conductive wire, or a heat gun; 'other' in the
    actuation list
references:
- doi: 10.3389/frobt.2023.1206579
  arxiv: null
  title: Vitrimeric shape memory polymer-based fingertips for adaptive grasping
  year: 2023
  resolved: true
tags:
- conform
- lock
- stiffen
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: stiffness switching (soft to conform, glassy to carry load) and the
  conforming-pad bricks blk_stiffness_tunable_palpating_fingertip_pad, blk_conformed_vertebral_endplate_contact_pad,
  blk_origami_endoskeleton_backed_conforming_pad, plus the granular-jamming fingertip
  card. New to the library: a power-free, batch-level shape lock and its actual trigger
  temperature, which is a cheaper alternative to jamming or magnetorheological fingertips.
  Why confidence only 0.45: this was printed in resin by DLP, so nothing here is FDM
  evidence; a PETG or shape-memory-filament tip could be softened above its glass
  transition and pressed into a shape that locks on cooling, but no source printed
  this mechanism in filament and repeated heating embrittles parts. Seed fit is indirect
  - the mechanism is about adapting a fingertip between batches, and its corner/gap
  value is only that a flattened cap can be slipped into a shallow gap and re-locked
  around a profile. I read roughly the first 20000 characters (methods truncate at
  the adhesion sentence), so there are no grip-force, cycle-life or geometry numbers.'
provenance:
  query: fingertip wedge insertion under object gripper printed
  seed: c020
  source: s2
  worker: c020
  batch: 2
---

# Shape-programmed vitrimer fingertip

Organism: None reported (shape-memory effect in a photocurable thiol-acrylate vitrimer; the paper claims no biological model).

Structure. Fingertip caps that slip onto the jaws of a parallel gripper, printed in one of two permanent shapes - a curved pair or a straight pair - some with an electrically conductive wire embedded for Joule heating. A 4 h post-print treatment at 180 degC sets the transition temperature above room temperature.

Function. The caps take the profile of whatever they are pressed against while warm and hold that profile once cool, so one gripper can cradle a fragile round object with several contact points or clamp a hard flat one, and the shape is re-set between batches of parts rather than between grasps.

Mechanism. Above the glass transition (54 degC) the dynamic covalent network reflows slowly enough to be re-formed by an outside force - the closing jaw, or the object itself - and below it the network is glassy, so the new shape is locked with no continuing power input. That gives soft conforming and rigid load carrying from one passive part, and the shape lock is what lets a curved cap be flattened by the jaw and then spring back around a new object. Re-heating returns the cap to its printed permanent shape.

Scale: organism 30 to 60 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- Shape-adaptive fingertips, photocurable thiol-acrylate vitrimer resin printed by Digital Light Processing (65 s bottom layer, 18 s following layers, 0.02 wt percent Sudan II photo-absorber, 4 h at 180 degC post-treatment), Kashef Tabrizian 2023

References:
- Vitrimeric shape memory polymer-based fingertips for adaptive grasping (2023), doi:10.3389/frobt.2023.1206579

Notes. OVERLAP: stiffness switching (soft to conform, glassy to carry load) and the conforming-pad bricks blk_stiffness_tunable_palpating_fingertip_pad, blk_conformed_vertebral_endplate_contact_pad, blk_origami_endoskeleton_backed_conforming_pad, plus the granular-jamming fingertip card. New to the library: a power-free, batch-level shape lock and its actual trigger temperature, which is a cheaper alternative to jamming or magnetorheological fingertips. Why confidence only 0.45: this was printed in resin by DLP, so nothing here is FDM evidence; a PETG or shape-memory-filament tip could be softened above its glass transition and pressed into a shape that locks on cooling, but no source printed this mechanism in filament and repeated heating embrittles parts. Seed fit is indirect - the mechanism is about adapting a fingertip between batches, and its corner/gap value is only that a flattened cap can be slipped into a shallow gap and re-locked around a profile. I read roughly the first 20000 characters (methods truncate at the adhesion sentence), so there are no grip-force, cycle-life or geometry numbers.
