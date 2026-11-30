---
id: blk_tilted_rod_forest_directional_friction
name: Tilted rod forest directional friction
organism: None in seed source (grown tilted titania nanorod forest); inclined insect
  setae and gecko spinules are the unnamed biological analogue
structure: A dense canopy of stiff rods that all lean the same way, reported as tilted
  about 57 degrees, carried on a rigid backing so the rod tips and not the backing
  meet the countersurface.
function: It grips hard when slid against the lean and slips easily when slid with
  the lean, so one surface reads as two different materials depending on stroke direction.
  The authors propose it as a direction- and velocity-dependent sensor for microscale
  sliding.
mechanism: Sliding with the lean presses the rods down onto the substrate and grows
  the real contact area, while sliding against the lean lifts the tips and the contact
  collapses; that is the along/opposite asymmetry the paper measures. Friction also
  falls roughly logarithmically with sliding speed, attributed to viscoelastic bending
  of the rods and reproduced by a Standard Linear Solid creep model. The anisotropy
  is therefore set by rod angle, slenderness and a viscoelastic time constant rather
  than by chemistry, and the speed sensitivity is largest for strokes perpendicular
  to the tilt.
bio_scale_mm:
- 0.001
- 1.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: rod lean from surface
  min: 30
  max: 70
  unit: deg
  note: source forest is tilted ~57 deg; the abstract does not say whether the angle
    is measured from the plane or from the normal
- name: printable bristle diameter
  min: 0.8
  max: 3.0
  unit: mm
  note: my FDM floor for a self-supporting inclined pin; the source works at nanorod
    scale
- name: bristle height
  min: 2
  max: 8
  unit: mm
  note: proposed; with diameter it sets the bending compliance that carries the speed
    dependence
- name: stroke angle to lean direction
  min: 0
  max: 180
  unit: deg
  note: source measures along, opposite and perpendicular to the tilt
- name: sliding speed
  min: null
  max: null
  unit: mm/s
  note: four speeds tested, values not in the abstract; friction falls logarithmically
    with speed (velocity weakening)
- name: viscoelastic relaxation time
  min: null
  max: null
  unit: s
  note: SLS model fits the creep; a TPU print needs its own time constant measured
    before the speed axis is usable
- name: normal pressure
  min: null
  max: null
  unit: kPa
  note: not reported in the abstract
references:
- doi: null
  arxiv: '2602.13343'
  title: Velocity Weakening in Anisotropic Friction on a Tilted Titania Nanorod Forest
  year: 2026
  resolved: true
- doi: 10.1016/j.jmps.2017.11.015
  arxiv: '1706.08055'
  title: A 2-D Model for friction of complex anisotropic surfaces
  year: 2017
  resolved: true
tags:
- adhere
- wipe
- scrape
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'CLASS REQUIREMENT NOT MET BY THIS SEED: the source grows titania nanorods
  and prints nothing, so fdm_evidence is empty and the card is a design rule, not
  printed evidence. bio_scale_mm is a placeholder (the source names no organism and
  no patch size; I gave the probe-contact order of magnitude), print_scale_mm is my
  choice for a fingertip traction patch on a cobot pad. Overlap: pad_bristle family
  - blk_angled_bristle_array_anisotropic, blk_gecko_directional_micro_wedge_traction_tread,
  blk_elytral_microtrichia_directional_friction_interlock, blk_caterpillar_asymmetric_friction_foot_array,
  and pad_scales for the direction-asymmetry idea. What this adds over those is the
  velocity axis (log friction drop with speed, strongest perpendicular to the tilt),
  which none of the existing bristle bricks carries. Print caveat: FDM inclined pins
  past roughly 45 degrees need supports or a toolpath trick, so the 57-degree geometry
  may not transfer directly; the source itself notes polymeric structured interfaces
  as the alternative it is replacing. Second reference (1706.08055) is cited only
  for the general claim that friction can be tuned by designing pillars and cavities.'
provenance:
  query: anisotropic friction
  seed: g005
  source: arxiv
  worker: g005
  batch: 3
---

# Tilted rod forest directional friction

Organism: None in seed source (grown tilted titania nanorod forest); inclined insect setae and gecko spinules are the unnamed biological analogue.

Structure. A dense canopy of stiff rods that all lean the same way, reported as tilted about 57 degrees, carried on a rigid backing so the rod tips and not the backing meet the countersurface.

Function. It grips hard when slid against the lean and slips easily when slid with the lean, so one surface reads as two different materials depending on stroke direction. The authors propose it as a direction- and velocity-dependent sensor for microscale sliding.

Mechanism. Sliding with the lean presses the rods down onto the substrate and grows the real contact area, while sliding against the lean lifts the tips and the contact collapses; that is the along/opposite asymmetry the paper measures. Friction also falls roughly logarithmically with sliding speed, attributed to viscoelastic bending of the rods and reproduced by a Standard Linear Solid creep model. The anisotropy is therefore set by rod angle, slenderness and a viscoelastic time constant rather than by chemistry, and the speed sensitivity is largest for strokes perpendicular to the tilt.

Scale: organism 0.001 to 1 mm; proposed brick 25 to 60 mm.

References:
- Velocity Weakening in Anisotropic Friction on a Tilted Titania Nanorod Forest (2026), arXiv:2602.13343
- A 2-D Model for friction of complex anisotropic surfaces (2017), doi:10.1016/j.jmps.2017.11.015

Notes. CLASS REQUIREMENT NOT MET BY THIS SEED: the source grows titania nanorods and prints nothing, so fdm_evidence is empty and the card is a design rule, not printed evidence. bio_scale_mm is a placeholder (the source names no organism and no patch size; I gave the probe-contact order of magnitude), print_scale_mm is my choice for a fingertip traction patch on a cobot pad. Overlap: pad_bristle family - blk_angled_bristle_array_anisotropic, blk_gecko_directional_micro_wedge_traction_tread, blk_elytral_microtrichia_directional_friction_interlock, blk_caterpillar_asymmetric_friction_foot_array, and pad_scales for the direction-asymmetry idea. What this adds over those is the velocity axis (log friction drop with speed, strongest perpendicular to the tilt), which none of the existing bristle bricks carries. Print caveat: FDM inclined pins past roughly 45 degrees need supports or a toolpath trick, so the 57-degree geometry may not transfer directly; the source itself notes polymeric structured interfaces as the alternative it is replacing. Second reference (1706.08055) is cited only for the general claim that friction can be tuned by designing pillars and cavities.
