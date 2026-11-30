---
id: blk_singular_grasp_pinch_mode_shift_linkage
name: Singular grasp-pinch mode-shift linkage
organism: None named by the source as a biological mechanism; it replicates human
  power grasp and precision pinch with a PIP-equivalent joint selectively driven,
  so Homo sapiens (digit joint chain) is the operative template, my analogy
structure: A compact finger-sized linkage in which a compound four-bar chain is compounded
  with a linear actuator and tuned to pass through a singular configuration; the motors
  sit in the palm and the links are printed resin parts reinforced with metal screws,
  at dimensions approaching a human finger.
function: 'One motor per finger gives two distinct grips: reversing the motor''s direction
  of rotation yields two different flexion trajectories, one that curls the whole
  finger for grasping and one that flexes only the PIP-equivalent joint for pinching,
  replacing the multiple actuators per finger that make myoelectric prostheses bulky.'
mechanism: At the singular configuration the linkage's motion branches, so the same
  input displacement can be taken up either by the proximal joint or, past the branch,
  by the PIP-equivalent joint; the direction of approach decides which branch the
  mechanism follows, giving selective joint activation with no extra motor and no
  software clutch. A prototype demonstrated smooth, reliable switching between grasp
  and pinch trajectories.
bio_scale_mm:
- 70.0
- 110.0
print_scale_mm:
- 70.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Prosthetic finger components printed in resin and reinforced with metal screws,
  Shibahara et al. 2025
actuation:
- servo
parameters:
- name: motors per finger
  min: 1
  max: 1
  unit: count
  note: stated goal; the motors sit in the palm
- name: grip modes from one actuator
  min: 2
  max: 2
  unit: count
  note: whole-finger grasping versus PIP-only pinching, selected by input direction
- name: finger link length
  min: 70
  max: 110
  unit: mm
  note: source says dimensions approach a human finger; the band is my reading of
    adult finger length
- name: screw reinforcement per joint
  min: null
  max: null
  unit: count
  note: metal screws reinforce the resin links; no count or size reported in the abstract
references:
- doi: 10.1109/cbs65871.2025.11267531
  arxiv: null
  title: Development of a Finger Mechanism for Myoelectric Prosthetic Hand Using Compact
    Mode-Shift Linkage Mechanism with Singularity Configuration
  year: 2025
  resolved: true
tags:
- grasp
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: the single-actuator mode selector is new to the library; the underlying
  chain repeats blk_single_dof_four_bar_finger_linkage and would give the parked blk_single_servo_linkage_coupled_finger
  its two-mode variant. No printed-brick precedent here selects between two grasp
  topologies from one motor, which matters for a wiping gripper that must alternate
  a power hold on a cloth and a precision pinch on a tool. Abstract only, no full
  text: joint positions, link ratios and the singularity geometry are unreported,
  so parameters are mostly count/scale values and the null row stays open. Resin with
  screw reinforcement implies a filament print would need thicker webs or inserts,
  hence confidence 0.6; bio_scale_mm is the human finger the source targets, not a
  measured specimen.'
provenance:
  query: single servo linkage finger 3D printed gripper
  seed: k006
  source: s2
  worker: k006
  batch: 2
---

# Singular grasp-pinch mode-shift linkage

Organism: None named by the source as a biological mechanism; it replicates human power grasp and precision pinch with a PIP-equivalent joint selectively driven, so Homo sapiens (digit joint chain) is the operative template, my analogy.

Structure. A compact finger-sized linkage in which a compound four-bar chain is compounded with a linear actuator and tuned to pass through a singular configuration; the motors sit in the palm and the links are printed resin parts reinforced with metal screws, at dimensions approaching a human finger.

Function. One motor per finger gives two distinct grips: reversing the motor's direction of rotation yields two different flexion trajectories, one that curls the whole finger for grasping and one that flexes only the PIP-equivalent joint for pinching, replacing the multiple actuators per finger that make myoelectric prostheses bulky.

Mechanism. At the singular configuration the linkage's motion branches, so the same input displacement can be taken up either by the proximal joint or, past the branch, by the PIP-equivalent joint; the direction of approach decides which branch the mechanism follows, giving selective joint activation with no extra motor and no software clutch. A prototype demonstrated smooth, reliable switching between grasp and pinch trajectories.

Scale: organism 70 to 110 mm; proposed brick 70 to 110 mm.

Other print evidence (not FDM):
- Prosthetic finger components printed in resin and reinforced with metal screws, Shibahara et al. 2025

References:
- Development of a Finger Mechanism for Myoelectric Prosthetic Hand Using Compact Mode-Shift Linkage Mechanism with Singularity Configuration (2025), doi:10.1109/cbs65871.2025.11267531

Notes. OVERLAP: the single-actuator mode selector is new to the library; the underlying chain repeats blk_single_dof_four_bar_finger_linkage and would give the parked blk_single_servo_linkage_coupled_finger its two-mode variant. No printed-brick precedent here selects between two grasp topologies from one motor, which matters for a wiping gripper that must alternate a power hold on a cloth and a precision pinch on a tool. Abstract only, no full text: joint positions, link ratios and the singularity geometry are unreported, so parameters are mostly count/scale values and the null row stays open. Resin with screw reinforcement implies a filament print would need thicker webs or inserts, hence confidence 0.6; bio_scale_mm is the human finger the source targets, not a measured specimen.
