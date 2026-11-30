---
id: blk_coupled_finger_close_spine_hook_foot
name: Coupled finger-close spine-hook foot gripper
organism: none (engineered spine-type climbing gripper; spine hooks as on insect tarsi)
structure: A foot gripper for a 10 kg quadruped climbing robot whose fingers close
  and whose spines hook in one coupled motion driven by a single motor; 525 g.
function: 'Engineered: grips rugged rock on steep slopes for climbing on planetary
  terrain.'
mechanism: One motor drives both the finger closing and the spine hooking, so the
  spines are pressed into asperities as the fingers wrap; the source reports more
  than 150 N grasping performance.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: grasp_force_n
  min: 150
  max: null
  unit: N
  note: measured, more than 150 N
- name: gripper_mass_g
  min: 525
  max: 525
  unit: g
  note: reported
references:
- doi: null
  arxiv: '2603.16531'
  title: 'LIMBERO: A Limbed Climbing Exploration Robot Toward Traveling on Rocky Cliffs'
  year: 2026
  resolved: true
tags:
- grasp
- adhere
confidence: 0.35
status: verified
restricted: false
notes: Opus escalation card for seed h001, abstract only. Restates pad_microspine
  (spines in a pad) with a single-motor coupling of closing and hooking; merge candidate
  as an actuation variant. Not tested on fabric. Hits 0, 4 and 5 are carded in batches
  2 and 3 and were not carded again; hits 1, 8 and 9 (aerial hooks, planners) carry
  no new mechanism. No embedded instructions found.
provenance:
  query: hook gripper
  seed: h001
  source: arxiv
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Coupled finger-close spine-hook foot gripper

Organism: none (engineered spine-type climbing gripper; spine hooks as on insect tarsi).

Structure. A foot gripper for a 10 kg quadruped climbing robot whose fingers close and whose spines hook in one coupled motion driven by a single motor; 525 g.

Function. Engineered: grips rugged rock on steep slopes for climbing on planetary terrain.

Mechanism. One motor drives both the finger closing and the spine hooking, so the spines are pressed into asperities as the fingers wrap; the source reports more than 150 N grasping performance.

Scale: organism 50 to 150 mm; proposed brick 40 to 120 mm.

References:
- LIMBERO: A Limbed Climbing Exploration Robot Toward Traveling on Rocky Cliffs (2026), arXiv:2603.16531

Notes. Opus escalation card for seed h001, abstract only. Restates pad_microspine (spines in a pad) with a single-motor coupling of closing and hooking; merge candidate as an actuation variant. Not tested on fabric. Hits 0, 4 and 5 are carded in batches 2 and 3 and were not carded again; hits 1, 8 and 9 (aerial hooks, planners) carry no new mechanism. No embedded instructions found.
