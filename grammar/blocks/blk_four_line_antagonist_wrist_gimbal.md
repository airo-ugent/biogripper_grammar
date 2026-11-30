---
id: blk_four_line_antagonist_wrist_gimbal
name: Four-line antagonist wrist gimbal
organism: Homo sapiens (forearm flexor and extensor muscle pairs crossing the wrist)
structure: Four actuator lines span the wrist in two pairs, each pair attached at
  both ends to pin-mounted U-shaped yokes on the hand-side and forearm-side plates;
  the four lines sit at roughly 90 degrees apart around the limb axis, two above and
  two below. He 2025 uses the same topology with two pairs of cables running over
  servo-driven pulleys to a spherical joint, and Liu 2021 builds it from eight identical
  modules arranged as four two-module units glued and sewn to fabric anchors.
function: It produces both wrist rotations with no skeletal frame enclosing the joint,
  so the device fits any wrist size, and Mehrez 2025 describes the arrangement as
  resembling the biceps and triceps. Co-contraction of the two pairs holds a pose
  and stiffens the joint; a tension difference between pairs drives it.
mechanism: 'Two lines lengthen while their two opponents shorten, so every load is
  closed inside the box and no reaction structure is needed at the joint. Actuating
  a pair together doubles force and halves the required stroke for one rotation, and
  picking which pair actsuates selects the axis, which is how the two rotations decouple
  in a symmetrical four-line layout. For a printed brick: four tendon channels at
  90 degrees around a two-axis yoke, one terminal on a compliant return strip and
  the other on a spool, driven by two Dynamixel servos or one servo plus a differential.'
bio_scale_mm:
- 40.0
- 130.0
print_scale_mm:
- 50.0
- 130.0
fdm_evidence: []
other_print_evidence:
- PLA+ (yield 70 MPa) named as the material for all robot parts, fabrication process
  not stated and no print claimed by the paper, Mehrez 2025
- 3D-printed wrist and hand interfaces on an aluminium frame, material and process
  not stated, Giovannetti 2025
actuation:
- pneumatic
- tendon
- servo
parameters:
- name: antagonist actuator pairs
  min: 2
  max: 4
  unit: count
  note: two pairs of pneumatic artificial muscles in Mehrez 2025; Liu 2021 uses four
    units of two modules, eight total
- name: module neutral length
  min: 42
  max: 42
  unit: mm
  note: Liu 2021 actuator height H; a tendon cord of this free length matches it
- name: joint pin and bore diameter
  min: 5
  max: 22
  unit: mm
  note: Mehrez 2025 lists roller bearings as 22/10 mm and 10/5 mm inner/outer; those
    pairs are inconsistent in the paper (inner larger than outer), so read them as
    the pin/bore range
- name: mount plate span
  min: 50
  max: 130
  unit: mm
  note: Mehrez 2025 hand-side division 50 x 150 x 10 mm and forearm-side division
    130 x 150 x 10 mm
- name: design line pull
  min: 300
  max: 300
  unit: N
  note: Mehrez 2025 finite-element load case on the U-shaped joint; 66.5 MPa peak
    against 70 MPa material yield, so the yoke is the sizing part
- name: joint torque ceiling
  min: 0
  max: 4
  unit: N m
  note: Mehrez 2025 design constraint for a patient with no active wrist control;
    a useful cap for a cloth-loaded pad too
- name: hardware mass
  min: 2
  max: 989
  unit: g
  note: about 1.8 g per Liu 2021 module; 989 g for the complete Mehrez 2025 exoskeleton
- name: paired-module bend output
  min: 47
  max: 48
  unit: deg
  note: two-module unit rotated 48 deg on extension and 47 deg on contraction once
    its far end was constrained by the anchor fabric (Liu 2021)
references:
- doi: 10.1007/s11044-025-10066-0
  arxiv: null
  title: 'Development of an exoskeleton for wrist-joint rehabilitation: modeling,
    identification, and control'
  year: 2025
  resolved: true
- doi: 10.3390/biomimetics10010052
  arxiv: null
  title: Development of a Cable-Driven Bionic Spherical Joint for a Robot Wrist
  year: 2025
  resolved: true
- doi: 10.3389/frobt.2021.614623
  arxiv: null
  title: A Compact Soft Robotic Wrist Brace With Origami Actuators
  year: 2021
  resolved: true
- doi: 10.1109/icorr66766.2025.11063038
  arxiv: null
  title: Mechatronic Design of a 2-DoF Wearable Robot for Wrist Stiffness Assessment
  year: 2025
  resolved: true
tags:
- stiffen
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps existing route (tendon routing, biology given as intersegmental muscle
  bands), return_strip (extensor ligaments) and the dxl_wrist / dxl_joint targets:
  it is not a new family, it is the missing parameter set for a two-axis tendon wrist
  box, which no batch-0 card supplied. It also supplies the only hard load numbers
  in this seed (300 N pull, 66.5 MPa peak, 4 N m cap, plate and bore sizes). Actuation
  lists pneumatic because both source devices are pneumatic; He 2025 and the tendon
  channel reading are what make it translatable to cable plus servo, which is what
  the library requires. Embedded instruction to report: the He 2025 abstract as returned
  by Semantic Scholar has a publisher proof-query spliced into the middle of a sentence,
  reading ''The performance Please confirm if the “1583 Iiyama” is necessary. Same
  as belowof the proposed robot wrist is validated''. That is a typesetting remnant
  in the source record, not an instruction from the user; I did not act on it and
  it does not touch the mechanism claim. bio_scale_mm is inferred from the two plate
  lengths Mehrez sizes to the human hand and forearm (50 and 130 mm), because no muscle-to-insertion
  length is reported; treat it as device-derived, not anatomy. Mehrez''s own parts
  are stated only as PLA+ material, never as printed, so nothing went in fdm_evidence.'
provenance:
  query: origami wrist joint robot
  seed: s150
  source: s2
  worker: s150
  batch: 1
---

# Four-line antagonist wrist gimbal

Organism: Homo sapiens (forearm flexor and extensor muscle pairs crossing the wrist).

Structure. Four actuator lines span the wrist in two pairs, each pair attached at both ends to pin-mounted U-shaped yokes on the hand-side and forearm-side plates; the four lines sit at roughly 90 degrees apart around the limb axis, two above and two below. He 2025 uses the same topology with two pairs of cables running over servo-driven pulleys to a spherical joint, and Liu 2021 builds it from eight identical modules arranged as four two-module units glued and sewn to fabric anchors.

Function. It produces both wrist rotations with no skeletal frame enclosing the joint, so the device fits any wrist size, and Mehrez 2025 describes the arrangement as resembling the biceps and triceps. Co-contraction of the two pairs holds a pose and stiffens the joint; a tension difference between pairs drives it.

Mechanism. Two lines lengthen while their two opponents shorten, so every load is closed inside the box and no reaction structure is needed at the joint. Actuating a pair together doubles force and halves the required stroke for one rotation, and picking which pair actsuates selects the axis, which is how the two rotations decouple in a symmetrical four-line layout. For a printed brick: four tendon channels at 90 degrees around a two-axis yoke, one terminal on a compliant return strip and the other on a spool, driven by two Dynamixel servos or one servo plus a differential.

Scale: organism 40 to 130 mm; proposed brick 50 to 130 mm.

Other print evidence (not FDM):
- PLA+ (yield 70 MPa) named as the material for all robot parts, fabrication process not stated and no print claimed by the paper, Mehrez 2025
- 3D-printed wrist and hand interfaces on an aluminium frame, material and process not stated, Giovannetti 2025

References:
- Development of an exoskeleton for wrist-joint rehabilitation: modeling, identification, and control (2025), doi:10.1007/s11044-025-10066-0
- Development of a Cable-Driven Bionic Spherical Joint for a Robot Wrist (2025), doi:10.3390/biomimetics10010052
- A Compact Soft Robotic Wrist Brace With Origami Actuators (2021), doi:10.3389/frobt.2021.614623
- Mechatronic Design of a 2-DoF Wearable Robot for Wrist Stiffness Assessment (2025), doi:10.1109/icorr66766.2025.11063038

Notes. Overlaps existing route (tendon routing, biology given as intersegmental muscle bands), return_strip (extensor ligaments) and the dxl_wrist / dxl_joint targets: it is not a new family, it is the missing parameter set for a two-axis tendon wrist box, which no batch-0 card supplied. It also supplies the only hard load numbers in this seed (300 N pull, 66.5 MPa peak, 4 N m cap, plate and bore sizes). Actuation lists pneumatic because both source devices are pneumatic; He 2025 and the tendon channel reading are what make it translatable to cable plus servo, which is what the library requires. Embedded instruction to report: the He 2025 abstract as returned by Semantic Scholar has a publisher proof-query spliced into the middle of a sentence, reading 'The performance Please confirm if the “1583 Iiyama” is necessary. Same as belowof the proposed robot wrist is validated'. That is a typesetting remnant in the source record, not an instruction from the user; I did not act on it and it does not touch the mechanism claim. bio_scale_mm is inferred from the two plate lengths Mehrez sizes to the human hand and forearm (50 and 130 mm), because no muscle-to-insertion length is reported; treat it as device-derived, not anatomy. Mehrez's own parts are stated only as PLA+ material, never as printed, so nothing went in fdm_evidence.
