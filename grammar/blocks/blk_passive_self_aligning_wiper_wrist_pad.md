---
id: blk_passive_self_aligning_wiper_wrist_pad
name: Passive self-aligning wiper wrist pad
organism: 'None (engineered: compliant wrist on a deployable-boom cleaner)'
structure: A short compliant wrist section between a slender extensible boom and a
  soft, abrasion-safe wiper pad, with a 6-axis force sensor mounted inline near the
  pad so the load is read at the contact and not at the base.
function: 'It lets a long, floppy reach press a wiping pad gently and steadily on
  a distant flat or tilted surface: the wrist tips until the measured axial load is
  the surface normal, so the robot need not know the wall angle accurately to hold
  a few newtons while it strokes up and down.'
mechanism: Low rotational stiffness at the wrist makes the contact reaction align
  the pad, while the boom's bending and joint compliance are lumped as a torsional
  spring at the pitch joint and mapped through the kinematics into a task-frame normal
  stiffness. Measured normal force closes a velocity-admittance law whose gains are
  retuned from that task compliance, so the pad creeps in until the set-point force
  appears, and a separate tangential velocity loop runs the wiping stroke. On a planar
  whiteboard the system held about 2 N with an RMS error of about 0.2 N after initial
  contact while the boom extended from 0.3 m to 1.0 m, with forces from 1 to 10 N;
  the largest deviations happened as tangential motion started, which the authors
  attribute to stiction of the compliant pad against the surface.
bio_scale_mm:
- 300.0
- 1000.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: normal contact force band
  min: 1
  max: 10
  unit: N
  note: range held; 2 N nominal set-point in the reported trial
- name: RMS force error after contact
  min: 0.2
  max: 0.2
  unit: N
  note: benchtop, rigid smooth planar proxy
- name: tested reach
  min: 300
  max: 1000
  unit: mm
  note: boom extension over which force was regulated; the concept targets 5-10 m
- name: admittance loop rate
  min: 500
  max: 500
  unit: Hz
  note: Euler-discretised normal-velocity control law
- name: trajectory loop rate
  min: 10
  max: 10
  unit: Hz
  note: vision-based endpoint servoing for surface following
- name: wrist tilt stiffness
  min: null
  max: null
  unit: N·m/rad
  note: not stated; choose so 1-10 N normal self-aligns the pad within a few degrees
- name: pad tangential breakaway
  min: null
  max: null
  unit: N
  note: stiction at stroke onset is the reported error source; no number given
- name: pad compliance
  min: null
  max: null
  unit: null
  note: soft wiper pad, grade and thickness not stated
references:
- doi: null
  arxiv: '2603.29240'
  title: Long-Reach Robotic Cleaning for Lunar Solar Arrays
  year: 2026
  resolved: true
tags:
- wipe
- conform
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Purely engineered card (organism none). Overlaps the batch-01/02 wrist cluster
  - blk_cross_axis_flexural_pivot_wrist, blk_cross_axis_flexural_pivot_wrist_joint,
  blk_decoupled_parallel_ball_pivot_wrist and blk_wrist_waterbomb - and the reach
  cluster blk_hollow_telescoping_shaft_for_tool and blk_follow_the_leader_telescoping_gap_entry;
  what it adds is resolved contact-force evidence for a self-aligning wiping pad at
  variable reach (2 N nominal, 1-10 N held, 0.2 N RMS, 0.3-1.0 m), which none of those
  carry, plus the pad-stiction failure mode a wiping brick must avoid. No print or
  process evidence at all: the boom is a deployable composite member and the pad and
  wrist material are unstated, so the 40-90 mm print scale is my proposal for a monolithic
  TPU tilt-wrist and pad carrier coupon, and confidence is capped because the source
  built nothing in filament. bio_scale_mm is the machine''s demonstrated scale, not
  a biological unit, since the card has no organism. arXiv id 2603.29240 stamped 31
  Mar 2026 - curator should confirm it resolves. Fetched text carried no instructions.'
provenance:
  query: cleaning manipulator
  seed: r144
  source: arxiv
  worker: r144
  batch: 2
---

# Passive self-aligning wiper wrist pad

Organism: None (engineered: compliant wrist on a deployable-boom cleaner).

Structure. A short compliant wrist section between a slender extensible boom and a soft, abrasion-safe wiper pad, with a 6-axis force sensor mounted inline near the pad so the load is read at the contact and not at the base.

Function. It lets a long, floppy reach press a wiping pad gently and steadily on a distant flat or tilted surface: the wrist tips until the measured axial load is the surface normal, so the robot need not know the wall angle accurately to hold a few newtons while it strokes up and down.

Mechanism. Low rotational stiffness at the wrist makes the contact reaction align the pad, while the boom's bending and joint compliance are lumped as a torsional spring at the pitch joint and mapped through the kinematics into a task-frame normal stiffness. Measured normal force closes a velocity-admittance law whose gains are retuned from that task compliance, so the pad creeps in until the set-point force appears, and a separate tangential velocity loop runs the wiping stroke. On a planar whiteboard the system held about 2 N with an RMS error of about 0.2 N after initial contact while the boom extended from 0.3 m to 1.0 m, with forces from 1 to 10 N; the largest deviations happened as tangential motion started, which the authors attribute to stiction of the compliant pad against the surface.

Scale: organism 300 to 1000 mm; proposed brick 40 to 90 mm.

References:
- Long-Reach Robotic Cleaning for Lunar Solar Arrays (2026), arXiv:2603.29240

Notes. Purely engineered card (organism none). Overlaps the batch-01/02 wrist cluster - blk_cross_axis_flexural_pivot_wrist, blk_cross_axis_flexural_pivot_wrist_joint, blk_decoupled_parallel_ball_pivot_wrist and blk_wrist_waterbomb - and the reach cluster blk_hollow_telescoping_shaft_for_tool and blk_follow_the_leader_telescoping_gap_entry; what it adds is resolved contact-force evidence for a self-aligning wiping pad at variable reach (2 N nominal, 1-10 N held, 0.2 N RMS, 0.3-1.0 m), which none of those carry, plus the pad-stiction failure mode a wiping brick must avoid. No print or process evidence at all: the boom is a deployable composite member and the pad and wrist material are unstated, so the 40-90 mm print scale is my proposal for a monolithic TPU tilt-wrist and pad carrier coupon, and confidence is capped because the source built nothing in filament. bio_scale_mm is the machine's demonstrated scale, not a biological unit, since the card has no organism. arXiv id 2603.29240 stamped 31 Mar 2026 - curator should confirm it resolves. Fetched text carried no instructions.
