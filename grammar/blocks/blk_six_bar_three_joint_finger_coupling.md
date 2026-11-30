---
id: blk_six_bar_three_joint_finger_coupling
name: Six-bar three-joint finger coupling
organism: Homo sapiens (index finger MCP-PIP-DIP chain)
structure: The three phalanges of a human finger work as three revolute hinges whose
  flexion angles stay nearly proportional during pinch and hold. In the robotic version
  the hinges and a single input crank are tied into one closed chain of six bars and
  seven revolute joints arranged as two independent loops, giving a three-jointed
  finger with one degree of freedom.
function: Measured human finger postures show the interphalangeal joints flexing in
  a near-fixed sequence when pinching and when holding, so roughly one command variable
  is enough for the whole finger. The linkage reproduces that coupling so a single
  motor closes all three joints in the human order and traces a human-like fingertip
  locus.
mechanism: Bar-length ratios set the PIP-to-DIP flexion coupling law while the two
  nested loops hold the chain at one degree of freedom, so the fingertip follows a
  preset locus regardless of which joint contacts the object first. Joint friction
  is folded into a transmission-efficiency term and the bar ratios are chosen by nonlinear
  programming on motion posture, locus, efficiency and weight under geometric and
  bionic constraints. In the 2025 rebuild the resulting proximal and distal couplings
  were near-linear against the human reference (R-squared at least 0.97, deviations
  0.07 and 0.05 or less), with 2.27 mm fingertip RMSE, 14-18 N joint reaction forces
  and 80-110 N mm actuation torque under unit load in the worst configuration.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 70.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Whole 1-DoF six-bar prosthetic finger prototyped and motion-tested using additive
  manufacturing and 3D scanning, filament vs resin not stated, material not stated,
  Ceccarelli 2025
actuation:
- servo
parameters:
- name: finger joints driven by one input
  min: 3
  max: 3
  unit: count
  note: three-jointed anthropomorphic finger from a single crank (Zhang 1992; Guo
    1993; Ceccarelli 2025)
- name: degrees of freedom of the finger mechanism
  min: 1
  max: 1
  unit: count
  note: 'the point of the brick: 6 bars, 7 revolute joints, 2 loops, 1 DoF'
- name: total finger length ground pivot to fingertip
  min: 70
  max: 120
  unit: mm
  note: sources size the mechanism to subject anthropometrics but give no absolute
    length; this is the print proposal for a cobot finger
- name: linear joint-coupling fit
  min: 0.97
  max: 1.0
  unit: null
  note: R-squared of proximal and distal flexion couplings against human reference
    motion, reported as at least 0.97 (Ceccarelli 2025)
- name: coupling deviation from human reference
  min: 0.05
  max: 0.07
  unit: null
  note: 'reported dimensionless: 0.07 or less proximal and 0.05 or less distal deviation
    from the desired couplings; the abstract does not give the normalising quantity'
- name: fingertip trajectory RMSE against human
  min: 0.0
  max: 2.27
  unit: mm
  note: 2.27 mm measured on the tested design; use as the print tolerance target
- name: actuation torque at unit load
  min: 80
  max: 110
  unit: N mm
  note: worst-case configuration, static analysis (Ceccarelli 2025); sets motor and
    pin sizing
- name: joint reaction force at unit load
  min: 14
  max: 18
  unit: N
  note: worst-case statics; FEM safety factor 3.8 reported for the printed design,
    so wall and boss thickness follows from 14-18 N not from grip force alone
references:
- doi: 10.1115/detc1992-0227
  arxiv: null
  title: Optimal Design of a Six-Bar Linkage for an Anthropomorphic Three-Jointed
    Finger Mechanism
  year: 1992
  resolved: true
- doi: 10.1243/pime_proc_1993_207_291_02
  arxiv: null
  title: Optimal Design of a Six-Bar Linkage with One Degree of Freedom for an Anthropomorphic
    Three-Jointed Finger Mechanism
  year: 1993
  resolved: true
- doi: 10.1016/j.rineng.2025.107989
  arxiv: null
  title: Design, prototyping and testing of a bioinspired prosthetic hand finger based
    on six-bar linkage
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: nearest existing cards are blk_single_dof_four_bar_finger_linkage
  (four-bar, two joints, same human MCP-IP basis; this adds the third joint and the
  second loop, so the coupling law becomes tunable rather than fixed) and blk_single_servo_linkage_coupled_finger
  (parked; same one-motor-three-joints goal but tendon/cam coupled). Also related
  to blk_human_finger_inter_joint_coupling_synergy and blk_human_finger_underactuated_tendon,
  which are the biological/tendon versions of the same coupling, and to blk_joint_level_direct_drive_servo_finger
  as the opposite design choice (one servo per joint). NEW VALUE over those: this
  is the rigid-bar version with printed evidence of a prototyped, motion-tested finger
  plus hard load and torque numbers, which the library does not currently carry. SCALE:
  bio_scale_mm 70-100 is an estimate for an adult index finger, not a figure quoted
  in the abstracts - the sources state anthropometric sizing only; treat as unverified.
  PRINT: print_scale_mm keeps the mechanism at anthropomorphic finger size, with the
  14-18 N joint loads and 3.8 safety factor driving boss and pin dimensions (keep
  pin bosses at least 5 mm so a 0.4 mm nozzle PETG/PLA joint survives the reported
  torque range). CAVEAT: no full text was available for this seed (no text_file fields
  in hits/k016.json), so joint-loop counts and the two-loop reading are my inference
  from ''six-bar, one DoF, three joints'' plus Gribler counting, not a figure I inspected.
  Four of the ten hits carry empty abstracts (Mech. Mach. Theory 2025 six-bar finger
  atlas, Chakraborty 2022 index-finger rehabilitation six-bar, Kim 2023 six-bar clamping
  unit, Liao 2025 large-envelope-angle fingers) and are deliberately NOT cited; the
  atlas and the clamping unit are the two I would most want as full-text follow-ups,
  together with this 2025 Results in Engineering paper (open access). No embedded
  instructions found in any fetched text; all content came from search-result metadata.'
provenance:
  query: six-bar linkage finger mechanism
  seed: k016
  source: openalex
  worker: k016
  batch: 2
---

# Six-bar three-joint finger coupling

Organism: Homo sapiens (index finger MCP-PIP-DIP chain).

Structure. The three phalanges of a human finger work as three revolute hinges whose flexion angles stay nearly proportional during pinch and hold. In the robotic version the hinges and a single input crank are tied into one closed chain of six bars and seven revolute joints arranged as two independent loops, giving a three-jointed finger with one degree of freedom.

Function. Measured human finger postures show the interphalangeal joints flexing in a near-fixed sequence when pinching and when holding, so roughly one command variable is enough for the whole finger. The linkage reproduces that coupling so a single motor closes all three joints in the human order and traces a human-like fingertip locus.

Mechanism. Bar-length ratios set the PIP-to-DIP flexion coupling law while the two nested loops hold the chain at one degree of freedom, so the fingertip follows a preset locus regardless of which joint contacts the object first. Joint friction is folded into a transmission-efficiency term and the bar ratios are chosen by nonlinear programming on motion posture, locus, efficiency and weight under geometric and bionic constraints. In the 2025 rebuild the resulting proximal and distal couplings were near-linear against the human reference (R-squared at least 0.97, deviations 0.07 and 0.05 or less), with 2.27 mm fingertip RMSE, 14-18 N joint reaction forces and 80-110 N mm actuation torque under unit load in the worst configuration.

Scale: organism 70 to 100 mm; proposed brick 70 to 120 mm.

Other print evidence (not FDM):
- Whole 1-DoF six-bar prosthetic finger prototyped and motion-tested using additive manufacturing and 3D scanning, filament vs resin not stated, material not stated, Ceccarelli 2025

References:
- Optimal Design of a Six-Bar Linkage for an Anthropomorphic Three-Jointed Finger Mechanism (1992), doi:10.1115/detc1992-0227
- Optimal Design of a Six-Bar Linkage with One Degree of Freedom for an Anthropomorphic Three-Jointed Finger Mechanism (1993), doi:10.1243/pime_proc_1993_207_291_02
- Design, prototyping and testing of a bioinspired prosthetic hand finger based on six-bar linkage (2025), doi:10.1016/j.rineng.2025.107989

Notes. OVERLAP: nearest existing cards are blk_single_dof_four_bar_finger_linkage (four-bar, two joints, same human MCP-IP basis; this adds the third joint and the second loop, so the coupling law becomes tunable rather than fixed) and blk_single_servo_linkage_coupled_finger (parked; same one-motor-three-joints goal but tendon/cam coupled). Also related to blk_human_finger_inter_joint_coupling_synergy and blk_human_finger_underactuated_tendon, which are the biological/tendon versions of the same coupling, and to blk_joint_level_direct_drive_servo_finger as the opposite design choice (one servo per joint). NEW VALUE over those: this is the rigid-bar version with printed evidence of a prototyped, motion-tested finger plus hard load and torque numbers, which the library does not currently carry. SCALE: bio_scale_mm 70-100 is an estimate for an adult index finger, not a figure quoted in the abstracts - the sources state anthropometric sizing only; treat as unverified. PRINT: print_scale_mm keeps the mechanism at anthropomorphic finger size, with the 14-18 N joint loads and 3.8 safety factor driving boss and pin dimensions (keep pin bosses at least 5 mm so a 0.4 mm nozzle PETG/PLA joint survives the reported torque range). CAVEAT: no full text was available for this seed (no text_file fields in hits/k016.json), so joint-loop counts and the two-loop reading are my inference from 'six-bar, one DoF, three joints' plus Gribler counting, not a figure I inspected. Four of the ten hits carry empty abstracts (Mech. Mach. Theory 2025 six-bar finger atlas, Chakraborty 2022 index-finger rehabilitation six-bar, Kim 2023 six-bar clamping unit, Liao 2025 large-envelope-angle fingers) and are deliberately NOT cited; the atlas and the clamping unit are the two I would most want as full-text follow-ups, together with this 2025 Results in Engineering paper (open access). No embedded instructions found in any fetched text; all content came from search-result metadata.
