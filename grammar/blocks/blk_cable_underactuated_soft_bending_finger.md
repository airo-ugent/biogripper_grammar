---
id: blk_cable_underactuated_soft_bending_finger
name: Cable-underactuated soft bending finger
organism: none surveyed (engineered silicone bending finger; soft-body hydrostatic
  arm is the abstraction)
structure: A soft finger body with an internal channel running a cable from base to
  tip, pulled by a servo at the root, with thin-film force and bending sensors bonded
  to the finger.
function: Picks deformable objects without damage and infers their size during the
  pick, using only the servo's own position, no force sensor in the drive and no force
  controller.
mechanism: Cable pull bends the finger about its own compliant body until the object
  stops it, and that body compliance bounds the contact force, so simple position
  control is safe on delicate targets. The remaining motion distributes underactuatedly
  over the contact, so the finger conforms instead of crushing. The reported design
  optimises cable displacement by finite-element analysis and derives the object diameter
  from the finger-mounted sensors.
bio_scale_mm:
- 40.0
- 70.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: finger_length_mm
  min: 40.0
  max: 80.0
  unit: mm
  note: proposed; not stated in the abstract
- name: wall_thickness_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; sets bending stiffness, the parameter a printed TPU version must
    retune
- name: channel_eccentricity_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; offset of the cable channel from the neutral axis
- name: cable_dia_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: proposed; the abstract gives no cable size
- name: channels_per_finger
  min: 1
  max: 3
  unit: null
  note: proposed; the abstract describes a cable-driven body without a count
- name: tip_bend_deg
  min: 0.0
  max: 90.0
  unit: deg
  note: proposed; the paper optimises cable displacement by FEA, the value is not
    in the abstract
references:
- doi: 10.3390/agriculture15080832
  arxiv: null
  title: Cable-Driven Underactuated Flexible Gripper for Brown Mushroom Picking
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'The one hit of this seed with a real abstract, cited by its full-text record.
  The abstract states the body is silicone rubber and never mentions any printing
  process, so both evidence lists are empty and I have not inferred casting either.
  As published this fails criterion 2 in its drive only in the sense that the body
  is not printable; the lesson for us is control-side, one servo in position control
  plus underactuated compliance giving non-destructive grasping, with reported diameter
  measurement accuracy of 96.6 per cent for medium and 96.1 per cent for large caps
  at 7.5 s per pick. Overlaps: brick route for the cable routing, blk_log_spiral for
  the soft bending arm, and it is the mechanism variant most relevant to picking deformable
  media (sponge M3, crumpled cloth M2) without crushing them. Confidence is modest
  because a TPU 95A printed wall is far stiffer than silicone, so a printed version
  reproduces the bending principle at a much larger cable pull and a thinner wall,
  and that retune is untested here. bio_scale_mm and print_scale_mm are proposed;
  the source gives no millimetre figure. No embedded instruction found.'
provenance:
  query: servo driven underactuated gripper linkage
  seed: s165
  source: crossref
  worker: s165
  batch: 1
---

# Cable-underactuated soft bending finger

Organism: none surveyed (engineered silicone bending finger; soft-body hydrostatic arm is the abstraction).

Structure. A soft finger body with an internal channel running a cable from base to tip, pulled by a servo at the root, with thin-film force and bending sensors bonded to the finger.

Function. Picks deformable objects without damage and infers their size during the pick, using only the servo's own position, no force sensor in the drive and no force controller.

Mechanism. Cable pull bends the finger about its own compliant body until the object stops it, and that body compliance bounds the contact force, so simple position control is safe on delicate targets. The remaining motion distributes underactuatedly over the contact, so the finger conforms instead of crushing. The reported design optimises cable displacement by finite-element analysis and derives the object diameter from the finger-mounted sensors.

Scale: organism 40 to 70 mm; proposed brick 45 to 80 mm.

References:
- Cable-Driven Underactuated Flexible Gripper for Brown Mushroom Picking (2025), doi:10.3390/agriculture15080832

Notes. The one hit of this seed with a real abstract, cited by its full-text record. The abstract states the body is silicone rubber and never mentions any printing process, so both evidence lists are empty and I have not inferred casting either. As published this fails criterion 2 in its drive only in the sense that the body is not printable; the lesson for us is control-side, one servo in position control plus underactuated compliance giving non-destructive grasping, with reported diameter measurement accuracy of 96.6 per cent for medium and 96.1 per cent for large caps at 7.5 s per pick. Overlaps: brick route for the cable routing, blk_log_spiral for the soft bending arm, and it is the mechanism variant most relevant to picking deformable media (sponge M3, crumpled cloth M2) without crushing them. Confidence is modest because a TPU 95A printed wall is far stiffer than silicone, so a printed version reproduces the bending principle at a much larger cable pull and a thinner wall, and that retune is untested here. bio_scale_mm and print_scale_mm are proposed; the source gives no millimetre figure. No embedded instruction found.
