---
id: blk_unpowered_tip_scoops_under_on_contact
name: Unpowered tip scoops under on contact
organism: None named by the sources - passive fingertip adaptation during insertion
  (engineering mechanism) in the same single-finger folding gripper
structure: The distal link of the folding finger is a thin flat blade on a pinned
  joint that stays free while its motor is unpowered, and it is wired into the same
  slide base as the rest of the link chain - so the tip has a load path back into
  the actuator instead of being held at a set angle.
function: When the blade touches a supporting surface, pushing the gripper body down
  rotates the tip rather than stopping it, so the blade slides underneath a flat object
  and lifts into a scoop. It is the way to grasp in a space closed above and to the
  sides, and it removes the need to know how deep to insert or to sense contact force.
mechanism: With motor torque off, contact force at the tip travels through the series
  links into the pinion, back-driving it so the slide base is pulled down and the
  tip conforms to the surface it rests on. The motor is then energised and the identical
  slide travel raises the latching upper claw, so the object is pinched between the
  claw and the scooping tip; the back cover and the protrusion hold the scooped posture.
  Because insertion depth is set by the environment rather than by a commanded angle,
  the same motion works at 1 mm clearance.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 3.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: scoop blade thickness
  min: 1.0
  max: 1.0
  unit: mm
  note: the fingertip link that does the scooping
- name: minimum clearance reached passively
  min: 1.0
  max: 1.0
  unit: mm
  note: the reported benefit of the passive strategy over active switching
- name: minimum clearance with active switching
  min: 4.0
  max: 4.0
  unit: mm
  note: same finger, motor-driven tip, four times the gap needed
- name: tip swing to scoop posture
  min: 90
  max: 90
  unit: deg
  note: rotation reported for the grasping-mode switch
- name: blade length
  min: null
  max: null
  unit: mm
  note: not reported in the fetched text; a template should sweep it with reach depth
- name: motor torque during insertion
  min: 0
  max: null
  unit: N.m
  note: held at zero (torque off) so contact can back-drive the slide; upper bound
    unpowered-detent limit, not stated
references:
- doi: 10.1109/lra.2022.3192653
  arxiv: '2211.05257'
  title: Single-fingered reconfigurable robotic gripper with a folding mechanism for
    narrow working spaces
  year: 2022
  resolved: true
tags:
- reach
- grasp
- capture
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: this is the closest relative of the existing tip_nail_scoop brick,
  blk_human_fingertip_scoop_under_wedge, blk_primate_fingernail_scooping_edge, blk_primate_fingernail_leading_edge
  and blk_hand_scoop_under_and_palm_cage. Those scoop with a nail or pulp edge closed
  by the host jaw; what this card adds is depth-agnostic insertion: the yielding tip
  is in the actuator''s own load path, so environment geometry sets insertion depth
  and the paper quantifies it (1 mm passive versus 4 mm active). EVIDENCE: empty lists,
  same reason as the partner card - the fetched text never names a process. SCALE
  CHOICE: bio_scale_mm again carries the robot''s blade (1.0 mm) to its insertion-mode
  envelope (10 mm); print_scale_mm is a 60 mm scoop blade at 3 mm minimum wall, the
  thinnest leading edge TPU or PETG can carry load on. DOUBT: the 1 mm figure is not
  reproducible as a loaded FDM blade - expect a scaled-up demonstration at about 3
  mm and a gap requirement nearer 6 mm; back-drivability also depends on the joint
  motor, so a host_jaw version would need a deliberately slipping detent instead.
  RESTRICTED=false: third-party IEEE RA-L letter.'
provenance:
  query: narrow space gripper
  seed: c001
  source: arxiv
  worker: c001
  batch: 2
---

# Unpowered tip scoops under on contact

Organism: None named by the sources - passive fingertip adaptation during insertion (engineering mechanism) in the same single-finger folding gripper.

Structure. The distal link of the folding finger is a thin flat blade on a pinned joint that stays free while its motor is unpowered, and it is wired into the same slide base as the rest of the link chain - so the tip has a load path back into the actuator instead of being held at a set angle.

Function. When the blade touches a supporting surface, pushing the gripper body down rotates the tip rather than stopping it, so the blade slides underneath a flat object and lifts into a scoop. It is the way to grasp in a space closed above and to the sides, and it removes the need to know how deep to insert or to sense contact force.

Mechanism. With motor torque off, contact force at the tip travels through the series links into the pinion, back-driving it so the slide base is pulled down and the tip conforms to the surface it rests on. The motor is then energised and the identical slide travel raises the latching upper claw, so the object is pinched between the claw and the scooping tip; the back cover and the protrusion hold the scooped posture. Because insertion depth is set by the environment rather than by a commanded angle, the same motion works at 1 mm clearance.

Scale: organism 1 to 10 mm; proposed brick 3 to 60 mm.

References:
- Single-fingered reconfigurable robotic gripper with a folding mechanism for narrow working spaces (2022), doi:10.1109/lra.2022.3192653

Notes. OVERLAP: this is the closest relative of the existing tip_nail_scoop brick, blk_human_fingertip_scoop_under_wedge, blk_primate_fingernail_scooping_edge, blk_primate_fingernail_leading_edge and blk_hand_scoop_under_and_palm_cage. Those scoop with a nail or pulp edge closed by the host jaw; what this card adds is depth-agnostic insertion: the yielding tip is in the actuator's own load path, so environment geometry sets insertion depth and the paper quantifies it (1 mm passive versus 4 mm active). EVIDENCE: empty lists, same reason as the partner card - the fetched text never names a process. SCALE CHOICE: bio_scale_mm again carries the robot's blade (1.0 mm) to its insertion-mode envelope (10 mm); print_scale_mm is a 60 mm scoop blade at 3 mm minimum wall, the thinnest leading edge TPU or PETG can carry load on. DOUBT: the 1 mm figure is not reproducible as a loaded FDM blade - expect a scaled-up demonstration at about 3 mm and a gap requirement nearer 6 mm; back-drivability also depends on the joint motor, so a host_jaw version would need a deliberately slipping detent instead. RESTRICTED=false: third-party IEEE RA-L letter.
