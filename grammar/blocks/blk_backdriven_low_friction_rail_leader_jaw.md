---
id: blk_backdriven_low_friction_rail_leader_jaw
name: Backdriven low-friction rail leader jaw
organism: Homo sapiens (the teleoperator's hand; ALOHA 2 names the lumbrical muscles
  as the muscles that open the leader jaw)
structure: Two jaws sliding on parallel low-friction linear rails, driven through
  one low-gear-ratio servo that the operator backdrives by hand instead of the servo
  driving the jaw. The hand-held unit carries swappable finger attachments in different
  sizes to suit different hand sizes.
function: 'It is the input device of a puppeteering teleoperation rig: squeezing it
  commands the follower gripper, so the resistance of the mechanism itself is what
  the operator''s hand overcomes thousands of times per session. Keeping that resistance
  near zero is what the team cites as the fix for hand and wrist strain during long
  data-collection shifts.'
mechanism: 'Effort is set by friction and gear ratio rather than by force sensing:
  replacing an XL430-W250-T with a lower-ratio XC430-W150-T with metal instead of
  plastic gears, and replacing the superseded scissor-rotor linkage with a straight
  rail, cut the force needed to open the leader from 14.68 N to 0.84 N. The two fingers
  are modelled as a single position-controlled linear actuator with an equality constraint
  between them, so one motor still yields symmetric opposition. A spring-loaded trigger
  that snaps back to a neutral open pose was evaluated as an alternative and was rated
  worse than the rail by the operator panel.'
bio_scale_mm:
- 85.0
- 110.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- custom 3D-printed rotors and rails in the superseded ALOHA scissor leader gripper,
  material and process unstated (ALOHA 2 Team, 2024)
- open-source Mobile ALOHA build tutorial covering 3D printing of the rig parts, material
  unstated (Fu, Zhao & Finn, 2024)
actuation:
- servo
- passive
parameters:
- name: operator force to open the jaw
  min: 0.84
  max: 14.68
  unit: N
  note: rail design vs the superseded scissor design, ALOHA 2 Fig. 4 (~10x stated
    by the team)
- name: follower tip closing force
  min: 12.8
  max: 27.9
  unit: N
  note: old vs new low-friction gripper; what a matched follower brick must deliver
- name: finger or jaw length
  min: 45
  max: 90
  unit: mm
  note: proposed print envelope; no source in this seed states any gripper dimension
- name: jaw stroke on the rail
  min: 10
  max: 40
  unit: mm
  note: proposed; the source gives a prismatic rail and a coupled single actuator
    but no stroke
- name: leader servo gear ratio
  min: null
  max: null
  unit: null
  note: stated only as lower for XC430-W150-T than for XL430-W250-T, with metal rather
    than plastic gears
- name: finger attachment size steps
  min: null
  max: null
  unit: null
  note: swappable attachments of different sizes exist; the number of sizes is not
    given
- name: joint position logging rate
  min: 50
  max: 50
  unit: Hz
  note: leader and follower joint data rate a printed joint must keep up with
references:
- doi: null
  arxiv: '2405.02292'
  title: 'ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2304.13705'
  title: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware
  year: 2023
  resolved: true
tags:
- grasp
confidence: 0.7
status: rejected
restricted: false
notes: 'Overlap: adds measured evidence to blk_backdrivable_low_ratio_joint_module
  (brick dxl_joint, pending_drawing) - the 14.68 -> 0.84 N result and the DXL part
  numbers are exactly the spec that brick lacks; also touches blk_single_servo_linkage_coupled_finger
  (parked) for the equality-coupled two-jaw single actuator, blk_preloaded_scissor_grip_pads
  for the superseded scissor route, and blk_host_jaw. Actionable for us: a backdrivable
  jaw can be bench-tested by hand with a spring scale, no force sensor needed. Disclosure:
  bio_scale_mm [85, 110] is the adult-hand envelope I chose because the operator''s
  hand is the actuator here - the sources report no hand or part dimensions; print_scale_mm
  is my proposal for a rail-jaw module on a cobot wrist. Caveat: the source''s claim
  that the lumbrical muscles open the gripper is anatomically loose (they flex the
  MCP and extend the IP joints); I record it as their stated ergonomic reasoning,
  not as a design basis. No FDM entry because ''3d printed'' is stated without a process
  or filament.'
provenance:
  query: ALOHA teleoperation
  seed: v006
  source: arxiv
  worker: v006
  batch: 2
---

# Backdriven low-friction rail leader jaw

Organism: Homo sapiens (the teleoperator's hand; ALOHA 2 names the lumbrical muscles as the muscles that open the leader jaw).

Structure. Two jaws sliding on parallel low-friction linear rails, driven through one low-gear-ratio servo that the operator backdrives by hand instead of the servo driving the jaw. The hand-held unit carries swappable finger attachments in different sizes to suit different hand sizes.

Function. It is the input device of a puppeteering teleoperation rig: squeezing it commands the follower gripper, so the resistance of the mechanism itself is what the operator's hand overcomes thousands of times per session. Keeping that resistance near zero is what the team cites as the fix for hand and wrist strain during long data-collection shifts.

Mechanism. Effort is set by friction and gear ratio rather than by force sensing: replacing an XL430-W250-T with a lower-ratio XC430-W150-T with metal instead of plastic gears, and replacing the superseded scissor-rotor linkage with a straight rail, cut the force needed to open the leader from 14.68 N to 0.84 N. The two fingers are modelled as a single position-controlled linear actuator with an equality constraint between them, so one motor still yields symmetric opposition. A spring-loaded trigger that snaps back to a neutral open pose was evaluated as an alternative and was rated worse than the rail by the operator panel.

Scale: organism 85 to 110 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- custom 3D-printed rotors and rails in the superseded ALOHA scissor leader gripper, material and process unstated (ALOHA 2 Team, 2024)
- open-source Mobile ALOHA build tutorial covering 3D printing of the rig parts, material unstated (Fu, Zhao & Finn, 2024)

References:
- ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation (2024), arXiv:2405.02292
- Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (2023), arXiv:2304.13705

Notes. Overlap: adds measured evidence to blk_backdrivable_low_ratio_joint_module (brick dxl_joint, pending_drawing) - the 14.68 -> 0.84 N result and the DXL part numbers are exactly the spec that brick lacks; also touches blk_single_servo_linkage_coupled_finger (parked) for the equality-coupled two-jaw single actuator, blk_preloaded_scissor_grip_pads for the superseded scissor route, and blk_host_jaw. Actionable for us: a backdrivable jaw can be bench-tested by hand with a spring scale, no force sensor needed. Disclosure: bio_scale_mm [85, 110] is the adult-hand envelope I chose because the operator's hand is the actuator here - the sources report no hand or part dimensions; print_scale_mm is my proposal for a rail-jaw module on a cobot wrist. Caveat: the source's claim that the lumbrical muscles open the gripper is anatomically loose (they flex the MCP and extend the IP joints); I record it as their stated ergonomic reasoning, not as a design basis. No FDM entry because '3d printed' is stated without a process or filament.
