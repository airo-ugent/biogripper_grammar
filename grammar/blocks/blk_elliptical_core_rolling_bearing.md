---
id: blk_elliptical_core_rolling_bearing
name: Elliptical CORE rolling bearing
organism: None surveyed (one of Cannon's three engineered CORE variants; nothing in
  the abstract is biological)
structure: A rolling-contact bearing whose compliant rolling element is elliptical
  rather than circular, so its centre and its contact geometry travel as it turns,
  seated against matching curved faces in the same monolithic planar part. Cannon
  lists it beside the plain CORE element and the circular CORE bearing as a third
  design that performs the functions of a bearing and a spring together.
function: 'It takes high in-plane lateral load from more than one direction while
  rotating with low friction, and returns toward its rest pose on its own elasticity,
  so a single printed part replaces bearing, race and spring with no clearance to
  take up. Its non-circular profile is the useful part for a gripper: the resistance
  and the effective pivot position change through the turn instead of staying fixed.'
mechanism: Load passes through the rolling lobes in compression rather than through
  a bending throat, so the element can stay thick and still rotate, which is how it
  carries load where a notch hinge would yield. Because the profile is elliptical,
  the instantaneous centre migrates with joint angle and the stiffness-angle curve
  is deliberately non-linear. Cannon gives a model for predicting the behaviour of
  these designs and discusses manufacture at macro, meso and micro scales, but the
  abstract states no profile dimensions.
bio_scale_mm:
- 15.0
- 70.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: ellipse_axis_ratio
  min: 1.05
  max: 1.8
  unit: major/minor
  note: proposed sweep; 1.0 collapses the element to Cannon's circular CORE bearing.
    No axis ratio appears in the abstract
- name: bearing_ring_diameter
  min: 20.0
  max: 90.0
  unit: mm
  note: proposed for a wrist-sized printed ring; Cannon's macro/meso/micro regimes
    are named but not dimensioned
- name: lobe_count_per_ring
  min: 2
  max: 6
  unit: count
  note: proposed; more lobes share the lateral load and set how far the centre migrates
    per step
- name: race_gap_at_rest
  min: 0.0
  max: 0.4
  unit: mm
  note: proposed, from achievable FDM tolerance; the sources never mention clearance
    because the joint is monolithic
- name: centre_migration
  min: null
  max: null
  unit: mm
  note: how far the instantaneous centre moves over the working arc is what an elliptical
    element buys; Cannon's model predicts it, the abstract gives no value
- name: in_plane_load_capacity
  min: null
  max: null
  unit: N
  note: stated only qualitatively as high in-plane lateral load
- name: element_thickness
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed; the thick rolling element is the point of the design, loading the
    lobes in compression
references:
- doi: 10.1115/detc2005-84073
  arxiv: null
  title: Compliant Rolling-Contact Element Mechanisms
  year: 2005
  resolved: true
tags:
- stiffen
- lock
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: splits the elliptical variant out of the same reference behind brick
  rolling_contact, and reads against blk_rolling_contact_joint_with_posture (posture-dependent
  stiffness) and blk_planetary_rolling_gear_polycentric_joint (a migrating centre
  of rotation) - this card proposes geometry that changes those properties continuously
  in one printed part rather than by cables or gears. Single reference, so the mechanism
  section leans on one abstract: ''elliptical CORE bearing'' is Cannon''s own term,
  but the abstract says nothing about the axis ratio or about why the ellipse is chosen,
  so the migrating-centre and non-linear-stiffness reading is my mechanical inference
  and a grader should treat it as a hypothesis to check against the full text before
  promotion. Both evidence lists empty: no print process or material is stated. print_scale_mm
  [25,90] mm and bio_scale_mm [15,70] are proposed envelopes (wrist ring), there is
  no organism. Confidence is the lowest of the four cards because a printed ellipse
  must hold its profile within a fraction of the layer pitch before the load-in-compression
  advantage over a notch hinge appears at all. Only an abstract was available for
  this source. No embedded instruction found.'
provenance:
  query: compliant rolling contact element flexure bands
  seed: t014
  source: crossref
  worker: t014
  batch: 2
---

# Elliptical CORE rolling bearing

Organism: None surveyed (one of Cannon's three engineered CORE variants; nothing in the abstract is biological).

Structure. A rolling-contact bearing whose compliant rolling element is elliptical rather than circular, so its centre and its contact geometry travel as it turns, seated against matching curved faces in the same monolithic planar part. Cannon lists it beside the plain CORE element and the circular CORE bearing as a third design that performs the functions of a bearing and a spring together.

Function. It takes high in-plane lateral load from more than one direction while rotating with low friction, and returns toward its rest pose on its own elasticity, so a single printed part replaces bearing, race and spring with no clearance to take up. Its non-circular profile is the useful part for a gripper: the resistance and the effective pivot position change through the turn instead of staying fixed.

Mechanism. Load passes through the rolling lobes in compression rather than through a bending throat, so the element can stay thick and still rotate, which is how it carries load where a notch hinge would yield. Because the profile is elliptical, the instantaneous centre migrates with joint angle and the stiffness-angle curve is deliberately non-linear. Cannon gives a model for predicting the behaviour of these designs and discusses manufacture at macro, meso and micro scales, but the abstract states no profile dimensions.

Scale: organism 15 to 70 mm; proposed brick 25 to 90 mm.

References:
- Compliant Rolling-Contact Element Mechanisms (2005), doi:10.1115/detc2005-84073

Notes. Overlap: splits the elliptical variant out of the same reference behind brick rolling_contact, and reads against blk_rolling_contact_joint_with_posture (posture-dependent stiffness) and blk_planetary_rolling_gear_polycentric_joint (a migrating centre of rotation) - this card proposes geometry that changes those properties continuously in one printed part rather than by cables or gears. Single reference, so the mechanism section leans on one abstract: 'elliptical CORE bearing' is Cannon's own term, but the abstract says nothing about the axis ratio or about why the ellipse is chosen, so the migrating-centre and non-linear-stiffness reading is my mechanical inference and a grader should treat it as a hypothesis to check against the full text before promotion. Both evidence lists empty: no print process or material is stated. print_scale_mm [25,90] mm and bio_scale_mm [15,70] are proposed envelopes (wrist ring), there is no organism. Confidence is the lowest of the four cards because a printed ellipse must hold its profile within a fraction of the layer pitch before the load-in-compression advantage over a notch hinge appears at all. Only an abstract was available for this source. No embedded instruction found.
