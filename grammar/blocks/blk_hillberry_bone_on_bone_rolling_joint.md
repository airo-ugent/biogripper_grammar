---
id: blk_hillberry_bone_on_bone_rolling_joint
name: Hillberry bone-on-bone rolling joint
organism: None named by the sources - a bone-on-bone rolling pair (Hillberry joint)
  at the seam of inflatable links; the robot, not an animal, is the reference
structure: 'Adjacent links of an articulated soft robot joined at a Hillberry rolling-contact
  pair: two mating curved end caps that roll over one another instead of relying on
  a bend in the wall between them. Each link is a double-layered bladder of tarpaulin
  sheet bonded to polyurethane sheet, airtight and free to change shape.'
function: 'The joint lets neighbouring links fold through a very wide arc while the
  pressure vessel stays continuous: the source reports plus or minus 150 degrees,
  the largest range of motion among the conventional inflatable joints it compares.
  Arms built from the links moved a 500 g payload with 3 DoF and lifted 3.4 kg and
  5 kg with 2-DoF and 1-DoF arms, and a single 3-DoF leg on a dolly showed the joint
  working in a load-bearing limb.'
mechanism: 'Deformation is concentrated in the rolling caps, so actuator work goes
  into moving the payload rather than into stretching the shell, and the joint''s
  friction and wear are set entirely by the two cap profiles. Because the contact
  line migrates as the caps roll, the joint can approach a flat fold without the shell
  pinching at a hinge line, which is what limits conventional inflatable joints. The
  transferable part for us is the cap geometry alone: the wide arc and the near-zero
  pinch come from the rolling pair, not from the air, so a rigid PETG version of the
  same two caps keeps the kinematics and the pneumatic body can be dropped.'
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: joint_rom_deg
  min: -150
  max: 150
  unit: deg
  note: Source-reported for the Hillberry rolling-contact joint and stated to be the
    largest among conventional inflatable joints.
- name: payload_mass_g
  min: 500
  max: 5000
  unit: g
  note: 'Source-reported: 500 g with a 3-DoF arm, 3.4 kg with a 2-DoF arm, 5 kg with
    a 1-DoF arm. Payload rises as DoF fall, i.e. each extra rolling joint costs load
    capacity.'
- name: arm_dof
  min: 1
  max: 3
  unit: null
  note: One joint per link, chained to 1, 2 or 3 DoF in the demonstrations.
- name: shell_layer_count
  min: 2
  max: 2
  unit: null
  note: Tarpaulin sheet plus polyurethane sheet; the pair is what makes the skin both
    airtight and shape-flexible, so a printed analogue needs the same two roles split
    - a stiff load layer and a sealing layer.
- name: cap_radius_over_link_diameter
  min: 0.35
  max: 0.6
  unit: ratio
  note: 'Proposed by me, not source-reported: large enough that the caps roll before
    their rim digs into the mating face. The abstract gives no linear dimension.'
- name: load_path_at_joint
  min: 5
  max: 5
  unit: kg
  note: 'The 1-DoF figure is the stress case for a printed cap pair: 49 N at the tip
    must cross one rolling contact without the contact line walking off the face.'
references:
- doi: 10.1109/iros58592.2024.10802836
  arxiv: '2512.20322'
  title: Pneumatic bladder links with wide range of motion joints for articulated
    inflatable robots
  year: 2025
  resolved: true
tags:
- conform
- reach
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the migrating-contact-line rolling pair is the same family as blk_rolling_contact_flexure_knee_hinge
  (promoted) and blk_cable_tensioned_rolling_contact_joint, so this card earns its
  place only through two things they lack: a hard range-of-motion number (plus or
  minus 150 deg) to design a wrist against, and the payload-versus-DoF series that
  says what one rolling joint is worth in load. For a gripper it is closest to blk_decoupled_parallel_ball_pivot_wrist
  and the `wrist` / `wrist_cross_flexure` slots - the value is an aim-a-brush wrist
  that folds far past 90 deg without a pinch point. NO PRINT EVIDENCE: the links are
  made by bonding sheet stock, which is a fabrication but not a print, so both evidence
  lists are empty by the never-infer-the-process rule; the DOI and arXiv id are both
  given in our hit record and are copied verbatim, though note the DOI venue (IROS
  2024) predates the arXiv listing year 2025. ACTUATION: the source drives the links
  pneumatically, which is outside our palette; ''tendon'' and ''passive'' are listed
  because the joint geometry itself is agnostic to how the two caps are pulled together,
  and a printed PETG cap pair with a tendon bridle is the version I would build. SCALE:
  bio_scale_mm [40, 120] is not an organism measurement - the abstract reports only
  angles and masses - so it is my proposed module band, mirrored into print_scale_mm;
  I deliberately did not scale it down because the 3.4-5 kg payloads imply the contact
  patch must stay generous. Confidence 0.55: a printed bone-on-bone pair is easy geometry,
  but here the wide-ROM advantage is demonstrated only in a soft shell, and a rigid
  printed version inherits the friction and wear problem the sheet body avoided.'
provenance:
  query: rolling contact joint
  seed: t003
  source: arxiv
  worker: t003
  batch: 2
---

# Hillberry bone-on-bone rolling joint

Organism: None named by the sources - a bone-on-bone rolling pair (Hillberry joint) at the seam of inflatable links; the robot, not an animal, is the reference.

Structure. Adjacent links of an articulated soft robot joined at a Hillberry rolling-contact pair: two mating curved end caps that roll over one another instead of relying on a bend in the wall between them. Each link is a double-layered bladder of tarpaulin sheet bonded to polyurethane sheet, airtight and free to change shape.

Function. The joint lets neighbouring links fold through a very wide arc while the pressure vessel stays continuous: the source reports plus or minus 150 degrees, the largest range of motion among the conventional inflatable joints it compares. Arms built from the links moved a 500 g payload with 3 DoF and lifted 3.4 kg and 5 kg with 2-DoF and 1-DoF arms, and a single 3-DoF leg on a dolly showed the joint working in a load-bearing limb.

Mechanism. Deformation is concentrated in the rolling caps, so actuator work goes into moving the payload rather than into stretching the shell, and the joint's friction and wear are set entirely by the two cap profiles. Because the contact line migrates as the caps roll, the joint can approach a flat fold without the shell pinching at a hinge line, which is what limits conventional inflatable joints. The transferable part for us is the cap geometry alone: the wide arc and the near-zero pinch come from the rolling pair, not from the air, so a rigid PETG version of the same two caps keeps the kinematics and the pneumatic body can be dropped.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

References:
- Pneumatic bladder links with wide range of motion joints for articulated inflatable robots (2025), doi:10.1109/iros58592.2024.10802836

Notes. OVERLAP: the migrating-contact-line rolling pair is the same family as blk_rolling_contact_flexure_knee_hinge (promoted) and blk_cable_tensioned_rolling_contact_joint, so this card earns its place only through two things they lack: a hard range-of-motion number (plus or minus 150 deg) to design a wrist against, and the payload-versus-DoF series that says what one rolling joint is worth in load. For a gripper it is closest to blk_decoupled_parallel_ball_pivot_wrist and the `wrist` / `wrist_cross_flexure` slots - the value is an aim-a-brush wrist that folds far past 90 deg without a pinch point. NO PRINT EVIDENCE: the links are made by bonding sheet stock, which is a fabrication but not a print, so both evidence lists are empty by the never-infer-the-process rule; the DOI and arXiv id are both given in our hit record and are copied verbatim, though note the DOI venue (IROS 2024) predates the arXiv listing year 2025. ACTUATION: the source drives the links pneumatically, which is outside our palette; 'tendon' and 'passive' are listed because the joint geometry itself is agnostic to how the two caps are pulled together, and a printed PETG cap pair with a tendon bridle is the version I would build. SCALE: bio_scale_mm [40, 120] is not an organism measurement - the abstract reports only angles and masses - so it is my proposed module band, mirrored into print_scale_mm; I deliberately did not scale it down because the 3.4-5 kg payloads imply the contact patch must stay generous. Confidence 0.55: a printed bone-on-bone pair is easy geometry, but here the wide-ROM advantage is demonstrated only in a soft shell, and a rigid printed version inherits the friction and wear problem the sheet body avoided.
