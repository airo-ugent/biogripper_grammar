---
id: blk_bar_extended_jaw_forms_hanging_hook
name: Bar-extended jaw forms hanging hook
organism: none (engineered parallel gripper retrofitted with an extending bar)
structure: A parallel gripper with an extending bar on one jaw so that the closed
  jaws form a loop.
function: 'Engineered: picks up unseen objects by hanging them from a hookable feature
  (handle, rim, hole) instead of pinching them.'
mechanism: The method finds structures that afford hanging from their geometry and
  the hanging mechanics, plans a 6D pose, and closes the jaws so the bar and fingers
  form a closed loop through the feature; the object then hangs under gravity.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
parameters:
- name: bar_length_mm
  min: 20
  max: 80
  unit: mm
  note: my proposal
- name: loop_inner_width_mm
  min: 5
  max: 30
  unit: mm
  note: my proposal
references:
- doi: null
  arxiv: '2408.06734'
  title: 'Grasping by Hanging: a Learning-Free Grasping Detection Method for Previously
    Unseen Objects'
  year: 2024
  resolved: true
tags:
- grasp
- lock
confidence: 0.5
status: verified
restricted: false
notes: Opus escalation card for seed h001, abstract only. A printed jaw extension
  on the Robotiq 2F-85 (host_jaw) that closes into a loop could carry the dish brush
  or spatula by its handle hole; no print evidence. No embedded instructions found.
provenance:
  query: hook gripper
  seed: h001
  source: arxiv
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Bar-extended jaw forms hanging hook

Organism: none (engineered parallel gripper retrofitted with an extending bar).

Structure. A parallel gripper with an extending bar on one jaw so that the closed jaws form a loop.

Function. Engineered: picks up unseen objects by hanging them from a hookable feature (handle, rim, hole) instead of pinching them.

Mechanism. The method finds structures that afford hanging from their geometry and the hanging mechanics, plans a 6D pose, and closes the jaws so the bar and fingers form a closed loop through the feature; the object then hangs under gravity.

Scale: organism 20 to 80 mm; proposed brick 20 to 80 mm.

References:
- Grasping by Hanging: a Learning-Free Grasping Detection Method for Previously Unseen Objects (2024), arXiv:2408.06734

Notes. Opus escalation card for seed h001, abstract only. A printed jaw extension on the Robotiq 2F-85 (host_jaw) that closes into a loop could carry the dish brush or spatula by its handle hole; no print evidence. No embedded instructions found.
