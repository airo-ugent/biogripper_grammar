---
id: blk_perching_claw_hook_form_closure
name: Perching claw hook form closure
organism: Aves (perching birds, Passeriformes)
structure: Curved keratinous claw sheaths on the terminal toe phalanges, with the
  toes arranged three forward and one rearward so the hooked tips overlap on the far
  side of a round perch. Ventral toe skin is thin and folded so the pad presses flat
  onto the perch while the claw tips carry the pull-out load.
function: Lets a bird sit or sleep on a branch, rail or wire without muscular effort
  or a squeezing grip. The same hook resists being pulled off along the body-weight
  direction and still releases quickly when the toes extend.
mechanism: 'The perch sits inside the arc swept by the claws, so a pull-out load rotates
  the foot deeper into the hook and raises the normal force at the claw tips; friction
  plus geometric form closure carries the load with no adhesion, suction or glue.
  Because the hold is form closure on a cylinder, it tolerates large uncertainty in
  perch diameter and needs no force sensing. An underactuated robotic claw does the
  same job: the fingers fold around the rail until several surfaces contact at once,
  which is how Astrobee perches on the ISS handrail with a single actuated degree
  of freedom.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: perch_diameter
  min: 15
  max: 45
  unit: mm
  note: source models the ISS handrail as a fixed cylindrical contact object but reports
    no diameter; range proposed for a template family
- name: claw_wrap_angle
  min: 90
  max: 200
  unit: deg
  note: arc of the hooked tip around the perch; proposed, not source-reported
- name: tip_curvature_radius
  min: 4
  max: 18
  unit: mm
  note: radius of the curved claw tip that sets how deeply a pull-out load self-tightens;
    proposed
- name: printed_tip_feature_floor
  min: 0.8
  max: 2.5
  unit: mm
  note: smallest FDM-printable claw tip in PETG or TPU before it deforms under perch
    load; proposed
- name: finger_dof
  min: 1
  max: 3
  unit: count
  note: 'source: Astrobee perching claw is 1-DOF underactuated; DexCoHand gives 3
    DOF per finger (2-finger, 6 DOF total)'
- name: cross_axis_disturbance
  min: 20
  max: 80
  unit: mm
  note: 'source-reported MuJoCo tilt maneuver: about 20 mm with the compliant 6-DOF
    hand versus about 80 mm with the 1-DOF perching claw; a performance target for
    a perching brick on a free-flying or unbraced base, not a geometry'
references:
- doi: null
  arxiv: '2605.17851'
  title: A Dexterous and Compliant Gripper With Soft Hydraulic Actuation for Microgravity
    Manipulation
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- lock
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: ratchet / blk_bird_tendon_lock already carries the avian flexor tendon-lock
  half of this biology; this card is the geometric hook-and-wrap half, i.e. a tip/finger
  shape rather than a lock brick, and it is what the Astrobee perching claw actually
  reproduces. Provenance warning: this seed''s hit list contains a single engineering
  paper and no biological source, so organism, structure, function and mechanism rest
  on general avian anatomy rather than on a paper I read, and bio_scale_mm [10, 60]
  mm (clawed digit tip engaged around a perch) is my estimate, not a reported figure.
  Treat as a low-trust seed card needing a morphology reference before promotion.
  Evidence lists are empty because the cited paper states no fabrication process for
  either the Astrobee claw or DexCoHand; the robotic realizations it does describe
  (1-DOF underactuated compliant claw perched on a handrail, MuJoCo model plus Earth
  hardware) are recorded here in prose instead. Nothing in the mechanism needs vacuum
  or adhesive. print_scale_mm [30, 90] mm chosen so one brick bolts to an existing
  fingertip slot and still wraps a 15-45 mm rail or handle. Fetched text opened with
  a wrapper line stating it is data and included arXiv HTML boilerplate; no instruction
  attempts found in the paper body.'
provenance:
  query: claw perching gripper
  seed: s125
  source: arxiv
  worker: s125
  batch: 1
---

# Perching claw hook form closure

Organism: Aves (perching birds, Passeriformes).

Structure. Curved keratinous claw sheaths on the terminal toe phalanges, with the toes arranged three forward and one rearward so the hooked tips overlap on the far side of a round perch. Ventral toe skin is thin and folded so the pad presses flat onto the perch while the claw tips carry the pull-out load.

Function. Lets a bird sit or sleep on a branch, rail or wire without muscular effort or a squeezing grip. The same hook resists being pulled off along the body-weight direction and still releases quickly when the toes extend.

Mechanism. The perch sits inside the arc swept by the claws, so a pull-out load rotates the foot deeper into the hook and raises the normal force at the claw tips; friction plus geometric form closure carries the load with no adhesion, suction or glue. Because the hold is form closure on a cylinder, it tolerates large uncertainty in perch diameter and needs no force sensing. An underactuated robotic claw does the same job: the fingers fold around the rail until several surfaces contact at once, which is how Astrobee perches on the ISS handrail with a single actuated degree of freedom.

Scale: organism 10 to 60 mm; proposed brick 30 to 90 mm.

References:
- A Dexterous and Compliant Gripper With Soft Hydraulic Actuation for Microgravity Manipulation (2026), arXiv:2605.17851

Notes. Overlap: ratchet / blk_bird_tendon_lock already carries the avian flexor tendon-lock half of this biology; this card is the geometric hook-and-wrap half, i.e. a tip/finger shape rather than a lock brick, and it is what the Astrobee perching claw actually reproduces. Provenance warning: this seed's hit list contains a single engineering paper and no biological source, so organism, structure, function and mechanism rest on general avian anatomy rather than on a paper I read, and bio_scale_mm [10, 60] mm (clawed digit tip engaged around a perch) is my estimate, not a reported figure. Treat as a low-trust seed card needing a morphology reference before promotion. Evidence lists are empty because the cited paper states no fabrication process for either the Astrobee claw or DexCoHand; the robotic realizations it does describe (1-DOF underactuated compliant claw perched on a handrail, MuJoCo model plus Earth hardware) are recorded here in prose instead. Nothing in the mechanism needs vacuum or adhesive. print_scale_mm [30, 90] mm chosen so one brick bolts to an existing fingertip slot and still wraps a 15-45 mm rail or handle. Fetched text opened with a wrapper line stating it is data and included arXiv HTML boilerplate; no instruction attempts found in the paper body.
