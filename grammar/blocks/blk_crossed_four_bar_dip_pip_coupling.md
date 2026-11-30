---
id: blk_crossed_four_bar_dip_pip_coupling
name: Crossed four-bar DIP-PIP coupling
organism: 'Homo sapiens (human finger: DIP motion naturally coupled to PIP, sigmoid
  DIP-versus-PIP trajectory)'
structure: Two phalanges in series joined by a pair of links that cross inside the
  finger, so the proximal segment drives the distal one through a closed loop; BiDexHand
  prints the crossing links and both phalanges, Ruka-v2 instead runs fixed-length
  coupling strings through enlarged internal channels between the same two segments.
function: In the human finger one flexor action curls both interphalangeal joints
  with the distal joint leading, which lets the pulp wrap a rounded object instead
  of bridging it; in a printed finger the same coupling buys two joints from a single
  actuator.
mechanism: An anti-parallelogram (crossed four-bar) gives a closed-form DIP angle
  as a function of the actuated PIP angle, and sweeping the crossed-side versus non-adjacent-side
  link lengths bends that curve onto the human trajectory. Ruka-v2's alternative is
  a deterministically equal-displacement string coupling, which is repeatable but
  gives up the per-joint passive deflection that an uncoupled shared tendon allows.
  ORCA removes the problem by making the distal joint rigid, which kills tendon slack
  paths and frees fingertip volume.
bio_scale_mm:
- 35.0
- 65.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Anti-parallelogram DIP linkage and phalanges, stated only as 'completely 3D-printed'
  (no process or filament named), Weng 2025
- Fixed-length PIP-DIP coupling strings inside 3D-printed phalanges, process and filament
  unstated (all major structural components 3D printed), Liu 2026
- Rigid (unactuated) distal phalanx in a 3D-printed PLA hand, process stated only
  as 3D printing, Christoph 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: PIP flexion range
  min: 105
  max: 130
  unit: deg
  note: human 105 (Ruka-v2 Table 2); printed hands reach 120 (Ruka-v2) and 130 (ORCA
    Table I)
- name: DIP flexion range
  min: 85
  max: 120
  unit: deg
  note: human 85 (Ruka-v2 Table 2); Ruka-v2 prints 120 from the same single motor
    that drives the PIP
- name: DIP-to-PIP angle ratio
  min: null
  max: 1.0
  unit: ratio
  note: 1.0 for Ruka-v2's synchronising strings; the crossed four-bar targets the
    human sub-linear curve (BiDexHand fits its links to that sigmoid). Lower bound
    not reported - do not treat a number as sourced
- name: Crossed-side link length
  min: null
  max: null
  unit: mm
  note: one of the two tuning lengths in BiDexHand eq. (1); the paper gives the equation
    but no tabulated lengths, so a template should sweep it
- name: Non-adjacent-side link length
  min: null
  max: null
  unit: mm
  note: second tuning length of eq. (1); its ratio to the crossed link sets the whole
    DIP(PIP) curve
- name: Coupling-string channel bore
  min: null
  max: null
  unit: mm
  note: Ruka-v2 says the strings route through enlarged internal channels in the phalanges;
    no dimension published in the first 20k characters
- name: Tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: braided nylon fishing line used for every joint tendon on the ORCA hand
- name: Joints coupled to one actuator
  min: 2
  max: 2
  unit: count
  note: BiDexHand has 21 joints, 16 actuated and 5 mechanically coupled; the finger
    chain is PIP-driven with a passive DIP
- name: Single-finger tip force
  min: 2.14
  max: 2.2
  unit: N
  note: BiDexHand average peak over five trials per finger (figure 7 quotes up to
    2.2 N); load case for the printed links
references:
- doi: null
  arxiv: '2504.14712'
  title: 'BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous
    Hand'
  year: 2025
  resolved: true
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
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: variant of blk_interphalangeal_tendon_coupled_hinge, blk_equal_displacement_tendon_coupling
  and blk_figure_eight_tendon_coupling_across, and adjacent to blk_single_dof_four_bar_finger_linkage
  (curator may prefer merge). What is new here is a tunable NON-equal coupling ratio:
  the anti-parallelogram closed form plus the three-way design trade (no coupling
  = compliant but build-to-build variable; rigid strings = repeatable but loses compliance;
  rigid DIP = simplest and frees tip volume), and joint ranges in degrees for the
  PIP/DIP chain that earlier cards lacked. print_scale_mm chosen as a two-phalanx
  finger chain at anthropomorphic size, because all three hands are human-scale and
  BiDexHand is the load case at 2.14 N. No servo model is named in any of the three
  full texts (BiDexHand: ''servo motors mounted in the proximal servo sleeve region'';
  Ruka-v2: forearm motors; ORCA: motors in a tower) - the batch-02 servo-class requirement
  cannot be met from these sources. bio_scale_mm is my estimate for a human two-phalanx
  chain: the sources report angles and anthropomorphic size, never phalanx lengths.
  Fetched files are arXiv HTML dumps; they contained site boilerplate and figure captions
  but no instructions to follow.'
provenance:
  query: open-source dexterous hand
  seed: v012
  source: arxiv
  worker: v012
  batch: 2
---

# Crossed four-bar DIP-PIP coupling

Organism: Homo sapiens (human finger: DIP motion naturally coupled to PIP, sigmoid DIP-versus-PIP trajectory).

Structure. Two phalanges in series joined by a pair of links that cross inside the finger, so the proximal segment drives the distal one through a closed loop; BiDexHand prints the crossing links and both phalanges, Ruka-v2 instead runs fixed-length coupling strings through enlarged internal channels between the same two segments.

Function. In the human finger one flexor action curls both interphalangeal joints with the distal joint leading, which lets the pulp wrap a rounded object instead of bridging it; in a printed finger the same coupling buys two joints from a single actuator.

Mechanism. An anti-parallelogram (crossed four-bar) gives a closed-form DIP angle as a function of the actuated PIP angle, and sweeping the crossed-side versus non-adjacent-side link lengths bends that curve onto the human trajectory. Ruka-v2's alternative is a deterministically equal-displacement string coupling, which is repeatable but gives up the per-joint passive deflection that an uncoupled shared tendon allows. ORCA removes the problem by making the distal joint rigid, which kills tendon slack paths and frees fingertip volume.

Scale: organism 35 to 65 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Anti-parallelogram DIP linkage and phalanges, stated only as 'completely 3D-printed' (no process or filament named), Weng 2025
- Fixed-length PIP-DIP coupling strings inside 3D-printed phalanges, process and filament unstated (all major structural components 3D printed), Liu 2026
- Rigid (unactuated) distal phalanx in a 3D-printed PLA hand, process stated only as 3D printing, Christoph 2025

References:
- BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous Hand (2025), arXiv:2504.14712
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259

Notes. OVERLAP: variant of blk_interphalangeal_tendon_coupled_hinge, blk_equal_displacement_tendon_coupling and blk_figure_eight_tendon_coupling_across, and adjacent to blk_single_dof_four_bar_finger_linkage (curator may prefer merge). What is new here is a tunable NON-equal coupling ratio: the anti-parallelogram closed form plus the three-way design trade (no coupling = compliant but build-to-build variable; rigid strings = repeatable but loses compliance; rigid DIP = simplest and frees tip volume), and joint ranges in degrees for the PIP/DIP chain that earlier cards lacked. print_scale_mm chosen as a two-phalanx finger chain at anthropomorphic size, because all three hands are human-scale and BiDexHand is the load case at 2.14 N. No servo model is named in any of the three full texts (BiDexHand: 'servo motors mounted in the proximal servo sleeve region'; Ruka-v2: forearm motors; ORCA: motors in a tower) - the batch-02 servo-class requirement cannot be met from these sources. bio_scale_mm is my estimate for a human two-phalanx chain: the sources report angles and anthropomorphic size, never phalanx lengths. Fetched files are arXiv HTML dumps; they contained site boilerplate and figure captions but no instructions to follow.
