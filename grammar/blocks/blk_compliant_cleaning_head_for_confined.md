---
id: blk_compliant_cleaning_head_for_confined
name: Compliant cleaning head for confined bowls
organism: None reported (toilet-cleaning mobile manipulator end-effector; the source
  gives a robot, not an organism)
structure: A highly compliant, multipurpose wiping end-effector carried by a mobile
  manipulator and sized to enter a toilet bowl and present a wiping face to its inner
  curved walls. The accessible text is the abstract, so no internal geometry, layer
  or material is named.
function: It lets the robot wipe the inside of a confined, curved ceramic bowl and
  also move garbage and liquid, in a task where accurate positioning is hard. Compliance
  stands in for accuracy, keeping contact over a changing curvature and into the junction
  between wall and base.
mechanism: The head deflects passively against the surface, so commanded arm motion
  still yields contact as the local normal direction swings through the corner; the
  same constant-normal-force requirement is solved numerically by posture planning
  in Sakata 2023 rather than by hardware. The reported design is compliant and multipurpose
  rather than rigid, so the contact patch adapts to the bowl geometry without an active
  wrist. The abstract gives no stiffness, hinge, or layering detail, and no measured
  force.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: compliant layer thickness
  min: null
  max: null
  unit: mm
  note: governs deflection at a given wipe force; not reported in the abstract, needs
    full text
- name: wiping face diameter
  min: null
  max: null
  unit: mm
  note: must stay inside the bowl opening while covering the corner; no value in the
    abstract
- name: normal contact force
  min: null
  max: null
  unit: N
  note: constant-force wiping is the stated goal (also Sakata 2023); neither source
    gives the value
- name: unloaded stand-off from mount face
  min: null
  max: null
  unit: mm
  note: sets how deep the head reaches into a junction; not reported
references:
- doi: 10.1080/01691864.2019.1698461
  arxiv: null
  title: Adaptive motion generation using imitation learning and highly compliant
    end effector for autonomous cleaning
  year: 2019
  resolved: true
- doi: 10.20965/jrm.2023.p0030
  arxiv: null
  title: Coverage Motion Planning Based on 3D Model's Curved Shape for Home Cleaning
    Robot
  year: 2023
  resolved: true
tags:
- conform
- wipe
- clean
- reach
confidence: 0.25
status: verified
restricted: false
notes: 'Nearest existing cards: blk_sponge_tool_sheath_on_tapered_probe (cleaning
  media carried on a slender probe) and blk_corner_fillet_compliant_flexure_hinge
  (passive conformity, engineered). Overlaps both in function; what it adds is a task-level
  reference for a compliant wiping head that must enter a confined curved volume,
  which is our inside-corner and concave-bowl target, and evidence that passivity
  alone was enough to complete it. It adds no geometry, no print and no parameter,
  so the curator should treat it as a pointer for a full-text follow-up (Tandfonline
  OA not fetched; no oa_url in the hit). bio_scale_mm is [0,0] because there is no
  organism and the source reports no dimension. print_scale_mm 40-90 mm is my own
  proposal for a TPU wiping fingertip pad: big enough for a folded microfibre patch,
  small enough to enter an inside corner on a cobot gripper. ''host_jaw'' is my carriage
  assumption; the paper drives the head with a mobile-manipulator arm and the compliance
  itself is passive. Reference 2 was read in full-text form (publisher page with abstract
  and bibliography) and is cited only for the constant-force-on-curvature problem
  statement, not for a mechanism.'
provenance:
  query: corner cleaning robot end effector
  seed: c008
  source: s2
  worker: c008
  batch: 2
---

# Compliant cleaning head for confined bowls

Organism: None reported (toilet-cleaning mobile manipulator end-effector; the source gives a robot, not an organism).

Structure. A highly compliant, multipurpose wiping end-effector carried by a mobile manipulator and sized to enter a toilet bowl and present a wiping face to its inner curved walls. The accessible text is the abstract, so no internal geometry, layer or material is named.

Function. It lets the robot wipe the inside of a confined, curved ceramic bowl and also move garbage and liquid, in a task where accurate positioning is hard. Compliance stands in for accuracy, keeping contact over a changing curvature and into the junction between wall and base.

Mechanism. The head deflects passively against the surface, so commanded arm motion still yields contact as the local normal direction swings through the corner; the same constant-normal-force requirement is solved numerically by posture planning in Sakata 2023 rather than by hardware. The reported design is compliant and multipurpose rather than rigid, so the contact patch adapts to the bowl geometry without an active wrist. The abstract gives no stiffness, hinge, or layering detail, and no measured force.

Scale: organism 0 to 0 mm; proposed brick 40 to 90 mm.

References:
- Adaptive motion generation using imitation learning and highly compliant end effector for autonomous cleaning (2019), doi:10.1080/01691864.2019.1698461
- Coverage Motion Planning Based on 3D Model's Curved Shape for Home Cleaning Robot (2023), doi:10.20965/jrm.2023.p0030

Notes. Nearest existing cards: blk_sponge_tool_sheath_on_tapered_probe (cleaning media carried on a slender probe) and blk_corner_fillet_compliant_flexure_hinge (passive conformity, engineered). Overlaps both in function; what it adds is a task-level reference for a compliant wiping head that must enter a confined curved volume, which is our inside-corner and concave-bowl target, and evidence that passivity alone was enough to complete it. It adds no geometry, no print and no parameter, so the curator should treat it as a pointer for a full-text follow-up (Tandfonline OA not fetched; no oa_url in the hit). bio_scale_mm is [0,0] because there is no organism and the source reports no dimension. print_scale_mm 40-90 mm is my own proposal for a TPU wiping fingertip pad: big enough for a folded microfibre patch, small enough to enter an inside corner on a cobot gripper. 'host_jaw' is my carriage assumption; the paper drives the head with a mobile-manipulator arm and the compliance itself is passive. Reference 2 was read in full-text form (publisher page with abstract and bibliography) and is cited only for the constant-force-on-curvature problem statement, not for a mechanism.
