---
id: blk_wrist_extension_tenodesis_grip_in
name: Wrist-extension tenodesis grip in printed orthosis
organism: Homo sapiens (long finger flexor tendons spanning the wrist; applied to
  hands weakened by cervical spinal cord injury)
structure: A wearable frame over the forearm, back of the hand and fingers, printed
  from polylactic acid filament and driven by an EMG-triggered motor, arranged to
  keep the natural tenodesis path from wrist to fingers intact.
function: 'Restores a functional grasp in tetraplegic hands: in the ten-subject trial
  the device improved Toronto Rehabilitation Institute Hand Function Test scores and
  let participants eat immediately while wearing it, with no reported side effects.
  It supplies the finger closure that the patient''s own wrist motion can no longer
  drive hard enough.'
mechanism: Extending the wrist stretches the finger flexor tendons that cross it,
  which passively closes the fingers into a tenodesis grip; plantarflexing the wrist
  releases them. The powered orthosis adds to that same one-drive-closes-many-joints
  coupling, so a single actuator at the wrist produces finger flexion instead of one
  actuator per joint. The root mean square of the surface EMG signal sets when the
  assist is applied.
bio_scale_mm:
- 60.0
- 100.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence:
- Hand exoskeleton frame printed with polylactic acid filament (Yoo et al. 2019)
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: filament material
  min: null
  max: null
  unit: null
  note: polylactic acid, stated as filament in the abstract
- name: joints driven per actuator
  min: null
  max: null
  unit: joints
  note: wrist couples to all fingers; the abstract gives no count or ratio
- name: linkage span
  min: null
  max: null
  unit: mm
  note: forearm-to-fingertip shell, personalised by design; no dimension in the abstract
- name: control input
  min: null
  max: null
  unit: null
  note: root mean square of surface EMG
- name: validation cohort
  min: 10
  max: 10
  unit: subjects
  note: chronic cervical spinal cord injury; outcome measure TRI-HFT, p < 0.05
references:
- doi: 10.1186/s12984-019-0633-6
  arxiv: null
  title: Development of 3D-printed myoelectric hand orthosis for patients with spinal
    cord injury
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'OUTSIDE THIS SEED''S CLASS (bristles/hooks/scrapers): a tendon-coupling card
  overlapping blk_wrist_to_finger_tenodesis_coupling and blk_flexor_tenodesis_joint_coupling
  almost exactly. It earns its place only as evidence: it is the cleanest explicit
  fused-filament statement in this seed (''printed with a polylactic acid filament'')
  attached to a tenodesis mechanism, and it carries a 10-subject functional validation
  of that mechanism. Abstract only - no full text was provided for this hit, so all
  parameters except material and cohort are unavailable, and I cannot tell from the
  abstract how much of the finger closure is motor-driven and how much is passive
  tendon coupling. bio_scale_mm [60,100] and print_scale_mm [50,150] are my estimates
  of the wrist-to-fingertip lever, not source numbers.'
provenance:
  query: spine gripper 3D printed
  seed: p018
  source: openalex
  worker: p018
  batch: 3
---

# Wrist-extension tenodesis grip in printed orthosis

Organism: Homo sapiens (long finger flexor tendons spanning the wrist; applied to hands weakened by cervical spinal cord injury).

Structure. A wearable frame over the forearm, back of the hand and fingers, printed from polylactic acid filament and driven by an EMG-triggered motor, arranged to keep the natural tenodesis path from wrist to fingers intact.

Function. Restores a functional grasp in tetraplegic hands: in the ten-subject trial the device improved Toronto Rehabilitation Institute Hand Function Test scores and let participants eat immediately while wearing it, with no reported side effects. It supplies the finger closure that the patient's own wrist motion can no longer drive hard enough.

Mechanism. Extending the wrist stretches the finger flexor tendons that cross it, which passively closes the fingers into a tenodesis grip; plantarflexing the wrist releases them. The powered orthosis adds to that same one-drive-closes-many-joints coupling, so a single actuator at the wrist produces finger flexion instead of one actuator per joint. The root mean square of the surface EMG signal sets when the assist is applied.

Scale: organism 60 to 100 mm; proposed brick 50 to 150 mm.

FDM evidence:
- Hand exoskeleton frame printed with polylactic acid filament (Yoo et al. 2019)

References:
- Development of 3D-printed myoelectric hand orthosis for patients with spinal cord injury (2019), doi:10.1186/s12984-019-0633-6

Notes. OUTSIDE THIS SEED'S CLASS (bristles/hooks/scrapers): a tendon-coupling card overlapping blk_wrist_to_finger_tenodesis_coupling and blk_flexor_tenodesis_joint_coupling almost exactly. It earns its place only as evidence: it is the cleanest explicit fused-filament statement in this seed ('printed with a polylactic acid filament') attached to a tenodesis mechanism, and it carries a 10-subject functional validation of that mechanism. Abstract only - no full text was provided for this hit, so all parameters except material and cohort are unavailable, and I cannot tell from the abstract how much of the finger closure is motor-driven and how much is passive tendon coupling. bio_scale_mm [60,100] and print_scale_mm [50,150] are my estimates of the wrist-to-fingertip lever, not source numbers.
