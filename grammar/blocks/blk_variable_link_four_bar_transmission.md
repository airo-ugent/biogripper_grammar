---
id: blk_variable_link_four_bar_transmission
name: Variable-link four-bar transmission stiffness dial
organism: None stated (legged-robot joint; animal limbs only as the paper's motivation)
structure: 'A planar four-bar in which one link length is set by a slider that a second
  small motor moves, so the closed loop can be re-geometryed while it runs. As a brick:
  a finger or wrist joint of two parallel bars with one pivot riding a printed slot
  and clamped by a leadscrew or wedge.'
function: It acts as a continuously variable transmission and a variable stiffness
  actuator in one mechanism, extending the usable torque-speed range of a single motor
  and tuning how compliant the joint feels, for dynamic machines that must both take
  impacts and move crisply.
mechanism: Changing the active link moves the loop toward or away from its singular
  postures, which changes the output-to-input angular velocity ratio and hence the
  torque multiplier; because reflected stiffness scales with that ratio, the two quantities
  vary inversely along the slot. One setting therefore gives high torque with low
  stiffness for impact mitigation, the other low torque with high stiffness for bandwidth,
  with no spring seat and no gearbox. The authors validated the combined behaviour
  on a legged robot.
bio_scale_mm:
- 60.0
- 150.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: slider travel of the variable link
  min: 5
  max: 30
  unit: mm
  note: proposed for a 40-110 mm brick; sets how far the ratio and stiffness can be
    swept
- name: transmission ratio range
  min: 0.4
  max: 3.0
  unit: '-'
  note: the letter reports ratio and stiffness varied inversely and continuously;
    numeric range not in the abstract, proposed design target
- name: stiffness ratio soft-setting to stiff-setting
  min: 2
  max: 10
  unit: '-'
  note: proposal; follows from the inverse ratio-stiffness coupling, no value reported
    in the abstract
- name: link length as ratio of ground link
  min: 0.05
  max: 3.0
  unit: '-'
  note: crank-rocker synthesis space with Grashof constraint (Lee 2024)
- name: slot length tolerance for backdrive free play
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed printed-fit clearance so the slider does not bind in PETG
references:
- doi: 10.1109/lra.2024.3418268
  arxiv: null
  title: Continuously Variable Transmission and Stiffness Actuator Based on Actively
    Variable Four-Bar Linkage for Highly Dynamic Robot Systems
  year: 2024
  resolved: true
- doi: 10.1093/jcde/qwae084
  arxiv: '2402.14882'
  title: Deep Generative Model-based Synthesis of Four-bar Linkage Mechanisms with
    Target Conditions
  year: 2024
  resolved: true
- doi: 10.1109/iros40897.2019.8968034
  arxiv: null
  title: Design of Robot Leg with Variable Reduction Ratio Crossed Four-bar Linkage
    Mechanism
  year: 2019
  resolved: true
tags:
- stiffen
- grasp
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: blk_sliding_anchor_belt_torsion_spring and blk_gear_shifted_stepped_stiffness_spring
  both change joint stiffness by relocating an anchor or a gear seat; this card is
  the linkage version, where moving a PIVOT of a closed four-bar sweeps transmission
  ratio and stiffness inversely and continuously, so a single finger servo can be
  soft for slapping a curved surface and stiff for scraping. Cited only from the abstract
  (no full text in this batch), so every number above is a design proposal except
  the link-ratio space; bio_scale_mm has no organism basis - it is the legged-robot
  joint class the paper targets. No printing reported (experiments on a legged robot,
  process unstated), hence empty evidence lists. Confidence is 0.6 rather than higher
  because a printed slider that carries joint load without bind or backlash is the
  hard part; recommend a TPU-lined slot or printed rollers, and a stiffness test on
  the bench before promotion.'
provenance:
  query: crossed four-bar linkage finger mechanism
  seed: k008
  source: s2
  worker: k008
  batch: 2
---

# Variable-link four-bar transmission stiffness dial

Organism: None stated (legged-robot joint; animal limbs only as the paper's motivation).

Structure. A planar four-bar in which one link length is set by a slider that a second small motor moves, so the closed loop can be re-geometryed while it runs. As a brick: a finger or wrist joint of two parallel bars with one pivot riding a printed slot and clamped by a leadscrew or wedge.

Function. It acts as a continuously variable transmission and a variable stiffness actuator in one mechanism, extending the usable torque-speed range of a single motor and tuning how compliant the joint feels, for dynamic machines that must both take impacts and move crisply.

Mechanism. Changing the active link moves the loop toward or away from its singular postures, which changes the output-to-input angular velocity ratio and hence the torque multiplier; because reflected stiffness scales with that ratio, the two quantities vary inversely along the slot. One setting therefore gives high torque with low stiffness for impact mitigation, the other low torque with high stiffness for bandwidth, with no spring seat and no gearbox. The authors validated the combined behaviour on a legged robot.

Scale: organism 60 to 150 mm; proposed brick 40 to 110 mm.

References:
- Continuously Variable Transmission and Stiffness Actuator Based on Actively Variable Four-Bar Linkage for Highly Dynamic Robot Systems (2024), doi:10.1109/lra.2024.3418268
- Deep Generative Model-based Synthesis of Four-bar Linkage Mechanisms with Target Conditions (2024), doi:10.1093/jcde/qwae084
- Design of Robot Leg with Variable Reduction Ratio Crossed Four-bar Linkage Mechanism (2019), doi:10.1109/iros40897.2019.8968034

Notes. OVERLAP: blk_sliding_anchor_belt_torsion_spring and blk_gear_shifted_stepped_stiffness_spring both change joint stiffness by relocating an anchor or a gear seat; this card is the linkage version, where moving a PIVOT of a closed four-bar sweeps transmission ratio and stiffness inversely and continuously, so a single finger servo can be soft for slapping a curved surface and stiff for scraping. Cited only from the abstract (no full text in this batch), so every number above is a design proposal except the link-ratio space; bio_scale_mm has no organism basis - it is the legged-robot joint class the paper targets. No printing reported (experiments on a legged robot, process unstated), hence empty evidence lists. Confidence is 0.6 rather than higher because a printed slider that carries joint load without bind or backlash is the hard part; recommend a TPU-lined slot or printed rollers, and a stiffness test on the bench before promotion.
