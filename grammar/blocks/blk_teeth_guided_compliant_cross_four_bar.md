---
id: blk_teeth_guided_compliant_cross_four_bar
name: Teeth-guided compliant cross-four-bar joint
organism: Homo sapiens (finger metacarpophalangeal and interphalangeal joints, modelled
  as one-DOF hinges)
structure: The finger and its joints are printed in one piece, each joint replaced
  by a compliant cross-four-bar linkage whose four pivots are thin flexure sections
  in the same material. Interlocking guide teeth on the mating joint faces carry the
  coupler, and a tendon line is the only thing added after printing.
function: Human knuckle and finger joints turn one tendon pull into a curl and their
  shaped articulating surfaces block sideways play, which is what lets a finger wrap
  an object predictably. The printed joint copies that single-axis curling with no
  pins, bearings or assembly.
mechanism: Bending is taken up by elastic deformation of the printed flexures instead
  of rotating pins, so the joint is monolithic. The engaged teeth constrain the coupler
  to a fixed path, removing the lateral slack and the soft nonlinear region of a plain
  compliant hinge, so joint angle follows tendon travel and control of delicate grasping
  gets simpler. Two such fingers wired to tendons close as an underactuated pair.
bio_scale_mm:
- 23.25
- 39.6
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Self-adaptive anthropomorphic finger and a two-finger underactuated hand, single-material
  additive manufacturing, material not named, Bai & Rojas 2018 (source says only 'basic
  single-material additive manufacturing')
- Entirely printed flexible TPU soft robotic hand whose joints flex without assembly,
  additive manufacturing, process not named, Deng & Tadesse 2020
actuation:
- tendon
- servo
- passive
- sma
parameters:
- name: links per printed joint
  min: 4
  max: 4
  unit: count
  note: 'cross-four-bar: four effective bars meeting at flexure pivots'
- name: joints per finger
  min: 2
  max: 3
  unit: count
  note: Bai & Rojas name MCP and IP joints as 1-DOF; the human finger adds DIP
- name: phalanx length
  min: 23.25
  max: 39.6
  unit: mm
  note: Bai's abstract gives no dimension; range is the adult human distal-to-proximal
    phalanx lengths from Wahit 2020 Table 2
- name: joint rotation range
  min: 85
  max: 105
  unit: deg
  note: human DIP/MCP to PIP values from Wahit 2020 Table 3, not from Bai
- name: guide-tooth pitch
  min: 0.6
  max: 1.2
  unit: mm
  note: not reported; my proposal at 3-6 times a 0.2 mm layer so the teeth survive
    printing
- name: tooth depth before engagement
  min: null
  max: null
  unit: mm
  note: not reported; sets how far the coupler may drift sideways before a tooth takes
    up
- name: flexure wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; the thinnest loaded feature and the stiffness knob of the joint
- name: post-print accessories
  min: 1
  max: 1
  unit: count
  note: tendon wiring only, per the source
references:
- doi: 10.1109/humanoids.2018.8624971
  arxiv: null
  title: Self-Adaptive Monolithic Anthropomorphic Finger with Teeth-Guided Compliant
    Cross-Four-Bar Joints for Underactuated Hands
  year: 2018
  resolved: true
- doi: 10.3390/s20154174
  arxiv: null
  title: 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic
    Application
  year: 2020
  resolved: true
- doi: 10.3390/act10010006
  arxiv: null
  title: A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA
  year: 2020
  resolved: true
tags:
- grasp
- conform
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps blk_single_dof_four_bar_finger_linkage, blk_monolithic_compliant_jointed_soft_finger,
  blk_flexure, blk_hinge_type_choice_in_a_compliant_finger and blk_compliant_rolling_contact_finger_joint;
  what it adds is the tooth-guided anti-backlash feature and a monolithic single-material
  print of a jointed finger. Abstract only (no full text supplied), so every geometry
  number in the paper is invisible to me: tooth pitch, depth and flexure thickness
  are my proposed template knobs and are labelled as such. bio_scale_mm and the rotation
  range are borrowed from Wahit 2020 Table 2/3, which I read in full, because Bai''s
  source reports no dimensions; print_scale_mm is a 1:1 human-joint module up to a
  ~90 mm two-joint finger on the same anchor. Deng & Tadesse is cited only as a second
  printed-monolithic-flexure instance and as the source of the sma option (their coiled
  SMA muscles: 0.2-0.5 mm wire, 1-1.5 mm spring diameter, 12-20 coils, 6.3-20 mm long
  in the works they survey; their hand is 425 mm long, 235 g, grasps 55-81 mm widths,
  holds 133 g, 0.125 Hz, 7.82 W average). Real doubt: engaging teeth and a bending
  flexure are contradictory demands in one material - rigid PLA teeth will not flex,
  soft TPU teeth will round over - which is why confidence is low.'
provenance:
  query: four-bar linkage robotic finger 3D printed
  seed: k013
  source: openalex
  worker: k013
  batch: 2
---

# Teeth-guided compliant cross-four-bar joint

Organism: Homo sapiens (finger metacarpophalangeal and interphalangeal joints, modelled as one-DOF hinges).

Structure. The finger and its joints are printed in one piece, each joint replaced by a compliant cross-four-bar linkage whose four pivots are thin flexure sections in the same material. Interlocking guide teeth on the mating joint faces carry the coupler, and a tendon line is the only thing added after printing.

Function. Human knuckle and finger joints turn one tendon pull into a curl and their shaped articulating surfaces block sideways play, which is what lets a finger wrap an object predictably. The printed joint copies that single-axis curling with no pins, bearings or assembly.

Mechanism. Bending is taken up by elastic deformation of the printed flexures instead of rotating pins, so the joint is monolithic. The engaged teeth constrain the coupler to a fixed path, removing the lateral slack and the soft nonlinear region of a plain compliant hinge, so joint angle follows tendon travel and control of delicate grasping gets simpler. Two such fingers wired to tendons close as an underactuated pair.

Scale: organism 23.25 to 39.6 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- Self-adaptive anthropomorphic finger and a two-finger underactuated hand, single-material additive manufacturing, material not named, Bai & Rojas 2018 (source says only 'basic single-material additive manufacturing')
- Entirely printed flexible TPU soft robotic hand whose joints flex without assembly, additive manufacturing, process not named, Deng & Tadesse 2020

References:
- Self-Adaptive Monolithic Anthropomorphic Finger with Teeth-Guided Compliant Cross-Four-Bar Joints for Underactuated Hands (2018), doi:10.1109/humanoids.2018.8624971
- 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic Application (2020), doi:10.3390/s20154174
- A Soft 3D-Printed Robotic Hand Actuated by Coiled SMA (2020), doi:10.3390/act10010006

Notes. Overlaps blk_single_dof_four_bar_finger_linkage, blk_monolithic_compliant_jointed_soft_finger, blk_flexure, blk_hinge_type_choice_in_a_compliant_finger and blk_compliant_rolling_contact_finger_joint; what it adds is the tooth-guided anti-backlash feature and a monolithic single-material print of a jointed finger. Abstract only (no full text supplied), so every geometry number in the paper is invisible to me: tooth pitch, depth and flexure thickness are my proposed template knobs and are labelled as such. bio_scale_mm and the rotation range are borrowed from Wahit 2020 Table 2/3, which I read in full, because Bai's source reports no dimensions; print_scale_mm is a 1:1 human-joint module up to a ~90 mm two-joint finger on the same anchor. Deng & Tadesse is cited only as a second printed-monolithic-flexure instance and as the source of the sma option (their coiled SMA muscles: 0.2-0.5 mm wire, 1-1.5 mm spring diameter, 12-20 coils, 6.3-20 mm long in the works they survey; their hand is 425 mm long, 235 g, grasps 55-81 mm widths, holds 133 g, 0.125 Hz, 7.82 W average). Real doubt: engaging teeth and a bending flexure are contradictory demands in one material - rigid PLA teeth will not flex, soft TPU teeth will round over - which is why confidence is low.
