---
id: blk_magnetic_interrupted_duty_finger_pose
name: Magnetic interrupted-duty finger pose lock
organism: None reported (engineering latch; functionally the same job as avian digital
  tendon locking)
structure: Magnetic locking structures at the finger joints of a four-fingered, 11-DOF
  coiled-SMA prosthetic hand that uses 22 muscles for individual phalangeal control,
  with muscle envelopes of 0.2 mm wire, 1.3 mm helix diameter, 12 turns and 7 mm length.
function: Traps each finger's current angle once it has conformed to the object, so
  the grasp is held with no continuous current in muscles that are otherwise thermally
  limited, and releases it on demand.
mechanism: As the joint closes, the gap across the latch shrinks until magnetic attraction
  beats the joint's restoring torque and the angle is captured; the object load then
  sits on the latch rather than on the energised coil. Because that hand has no return
  spring - the finger return mode is the actuator itself - the antagonist coil doubles
  as the release stroke, giving interrupted-duty pull, latch and release from one
  agonist/antagonist pair.
bio_scale_mm:
- 1.3
- 7.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- passive
- other
parameters:
- name: latch_gap
  min: null
  max: null
  unit: mm
  note: not reported; the standoff that sets the holding torque against the joint
    restoring torque, and the main sweep variable
- name: release_actuator_wire_diameter
  min: 0.2
  max: 0.2
  unit: mm
  note: coil of the antagonist that pulls the latch open
- name: release_actuator_helix_diameter
  min: 1.3
  max: 1.3
  unit: mm
  note: as reported
- name: release_actuator_turns
  min: 12
  max: 12
  unit: count
  note: as reported
- name: release_actuator_free_length
  min: 7
  max: 7
  unit: mm
  note: as reported
- name: latch_sites_per_hand
  min: null
  max: 22
  unit: count
  note: upper bound taken as one latch per jointly-controlled phalanx; the source
    gives 22 muscles for 11 DOF and 4 fingers, not a latch count
- name: magnet_pocket_wall_thickness
  min: null
  max: null
  unit: mm
  note: not reported; in a print this is where the latch becomes a printed TPU or
    PETG carrier with a press-fit magnet
references:
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2021
  resolved: true
tags:
- lock
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'SECOND-HAND EVIDENCE: the latch is reported inside the literature review of
  Deng & Tadesse 2021 (their reference to Farias et al.); I did not read that primary
  paper, so only the DOI I read is listed as a reference and no year is asserted for
  the original. OVERLAP: same job as blk_bird_tendon_lock, blk_ratchet, blk_self_locking_tendon_clutch_power_off_hold
  and blk_impact_latched_bistable_arch_gripper; its distinct contribution is the interrupted-duty
  argument for thermal muscles - holding current, not holding force, is what a prosthetic
  cannot afford. bio_scale_mm is the reported muscle envelope at the joint because
  no organism dimension and no latch geometry are given; print_scale_mm is my proposal
  for a printed magnet carrier and striker at a phalangeal joint. Confidence is limited
  to printing the carrier, striker and release routing, since the attraction itself
  comes from bought magnets.'
provenance:
  query: servo actuated 3D printed prosthetic hand underactuated
  seed: v035
  source: crossref
  worker: v035
  batch: 2
---

# Magnetic interrupted-duty finger pose lock

Organism: None reported (engineering latch; functionally the same job as avian digital tendon locking).

Structure. Magnetic locking structures at the finger joints of a four-fingered, 11-DOF coiled-SMA prosthetic hand that uses 22 muscles for individual phalangeal control, with muscle envelopes of 0.2 mm wire, 1.3 mm helix diameter, 12 turns and 7 mm length.

Function. Traps each finger's current angle once it has conformed to the object, so the grasp is held with no continuous current in muscles that are otherwise thermally limited, and releases it on demand.

Mechanism. As the joint closes, the gap across the latch shrinks until magnetic attraction beats the joint's restoring torque and the angle is captured; the object load then sits on the latch rather than on the energised coil. Because that hand has no return spring - the finger return mode is the actuator itself - the antagonist coil doubles as the release stroke, giving interrupted-duty pull, latch and release from one agonist/antagonist pair.

Scale: organism 1.3 to 7 mm; proposed brick 15 to 60 mm.

References:
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2021), doi:10.3390/act10010006

Notes. SECOND-HAND EVIDENCE: the latch is reported inside the literature review of Deng & Tadesse 2021 (their reference to Farias et al.); I did not read that primary paper, so only the DOI I read is listed as a reference and no year is asserted for the original. OVERLAP: same job as blk_bird_tendon_lock, blk_ratchet, blk_self_locking_tendon_clutch_power_off_hold and blk_impact_latched_bistable_arch_gripper; its distinct contribution is the interrupted-duty argument for thermal muscles - holding current, not holding force, is what a prosthetic cannot afford. bio_scale_mm is the reported muscle envelope at the joint because no organism dimension and no latch geometry are given; print_scale_mm is my proposal for a printed magnet carrier and striker at a phalangeal joint. Confidence is limited to printing the carrier, striker and release routing, since the attraction itself comes from bought magnets.
