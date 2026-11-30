---
id: blk_rigid_pla_body_with_tpu_flexure_joints
name: Rigid-PLA body with TPU flexure joints
organism: None named by the source - engineered dual-material compliant micromanipulator
  (no organism in the abstract)
structure: 'One printed body carries both stiffness regimes: PLA forms the rigid three-branch
  transmission, and TPU forms the compliant flexure joints that connect the moving
  members. A needle-shaped end effector rides on the platform those branches move.'
function: The mechanism positions a needle tip inside a limited planar X-Y task space
  for micro-scale work. Replacing assembled hinges with printed TPU joints removes
  play, at the cost of nonlinear coupling and hysteresis that the authors then compensate
  in software.
mechanism: Three piezoelectric branches in a parallel layout drive the rigid PLA links,
  and motion reaches the platform only through the TPU flexures, which bend elastically
  and return. Joint stiffness is set by the printed TPU section while the PLA links
  stay effectively rigid, so the geometry of the material boundary, not a bearing,
  fixes the centre of rotation.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- 'Dual-material 3D-printed compliant micromanipulator: PLA rigid transmission structure
  with TPU compliant flexure joints and a needle-shaped end effector (Ren 2026); the
  abstract says 3D-printed but does not state the process'
actuation:
- other
parameters:
- name: actuation branches in parallel
  min: 3
  max: 3
  unit: count
  note: 'from the source: three piezoelectric actuation branches arranged in parallel
    for planar motion'
- name: TPU flexure joint thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: my proposal; the abstract gives no joint dimension
- name: rigid-to-flexure transition length
  min: 3
  max: 12
  unit: mm
  note: my proposal; the length over which the printed PLA and TPU paths interlock
    is where a dual-material joint debonds or cracks first
- name: rigid link wall thickness
  min: 1.6
  max: 4.0
  unit: mm
  note: my proposal; enough PLA wall that the link, not the flexure, sets the structural
    stiffness
- name: planar task-space stroke
  min: 5
  max: 30
  unit: mm
  note: my proposal; the source reports a local planar X-Y task space but no stroke
    figure
- name: materials in one printed body
  min: 2
  max: 2
  unit: count
  note: 'from the source: PLA rigid plus TPU compliant in the same part; printer and
    tool-path arrangement not stated'
references:
- doi: 10.1088/1742-6596/3291/1/012031
  arxiv: null
  title: A 3D-Printed Dual-Material Compliant Piezoelectric Micromanipulator for Vision-Assisted
    Local Task-Space Positioning
  year: 2026
  resolved: true
tags:
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Carded for the rigid-flexure print pattern, not for the micro-positioning
  task: a gripper brick whose links are rigid PLA and whose hinges are printed TPU
  in one setup is exactly what gap 5 of the brief wants evidence for. Actuation is
  ''other'' because the source drives it with three piezoelectric stacks; that fails
  promotion criterion 2 as built, so the useful transfer is tendon or servo drive
  of the same dual-material joint, and I list no actuation the sources do not state.
  bio_scale_mm has no organism behind it - it is my estimate of the printed joint/link
  scale, since the abstract reports no dimensions; print_scale_mm is my proposal for
  a dual-material finger link or wrist carrier at gripper scale. The process is unstated,
  so the PLA/TPU build sits in other_print_evidence with fdm_evidence empty despite
  both materials being filament. Also carries a caution worth keeping: the authors
  needed quadratic model identification, residual-field feedforward and vision refinement
  to remove hysteresis and nonlinear coupling, i.e. a printed rigid-flexure joint
  is not dimensionally honest without calibration. Overlaps with blk_self_sensing_monolithic_flexure_finger
  and the `flexure` brick on the monolithic-joint idea; nothing here touches rolling
  contact. Low task-set relevance (needle-tip positioning), so I would rank it below
  the bristle and shear-pad cards the brief asks for.'
provenance:
  query: TPU flexure hinge rolling contact joint printed
  seed: t013
  source: s2
  worker: t013
  batch: 2
---

# Rigid-PLA body with TPU flexure joints

Organism: None named by the source - engineered dual-material compliant micromanipulator (no organism in the abstract).

Structure. One printed body carries both stiffness regimes: PLA forms the rigid three-branch transmission, and TPU forms the compliant flexure joints that connect the moving members. A needle-shaped end effector rides on the platform those branches move.

Function. The mechanism positions a needle tip inside a limited planar X-Y task space for micro-scale work. Replacing assembled hinges with printed TPU joints removes play, at the cost of nonlinear coupling and hysteresis that the authors then compensate in software.

Mechanism. Three piezoelectric branches in a parallel layout drive the rigid PLA links, and motion reaches the platform only through the TPU flexures, which bend elastically and return. Joint stiffness is set by the printed TPU section while the PLA links stay effectively rigid, so the geometry of the material boundary, not a bearing, fixes the centre of rotation.

Scale: organism 10 to 40 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Dual-material 3D-printed compliant micromanipulator: PLA rigid transmission structure with TPU compliant flexure joints and a needle-shaped end effector (Ren 2026); the abstract says 3D-printed but does not state the process

References:
- A 3D-Printed Dual-Material Compliant Piezoelectric Micromanipulator for Vision-Assisted Local Task-Space Positioning (2026), doi:10.1088/1742-6596/3291/1/012031

Notes. Carded for the rigid-flexure print pattern, not for the micro-positioning task: a gripper brick whose links are rigid PLA and whose hinges are printed TPU in one setup is exactly what gap 5 of the brief wants evidence for. Actuation is 'other' because the source drives it with three piezoelectric stacks; that fails promotion criterion 2 as built, so the useful transfer is tendon or servo drive of the same dual-material joint, and I list no actuation the sources do not state. bio_scale_mm has no organism behind it - it is my estimate of the printed joint/link scale, since the abstract reports no dimensions; print_scale_mm is my proposal for a dual-material finger link or wrist carrier at gripper scale. The process is unstated, so the PLA/TPU build sits in other_print_evidence with fdm_evidence empty despite both materials being filament. Also carries a caution worth keeping: the authors needed quadratic model identification, residual-field feedforward and vision refinement to remove hysteresis and nonlinear coupling, i.e. a printed rigid-flexure joint is not dimensionally honest without calibration. Overlaps with blk_self_sensing_monolithic_flexure_finger and the `flexure` brick on the monolithic-joint idea; nothing here touches rolling contact. Low task-set relevance (needle-tip positioning), so I would rank it below the bristle and shear-pad cards the brief asks for.
