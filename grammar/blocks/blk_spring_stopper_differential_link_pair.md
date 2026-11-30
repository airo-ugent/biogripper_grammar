---
id: blk_spring_stopper_differential_link_pair
name: Spring-stopper differential link pair
organism: none (engineered underactuated linkage; no organism is named in any source
  read for this card)
structure: Two bars hinged at one knuckle and pulled closed by a spring against a
  mechanical stop, so the pair behaves as a single rigid member until something blocks
  it; the SP-Diff build puts a compression spring between its two driving links and
  ends the parallel stroke on double-toggle blocks.
function: Lets one actuator run a straight parallel pinch and, when a fingertip is
  stopped by a taller or irregular object, fold that fingertip inward into an enveloping
  grasp with no sensor or control change.
mechanism: While both fingers swing free the spring holds the pair closed, the pair
  transmits the drive as one member, and the double parallelogram keeps the two pads
  facing each other. When one finger is blocked the drive side keeps turning, differential
  link 1 rotates against differential link 2, the spring stretches past the stopper
  and the outer link is pulled back, rotating the distal phalanx inward around the
  object. Spring stiffness and preload set the contact force at which the switch happens,
  so the same stroke gives precision pinch on a bottle and power wrap on a crumpled
  cloth.
bio_scale_mm:
- 200.0
- 220.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Two-finger hand with a Hoecken straight-line linkage plus this spring-and-stopper
  differential pair, PLA (source says only 'PLA-based 3D printing', process not named),
  Guo & Zhang 2025 (arXiv:2510.13553)
actuation:
- servo
- passive
- other
parameters:
- name: pair_closed_stroke_mm
  min: 0.0
  max: 200.0
  unit: mm
  note: measured parallel-pinching span of the PLA prototype, Guo & Zhang 2025
- name: switch_normal_force_N
  min: 1.0
  max: 20.0
  unit: N
  note: fingertip normal-force range used in the SP-Diff force model; with spring
    preload this is the pinch-to-wrap threshold
- name: torsion_spring_preset_angle_deg
  min: 60.0
  max: 60.0
  unit: deg
  note: SP-Diff preset of spring S2 relative to the base; single stated value
- name: differential_arm_length_mm
  min: null
  max: null
  unit: mm
  note: Guo & Zhang Table II lists 'differential arm lengths' but the values were
    lost in text extraction - read the PDF table
- name: spring_stiffness_N_per_mm
  min: null
  max: null
  unit: N/mm
  note: 'stated design intent: high enough to avoid premature mode switching, low
    enough to open at reliable contact force; value not extracted'
- name: stopper_release_angle_deg
  min: null
  max: null
  unit: deg
  note: rotation past the stopper before the pair opens (SP-Diff double-toggle blocks);
    value not extracted
- name: sheet_thickness_captured_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: thin sheets in the Guo & Zhang trials, the cases pure parallel pinching mostly
    lost to alignment error
- name: envelop_diameter_mm
  min: 60.0
  max: 100.0
  unit: mm
  note: object diameters the enveloping mode held; larger objects were limited by
    the maximum opening span
references:
- doi: 10.1109/robio66223.2025.11377904
  arxiv: '2510.13553'
  title: 'Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive
    Grasping'
  year: 2025
  resolved: true
- doi: 10.1109/case58245.2025.11163785
  arxiv: '2510.16524'
  title: Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and
    Self-Adaptive Grasping
  year: 2025
  resolved: true
- doi: 10.1109/case69030.2026.11704164
  arxiv: null
  title: 'HPA Gripper: An Underactuated Gripper for Parallel Pinching and Adaptive
    Enveloping'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.75
status: verified
restricted: false
notes: 'Target brick dxl_joint (and as a compliance element it competes with return_strip).
  Overlap: blk_differential_two_joint_finger_drive is a different topology (two palm
  motors whose sum drives the proximal joint and whose difference drives the distal
  one, quasi-direct-drive, 8.2 N tip force); this card is one input with a spring-held
  link pair that opens on obstruction, so the two are variants the curator may merge
  under dxl_joint. blk_single_servo_linkage_coupled_finger (parked, batch 1) is the
  same single-input idea but with bars only, no mode-switch element; this card is
  its printed evidence plus the switch threshold. PROVENANCE CAUTION: the two mechanism-carrying
  references are NOT hits of this seed (k012) - I read them in the local batch-02
  cache of the sibling seed k009 (experiments/scout/batch-02/hits/k009.json plus its
  full texts k009/04.txt and k009/08.txt), so the k009 worker will file cards on the
  same papers and this card is a cross-seed duplicate by construction. The HPA gripper
  reference is one of this seed''s hits and is title-only, so only its ''parallel
  pinching plus adaptive enveloping'' framing is used. The PLA print is filed under
  other_print_evidence, not fdm_evidence, because the source names the material but
  never the process, and the no-inference rule applies. Guo & Zhang report the mode-switch
  success rates for thin sheets as ''over _% compared to below _%'' with both numbers
  dropped by the text extraction; recover them from the PDF before promotion. No servo
  or linear-actuator model is named by any source here.'
provenance:
  query: underactuated linkage gripper self-adaptive
  seed: k012
  source: crossref
  worker: k012
  batch: 2
---

# Spring-stopper differential link pair

Organism: none (engineered underactuated linkage; no organism is named in any source read for this card).

Structure. Two bars hinged at one knuckle and pulled closed by a spring against a mechanical stop, so the pair behaves as a single rigid member until something blocks it; the SP-Diff build puts a compression spring between its two driving links and ends the parallel stroke on double-toggle blocks.

Function. Lets one actuator run a straight parallel pinch and, when a fingertip is stopped by a taller or irregular object, fold that fingertip inward into an enveloping grasp with no sensor or control change.

Mechanism. While both fingers swing free the spring holds the pair closed, the pair transmits the drive as one member, and the double parallelogram keeps the two pads facing each other. When one finger is blocked the drive side keeps turning, differential link 1 rotates against differential link 2, the spring stretches past the stopper and the outer link is pulled back, rotating the distal phalanx inward around the object. Spring stiffness and preload set the contact force at which the switch happens, so the same stroke gives precision pinch on a bottle and power wrap on a crumpled cloth.

Scale: organism 200 to 220 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- Two-finger hand with a Hoecken straight-line linkage plus this spring-and-stopper differential pair, PLA (source says only 'PLA-based 3D printing', process not named), Guo & Zhang 2025 (arXiv:2510.13553)

References:
- Hoecken-D Hand: A Novel Robotic Hand for Linear Parallel Pinching and Self-Adaptive Grasping (2025), doi:10.1109/robio66223.2025.11377904
- Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and Self-Adaptive Grasping (2025), doi:10.1109/case58245.2025.11163785
- HPA Gripper: An Underactuated Gripper for Parallel Pinching and Adaptive Enveloping (2026), doi:10.1109/case69030.2026.11704164

Notes. Target brick dxl_joint (and as a compliance element it competes with return_strip). Overlap: blk_differential_two_joint_finger_drive is a different topology (two palm motors whose sum drives the proximal joint and whose difference drives the distal one, quasi-direct-drive, 8.2 N tip force); this card is one input with a spring-held link pair that opens on obstruction, so the two are variants the curator may merge under dxl_joint. blk_single_servo_linkage_coupled_finger (parked, batch 1) is the same single-input idea but with bars only, no mode-switch element; this card is its printed evidence plus the switch threshold. PROVENANCE CAUTION: the two mechanism-carrying references are NOT hits of this seed (k012) - I read them in the local batch-02 cache of the sibling seed k009 (experiments/scout/batch-02/hits/k009.json plus its full texts k009/04.txt and k009/08.txt), so the k009 worker will file cards on the same papers and this card is a cross-seed duplicate by construction. The HPA gripper reference is one of this seed's hits and is title-only, so only its 'parallel pinching plus adaptive enveloping' framing is used. The PLA print is filed under other_print_evidence, not fdm_evidence, because the source names the material but never the process, and the no-inference rule applies. Guo & Zhang report the mode-switch success rates for thin sheets as 'over _% compared to below _%' with both numbers dropped by the text extraction; recover them from the PDF before promotion. No servo or linear-actuator model is named by any source here.
