---
id: blk_handle_loop_catch_behind_the_jaw
name: Handle-loop catch behind the jaw
organism: None reported (a grasping technique recorded on an ALOHA2 follower gripper,
  not on an animal). The closed hook of a climbing or perching digit is an analogy
  proposed by this scout and is not evidenced in the sources read.
structure: A shoulder or step on the inner face of the finger, set back from the tip,
  so a looped handle can be reached into and hooked; the jaws then only steady the
  bar instead of pinching it.
function: 'It is what made carrying a pan or a small pot stable in the reproduction
  trials: the operator is told to extend the gripper to the inner part of the handle
  so the handle tail is stuck on the gripper. Where that catch was not made, the arm
  could still close on the handle and the object was still dropped.'
mechanism: Pull loads then travel through the shoulder in shear and bending rather
  than through two friction contacts, so the force needed to hold falls to whatever
  keeps the bar seated. A bar captured in a recess also fixes its position along its
  own axis, which is what stops a thin round pot handle from tilting and spilling
  during pouring. The pinch is left to control attitude only, which tolerates the
  pose error the trained policy actually has.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- passive
parameters:
- name: catch recess depth behind the shoulder
  min: 4
  max: 12
  unit: mm
  note: proposed; no dimensions in the source
- name: catch mouth width
  min: 6
  max: 20
  unit: mm
  note: proposed; must pass a handle and its own finger
- name: shoulder face angle to the jaw axis
  min: 30
  max: 90
  unit: deg
  note: proposed; 90 deg resists pull-out best but jams on insertion
- name: captured bar diameter
  min: 6
  max: 16
  unit: mm
  note: proposed; handles are described only as thin and looped
- name: jaw force available at the catch
  min: 12.8
  max: 27.9
  unit: N
  note: platform values from ALOHA 2; the catch is why modest force suffices
- name: stage success with the technique
  min: 0.6
  max: 0.9
  unit: fraction of 10 trials
  note: 0.8 pan move in clutter, 0.8 pot pouring, 0.9 spatula pick-up, 0.6 spatula
    withdrawal
references:
- doi: null
  arxiv: '2510.13284'
  title: ALOHA2 Robot Kitchen Application Scenario Reproduction Report
  year: 2025
  resolved: true
- doi: null
  arxiv: '2405.02292'
  title: 'ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation'
  year: 2024
  resolved: true
tags:
- grasp
- lock
- capture
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: functionally parallel to blk_perching_claw_hook_form_closure, blk_sloth_hook_claw_passive_anchor
  and blk_squirrel_claw_asperity_hook_lock, and it is the engineered reading of the
  hook grasp named in blk_cross_layer_jamming_finger_body''s organism line; unlike
  those cards it targets an object feature (a loop) rather than a rough surface. Both
  evidence lists are empty on purpose: nothing in the seed prints this feature, it
  is pure geometry, so it needs a bench print rather than a citation. Doubt: the reproduction
  report is a low-N engineering write-up (10 trials per stage, one workcell) and never
  treats the catch as a designed variable, so the technique is observed evidence while
  the recess dimensions are entirely mine. Relevance to our job: handles, loops, rims
  and tool shanks are exactly what a cleaning gripper meets, and a printed shoulder
  is a cheap way to stop a dropped implement.'
provenance:
  query: ALOHA teleoperation
  seed: v006
  source: arxiv
  worker: v006
  batch: 2
---

# Handle-loop catch behind the jaw

Organism: None reported (a grasping technique recorded on an ALOHA2 follower gripper, not on an animal). The closed hook of a climbing or perching digit is an analogy proposed by this scout and is not evidenced in the sources read..

Structure. A shoulder or step on the inner face of the finger, set back from the tip, so a looped handle can be reached into and hooked; the jaws then only steady the bar instead of pinching it.

Function. It is what made carrying a pan or a small pot stable in the reproduction trials: the operator is told to extend the gripper to the inner part of the handle so the handle tail is stuck on the gripper. Where that catch was not made, the arm could still close on the handle and the object was still dropped.

Mechanism. Pull loads then travel through the shoulder in shear and bending rather than through two friction contacts, so the force needed to hold falls to whatever keeps the bar seated. A bar captured in a recess also fixes its position along its own axis, which is what stops a thin round pot handle from tilting and spilling during pouring. The pinch is left to control attitude only, which tolerates the pose error the trained policy actually has.

Scale: organism 20 to 60 mm; proposed brick 45 to 90 mm.

References:
- ALOHA2 Robot Kitchen Application Scenario Reproduction Report (2025), arXiv:2510.13284
- ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation (2024), arXiv:2405.02292

Notes. Overlap: functionally parallel to blk_perching_claw_hook_form_closure, blk_sloth_hook_claw_passive_anchor and blk_squirrel_claw_asperity_hook_lock, and it is the engineered reading of the hook grasp named in blk_cross_layer_jamming_finger_body's organism line; unlike those cards it targets an object feature (a loop) rather than a rough surface. Both evidence lists are empty on purpose: nothing in the seed prints this feature, it is pure geometry, so it needs a bench print rather than a citation. Doubt: the reproduction report is a low-N engineering write-up (10 trials per stage, one workcell) and never treats the catch as a designed variable, so the technique is observed evidence while the recess dimensions are entirely mine. Relevance to our job: handles, loops, rims and tool shanks are exactly what a cleaning gripper meets, and a printed shoulder is a cheap way to stop a dropped implement.
