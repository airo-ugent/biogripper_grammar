---
id: blk_non_backdrivable_adaptive_force
name: Non-backdrivable adaptive force-magnification finger chain
organism: Homo sapiens (anthropomorphic five-digit hand and its synergy)
structure: A modular, anthropomorphic, under-actuated finger mechanism whose coupled
  linkages move all digits together, deliberately built so the drive cannot be pushed
  backwards from the fingertip.
function: One actuation closes the digits into whatever silhouette the object presents,
  magnifying grip force as the finger conforms, and holds it without the object being
  able to drive the motor back; aimed at activities of daily living at an order of
  magnitude below the cheapest commercial prosthetic, with user-specific customisation.
mechanism: 'Under-actuation hands the shape problem to the object: the link that meets
  the surface first is stopped and the remaining input travel goes into the next joint,
  so the digit wraps instead of following a fixed trajectory. The same coupling trades
  velocity for force as the transmission reaches its loaded configuration, which is
  the reported adaptive force magnification. Non-backdrivability dumps the reaction
  force into the linkage geometry rather than back into the actuator, so the grasp
  holds itself.'
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: actuators_per_underactuated_hand
  min: 2
  max: 16
  unit: count
  note: not stated in this abstract; range of tendon/linkage hands in Deng & Tadesse
    Table 1, which I read
- name: degrees_of_freedom_per_hand
  min: 5
  max: 19
  unit: count
  note: same comparative table; the point of the mechanism is actuators far below
    DOF
- name: joints_per_finger
  min: 3
  max: 3
  unit: count
  note: three phalangeal joints, the anthropomorphic target of the design
- name: force_magnification_ratio
  min: null
  max: null
  unit: ratio
  note: adaptive force magnification is claimed but the abstract gives no value; this
    is the parameter to sweep first
- name: backdrive_locking_condition
  min: null
  max: null
  unit: dimensionless
  note: the friction or lead-angle condition that makes the transmission non-backdrivable;
    not reported, and in a print it is set by joint-face friction and linkage proportions
- name: modular_link_length
  min: null
  max: null
  unit: mm
  note: modularity is claimed, dimensions not reported
references:
- doi: 10.36227/techrxiv.20153579.v1
  arxiv: null
  title: Design and validation of an under-actuated prosthetic hand with adaptive
    force magnification
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits with blk_single_servo_linkage_coupled_finger_joints, blk_single_dof_four_bar_finger_linkage
  and the two power-off bricks blk_self_locking_leadscrew_finger_joint and blk_self_locking_tendon_clutch_power_off_hold;
  what it adds is the pairing of non-backdrivability with an explicitly adaptive force-magnification
  ratio in an open-source anthropomorphic prosthetic, plus the modularity claim. EVIDENCE
  LEVEL: abstract only - the hit carries no oa_url and no text_file, so no geometry,
  no print statement and no force ratio could be verified. Nothing printed is asserted:
  both print-evidence lists are empty on purpose. bio_scale_mm [100, 200] is an assumption
  from ''anthropomorphic'' and is not reported by the source; print_scale_mm is my
  proposal for one linkage finger plus its palm seat, inside a cobot-wrist footprint.
  Whether the transmission is tendon or rigid linkage cannot be told from the abstract,
  hence both in actuation.'
provenance:
  query: servo actuated 3D printed prosthetic hand underactuated
  seed: v035
  source: crossref
  worker: v035
  batch: 2
---

# Non-backdrivable adaptive force-magnification finger chain

Organism: Homo sapiens (anthropomorphic five-digit hand and its synergy).

Structure. A modular, anthropomorphic, under-actuated finger mechanism whose coupled linkages move all digits together, deliberately built so the drive cannot be pushed backwards from the fingertip.

Function. One actuation closes the digits into whatever silhouette the object presents, magnifying grip force as the finger conforms, and holds it without the object being able to drive the motor back; aimed at activities of daily living at an order of magnitude below the cheapest commercial prosthetic, with user-specific customisation.

Mechanism. Under-actuation hands the shape problem to the object: the link that meets the surface first is stopped and the remaining input travel goes into the next joint, so the digit wraps instead of following a fixed trajectory. The same coupling trades velocity for force as the transmission reaches its loaded configuration, which is the reported adaptive force magnification. Non-backdrivability dumps the reaction force into the linkage geometry rather than back into the actuator, so the grasp holds itself.

Scale: organism 100 to 200 mm; proposed brick 60 to 140 mm.

References:
- Design and validation of an under-actuated prosthetic hand with adaptive force magnification (2022), doi:10.36227/techrxiv.20153579.v1

Notes. OVERLAP: sits with blk_single_servo_linkage_coupled_finger_joints, blk_single_dof_four_bar_finger_linkage and the two power-off bricks blk_self_locking_leadscrew_finger_joint and blk_self_locking_tendon_clutch_power_off_hold; what it adds is the pairing of non-backdrivability with an explicitly adaptive force-magnification ratio in an open-source anthropomorphic prosthetic, plus the modularity claim. EVIDENCE LEVEL: abstract only - the hit carries no oa_url and no text_file, so no geometry, no print statement and no force ratio could be verified. Nothing printed is asserted: both print-evidence lists are empty on purpose. bio_scale_mm [100, 200] is an assumption from 'anthropomorphic' and is not reported by the source; print_scale_mm is my proposal for one linkage finger plus its palm seat, inside a cobot-wrist footprint. Whether the transmission is tendon or rigid linkage cannot be told from the abstract, hence both in actuation.
