---
id: blk_hummingbird_jaw_thin_sheet_snap_clamp
name: Hummingbird-jaw thin-sheet snap clamp
organism: Trochilidae (hummingbirds), jaw (bill) closure
structure: Each jaw of the robotic version is a thin elastic sheet whose two ends
  are clamped to a hinged frame, so the sheet sits buckled in one of two curved shapes.
function: The hummingbird closes its jaw very fast; the gripper copies this to close
  on an object in milliseconds and then hold it without continuous force.
mechanism: A linkage rotates the clamped ends of each sheet until the buckled sheet
  passes its unstable middle shape and snaps into the opposite curvature, wrapping
  the object. The motion has a slow delay phase followed by the snap. Pulling the
  actuating rod snaps it back and the jaws return to the open state.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: sheet_length_mm
  min: null
  max: null
  unit: mm
  note: optimised by geometric analysis in Cai 2022; values not in the abstract
- name: sheet_thickness_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: my proposal for a printed PETG or TPU ribbon; the source uses thin PVC sheet
- name: end_clamp_angle_deg
  min: null
  max: null
  unit: deg
  note: angle of the two clamped ends set by the hinge; drives the snap
- name: hinge_rotation_to_snap_deg
  min: null
  max: null
  unit: deg
  note: delay phase before the snap; measured in the source, not given in the abstract
- name: pull_force_to_trigger_n
  min: null
  max: null
  unit: N
  note: the abstract reports a low pull force during the snap phase
- name: jaw_count
  min: 2
  max: 2
  unit: count
  note: two bionic jaws
references:
- doi: 10.1088/1748-3190/acaa7d
  arxiv: null
  title: Mechanically controlled robotic gripper with bistability for fast and adaptive
    grasping
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.5
status: parked
restricted: false
notes: 'Written by Opus for escalated seed j023 (the Qwen worker failed the schema
  twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts;
  full texts 01, 02 and 05). No embedded instructions found in the hits or texts.
  Closest hit to the brief''s missing printed snap ribbon: a buckled sheet clamped
  at both ends, snapped by rotating its ends, released by a pull. The sheets are PVC,
  not printed, so no print evidence; a PETG or TPU 95A ribbon 0.4 to 1.0 mm thick
  is my proposal and needs a coupon with a measured snap force. Overlaps tip_bistable
  (flytrap leaf, snap_n parameter) and the Xiong 2023 ribbon-snap cards (blk_prestressed_ribbon_snap_pinch_cloth_cusp);
  it adds the end-rotation trigger and the pull-rod release, which a tendon could
  drive. bio_scale_mm is my estimate of a hummingbird bill length; the abstract gives
  no bird measurement. print_scale_mm is a jaw for a cobot finger. Abstract only:
  check the hummingbird claim and the sheet dimensions in the full text before promotion.'
provenance:
  query: bistable gripper 3D printed snap-through
  seed: j023
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 3
---

# Hummingbird-jaw thin-sheet snap clamp

Organism: Trochilidae (hummingbirds), jaw (bill) closure.

Structure. Each jaw of the robotic version is a thin elastic sheet whose two ends are clamped to a hinged frame, so the sheet sits buckled in one of two curved shapes.

Function. The hummingbird closes its jaw very fast; the gripper copies this to close on an object in milliseconds and then hold it without continuous force.

Mechanism. A linkage rotates the clamped ends of each sheet until the buckled sheet passes its unstable middle shape and snaps into the opposite curvature, wrapping the object. The motion has a slow delay phase followed by the snap. Pulling the actuating rod snaps it back and the jaws return to the open state.

Scale: organism 10 to 40 mm; proposed brick 40 to 120 mm.

References:
- Mechanically controlled robotic gripper with bistability for fast and adaptive grasping (2022), doi:10.1088/1748-3190/acaa7d

Notes. Written by Opus for escalated seed j023 (the Qwen worker failed the schema twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts; full texts 01, 02 and 05). No embedded instructions found in the hits or texts. Closest hit to the brief's missing printed snap ribbon: a buckled sheet clamped at both ends, snapped by rotating its ends, released by a pull. The sheets are PVC, not printed, so no print evidence; a PETG or TPU 95A ribbon 0.4 to 1.0 mm thick is my proposal and needs a coupon with a measured snap force. Overlaps tip_bistable (flytrap leaf, snap_n parameter) and the Xiong 2023 ribbon-snap cards (blk_prestressed_ribbon_snap_pinch_cloth_cusp); it adds the end-rotation trigger and the pull-rod release, which a tendon could drive. bio_scale_mm is my estimate of a hummingbird bill length; the abstract gives no bird measurement. print_scale_mm is a jaw for a cobot finger. Abstract only: check the hummingbird claim and the sheet dimensions in the full text before promotion.
