---
id: blk_tendon_driven_printed_tpu_conforming
name: Tendon-driven printed TPU conforming gripper
organism: None named in source - three-finger soft gripper printing in TPU used on
  Capsicum annuum (bell pepper) fruit
structure: Three soft fingers printed in TPU, pulled closed by tendons and mounted
  on a palm, grasping the fruit body while a separate instrument on the other arm
  does the cutting. The whole end-effector is described as composed of 3D-printed
  parts.
function: It adapts to a highly variable, irregular object shape and holds it securely
  through a cutting event and a transport move, in an outdoor setting with plant motion,
  without any force sensing and without a pneumatic supply.
mechanism: 'Adaptive conformance is built into the printed elastomer body, so the
  grasp adjusts itself to object geometry instead of being regulated by a force loop,
  which is why the system needs neither force sensors nor air hardware. Candidate
  grasp poses are sampled on a circle orthogonal to the stem axis, so the fingers
  wrap the fruit while the cutter keeps a clear path to the peduncle. Reported field
  outcome: over 60 percent harvest success at under 100 seconds per fruit, with the
  grip surviving plant disturbance that defeated earlier single-arm recovery schemes.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Tendon-actuated 3D-printed TPU three-finger soft gripper, filament process not stated,
  Bhat et al. 2026 (arXiv 2603.13987)
actuation:
- tendon
- servo
parameters:
- name: finger number
  min: 3
  max: 3
  unit: '-'
  note: 'source figure caption: 3-fingered soft gripper'
- name: finger body Shore class
  min: null
  max: null
  unit: null
  note: TPU named, hardness and grade not reported
- name: grasp circle radius around stem axis
  min: null
  max: null
  unit: mm
  note: not reported; the geometry rule (circle orthogonal to the stem axis) is the
    transferable part
- name: held object width
  min: 40
  max: 90
  unit: mm
  note: bell pepper fruit scale implied by the task, not stated as a dimension; treat
    as proposal
- name: tendon routing
  min: null
  max: null
  unit: null
  note: source says tendon-actuated without giving routing, sheath or stroke numbers
references:
- doi: null
  arxiv: '2603.13987'
  title: Vision-guided Autonomous Dual-arm Extraction Robot for Bell Pepper Harvesting
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Added as the full-text follow-up that the seed produced: it is a printed,
  tendon-driven soft gripper demonstrated in the field, which is the strongest printed
  evidence in this batch for the wrap/conform family. Overlaps blk_antagonistic_dual_tendon_underactuated
  and the route brick blk_split_tendon_chiasma_with_shared_sheath only partially (single-direction
  tendons, soft printed body) and overlaps the log_spiral/taper compliant-finger family
  in function, but adds a reference with an outdoor success rate. TPU is a filament-class
  material yet the paper never says FDM or filament, so per the no-inference rule
  the record is in other_print_evidence and fdm_evidence is empty - flag for the orchestrator
  if the batch wants TPU-printed references and is willing to accept material-only
  statements. The gripper is cited from a third paper (reference 18 of VADER) that
  I could not read, so its own biological inspiration, if any, is unrecorded.'
provenance:
  query: GELLO teleoperation
  seed: v007
  source: arxiv
  worker: v007
  batch: 2
---

# Tendon-driven printed TPU conforming gripper

Organism: None named in source - three-finger soft gripper printing in TPU used on Capsicum annuum (bell pepper) fruit.

Structure. Three soft fingers printed in TPU, pulled closed by tendons and mounted on a palm, grasping the fruit body while a separate instrument on the other arm does the cutting. The whole end-effector is described as composed of 3D-printed parts.

Function. It adapts to a highly variable, irregular object shape and holds it securely through a cutting event and a transport move, in an outdoor setting with plant motion, without any force sensing and without a pneumatic supply.

Mechanism. Adaptive conformance is built into the printed elastomer body, so the grasp adjusts itself to object geometry instead of being regulated by a force loop, which is why the system needs neither force sensors nor air hardware. Candidate grasp poses are sampled on a circle orthogonal to the stem axis, so the fingers wrap the fruit while the cutter keeps a clear path to the peduncle. Reported field outcome: over 60 percent harvest success at under 100 seconds per fruit, with the grip surviving plant disturbance that defeated earlier single-arm recovery schemes.

Scale: organism 40 to 90 mm; proposed brick 50 to 120 mm.

Other print evidence (not FDM):
- Tendon-actuated 3D-printed TPU three-finger soft gripper, filament process not stated, Bhat et al. 2026 (arXiv 2603.13987)

References:
- Vision-guided Autonomous Dual-arm Extraction Robot for Bell Pepper Harvesting (2026), arXiv:2603.13987

Notes. Added as the full-text follow-up that the seed produced: it is a printed, tendon-driven soft gripper demonstrated in the field, which is the strongest printed evidence in this batch for the wrap/conform family. Overlaps blk_antagonistic_dual_tendon_underactuated and the route brick blk_split_tendon_chiasma_with_shared_sheath only partially (single-direction tendons, soft printed body) and overlaps the log_spiral/taper compliant-finger family in function, but adds a reference with an outdoor success rate. TPU is a filament-class material yet the paper never says FDM or filament, so per the no-inference rule the record is in other_print_evidence and fdm_evidence is empty - flag for the orchestrator if the batch wants TPU-printed references and is willing to accept material-only statements. The gripper is cited from a third paper (reference 18 of VADER) that I could not read, so its own biological inspiration, if any, is unrecorded.
