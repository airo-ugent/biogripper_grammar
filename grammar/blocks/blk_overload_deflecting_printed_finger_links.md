---
id: blk_overload_deflecting_printed_finger_links
name: Overload-deflecting printed finger links
organism: None reported (ALOHA 2 follower gripper; a robot-derived card). Any resemblance
  to a digit that bends before it breaks is proposed by this scout and is not evidenced
  in the sources read.
structure: A follower finger built as open printed links running on a low-friction
  rail, replacing the superseded PLA-and-acrylic finger body. Both the links and the
  supporting structure are left compliant enough to deform visibly when the gripper
  is loaded.
function: It raises the usable tip force and, in the team's words, improves system
  safety, because the finger yields elastically instead of cracking when overloaded.
  The lower internal friction also shortens the perceived lag between the operator's
  hand and the robot finger.
mechanism: The load path runs through the printed links, so stiffness comes from wall
  geometry rather than from a rigid acrylic shell; the links stretch and bend slightly
  under load and recover. Removing rail and joint friction is what turned the same
  motor into 27.9 N at the tip instead of 12.8 N. Because the compliance is distributed
  along the finger rather than concentrated in a pad, deflection scales with link
  length and wall thickness instead of with a separate elastomer layer.
bio_scale_mm:
- 45.0
- 90.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- follower gripper fingers and support structure printed in carbon-fibre nylon, process
  unstated, replacing an original PLA + acrylic structure (ALOHA 2 Team, 2024)
actuation:
- servo
- passive
parameters:
- name: tip closing force
  min: 12.8
  max: 27.9
  unit: N
  note: rigid acrylic-era gripper vs the compliant printed low-friction gripper
- name: finger length
  min: 45
  max: 90
  unit: mm
  note: proposed; no dimension reported by the source
- name: link wall thickness
  min: 1.6
  max: 3.2
  unit: mm
  note: proposed sweep for trading tip force against overload yield; not from a source
- name: open fraction of the see-through link
  min: 20
  max: 60
  unit: '%'
  note: the see-through finger-link layout is retained from the original ALOHA; no
    coverage figure is given
- name: elastic tip deflection at full load
  min: 1
  max: 5
  unit: mm
  note: proposed target for the 'deforms when loaded' behaviour; the source gives
    no deflection
- name: structural material
  min: null
  max: null
  unit: null
  note: carbon-fibre nylon replaced PLA + acrylic; neither printing process is stated
references:
- doi: null
  arxiv: '2405.02292'
  title: 'ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2304.13705'
  title: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware
  year: 2023
  resolved: true
tags:
- grasp
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: nearest cards are blk_flexure-adjacent (brick flexure, compliant
  hinge) and blk_return_strip for graded restoring behaviour; the concept contrasts
  with pad_plain, where compliance sits in a soft pad rather than in the finger body.
  Doubt and transfer limit: CF-nylon as used here is very likely a continuous-filament
  composite print, which our TPU/PETG/PLA template scope excludes, so what transfers
  is the geometry (open links on a low-friction rail, finger body as overload fuse)
  and the measured friction-to-force relation, not the material. PLA is named only
  as the superseded material and no process is stated for it, so it is deliberately
  not entered in fdm_evidence. bio_scale_mm carries the robot finger size because
  there is no specimen.'
provenance:
  query: ALOHA teleoperation
  seed: v006
  source: arxiv
  worker: v006
  batch: 2
---

# Overload-deflecting printed finger links

Organism: None reported (ALOHA 2 follower gripper; a robot-derived card). Any resemblance to a digit that bends before it breaks is proposed by this scout and is not evidenced in the sources read..

Structure. A follower finger built as open printed links running on a low-friction rail, replacing the superseded PLA-and-acrylic finger body. Both the links and the supporting structure are left compliant enough to deform visibly when the gripper is loaded.

Function. It raises the usable tip force and, in the team's words, improves system safety, because the finger yields elastically instead of cracking when overloaded. The lower internal friction also shortens the perceived lag between the operator's hand and the robot finger.

Mechanism. The load path runs through the printed links, so stiffness comes from wall geometry rather than from a rigid acrylic shell; the links stretch and bend slightly under load and recover. Removing rail and joint friction is what turned the same motor into 27.9 N at the tip instead of 12.8 N. Because the compliance is distributed along the finger rather than concentrated in a pad, deflection scales with link length and wall thickness instead of with a separate elastomer layer.

Scale: organism 45 to 90 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- follower gripper fingers and support structure printed in carbon-fibre nylon, process unstated, replacing an original PLA + acrylic structure (ALOHA 2 Team, 2024)

References:
- ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation (2024), arXiv:2405.02292
- Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (2023), arXiv:2304.13705

Notes. Overlap: nearest cards are blk_flexure-adjacent (brick flexure, compliant hinge) and blk_return_strip for graded restoring behaviour; the concept contrasts with pad_plain, where compliance sits in a soft pad rather than in the finger body. Doubt and transfer limit: CF-nylon as used here is very likely a continuous-filament composite print, which our TPU/PETG/PLA template scope excludes, so what transfers is the geometry (open links on a low-friction rail, finger body as overload fuse) and the measured friction-to-force relation, not the material. PLA is named only as the superseded material and no process is stated for it, so it is deliberately not entered in fdm_evidence. bio_scale_mm carries the robot finger size because there is no specimen.
