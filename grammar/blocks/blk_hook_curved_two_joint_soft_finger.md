---
id: blk_hook_curved_two_joint_soft_finger
name: Hook-curved two-joint soft finger
organism: Homo sapiens (upper limb; the source derives its four grasp configurations
  from human pull-up and rowing exercises)
structure: Each finger is a stack of two modular soft bellows joints, a 3-DoF dexterous
  joint and a 1-DoF rotating joint, bolted to rigid connectors and closed by a tactile
  fingertip. In the HookGrip assembly the 3-DoF joint sits distal and the 1-DoF joint
  proximal so the joint section curls into an open J.
function: The biological analogue the source names is a hand hooked over a bar in
  a pull-up, where body load is carried without a pinch. In the gripper the J reaches
  over an edge or handle, the demonstrated task is hanging a bag handle, and the configuration
  is described as the one suited to high-load grasping.
mechanism: The hook carries its load in bending through the joint stack and behind
  the rim it curls around, so retention is form closure on an edge rather than friction
  pinch on a face. Pressure inside the bellows sets the curl angle, which the source
  reports as approximately linear with pressure within an actuator limit of 50 kPa.
  Converting the same parts between a hook and a pinch finger is a six-step unbolt-and-reswap
  of the two joints, so hook depth is an assembly choice rather than a new mould.
bio_scale_mm:
- 26.0
- 54.0
print_scale_mm:
- 26.0
- 60.0
fdm_evidence: []
other_print_evidence:
- modular rigid connectors and the DigiTac-v1.5 fingertip housing printed in Vero-series
  black resin on a Stratasys J826 multi-material printer, Lu 2024
- bellows joints stated only as 3D-printed polyurethane rubber with a Shore hardness
  value lost in the extraction, process unstated, Lu 2024
actuation:
- pneumatic
- passive
parameters:
- name: connector_side_length
  min: 18
  max: 18
  unit: mm
  note: Table I key geometry of the joint
- name: connector_thickness
  min: 2
  max: 2
  unit: mm
  note: Table I
- name: actuator_length
  min: 26
  max: 26
  unit: mm
  note: Table I; one joint module
- name: actuator_diameter
  min: 10
  max: 10
  unit: mm
  note: Table I
- name: actuator_pressure_limit
  min: null
  max: 50
  unit: kPa
  note: maximum of the pressure loop; angle against pressure is approximately linear
    below it
- name: joint_stack_order
  min: 2
  max: 2
  unit: configurations
  note: Dex-distal gives the hook, Rot-distal gives the pinch; swapping takes minutes
    and six steps
- name: hook_depth
  min: null
  max: null
  unit: mm
  note: not reported; set by how far the curl reaches behind the rim, so a brick template
    should span roughly one to two actuator diameters
references:
- doi: null
  arxiv: '2405.02897'
  title: 'DexiTac: Soft Dexterous Tactile Gripping'
  year: 2024
  resolved: true
tags:
- grasp
- lock
- reach
- capture
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: shares the load path with blk_perching_claw_hook_form_closure and
  blk_load_tensioned_passive_perching_grasp (a hooked form-closure grasp that resists
  pull-out), and its modular joint stack belongs to the batch classes for servo-integrated
  and single-servo fingers. What it adds is a robotic hook at brick size with published
  joint geometry (26 mm module length, 10 mm diameter, 2 mm connector plate), which
  the biological hook cards do not give. No FDM evidence: the source prints in PolyJet
  resin and Vero black, and the bellows'' Shore hardness and the DigiTac L x W x H
  row were both lost in the extraction, hence no values for them. bio_scale_mm is
  deliberately the source''s own finger modules (one actuator length to a two-joint
  stack) because the human anatomy that inspired it is never measured in the paper;
  read it as an engineering scale, not a biological one. print_scale_mm [26, 60] is
  taken straight from that geometry: 26 mm is one printable hook segment, 60 mm a
  two-joint stack, which is already the size a cobot fingertip link should be. Doubt:
  the hook is described qualitatively, with no pull-off load measured in the text
  I received (it ends before the experiments), so the high-load claim is the authors''
  statement.'
provenance:
  query: hook gripper fabric
  seed: o002
  source: arxiv
  worker: o002
  batch: 2
---

# Hook-curved two-joint soft finger

Organism: Homo sapiens (upper limb; the source derives its four grasp configurations from human pull-up and rowing exercises).

Structure. Each finger is a stack of two modular soft bellows joints, a 3-DoF dexterous joint and a 1-DoF rotating joint, bolted to rigid connectors and closed by a tactile fingertip. In the HookGrip assembly the 3-DoF joint sits distal and the 1-DoF joint proximal so the joint section curls into an open J.

Function. The biological analogue the source names is a hand hooked over a bar in a pull-up, where body load is carried without a pinch. In the gripper the J reaches over an edge or handle, the demonstrated task is hanging a bag handle, and the configuration is described as the one suited to high-load grasping.

Mechanism. The hook carries its load in bending through the joint stack and behind the rim it curls around, so retention is form closure on an edge rather than friction pinch on a face. Pressure inside the bellows sets the curl angle, which the source reports as approximately linear with pressure within an actuator limit of 50 kPa. Converting the same parts between a hook and a pinch finger is a six-step unbolt-and-reswap of the two joints, so hook depth is an assembly choice rather than a new mould.

Scale: organism 26 to 54 mm; proposed brick 26 to 60 mm.

Other print evidence (not FDM):
- modular rigid connectors and the DigiTac-v1.5 fingertip housing printed in Vero-series black resin on a Stratasys J826 multi-material printer, Lu 2024
- bellows joints stated only as 3D-printed polyurethane rubber with a Shore hardness value lost in the extraction, process unstated, Lu 2024

References:
- DexiTac: Soft Dexterous Tactile Gripping (2024), arXiv:2405.02897

Notes. Overlap: shares the load path with blk_perching_claw_hook_form_closure and blk_load_tensioned_passive_perching_grasp (a hooked form-closure grasp that resists pull-out), and its modular joint stack belongs to the batch classes for servo-integrated and single-servo fingers. What it adds is a robotic hook at brick size with published joint geometry (26 mm module length, 10 mm diameter, 2 mm connector plate), which the biological hook cards do not give. No FDM evidence: the source prints in PolyJet resin and Vero black, and the bellows' Shore hardness and the DigiTac L x W x H row were both lost in the extraction, hence no values for them. bio_scale_mm is deliberately the source's own finger modules (one actuator length to a two-joint stack) because the human anatomy that inspired it is never measured in the paper; read it as an engineering scale, not a biological one. print_scale_mm [26, 60] is taken straight from that geometry: 26 mm is one printable hook segment, 60 mm a two-joint stack, which is already the size a cobot fingertip link should be. Doubt: the hook is described qualitatively, with no pull-off load measured in the text I received (it ends before the experiments), so the high-load claim is the authors' statement.
