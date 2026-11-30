---
id: blk_decoupled_parallel_ball_pivot_wrist
name: Decoupled parallel ball-pivot wrist
organism: Homo sapiens (radiocarpal plus distal radioulnar joints, 2-DOF carpus)
structure: A passive spherical ball joint fixes one geometric centre for the wrist,
  and two independent rectangular linkage chains that surround the wrist, each driven
  by its own motor mounted just below it, deliver the two axes at that shared pivot.
  Everything structural is 3D-printed; bearings, fasteners and springs are off-the-shelf.
function: Gives near-human wrist flexion/extension and radial/ulnar deviation that
  stay independent, so the palm can be aimed into confined spaces such as cabinets
  and the inside of a bowl without dragging the other axis or translating the palm.
mechanism: Decoupling pivot definition (the ball joint) from torque transmission (the
  two linkages) is what removes cross-axis coupling, in contrast to offset-axis or
  serial wrists whose axes do not meet. Because both linkage chains rotate about axes
  that intersect at the single ball centre, the palm stays put while the wrist turns,
  which keeps modelling and calibration simple. The same ball carries a through-hole
  so the finger tendons stay near the rotation centre, limiting wrist-induced change
  in tendon length.
bio_scale_mm:
- 40.0
- 70.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Ruka-v2 2-DOF wrist module, ball joint, rectangular linkages, knuckle modules and
  fingertip attachments, all major structural components 3D-printed (filament unstated;
  compliance reached with E-flesh printed fingertip attachments instead of silicone
  casting), Liu et al. 2026
actuation:
- servo
- tendon
- passive
parameters:
- name: wrist flexion
  min: 45
  max: 90
  unit: deg
  note: 'Ruka-v2 Table 2: 45 deg achieved against a human 80-90 deg requirement'
- name: wrist extension
  min: 30
  max: 70
  unit: deg
  note: Ruka-v2 Table 2
- name: radial deviation
  min: 20
  max: 35
  unit: deg
  note: 'Ruka-v2 Table 2: human 20 deg, achieved 35 deg'
- name: ulnar deviation
  min: 30
  max: 35
  unit: deg
  note: 'Ruka-v2 Table 2: human 30 deg, achieved 35 deg'
- name: linkage chains per wrist
  min: 2
  max: 2
  unit: count
  note: one closed rectangular loop per axis, both meeting at the ball centre
- name: mount position
  min: null
  max: null
  unit: offset
  note: Ruka-v2 moved the arm mount to the side of the wrist rather than the bottom
    so a table-top manipulator can bolt to it - a flange-placement option a wrist
    brick should expose
- name: tendon through-hole
  min: null
  max: null
  unit: mm
  note: diameter not reported; pass 0.4 mm tendons (ORCA figure) with a bearing-supported
    exit plate
references:
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
tags:
- conform
- reach
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the strongest published candidate for the empty dxl_wrist brick,
  and it also carries a passive-DOF option (''passive'' here = the ball joint defines
  the centre while the motors sit in the forearm). It is a two-DOF sibling of the
  belt-driven wrist card above; both span the same human angle budget, so one wrist
  template with a drive-select parameter is the merge I would propose. Doubts: Ruka-v2''s
  motors are proximal in the forearm (tendon-driven), so a Dynamixel-in-joint version
  has to relocate the servo into the rotating link and re-check inertia; the spherical
  centre is an off-the-shelf bearing in the source, and a fully printed ball socket
  in TPU is the part I would not trust at 50-90 mm without a coupon - hence 0.55.
  The same hand reports a 5 h durability figure against ORCA''s 10,000 cycles and
  notes that other direct-driven hands throttle thermally after 30-40 min of continuous
  use, which matters for a wiping task held in contact. bio_scale_mm and print_scale_mm
  are my estimates from an average human carpus and a cobot wrist envelope sized to
  the servos in hardware/servos.yaml; neither source reports part dimensions.'
provenance:
  query: open-source robot hand
  seed: s161
  source: arxiv
  worker: s161
  batch: 1
---

# Decoupled parallel ball-pivot wrist

Organism: Homo sapiens (radiocarpal plus distal radioulnar joints, 2-DOF carpus).

Structure. A passive spherical ball joint fixes one geometric centre for the wrist, and two independent rectangular linkage chains that surround the wrist, each driven by its own motor mounted just below it, deliver the two axes at that shared pivot. Everything structural is 3D-printed; bearings, fasteners and springs are off-the-shelf.

Function. Gives near-human wrist flexion/extension and radial/ulnar deviation that stay independent, so the palm can be aimed into confined spaces such as cabinets and the inside of a bowl without dragging the other axis or translating the palm.

Mechanism. Decoupling pivot definition (the ball joint) from torque transmission (the two linkages) is what removes cross-axis coupling, in contrast to offset-axis or serial wrists whose axes do not meet. Because both linkage chains rotate about axes that intersect at the single ball centre, the palm stays put while the wrist turns, which keeps modelling and calibration simple. The same ball carries a through-hole so the finger tendons stay near the rotation centre, limiting wrist-induced change in tendon length.

Scale: organism 40 to 70 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Ruka-v2 2-DOF wrist module, ball joint, rectangular linkages, knuckle modules and fingertip attachments, all major structural components 3D-printed (filament unstated; compliance reached with E-flesh printed fingertip attachments instead of silicone casting), Liu et al. 2026

References:
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259

Notes. Overlap: the strongest published candidate for the empty dxl_wrist brick, and it also carries a passive-DOF option ('passive' here = the ball joint defines the centre while the motors sit in the forearm). It is a two-DOF sibling of the belt-driven wrist card above; both span the same human angle budget, so one wrist template with a drive-select parameter is the merge I would propose. Doubts: Ruka-v2's motors are proximal in the forearm (tendon-driven), so a Dynamixel-in-joint version has to relocate the servo into the rotating link and re-check inertia; the spherical centre is an off-the-shelf bearing in the source, and a fully printed ball socket in TPU is the part I would not trust at 50-90 mm without a coupon - hence 0.55. The same hand reports a 5 h durability figure against ORCA's 10,000 cycles and notes that other direct-driven hands throttle thermally after 30-40 min of continuous use, which matters for a wiping task held in contact. bio_scale_mm and print_scale_mm are my estimates from an average human carpus and a cobot wrist envelope sized to the servos in hardware/servos.yaml; neither source reports part dimensions.
