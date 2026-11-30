---
id: blk_bending_plane_rolling_joint_with_geared
name: Bending-plane rolling joint with geared lock
organism: Serpentes - the source's own frame is snake locomotion (lateral undulation,
  sidewinding, rolling, twisting), but it reports a cable-driven limbless robot, not
  an animal
structure: Rolling joints set between the segments of a cable-driven limbless body,
  where each joint lets the bending plane of everything downstream swing around the
  body axis. Each joint carries a gear train that can be engaged to freeze that rotation,
  and the body's compliance is passive, programmed by cable pre-tension rather than
  by active control.
function: Reorienting the bending plane at a few joints lets one chain switch gait
  and switch plane without an extra actuator at every segment, and the geared lock
  holds the chosen configuration with no continuous power. The source reports lateral
  undulation, sidewinding, rolling and twisting from a single platform, reliable gait
  generation, traversal of obstacle-rich environments, and smooth transitions between
  modes.
mechanism: Rolling contact transmits bend across the joint while still allowing the
  two link cross-sections to rotate relative to each other about the long axis, which
  is what swings the bending plane around without adding a degree of freedom to the
  cable set. Engaging the gears freezes that relative rotation and returns the chain
  to a planar one, so the lock is a geometric engagement rather than a powered brake.
  The compliance that makes the contact-rich locomotion robust stays passive throughout,
  so the system needs neither terrain knowledge nor high-bandwidth feedback.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: bending_plane_reorientation_deg
  min: 0
  max: 180
  unit: deg
  note: Proposed span. The source states that rolling joints reorient bending planes
    along the body but gives no angle; 180 deg is what a full plane flip needs.
- name: locomotion_modes
  min: 4
  max: 4
  unit: null
  note: 'Source-reported: lateral undulation, sidewinding, rolling and twisting from
    one reconfigurable body.'
- name: lock_engagement
  min: null
  max: null
  unit: null
  note: Geared locking maintains configuration without continuous power - the power-off
    pose hold a wrist brick needs, achieved by tooth engagement instead of a brake
    or jamming.
- name: body_compliance
  min: null
  max: null
  unit: null
  note: 'Programmable passive compliance: the source credits robust contact-rich locomotion
    to this rather than to sensing or feedback bandwidth.'
- name: segment_length_mm
  min: 25
  max: 60
  unit: mm
  note: Proposed by me for one printed rolling-joint plus gear module; the source
    reports no dimensions.
- name: printed_gear_module_mm
  min: 0.4
  max: 0.8
  unit: mm
  note: 'Proposed, not source-reported: the coarse end suits a PETG lock ring that
    a gripper wrist could carry without tooth stripping.'
- name: cable_actuation
  min: null
  max: null
  unit: null
  note: Distributed cable actuation generates travelling body waves; one cable set
    therefore drives bending while the rolling joint sets the plane, which is the
    DoF economy worth stealing.
references:
- doi: null
  arxiv: '2607.19714'
  title: 'Morphing MILR: Design and control of a cable-driven limbless robot with
    rolling joints for maneuvering in complex environments'
  year: 2026
  resolved: true
tags:
- lock
- reach
- stiffen
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the geared power-off lock sits with blk_lockable_differential_pose_hold,
  blk_spring_centred_wrist_with_unidirectional and the `ratchet` / `intervertebral`
  lock bricks; the bending-plane switch is new to the library and is the part I would
  card for a wrist - a single rolling joint that picks which way the finger or brush
  bends, then locks, so a 1-DoF wrist gets planar steering in two axes without a second
  motor. Only the abstract was available (no text_file), so the card carries no geometry,
  no material, no fabrication and no performance numbers; both evidence lists are
  empty for that reason and confidence is low as a result. The source''s motivation
  is search-and-rescue and inspection in confined and cluttered space, which is the
  same constraint as `reach into narrow spaces` in this batch. The arXiv id is dated
  2026 and no DOI appears in the hit record, so the id is copied verbatim. bio_scale_mm
  [20, 60] is not an organism measurement: the robot is described only as slender
  and snake-like, so the band is my proposal for the joint module and print_scale_mm
  [25, 90] is the same module sized so a wrist stack of two or three fits a cobot
  gripper. Risk to flag: a printed gear that must engage while a rolling contact is
  still carrying the bending load is the least evidence-backed part of this card;
  the lock idea is sound, its tooth geometry here is mine.'
provenance:
  query: rolling contact joint
  seed: t003
  source: arxiv
  worker: t003
  batch: 2
---

# Bending-plane rolling joint with geared lock

Organism: Serpentes - the source's own frame is snake locomotion (lateral undulation, sidewinding, rolling, twisting), but it reports a cable-driven limbless robot, not an animal.

Structure. Rolling joints set between the segments of a cable-driven limbless body, where each joint lets the bending plane of everything downstream swing around the body axis. Each joint carries a gear train that can be engaged to freeze that rotation, and the body's compliance is passive, programmed by cable pre-tension rather than by active control.

Function. Reorienting the bending plane at a few joints lets one chain switch gait and switch plane without an extra actuator at every segment, and the geared lock holds the chosen configuration with no continuous power. The source reports lateral undulation, sidewinding, rolling and twisting from a single platform, reliable gait generation, traversal of obstacle-rich environments, and smooth transitions between modes.

Mechanism. Rolling contact transmits bend across the joint while still allowing the two link cross-sections to rotate relative to each other about the long axis, which is what swings the bending plane around without adding a degree of freedom to the cable set. Engaging the gears freezes that relative rotation and returns the chain to a planar one, so the lock is a geometric engagement rather than a powered brake. The compliance that makes the contact-rich locomotion robust stays passive throughout, so the system needs neither terrain knowledge nor high-bandwidth feedback.

Scale: organism 20 to 60 mm; proposed brick 25 to 90 mm.

References:
- Morphing MILR: Design and control of a cable-driven limbless robot with rolling joints for maneuvering in complex environments (2026), arXiv:2607.19714

Notes. OVERLAP: the geared power-off lock sits with blk_lockable_differential_pose_hold, blk_spring_centred_wrist_with_unidirectional and the `ratchet` / `intervertebral` lock bricks; the bending-plane switch is new to the library and is the part I would card for a wrist - a single rolling joint that picks which way the finger or brush bends, then locks, so a 1-DoF wrist gets planar steering in two axes without a second motor. Only the abstract was available (no text_file), so the card carries no geometry, no material, no fabrication and no performance numbers; both evidence lists are empty for that reason and confidence is low as a result. The source's motivation is search-and-rescue and inspection in confined and cluttered space, which is the same constraint as `reach into narrow spaces` in this batch. The arXiv id is dated 2026 and no DOI appears in the hit record, so the id is copied verbatim. bio_scale_mm [20, 60] is not an organism measurement: the robot is described only as slender and snake-like, so the band is my proposal for the joint module and print_scale_mm [25, 90] is the same module sized so a wrist stack of two or three fits a cobot gripper. Risk to flag: a printed gear that must engage while a rolling contact is still carrying the bending load is the least evidence-backed part of this card; the lock idea is sound, its tooth geometry here is mine.
