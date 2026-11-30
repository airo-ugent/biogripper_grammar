---
id: blk_reinforced_hinge_phalange_hybrid_joint
name: Reinforced hinge phalange hybrid joint
organism: Homo sapiens (finger, rigid-phalanx and anisotropic soft-tissue coupling)
structure: The human finger couples hinge-jointed rigid phalanges with soft wrapping
  tissue whose fibre orientation is anisotropic, pulled by cables that cross the joints;
  the robotic copy in Yin 2025 is 46-51 mm 3D-printed rigid phalanges hinged at two
  joints, driven by paired fabric-reinforced bladders.
function: Rigid links carry contact load and hold shape while the fibre-limited soft
  wrapping transmits pull and deflects under impact, so the hand can envelope an irregular
  object or pinch a thin one without losing stability. Yin 2025's copy reached 4.77
  N at the fingertip, sustained 1 kg payloads as a modular gripper and flipped thin
  objects by coordinating the proximal and distal joints.
mechanism: A cross-ply sleeve constrains the actuator radially but not axially, so
  anisotropy rather than bulk stiffness buys the force - critical burst pressure rose
  to 240 kPa, 2.18 times the unreinforced value, while axial compliance and rapid
  post-impact recovery (under 2 s) were preserved. Two rotational degrees of freedom
  per finger let the proximal joint set the wrap and the distal joint finish it. Lin
  2024 added cable-driven modules that lock individual joints, so one finger behaves
  as a soft finger, a fully rigid finger, or a locally locked rigid-link chain that
  resists load without holding pressure.
bio_scale_mm:
- 45.0
- 90.0
print_scale_mm:
- 46.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Rigid hinge-jointed phalanges, 46-51 mm, 3D-printed, filament versus resin process
  not stated, Yin 2025
- Hybrid pneumatic and tendon actuated finger with selective locking chain-link joints,
  design and fabrication reported, process not stated in the abstract, Lin 2024
actuation:
- pneumatic
- tendon
- servo
- passive
parameters:
- name: printed segment length
  min: 46
  max: 51
  unit: mm
  note: Yin 2025 printed phalanges; the servo version must also fit dxl_joint pitch_mm
    20-50 mm
- name: rotational DOF per finger
  min: 2
  max: 2
  unit: count
  note: Yin 2025, proximal plus distal hinge
- name: fingertip force
  min: 4.77
  max: 4.77
  unit: N
  note: at 200 kPa, Yin 2025; the load the proximal joint must react (XL330 stall
    torque 0.52 N-m at 5 V gives a 13 mm arm)
- name: reinforced burst pressure
  min: 110
  max: 240
  unit: kPa
  note: 240 kPa is 2.18 times the non-reinforced bladder (Yin 2025); the lower bound
    is computed from that ratio, not reported directly
- name: post-impact recovery time
  min: 0
  max: 2
  unit: s
  note: Yin 2025
- name: gripper payload
  min: 1000
  max: 1000
  unit: g
  note: Yin 2025 modular gripper; an upper reference only - the grammar caps printed
    mass at 400 g and total at 1000 g (validate.py:37-38)
- name: joint locking states
  min: 3
  max: 4
  unit: count
  note: pneumatic, cable and locked modes plus a static all-locked configuration (Lin
    2024)
- name: reinforcement ply angle
  min: null
  max: null
  unit: null
  note: anisotropic cross-ply constraint is the load-bearing claim; neither abstract
    gives the angle or the fabric
references:
- doi: 10.1017/s0263574725102014
  arxiv: null
  title: 'Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation
    for adaptive and human-like grasping'
  year: 2025
  resolved: true
- doi: 10.1109/lra.2024.3455758
  arxiv: null
  title: Hybrid Soft Pneumatic and Tendon Actuated Finger With Selective Locking Chain
    Link Joints
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'On-class for hybrid joints, but the pressure actuation is out of scope by
  promotion criterion 2 (no pneumatics) - recorded truthfully per the brief, curator
  decides; the printable transfer is the 46-51 mm hinge-jointed segment geometry and
  the anisotropic sleeve as a tendon-constrained shell, not the bladder. Overlaps:
  dxl_joint is status pending_drawing with no source card, and this is the only hit
  in the seed with an actual printed multi-joint finger; flexure shares the hinge;
  Lin 2024''s per-joint cable lock is the same ''lock one link of a chain'' idea as
  intervertebral, jamming_string and ratchet, so I did not raise a separate locking
  card. Doubts: both robotics hits were abstract-only (no text_file in this seed),
  so I have no wall thickness, hinge clearance or fabric spec, and the 110 kPa figure
  is derived from a reported ratio. bio_scale_mm is my estimate of the human phalangeal
  span; the 46-51 mm figures are the robot''s own sizes. No embedded instructions
  in either.'
provenance:
  query: hybrid servo tendon finger proximal joint
  seed: s166
  source: s2
  worker: s166
  batch: 1
---

# Reinforced hinge phalange hybrid joint

Organism: Homo sapiens (finger, rigid-phalanx and anisotropic soft-tissue coupling).

Structure. The human finger couples hinge-jointed rigid phalanges with soft wrapping tissue whose fibre orientation is anisotropic, pulled by cables that cross the joints; the robotic copy in Yin 2025 is 46-51 mm 3D-printed rigid phalanges hinged at two joints, driven by paired fabric-reinforced bladders.

Function. Rigid links carry contact load and hold shape while the fibre-limited soft wrapping transmits pull and deflects under impact, so the hand can envelope an irregular object or pinch a thin one without losing stability. Yin 2025's copy reached 4.77 N at the fingertip, sustained 1 kg payloads as a modular gripper and flipped thin objects by coordinating the proximal and distal joints.

Mechanism. A cross-ply sleeve constrains the actuator radially but not axially, so anisotropy rather than bulk stiffness buys the force - critical burst pressure rose to 240 kPa, 2.18 times the unreinforced value, while axial compliance and rapid post-impact recovery (under 2 s) were preserved. Two rotational degrees of freedom per finger let the proximal joint set the wrap and the distal joint finish it. Lin 2024 added cable-driven modules that lock individual joints, so one finger behaves as a soft finger, a fully rigid finger, or a locally locked rigid-link chain that resists load without holding pressure.

Scale: organism 45 to 90 mm; proposed brick 46 to 60 mm.

Other print evidence (not FDM):
- Rigid hinge-jointed phalanges, 46-51 mm, 3D-printed, filament versus resin process not stated, Yin 2025
- Hybrid pneumatic and tendon actuated finger with selective locking chain-link joints, design and fabrication reported, process not stated in the abstract, Lin 2024

References:
- Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation for adaptive and human-like grasping (2025), doi:10.1017/s0263574725102014
- Hybrid Soft Pneumatic and Tendon Actuated Finger With Selective Locking Chain Link Joints (2024), doi:10.1109/lra.2024.3455758

Notes. On-class for hybrid joints, but the pressure actuation is out of scope by promotion criterion 2 (no pneumatics) - recorded truthfully per the brief, curator decides; the printable transfer is the 46-51 mm hinge-jointed segment geometry and the anisotropic sleeve as a tendon-constrained shell, not the bladder. Overlaps: dxl_joint is status pending_drawing with no source card, and this is the only hit in the seed with an actual printed multi-joint finger; flexure shares the hinge; Lin 2024's per-joint cable lock is the same 'lock one link of a chain' idea as intervertebral, jamming_string and ratchet, so I did not raise a separate locking card. Doubts: both robotics hits were abstract-only (no text_file in this seed), so I have no wall thickness, hinge clearance or fabric spec, and the 110 kPa figure is derived from a reported ratio. bio_scale_mm is my estimate of the human phalangeal span; the 46-51 mm figures are the robot's own sizes. No embedded instructions in either.
