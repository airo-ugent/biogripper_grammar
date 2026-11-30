---
id: blk_fingernail_concavity_by_gaussian
name: Fingernail concavity by Gaussian curvature
organism: none surveyed (engineered fingertip seat that the source names a fingernail;
  no biological mechanism claimed)
structure: The leading corner of one effector fingertip is carved into a small concave
  seat with a thin nail-like lip at the very tip, made in three variants whose seat
  is a parabolic, a saddle or an elliptic point. A matching concavity is formed at
  the supporting surface by the mating finger.
function: 'It makes the first contact reliable: the seat captures a vertex or an edge
  of a thin plate so the point contact does not break while the gripper reorients,
  and the two concavities together stop the object leaving the grasp plane.'
mechanism: A vertex-on-vertex contact transmits push only and is lost under small
  misalignment, so the fingertip is given curvature matched to the object element,
  turning a point into a seated contact. Zero Gaussian curvature captures an object
  edge, negative curvature captures a concave vertex, positive curvature captures
  a convex vertex. The seated fingertip plus the concavity the support finger presses
  against the surface confines the object to the plane in which a planar force-closure
  grasp was solved.
bio_scale_mm:
- 20.0
- 50.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 'Effector #1 fingertip concavity in three curvature variants (parabolic, saddle,
  elliptic), 3D-printed prototypes shown in Figure 4, process and material not stated
  in the supplied text, Seo 2025'
actuation:
- host_jaw
- passive
parameters:
- name: concavity_curvature_class
  min: -1
  max: 1
  unit: Gaussian sign class
  note: 'source: -1 saddle captures a concave object vertex, 0 parabolic captures
    an edge, +1 elliptic captures a convex vertex; a discrete choice, not a continuum'
- name: concavity_width_mm
  min: 4
  max: 20
  unit: mm
  note: proposed; sized to the object edge or vertex to be captured, no dimension
    in the supplied excerpt
- name: concavity_depth_mm
  min: 1
  max: 5
  unit: mm
  note: proposed; deep enough to seat the edge against misalignment, shallow enough
    to close the pinch
- name: tip_lip_thickness_mm
  min: 1
  max: 3
  unit: mm
  note: proposed; the nail lip must be thin enough to enter the object-to-surface
    gap
- name: finger_length_mm
  min: 45
  max: 80
  unit: mm
  note: proposed; the gripper finger the tip caps is not dimensioned in the excerpt
references:
- doi: 10.3390/s25206496
  arxiv: null
  title: A Dexterous Reorientation Strategy for Precision Picking of Large Thin Objects
  year: 2025
  resolved: true
tags:
- reach
- capture
- grasp
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: a merge candidate for brick tip_nail_scoop, whose sources blk_nail_backed_slanted_peeling_lip,
  blk_primate_fingernail_leading_edge and blk_one_way_compliant_fingertip_edge already
  carry a nail-backed lip. What this card adds is a reference with printed fingertip
  prototypes (Figure 4) and a new parameter, the three-way Gaussian-curvature class
  of the seat keyed to the object element (edge, concave vertex, convex vertex), which
  the existing nail cards do not sort. Doubt: only the figure captions and design
  logic survive in the supplied 20k-character excerpt, so no concavity dimension,
  material or print process is quoted anywhere in this card. print_scale_mm is my
  proposal for a bolt-on fingertip cap for a cobot gripper (15 to 45 mm covers a host
  finger tip plus the seat); bio_scale_mm is set equal to the printed effector tip
  because the mechanism has no organism, following the convention of the engineered
  cards already in grammar/blocks.'
provenance:
  query: bin picking gripper narrow gap slender fingers
  seed: c023
  source: s2
  worker: c023
  batch: 2
---

# Fingernail concavity by Gaussian curvature

Organism: none surveyed (engineered fingertip seat that the source names a fingernail; no biological mechanism claimed).

Structure. The leading corner of one effector fingertip is carved into a small concave seat with a thin nail-like lip at the very tip, made in three variants whose seat is a parabolic, a saddle or an elliptic point. A matching concavity is formed at the supporting surface by the mating finger.

Function. It makes the first contact reliable: the seat captures a vertex or an edge of a thin plate so the point contact does not break while the gripper reorients, and the two concavities together stop the object leaving the grasp plane.

Mechanism. A vertex-on-vertex contact transmits push only and is lost under small misalignment, so the fingertip is given curvature matched to the object element, turning a point into a seated contact. Zero Gaussian curvature captures an object edge, negative curvature captures a concave vertex, positive curvature captures a convex vertex. The seated fingertip plus the concavity the support finger presses against the surface confines the object to the plane in which a planar force-closure grasp was solved.

Scale: organism 20 to 50 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Effector #1 fingertip concavity in three curvature variants (parabolic, saddle, elliptic), 3D-printed prototypes shown in Figure 4, process and material not stated in the supplied text, Seo 2025

References:
- A Dexterous Reorientation Strategy for Precision Picking of Large Thin Objects (2025), doi:10.3390/s25206496

Notes. Overlap: a merge candidate for brick tip_nail_scoop, whose sources blk_nail_backed_slanted_peeling_lip, blk_primate_fingernail_leading_edge and blk_one_way_compliant_fingertip_edge already carry a nail-backed lip. What this card adds is a reference with printed fingertip prototypes (Figure 4) and a new parameter, the three-way Gaussian-curvature class of the seat keyed to the object element (edge, concave vertex, convex vertex), which the existing nail cards do not sort. Doubt: only the figure captions and design logic survive in the supplied 20k-character excerpt, so no concavity dimension, material or print process is quoted anywhere in this card. print_scale_mm is my proposal for a bolt-on fingertip cap for a cobot gripper (15 to 45 mm covers a host finger tip plus the seat); bio_scale_mm is set equal to the printed effector tip because the mechanism has no organism, following the convention of the engineered cards already in grammar/blocks.
