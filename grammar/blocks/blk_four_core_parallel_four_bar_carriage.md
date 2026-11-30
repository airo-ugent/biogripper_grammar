---
id: blk_four_core_parallel_four_bar_carriage
name: Four-CORE parallel four-bar carriage
organism: None surveyed (engineered compliant linear-motion mechanism; the normal-approach
  behaviour it produces is the one the library already carded biologically for straight-line
  pinch)
structure: A parallel four-bar loop in which all four rigid pivots are replaced by
  compliant rolling-contact (CORE) pivots, so the moving platform translates on a
  straight path with no assembled bearing anywhere in the loop. Huo derives the configuration,
  models the parametric design condition on the four pivot geometries that makes the
  motion rectilinear, and designs the detailed topological structures from that condition;
  the conference version also gives five extended pivot arrangements for bearing heavy
  load.
function: It delivers high-accuracy linear motion that still carries a large working
  load, at infinite resolution and low cost because it is one compliant piece. For
  a gripper that means a fingertip or pad carriage that presses straight into a curved
  or concave surface instead of sweeping the arc a hinge traces, and keeps its orientation
  while the pressing force builds - the constant-normal case in wiping and the under-thin-object
  case in scooping.
mechanism: The parallelogram constrains the platform to translation while the four
  CORE pivots supply both the rotation and the restoring force, each carrying lateral
  load through rolling contact rather than a bending throat. Huo shows that designing
  the four contacting surfaces as a matched set is what raises the motion accuracy,
  and that a parametric condition on the pivot geometry is what makes the path rectilinear;
  motion simulations, and in the journal version experiment tests, verify the accuracy
  of the resulting topologies.
bio_scale_mm:
- 60.0
- 140.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: core_pivots_per_loop
  min: 4
  max: 4
  unit: count
  note: 'the defining move of the design: four rigid pivots replaced by four CORE
    pivots'
- name: pivot_load_arrangements
  min: 1
  max: 5
  unit: count
  note: five extended CORE arrangements for bearing heavy load are presented
- name: platform_span
  min: 40.0
  max: 120.0
  unit: mm
  note: proposed carriage footprint for a cobot fingertip; the abstracts give no link
    lengths
- name: linear_stroke
  min: null
  max: null
  unit: mm
  note: not stated; the rectilinear condition limits usable stroke to the near-flat
    part of the coupler path
- name: straightness_error
  min: null
  max: null
  unit: µm
  note: claimed only as high-precision linear motion; no figure in either abstract
- name: pivot_geometry_mismatch
  min: 0.05
  max: 0.3
  unit: mm
  note: 'proposed template constraint: four matched printed pivots must agree within
    roughly the FDM tolerance, and mismatch is what turns translation into parasitic
    rotation'
- name: link_band_thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed for PETG or TPU; the loop links are load paths first and flexures
    second in this design
- name: working_load_capacity
  min: null
  max: null
  unit: N
  note: the design goal is heavy load versus ordinary compliant linear mechanisms;
    never quantified in the abstract
references:
- doi: 10.1115/detc2021-69887
  arxiv: null
  title: A Family of Novel Compliant Linear-Motion Mechanisms Based on Compliant Rolling-Contact
    Element Pivot
  year: 2021
  resolved: true
- doi: 10.1115/1.4053377
  arxiv: null
  title: A Family of Novel Compliant Linear-Motion Mechanisms Based on Compliant Rolling-Contact
    Element Pivot
  year: 2022
  resolved: true
- doi: 10.1115/detc2005-84073
  arxiv: null
  title: Compliant Rolling-Contact Element Mechanisms
  year: 2005
  resolved: true
tags:
- grasp
- wipe
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: same job as blk_peaucellier_straight_line_pinch_joint and brick rolling_contact
  - orientation-preserving straight travel for a fingertip - and the same job as the
  parallelogram and Hoeckens cards in raw/f03.json, which reached those behaviours
  with pin joints and steel shafts. Its difference is that the pivots here are the
  rolling CORE joint of card 1, so the whole carriage can print as one monolithic
  piece with no pin, bore or clearance, and the load goes through rolling contact
  rather than bending throats. Also overlaps blk_single_dof_four_bar_finger_linkage
  and blk_four_bar_knuckle_with_tendon_phalanges as a four-bar, and brick flexure
  as a hinge choice. The 2021 and 2022 references are the same work at conference
  and journal length - the journal one adds the pure-roll precondition and the experiment
  tests, the conference one adds nothing I could not read in the journal abstract;
  both are kept because I saw both abstracts in tool results, which the rules allow.
  Evidence lists empty: no fabrication process is stated for any Huo prototype. bio_scale_mm
  [60,140] and print_scale_mm [60,150] are both proposed carriage envelopes sized
  to a palm-width parallel four-bar under a fingertip pad, since there is no organism;
  a template must keep the four pivots geometrically matched. Confidence sits at 0.5
  because the mechanism prints but the printed straightness will be far worse than
  the simulated rectilinear path: a matched-set error of a few tenths of a millimetre
  at this scale shows up as tip drift in the pressing direction. No embedded instruction
  found in any tool result.'
provenance:
  query: compliant rolling contact element flexure bands
  seed: t014
  source: crossref
  worker: t014
  batch: 2
---

# Four-CORE parallel four-bar carriage

Organism: None surveyed (engineered compliant linear-motion mechanism; the normal-approach behaviour it produces is the one the library already carded biologically for straight-line pinch).

Structure. A parallel four-bar loop in which all four rigid pivots are replaced by compliant rolling-contact (CORE) pivots, so the moving platform translates on a straight path with no assembled bearing anywhere in the loop. Huo derives the configuration, models the parametric design condition on the four pivot geometries that makes the motion rectilinear, and designs the detailed topological structures from that condition; the conference version also gives five extended pivot arrangements for bearing heavy load.

Function. It delivers high-accuracy linear motion that still carries a large working load, at infinite resolution and low cost because it is one compliant piece. For a gripper that means a fingertip or pad carriage that presses straight into a curved or concave surface instead of sweeping the arc a hinge traces, and keeps its orientation while the pressing force builds - the constant-normal case in wiping and the under-thin-object case in scooping.

Mechanism. The parallelogram constrains the platform to translation while the four CORE pivots supply both the rotation and the restoring force, each carrying lateral load through rolling contact rather than a bending throat. Huo shows that designing the four contacting surfaces as a matched set is what raises the motion accuracy, and that a parametric condition on the pivot geometry is what makes the path rectilinear; motion simulations, and in the journal version experiment tests, verify the accuracy of the resulting topologies.

Scale: organism 60 to 140 mm; proposed brick 60 to 150 mm.

References:
- A Family of Novel Compliant Linear-Motion Mechanisms Based on Compliant Rolling-Contact Element Pivot (2021), doi:10.1115/detc2021-69887
- A Family of Novel Compliant Linear-Motion Mechanisms Based on Compliant Rolling-Contact Element Pivot (2022), doi:10.1115/1.4053377
- Compliant Rolling-Contact Element Mechanisms (2005), doi:10.1115/detc2005-84073

Notes. Overlap: same job as blk_peaucellier_straight_line_pinch_joint and brick rolling_contact - orientation-preserving straight travel for a fingertip - and the same job as the parallelogram and Hoeckens cards in raw/f03.json, which reached those behaviours with pin joints and steel shafts. Its difference is that the pivots here are the rolling CORE joint of card 1, so the whole carriage can print as one monolithic piece with no pin, bore or clearance, and the load goes through rolling contact rather than bending throats. Also overlaps blk_single_dof_four_bar_finger_linkage and blk_four_bar_knuckle_with_tendon_phalanges as a four-bar, and brick flexure as a hinge choice. The 2021 and 2022 references are the same work at conference and journal length - the journal one adds the pure-roll precondition and the experiment tests, the conference one adds nothing I could not read in the journal abstract; both are kept because I saw both abstracts in tool results, which the rules allow. Evidence lists empty: no fabrication process is stated for any Huo prototype. bio_scale_mm [60,140] and print_scale_mm [60,150] are both proposed carriage envelopes sized to a palm-width parallel four-bar under a fingertip pad, since there is no organism; a template must keep the four pivots geometrically matched. Confidence sits at 0.5 because the mechanism prints but the printed straightness will be far worse than the simulated rectilinear path: a matched-set error of a few tenths of a millimetre at this scale shows up as tip drift in the pressing direction. No embedded instruction found in any tool result.
