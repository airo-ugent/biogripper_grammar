---
id: blk_printed_ten_dof_underactuated_servo
name: Printed ten-DoF underactuated servo finger
organism: Homo sapiens (human hand; URHAND is an anthropomorphic prosthetic replica
  of it)
structure: A fully 3D-printed prosthetic hand reported with ten degrees of freedom
  and a single underactuated mechanism that drives the digits, with Dynamixel MX-106
  servos controlling the fingers and force-sensitive resistor (FSR) sensing used alongside
  motor position, load and current readouts. The abstract gives no segment geometry,
  no servo seat or horn coupling, and no finger length, so the structure is stated
  only at the level the source supports.
function: Adapts each digit to objects of very different shape and size with fewer
  actuators than joints, so contact with the object rather than a control schedule
  decides the final wrap. In URHAND the same underactuated finger is used to generate
  distinguishable motor-and-FSR signals per grip type, which a classifier maps back
  to the object handled.
mechanism: Underactuation couples several finger joints to one servo output, so the
  proximal joint loads first and the chain re-distributes its remaining travel once
  a phalanx contacts the object, wrapping it instead of pressing it. The servo's internal
  position and current loops plus the fingertip FSRs read back that contact state,
  which is what lets grip type be inferred without a force schedule. The printed links,
  hinges and servo bracket are the part transferable to a brick; the exact coupling
  is not described in the abstract.
bio_scale_mm:
- 70.0
- 105.0
print_scale_mm:
- 60.0
- 95.0
fdm_evidence: []
other_print_evidence:
- Ten-DoF underactuated prosthetic hand, whole hand 3D printed, filament, material
  and process unstated in the abstract (Ramos 2024)
actuation:
- servo
- passive
parameters:
- name: servo model
  min: null
  max: null
  unit: null
  note: Dynamixel MX-106 named in the abstract; MX-series is not in hardware/servos.yaml
    (that file holds xl330_m288, xc330_m288, xm430_w350), so a kit build substitutes
    an on-list model and keeps only the printed horn-to-link bracket
- name: hand degrees of freedom
  min: 10
  max: 10
  unit: DoF
  note: Abstract-level value for the whole hand, not per finger; the paper's own wording
    is 'unique underactuated mechanism' without a per-digit count
- name: servo count
  min: null
  max: null
  unit: count
  note: Not reported in the abstract; one MX-106 per finger is not established and
    must not be assumed
- name: servo seat in the brick
  min: null
  max: null
  unit: null
  note: 'Not reported: the abstract does not say whether the servo sits in the joint,
    the palm or the forearm, which is exactly the field batch 02 asks servo cards
    to fill'
- name: printed finger length
  min: 60
  max: 95
  unit: mm
  note: My proposal for an anthropomorphic cobot finger in the library envelope, NOT
    a source value; chosen to match a human-digit replica so that the underactuated
    wrap geometry scales with the object sizes in the task set
- name: functional digit length (organism)
  min: 70
  max: 105
  unit: mm
  note: Order-of-magnitude adult human digit, inferred from the paper's anthropomorphic
    template; the source reports no dimension
- name: fingertip force sensor
  min: null
  max: null
  unit: null
  note: FSRs are named but their count, position, range and pad geometry are not,
    so no sensing-pocket parameter can be set from this source
- name: measured grip force or payload
  min: null
  max: null
  unit: N
  note: Not reported in the abstract; blocks the load-bearing check for a printed
    joint bracket
references:
- doi: 10.1109/tim.2024.3470013
  arxiv: null
  title: 'URHAND: Hand Prosthesis for Identifying Objects for Activities of Daily
    Living'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.4
status: rejected
restricted: false
notes: 'Abstract-only card: v031 returned a single hit and it has no text_file, so
  nothing was read beyond the Semantic Scholar abstract (the open-access PDF at uwe-repository.worktribe.com/preview/13326510/1B.pdf
  was NOT fetched). Overlaps: same mechanism family as blk_joint_level_direct_drive_servo_finger
  (merged into brick dxl_joint), blk_single_servo_linkage_coupled_finger, blk_human_finger_underactuated_tendon
  and blk_antagonistic_dual_tendon_underactuated; a merge candidate, not a new brick.
  Its only additive content is a printed ten-DoF underactuated hand reference naming
  an MX-series Dynamixel plus FSR-based grip-type readout; both absent from those
  four cards, none of which cite Ramos 2024. Process deliberately in other_print_evidence,
  not fdm_evidence: the abstract says only ''advanced 3-D printing technologies''
  and never states fused filament, TPU, PETG or PLA. bio_scale_mm and print_scale_mm
  are mine, not the source''s (see the two parameter notes); confidence 0.4 reflects
  that underactuated printed finger chains are plainly printable in the 5-150 mm envelope
  while this source supplies no geometry, material or force to template from. Seed
  quality: the query ''Dynamixel MX-64 gripper fingers'' matched MX-106, not MX-64,
  and no gripper - consider re-seeding toward the Yale OpenHand / LEAP / ORCA families
  the arXiv seeds v003-v005 target. No instruction, directive or embedded prompt text
  found in the fetched data (abstract only); the oa_url is recorded above as a follow-up
  lead, not something I read.'
provenance:
  query: Dynamixel MX-64 gripper fingers
  seed: v031
  source: s2
  worker: v031
  batch: 2
---

# Printed ten-DoF underactuated servo finger

Organism: Homo sapiens (human hand; URHAND is an anthropomorphic prosthetic replica of it).

Structure. A fully 3D-printed prosthetic hand reported with ten degrees of freedom and a single underactuated mechanism that drives the digits, with Dynamixel MX-106 servos controlling the fingers and force-sensitive resistor (FSR) sensing used alongside motor position, load and current readouts. The abstract gives no segment geometry, no servo seat or horn coupling, and no finger length, so the structure is stated only at the level the source supports.

Function. Adapts each digit to objects of very different shape and size with fewer actuators than joints, so contact with the object rather than a control schedule decides the final wrap. In URHAND the same underactuated finger is used to generate distinguishable motor-and-FSR signals per grip type, which a classifier maps back to the object handled.

Mechanism. Underactuation couples several finger joints to one servo output, so the proximal joint loads first and the chain re-distributes its remaining travel once a phalanx contacts the object, wrapping it instead of pressing it. The servo's internal position and current loops plus the fingertip FSRs read back that contact state, which is what lets grip type be inferred without a force schedule. The printed links, hinges and servo bracket are the part transferable to a brick; the exact coupling is not described in the abstract.

Scale: organism 70 to 105 mm; proposed brick 60 to 95 mm.

Other print evidence (not FDM):
- Ten-DoF underactuated prosthetic hand, whole hand 3D printed, filament, material and process unstated in the abstract (Ramos 2024)

References:
- URHAND: Hand Prosthesis for Identifying Objects for Activities of Daily Living (2024), doi:10.1109/tim.2024.3470013

Notes. Abstract-only card: v031 returned a single hit and it has no text_file, so nothing was read beyond the Semantic Scholar abstract (the open-access PDF at uwe-repository.worktribe.com/preview/13326510/1B.pdf was NOT fetched). Overlaps: same mechanism family as blk_joint_level_direct_drive_servo_finger (merged into brick dxl_joint), blk_single_servo_linkage_coupled_finger, blk_human_finger_underactuated_tendon and blk_antagonistic_dual_tendon_underactuated; a merge candidate, not a new brick. Its only additive content is a printed ten-DoF underactuated hand reference naming an MX-series Dynamixel plus FSR-based grip-type readout; both absent from those four cards, none of which cite Ramos 2024. Process deliberately in other_print_evidence, not fdm_evidence: the abstract says only 'advanced 3-D printing technologies' and never states fused filament, TPU, PETG or PLA. bio_scale_mm and print_scale_mm are mine, not the source's (see the two parameter notes); confidence 0.4 reflects that underactuated printed finger chains are plainly printable in the 5-150 mm envelope while this source supplies no geometry, material or force to template from. Seed quality: the query 'Dynamixel MX-64 gripper fingers' matched MX-106, not MX-64, and no gripper - consider re-seeding toward the Yale OpenHand / LEAP / ORCA families the arXiv seeds v003-v005 target. No instruction, directive or embedded prompt text found in the fetched data (abstract only); the oa_url is recorded above as a follow-up lead, not something I read.
