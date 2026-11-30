---
id: blk_pre_tensioned_default_closed_joint
name: Pre-tensioned default-closed joint springs
organism: none (joints of a compliant underactuated robotic finger; the source studies
  no organism)
structure: A multi-phalanx finger in which each joint carries its own elastic element
  with a chosen torsional stiffness and a chosen rest (pre-form) angle, arranged so
  the finger is closed at rest, with a single cable driving all joints and no opposing
  cable pair; the source's joints are superelastic shape-memory alloy and the cable
  is routed off the palmar face.
function: 'One actuator gives an adaptive grasp: the phalanges move together in free
  space, and once a tip touches, that joint''s spring is deflected further while the
  remaining joints keep closing, so the finger conforms around the object. The stored
  pre-tension makes grasp force grow by itself with object size.'
mechanism: 'Stiffness is programmed into the joint springs and their rest angles instead
  of being actuated, which is why one tendon can replace an agonist-antagonist pair:
  the springs hold preload and the contact sequence decides where that preload is
  released. Pre-form angles set a default-closed pose, so tension rises the more the
  object pushes back. Keeping the cable away from the palmar side leaves the volume
  where the object, cloth or instrument sits unobstructed.'
bio_scale_mm:
- 45.0
- 120.0
print_scale_mm:
- 45.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- sma
parameters:
- name: joints_per_finger
  min: 2
  max: 4
  unit: count
  note: proposed; the source describes phalanges without a count
- name: phalanx_length
  min: 20
  max: 60
  unit: mm
  note: proposed
- name: joint_torsional_stiffness
  min: 0.05
  max: 1.5
  unit: Nm/rad
  note: proposed; graded along the chain, the source says only that joints are given
    specific stiffness
- name: default_closed_preform_angle
  min: 5
  max: 30
  unit: deg
  note: proposed; rest-angle offset per joint that closes the finger with no power
- name: tendon_pretension_takeup
  min: 1
  max: 6
  unit: mm
  note: proposed; how much the single cable can shorten to build the preload
- name: palmar_cable_clearance
  min: 1
  max: 5
  unit: mm
  note: proposed; keeps the tendon out of the grasp workspace, which is the point
    of the design for carrying a spatula or a cloth
- name: hinge_web_thickness
  min: 0.8
  max: 3
  unit: mm
  note: proposed; the printed TPU flexure that would replace the superelastic joint
references:
- doi: 10.1115/detc2013-13358
  arxiv: null
  title: Design of a Compliant Underactuated Robotic Finger With Coordinated Stiffness
  year: 2013
  resolved: true
tags:
- grasp
- wrap
- stiffen
- lock
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'The abstract gives no numbers at all, so every parameter is a proposal and
  the scale ranges stand in for an unstated specimen size. The source''s own joints
  are superelastic SMA, which we cannot print; the transferable content is the design
  rule (graded joint spring plus pre-form angle plus single-cable pretension equals
  adaptive stiffening with one actuator), and the FDM reading is tuned TPU hinge webs
  with printed PLA or TPU pre-form stops, which the library already prints in the
  flexure brick. Overlap: brick flexure, plus blk_single_tendon_two_joint_underactuated,
  blk_muscle_tendon_series_elastic_joint, blk_strain_stiffening_series_elastic_tendon,
  blk_graded_joint_wrap_stiffness_taper, blk_hyperextending_fingertip_on_contact,
  and the biology already carded as blk_eagle_closed_at_rest_distal_talon for default-closed
  digits; likely a merge with the tendon/spool bricks. Doubt: a conference abstract
  from 2013 with no published full text in this batch - the coordinated-stiffness
  claim should be checked against the paper before a template is cut.'
provenance:
  query: stiffness switching mechanism robotic finger
  seed: j032
  source: crossref
  worker: j032
  batch: 3
---

# Pre-tensioned default-closed joint springs

Organism: none (joints of a compliant underactuated robotic finger; the source studies no organism).

Structure. A multi-phalanx finger in which each joint carries its own elastic element with a chosen torsional stiffness and a chosen rest (pre-form) angle, arranged so the finger is closed at rest, with a single cable driving all joints and no opposing cable pair; the source's joints are superelastic shape-memory alloy and the cable is routed off the palmar face.

Function. One actuator gives an adaptive grasp: the phalanges move together in free space, and once a tip touches, that joint's spring is deflected further while the remaining joints keep closing, so the finger conforms around the object. The stored pre-tension makes grasp force grow by itself with object size.

Mechanism. Stiffness is programmed into the joint springs and their rest angles instead of being actuated, which is why one tendon can replace an agonist-antagonist pair: the springs hold preload and the contact sequence decides where that preload is released. Pre-form angles set a default-closed pose, so tension rises the more the object pushes back. Keeping the cable away from the palmar side leaves the volume where the object, cloth or instrument sits unobstructed.

Scale: organism 45 to 120 mm; proposed brick 45 to 120 mm.

References:
- Design of a Compliant Underactuated Robotic Finger With Coordinated Stiffness (2013), doi:10.1115/detc2013-13358

Notes. The abstract gives no numbers at all, so every parameter is a proposal and the scale ranges stand in for an unstated specimen size. The source's own joints are superelastic SMA, which we cannot print; the transferable content is the design rule (graded joint spring plus pre-form angle plus single-cable pretension equals adaptive stiffening with one actuator), and the FDM reading is tuned TPU hinge webs with printed PLA or TPU pre-form stops, which the library already prints in the flexure brick. Overlap: brick flexure, plus blk_single_tendon_two_joint_underactuated, blk_muscle_tendon_series_elastic_joint, blk_strain_stiffening_series_elastic_tendon, blk_graded_joint_wrap_stiffness_taper, blk_hyperextending_fingertip_on_contact, and the biology already carded as blk_eagle_closed_at_rest_distal_talon for default-closed digits; likely a merge with the tendon/spool bricks. Doubt: a conference abstract from 2013 with no published full text in this batch - the coordinated-stiffness claim should be checked against the paper before a template is cut.
