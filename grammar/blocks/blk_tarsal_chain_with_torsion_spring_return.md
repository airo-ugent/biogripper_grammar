---
id: blk_tarsal_chain_with_torsion_spring_return
name: Tarsal chain with torsion-spring return
organism: Coleoptera (beetle tarsal chain)
structure: A short serial chain of tarsal joints ending in the pretarsal claws, so
  the claw tips sit at the end of a multi-joint lever rather than on a rigid stalk;
  the arthropod pretarsus closes the claws with an intrinsic muscle and the joints
  open again elastically. The robot branch reproduces it as a tendon-loaded serial
  chain whose joints are held open by passive torsion springs.
function: Lets the insect present its claw tips at a range of angles to uneven ground
  and re-open the foot for the next step without actively driving each claw, while
  the attachment model of the tarsal chain sets how load reaches the tips.
mechanism: Tendon tension closes the branch and the joint springs store energy; when
  tension drops they re-open it, so the branch conforms to surface relief under load
  and detaches cleanly on release. Active and elastic elements in series mean the
  adhesion comes from branch geometry and spring preload, not from control authority,
  which is what the source reports as self-adaptation with strong adhesion on irregular
  rough surfaces. Release direction is set by the springs, so attachment and detachment
  stay simple.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: chain_joints
  min: 2
  max: 5
  unit: count
  note: serial tarsal chain length; source gives no count
- name: segment_length_mm
  min: 10
  max: 35
  unit: mm
  note: design proposal
- name: printed_hinge_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: sets the spring rate that replaces the torsion spring
- name: printed_hinge_width_mm
  min: 4
  max: 15
  unit: mm
  note: second lever on hinge stiffness
- name: rest_abduction_angle_deg
  min: 0
  max: 60
  unit: deg
  note: how far the spring holds the branch open at zero tendon tension
- name: tendon_pretension_N
  min: 0
  max: 20
  unit: N
  note: design proposal; source reports 39.7 N normal and 47.5 N tangential adhesion,
    which are hold loads not pretension
- name: branch_stroke_mm
  min: 5
  max: 25
  unit: mm
  note: tendon travel available at the branch tip
references:
- doi: 10.2139/ssrn.4133210
  arxiv: null
  title: A Mechanical Adhesive Gripper Inspired by Beetle Claw for a Rock Climbing
    Robot
  year: 2022
  resolved: true
tags:
- adhere
- conform
- lock
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Registry gap this can fill: brief-01 lists return_strip (extensor ligaments)
  and route as bricks with no source card, and this card is a tendon-plus-passive-return
  mechanism on a printed chain, so it is a candidate reference for both. Overlap:
  blk_bird_tendon_lock / brick ratchet also gets passive holding from elastic elements,
  but that lock is a ratchet in the tendon while this is a sprung serial chain that
  never locks, so keep both. Honest split: this card is the drive and compliance of
  the same beetle-claw gripper as card 1 (same reference), drawn out separately because
  the transferable mechanism is the hybrid active-tendon / passive-torsion-spring
  series arrangement, not the hooks. The pretarsal muscle detail is general arthropod
  morphology from my own knowledge, not from the abstract, which only states that
  an attachment model of the beetle tarsal chain was established; the robot-side claims
  (tendons plus passive torsion springs, self-adaptation, strong adhesion on irregular
  rough surfaces) are the abstract''s. Evidence lists empty: the abstract names no
  fabrication process, and steel torsion springs are outside the brick rule, so the
  printable route is compliant hinges sized by hinge_thickness and hinge_width - confidence
  0.45 refers to that substitution working, and it is the card''s main risk. bio_scale_mm
  is my estimate; no biological dimension is reported. print_scale_mm [25,90] is a
  one-segment-to-three-segment finger branch for a cobot gripper, chosen to stay inside
  the 5-150 mm window with 0.8 mm minimum hinge features. No embedded instructions
  encountered.'
provenance:
  query: squirrel claw climbing
  seed: s124
  source: crossref
  worker: s124
  batch: 1
---

# Tarsal chain with torsion-spring return

Organism: Coleoptera (beetle tarsal chain).

Structure. A short serial chain of tarsal joints ending in the pretarsal claws, so the claw tips sit at the end of a multi-joint lever rather than on a rigid stalk; the arthropod pretarsus closes the claws with an intrinsic muscle and the joints open again elastically. The robot branch reproduces it as a tendon-loaded serial chain whose joints are held open by passive torsion springs.

Function. Lets the insect present its claw tips at a range of angles to uneven ground and re-open the foot for the next step without actively driving each claw, while the attachment model of the tarsal chain sets how load reaches the tips.

Mechanism. Tendon tension closes the branch and the joint springs store energy; when tension drops they re-open it, so the branch conforms to surface relief under load and detaches cleanly on release. Active and elastic elements in series mean the adhesion comes from branch geometry and spring preload, not from control authority, which is what the source reports as self-adaptation with strong adhesion on irregular rough surfaces. Release direction is set by the springs, so attachment and detachment stay simple.

Scale: organism 2 to 20 mm; proposed brick 25 to 90 mm.

References:
- A Mechanical Adhesive Gripper Inspired by Beetle Claw for a Rock Climbing Robot (2022), doi:10.2139/ssrn.4133210

Notes. Registry gap this can fill: brief-01 lists return_strip (extensor ligaments) and route as bricks with no source card, and this card is a tendon-plus-passive-return mechanism on a printed chain, so it is a candidate reference for both. Overlap: blk_bird_tendon_lock / brick ratchet also gets passive holding from elastic elements, but that lock is a ratchet in the tendon while this is a sprung serial chain that never locks, so keep both. Honest split: this card is the drive and compliance of the same beetle-claw gripper as card 1 (same reference), drawn out separately because the transferable mechanism is the hybrid active-tendon / passive-torsion-spring series arrangement, not the hooks. The pretarsal muscle detail is general arthropod morphology from my own knowledge, not from the abstract, which only states that an attachment model of the beetle tarsal chain was established; the robot-side claims (tendons plus passive torsion springs, self-adaptation, strong adhesion on irregular rough surfaces) are the abstract's. Evidence lists empty: the abstract names no fabrication process, and steel torsion springs are outside the brick rule, so the printable route is compliant hinges sized by hinge_thickness and hinge_width - confidence 0.45 refers to that substitution working, and it is the card's main risk. bio_scale_mm is my estimate; no biological dimension is reported. print_scale_mm [25,90] is a one-segment-to-three-segment finger branch for a cobot gripper, chosen to stay inside the 5-150 mm window with 0.8 mm minimum hinge features. No embedded instructions encountered.
