---
id: blk_four_bar_knuckle_with_tendon_phalanges
name: Four-bar knuckle with tendon phalanges
organism: Actinopterygii (ray-finned fish fin); Homo sapiens finger joints
structure: A soft continuous finger built on Fin-Ray style beams with embedded flexible
  living-hinge joints, printed in compliant material. Its two distal joints (PIP and
  DIP) are pulled by a tendon, while the MCP is a four-bar linkage connected directly
  to the motor.
function: One motor yields a curl that begins as a repeatable reach at the knuckle
  and ends as an adaptive wrap at the fingertips, and the Fin-Ray beams spread the
  contact force along the object instead of point-loading it.
mechanism: The linkage pins MCP angle to motor angle, so the reaching stage is consistent;
  the tendon then carries the remaining stroke into the interphalangeal joints, and
  once the tip contacts, further excursion goes into deflecting the compliant beams
  rather than into joint rotation. Living hinges localise the bending so no separate
  hinge hardware is needed at the joint. The design was informed by finite-element
  parameter search and evaluated as two fingers in a parallel gripper against conventional
  Fin-Ray fingers over nine objects at various heights.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- soft hybrid Fin-Ray finger with embedded living hinges, 3D-printed with compliant
  materials (filament vs resin not stated), Capsi-Morales 2025
actuation:
- servo
- tendon
- passive
parameters:
- name: joints per servo
  min: 3
  max: 3
  unit: joints
  note: all three joints connected to a single servo motor, Capsi-Morales 2025
- name: tendon-driven joints
  min: 2
  max: 2
  unit: joints
  note: DIP and PIP tendon-driven, Capsi-Morales 2025
- name: linkage-driven joint
  min: 1
  max: 1
  unit: joints
  note: MCP is part of a four-bar mechanism linked to the motor, Capsi-Morales 2025
- name: living hinge thickness
  min: null
  max: null
  unit: null
  note: found by FEA parameter search; value not in the abstract
- name: objects in evaluation
  min: 9
  max: 9
  unit: objects
  note: grasped at various heights to compare joint deformation, Capsi-Morales 2025
references:
- doi: 10.1109/cbs65871.2025.11267540
  arxiv: null
  title: Design of a Soft Robotic Finger Inspired by the Fin Ray Effect with Anthropomorphic
    Features
  year: 2025
  resolved: true
- doi: 10.1109/icorr66766.2025.11062954
  arxiv: null
  title: 'HADAR Hand: 13-DoF Hybrid Actuation-Based Dextrous Anthropomorphic Robotic
    Hand'
  year: 2025
  resolved: true
- doi: 10.1109/iros58592.2024.10801538
  arxiv: '2408.13044'
  title: Identification and validation of the dynamic model of a tendon-driven anthropomorphic
    finger
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: the biological part is brick `fin_ray` (available) and the hinge
  part is brick `flexure` (available); the new content is the actuation split - one
  servo, deterministic four-bar knuckle plus tendon-driven distal joints - which is
  exactly this seed''s query and lands on `dxl_joint`. HADAR (Jonna 2025, abstract
  only) makes the same split at whole-hand level: linkage-driven proximal joints for
  robustness, tendon-driven distal joints for compliance, with rigid and elastomeric
  couplings cutting the actuator count below half the number of major hand tendons
  and driving 13 N20 DC motors from one two-layer PCB using additive manufacturing
  (process unstated); it is cited here rather than given its own card because the
  mechanism duplicates this one. Capsi-Morales 2025 says only ''3D-printed with compliant
  materials'', so no FDM entry. bio_scale_mm is not reported by the source; the range
  is the anthropomorphic finger scale the design imitates (46-51 mm printed phalanx
  proxy, Yin 2025).'
provenance:
  query: anthropomorphic finger servo tendon combined actuation
  seed: s174
  source: s2
  worker: s174
  batch: 1
---

# Four-bar knuckle with tendon phalanges

Organism: Actinopterygii (ray-finned fish fin); Homo sapiens finger joints.

Structure. A soft continuous finger built on Fin-Ray style beams with embedded flexible living-hinge joints, printed in compliant material. Its two distal joints (PIP and DIP) are pulled by a tendon, while the MCP is a four-bar linkage connected directly to the motor.

Function. One motor yields a curl that begins as a repeatable reach at the knuckle and ends as an adaptive wrap at the fingertips, and the Fin-Ray beams spread the contact force along the object instead of point-loading it.

Mechanism. The linkage pins MCP angle to motor angle, so the reaching stage is consistent; the tendon then carries the remaining stroke into the interphalangeal joints, and once the tip contacts, further excursion goes into deflecting the compliant beams rather than into joint rotation. Living hinges localise the bending so no separate hinge hardware is needed at the joint. The design was informed by finite-element parameter search and evaluated as two fingers in a parallel gripper against conventional Fin-Ray fingers over nine objects at various heights.

Scale: organism 20 to 60 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- soft hybrid Fin-Ray finger with embedded living hinges, 3D-printed with compliant materials (filament vs resin not stated), Capsi-Morales 2025

References:
- Design of a Soft Robotic Finger Inspired by the Fin Ray Effect with Anthropomorphic Features (2025), doi:10.1109/cbs65871.2025.11267540
- HADAR Hand: 13-DoF Hybrid Actuation-Based Dextrous Anthropomorphic Robotic Hand (2025), doi:10.1109/icorr66766.2025.11062954
- Identification and validation of the dynamic model of a tendon-driven anthropomorphic finger (2024), doi:10.1109/iros58592.2024.10801538

Notes. Overlap: the biological part is brick `fin_ray` (available) and the hinge part is brick `flexure` (available); the new content is the actuation split - one servo, deterministic four-bar knuckle plus tendon-driven distal joints - which is exactly this seed's query and lands on `dxl_joint`. HADAR (Jonna 2025, abstract only) makes the same split at whole-hand level: linkage-driven proximal joints for robustness, tendon-driven distal joints for compliance, with rigid and elastomeric couplings cutting the actuator count below half the number of major hand tendons and driving 13 N20 DC motors from one two-layer PCB using additive manufacturing (process unstated); it is cited here rather than given its own card because the mechanism duplicates this one. Capsi-Morales 2025 says only '3D-printed with compliant materials', so no FDM entry. bio_scale_mm is not reported by the source; the range is the anthropomorphic finger scale the design imitates (46-51 mm printed phalanx proxy, Yin 2025).
