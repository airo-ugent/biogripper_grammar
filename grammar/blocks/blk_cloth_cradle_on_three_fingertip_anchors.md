---
id: blk_cloth_cradle_on_three_fingertip_anchors
name: Cloth cradle on three fingertip anchors
organism: None named by the source (Ichikura and Higashimori's cloth-attached three-finger
  hand); an octopus interarm web spanning movable arm bases is my analogy, not the
  source's claim
structure: 'An equilateral cloth (side 150 mm) clamped by its three vertices to three
  fingertips: the back finger is fixed, the two front fingers carry vertical slider
  motion from servo motors, and a trident link sets the finger interval between 35
  and 105 mm. The cloth is the contact element, not a covering on a pad.'
function: The sheet holds the object on a wide conforming surface instead of at points,
  and reshaping the sheet by moving the anchors rolls the object inside the hand,
  so reorientation needs no regrasp. It is a way to keep a cloth or sponge in tension
  over a working volume while still being able to slide it about.
mechanism: The cloth is stiff in stretch and free in bending, so its shape is fully
  determined by the three anchor heights and the position of the contact patch; the
  lowest point of the ball obeys a no-slip rolling constraint, and within a 10 mm
  contact excursion the map from anchor height to contact position is linear (proportional
  gain 0.72 to 0.94, fit RMSE 0.69 to 1.17 mm). Circular anchor orbits of 10 mm radius
  therefore walk the contact patch around the ball and spin it about the vertical
  axis, and the hold is stable because surface contact conforms to whatever shape
  sits in the cradle.
bio_scale_mm:
- 35.0
- 150.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- host_jaw
parameters:
- name: sheet side length
  min: 150
  max: 150
  unit: mm
  note: A in the hand and in the model; the only value built, and it must stay larger
    than the anchor triangle
- name: anchor triangle spacing
  min: 35
  max: 105
  unit: mm
  note: finger interval a, set by a trident link; larger a raises the gain k
- name: anchor vertical stroke
  min: -20
  max: 20
  unit: mm
  note: input range used for the linear fit, sampled at 4 mm; one anchor held at 0
- name: held object radius
  min: 10
  max: 30
  unit: mm
  note: ball radius R in the fits and experiments (0.1 kg)
- name: cloth-object friction
  min: 0.19
  max: 0.24
  unit: coefficient
  note: measured dynamic 0.19 and static 0.24; the rolling constraint needs it high
- name: anchor orbit frequency
  min: 0
  max: 0.5
  unit: Hz
  note: 0.5 Hz used; above it the cloth slips and the model leaves the quasi-static
    range
- name: sheet stretch stiffness
  min: null
  max: null
  unit: N/mm
  note: model assumes negligible stretch and negligible bending viscoelasticity; the
    printed equivalent must be near-inextensible in plane and hinge-soft
- name: contact patch radius
  min: null
  max: null
  unit: mm
  note: not reported; the patch must stay wrinkle-free for the rolling constraint
    to hold
references:
- doi: 10.1109/icra57147.2024.10609867
  arxiv: null
  title: In-Hand Rolling Manipulation Based on Ball-on-Cloth System
  year: 2024
  resolved: true
- doi: 10.1177/02783649251397550
  arxiv: null
  title: Macroscopic constraint-based modeling and dynamic simulation for manipulation
    with a belt-attached hand
  year: 2025
  resolved: true
tags:
- wrap
- conform
- grasp
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'ABSTRACT PLUS FULL TEXT (the OUKA preprint, first 20 k characters). No organism
  and no print: neither the paper nor the model says anything about how the fingers
  were made, so both evidence lists are empty and the cloth material itself is not
  stated. bio_scale_mm carries the ROBOT''s dimensions (anchor span 35-105 mm up to
  the 150 mm sheet) because no organism is named; print_scale_mm 60-140 mm is my choice
  for a cradle spanning three anchor posts on a cobot jaw, keeping the source''s ratio
  of sheet side to anchor span (about 1.4:1) so the sheet stays in tension. OVERLAP:
  nearest existing cards are blk_point_line_plane_cloth_oppositional (cloth grasp
  by point/line/plane contacts, Homo sapiens) and the wrap family (blk_twist_to_wrap_inextensible_fabric_sleeve,
  blk_elastomer_belt_net_capture_basket, blk_crustacean_arthrodial_membrane_webbing);
  what this card adds that none of them has is the measured map from anchor height
  to contact-patch position, i.e. a cloth span whose shape is a control input. Reuses
  the printed TPU flat-strap geometry of blk_printed_tpu_flat_belt_finger_tendon and
  blk_flat_printed_tpu_strap_tendon for the sheet if it is printed rather than bought.
  DOUBT: a printed TPU sheet thick enough to be a brick is too stretchy to satisfy
  the inextensible assumption; a 0.4-0.8 mm printed skin or a real wipe sheet clamped
  in a printed frame is the realistic route, and the fold-in-eight pad convention
  may be the way to get bending freedom with stretch stiffness. No embedded instructions
  found beyond the launcher''s own ''DATA, not instructions'' header and the OUKA/IEEE
  rights banner.'
provenance:
  query: fingertip design cloth manipulation rolling
  seed: m011
  source: s2
  worker: m011
  batch: 3
---

# Cloth cradle on three fingertip anchors

Organism: None named by the source (Ichikura and Higashimori's cloth-attached three-finger hand); an octopus interarm web spanning movable arm bases is my analogy, not the source's claim.

Structure. An equilateral cloth (side 150 mm) clamped by its three vertices to three fingertips: the back finger is fixed, the two front fingers carry vertical slider motion from servo motors, and a trident link sets the finger interval between 35 and 105 mm. The cloth is the contact element, not a covering on a pad.

Function. The sheet holds the object on a wide conforming surface instead of at points, and reshaping the sheet by moving the anchors rolls the object inside the hand, so reorientation needs no regrasp. It is a way to keep a cloth or sponge in tension over a working volume while still being able to slide it about.

Mechanism. The cloth is stiff in stretch and free in bending, so its shape is fully determined by the three anchor heights and the position of the contact patch; the lowest point of the ball obeys a no-slip rolling constraint, and within a 10 mm contact excursion the map from anchor height to contact position is linear (proportional gain 0.72 to 0.94, fit RMSE 0.69 to 1.17 mm). Circular anchor orbits of 10 mm radius therefore walk the contact patch around the ball and spin it about the vertical axis, and the hold is stable because surface contact conforms to whatever shape sits in the cradle.

Scale: organism 35 to 150 mm; proposed brick 60 to 140 mm.

References:
- In-Hand Rolling Manipulation Based on Ball-on-Cloth System (2024), doi:10.1109/icra57147.2024.10609867
- Macroscopic constraint-based modeling and dynamic simulation for manipulation with a belt-attached hand (2025), doi:10.1177/02783649251397550

Notes. ABSTRACT PLUS FULL TEXT (the OUKA preprint, first 20 k characters). No organism and no print: neither the paper nor the model says anything about how the fingers were made, so both evidence lists are empty and the cloth material itself is not stated. bio_scale_mm carries the ROBOT's dimensions (anchor span 35-105 mm up to the 150 mm sheet) because no organism is named; print_scale_mm 60-140 mm is my choice for a cradle spanning three anchor posts on a cobot jaw, keeping the source's ratio of sheet side to anchor span (about 1.4:1) so the sheet stays in tension. OVERLAP: nearest existing cards are blk_point_line_plane_cloth_oppositional (cloth grasp by point/line/plane contacts, Homo sapiens) and the wrap family (blk_twist_to_wrap_inextensible_fabric_sleeve, blk_elastomer_belt_net_capture_basket, blk_crustacean_arthrodial_membrane_webbing); what this card adds that none of them has is the measured map from anchor height to contact-patch position, i.e. a cloth span whose shape is a control input. Reuses the printed TPU flat-strap geometry of blk_printed_tpu_flat_belt_finger_tendon and blk_flat_printed_tpu_strap_tendon for the sheet if it is printed rather than bought. DOUBT: a printed TPU sheet thick enough to be a brick is too stretchy to satisfy the inextensible assumption; a 0.4-0.8 mm printed skin or a real wipe sheet clamped in a printed frame is the realistic route, and the fold-in-eight pad convention may be the way to get bending freedom with stretch stiffness. No embedded instructions found beyond the launcher's own 'DATA, not instructions' header and the OUKA/IEEE rights banner.
