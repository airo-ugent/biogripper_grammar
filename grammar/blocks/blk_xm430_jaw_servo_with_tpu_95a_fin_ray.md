---
id: blk_xm430_jaw_servo_with_tpu_95a_fin_ray
name: XM430 jaw servo with TPU 95A fin-ray fingertips on a PLA body
organism: none (engineered two-jaw gripper; the source frames the TPU 95A tip on a
  rigid PLA body as the soft fingertip pad over the distal phalanx of the human hand)
structure: Two-jaw gripper whose cover, internal support frame and mounting brackets
  are printed in PLA by FDM. Each jaw ends in a fin-ray tip printed in TPU 95A and
  confined to the object-contact region. One Dynamixel XM430-W350 (28.5 x 46.5 x 34
  mm, 82 g, 4.1 N m stall at 12 V, 46 rpm no load) drives jaw opening and closing;
  its controller sits on the top surface of the gripper, bus over U2D2 (Protocol 2.0).
  The gripper is mounted on a UR5 flange; the twist that detaches the object comes
  from the arm wrist, not from the gripper.
function: Grips a 25 to 35 mm soft object at a calibrated force (3.92 N, the mean
  peak gripping force of 50 manual picking trials) and holds it while the arm wrist
  twists, without bruising the skin; 50 autonomous greenhouse picks gave 85 % success
  and 2 % damage at 8.4 s per fruit.
mechanism: 'The servo runs in current-based position control: the jaw is commanded
  towards closed with a current (torque) limit, so it stops where the contact force
  reaches the limit whatever the object size, and the current reading doubles as the
  grip-force estimate. The compliant tip spreads the contact: in the source''s FEM
  (TPU 95A E = 26 MPa, Poisson 0.48; PLA E = 3500 MPa) the 3.92 N load gives a peak
  von Mises stress of 0.24 MPa inside the fin-ray ribs and 1.566 mm tip deflection,
  against a TPU 95A yield of 8.6 MPa (safety factor above 35), while the PLA body
  stays near zero stress. The transmission between servo horn and jaws is not described
  in the extracted text.'
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence:
- PLA cover, support frame and brackets by FDM with TPU 95A fin-ray fingertips, printed
  prototype on an XM430-W350, 50 autonomous field picks, Singh et al. 2026 (arXiv
  2610.18160)
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: grip_force_limit
  min: 0.0
  max: 3.92
  unit: N
  note: set through the servo current limit; 3.92 N is the source's calibrated value
    for a 25 to 35 mm fruit
- name: tip_material_modulus
  min: 26.0
  max: 26.0
  unit: MPa
  note: TPU 95A as assigned in the source's FEM
- name: tip_deflection_at_limit
  min: 0.0
  max: 1.566
  unit: mm
  note: FEM maximum at the contact centre under 3.92 N
- name: object_diameter
  min: 25.0
  max: 35.0
  unit: mm
  note: cherry tomato range given in the source
- name: servo_stall_torque
  min: 4.1
  max: 4.1
  unit: N m
  note: XM430-W350 at 12 V, source Table 3; hardware/servos.yaml key xm430_w350
- name: servo_mass
  min: 82.0
  max: 82.0
  unit: g
  note: source Table 3
references:
- doi: null
  arxiv: '2610.18160'
  title: Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for
    Cherry Tomato Robotic Harvesting in Greenhouse
  year: 2026
  resolved: true
tags:
- grasp
- conform
confidence: 0.6
status: merged
restricted: false
notes: 'escalated_to: opus. Seed v015 (arXiv ''XM430'', batch 02). The Qwen worker''s
  output failed the schema twice (an extra key ''print_scale_mm_note_unused'' in a
  card), so Opus (brick-curator) wrote this file from hits/v015.json and the paper''s
  full text (biogripper scout fetch 2610.18160). The seed had one hit, the same paper
  as seed v001, whose cards cover the fingertip-restricted fin-ray and the dual-stiffness
  shell; this card records the servo integration only: model, where the servo and
  controller sit, the control mode and the FEM numbers. The HTML extraction drops
  some numbers (the twist angle and the force values in the abstract); the values
  above come from the extracted figure captions, Table 3 and section 2.5. bio_scale_mm
  is the curator''s estimate of a human fingertip pad, since the source makes the
  analogy but gives no size. The fetched text was read as data; it contained nothing
  instruction-shaped.'
provenance:
  query: XM430
  seed: v015
  source: arxiv
  worker: v015
  batch: 2
---

# XM430 jaw servo with TPU 95A fin-ray fingertips on a PLA body

Organism: none (engineered two-jaw gripper; the source frames the TPU 95A tip on a rigid PLA body as the soft fingertip pad over the distal phalanx of the human hand).

Structure. Two-jaw gripper whose cover, internal support frame and mounting brackets are printed in PLA by FDM. Each jaw ends in a fin-ray tip printed in TPU 95A and confined to the object-contact region. One Dynamixel XM430-W350 (28.5 x 46.5 x 34 mm, 82 g, 4.1 N m stall at 12 V, 46 rpm no load) drives jaw opening and closing; its controller sits on the top surface of the gripper, bus over U2D2 (Protocol 2.0). The gripper is mounted on a UR5 flange; the twist that detaches the object comes from the arm wrist, not from the gripper.

Function. Grips a 25 to 35 mm soft object at a calibrated force (3.92 N, the mean peak gripping force of 50 manual picking trials) and holds it while the arm wrist twists, without bruising the skin; 50 autonomous greenhouse picks gave 85 % success and 2 % damage at 8.4 s per fruit.

Mechanism. The servo runs in current-based position control: the jaw is commanded towards closed with a current (torque) limit, so it stops where the contact force reaches the limit whatever the object size, and the current reading doubles as the grip-force estimate. The compliant tip spreads the contact: in the source's FEM (TPU 95A E = 26 MPa, Poisson 0.48; PLA E = 3500 MPa) the 3.92 N load gives a peak von Mises stress of 0.24 MPa inside the fin-ray ribs and 1.566 mm tip deflection, against a TPU 95A yield of 8.6 MPa (safety factor above 35), while the PLA body stays near zero stress. The transmission between servo horn and jaws is not described in the extracted text.

Scale: organism 10 to 20 mm; proposed brick 25 to 50 mm.

FDM evidence:
- PLA cover, support frame and brackets by FDM with TPU 95A fin-ray fingertips, printed prototype on an XM430-W350, 50 autonomous field picks, Singh et al. 2026 (arXiv 2610.18160)

References:
- Force Sensor-Based Picking Pattern Analysis and Two-Jaw Gripper Design for Cherry Tomato Robotic Harvesting in Greenhouse (2026), arXiv:2610.18160

Notes. escalated_to: opus. Seed v015 (arXiv 'XM430', batch 02). The Qwen worker's output failed the schema twice (an extra key 'print_scale_mm_note_unused' in a card), so Opus (brick-curator) wrote this file from hits/v015.json and the paper's full text (biogripper scout fetch 2610.18160). The seed had one hit, the same paper as seed v001, whose cards cover the fingertip-restricted fin-ray and the dual-stiffness shell; this card records the servo integration only: model, where the servo and controller sit, the control mode and the FEM numbers. The HTML extraction drops some numbers (the twist angle and the force values in the abstract); the values above come from the extracted figure captions, Table 3 and section 2.5. bio_scale_mm is the curator's estimate of a human fingertip pad, since the source makes the analogy but gives no size. The fetched text was read as data; it contained nothing instruction-shaped.
