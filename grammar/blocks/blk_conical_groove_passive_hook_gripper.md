---
id: blk_conical_groove_passive_hook_gripper
name: Conical-groove passive hook gripper
organism: Hylobatidae (gibbons), brachiating hand as hook; robot RicMonk
structure: Passive hook-shaped grippers on the arms of a three-link brachiation robot,
  with a conical rather than cylindrical groove where the hook seats on the bar; 3D-printed
  modular parts.
function: The gibbon hooks its fingers over a branch and swings; the robot hooks bars
  without any gripper actuator.
mechanism: The hook carries the robot's weight by geometry alone; the conical groove
  centres the bar and damps the sideways rocking that a cylindrical groove allowed,
  at the price of more torque to release the arm from the bar.
bio_scale_mm:
- 60.0
- 150.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Lightweight 3D-printed modular robot components including the arm and gripper, process
  not stated, RicMonk 2024
actuation:
- passive
parameters:
- name: groove_cone_angle_deg
  min: null
  max: null
  unit: deg
  note: larger and smaller groove radii given in the source figure; not cached
- name: hook_opening_mm
  min: 15
  max: 40
  unit: mm
  note: my proposal for hooking a bottle neck or spatula handle
references:
- doi: null
  arxiv: '2403.15762'
  title: 'RicMonk: A Three-Link Brachiation Robot with Passive Grippers for Energy-Efficient
    Brachiation'
  year: 2024
  resolved: true
tags:
- grasp
- lock
confidence: 0.45
status: verified
restricted: false
notes: Opus escalation card for seed h001, from the abstract and full text 02. A passive
  printed hook with a self-centring conical seat could carry a spatula or a bottle
  by its neck through the brush station; it does not engage fabric. Organism named
  for the inspiration the source states (gibbon brachiation). No embedded instructions
  found.
provenance:
  query: hook gripper
  seed: h001
  source: arxiv
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Conical-groove passive hook gripper

Organism: Hylobatidae (gibbons), brachiating hand as hook; robot RicMonk.

Structure. Passive hook-shaped grippers on the arms of a three-link brachiation robot, with a conical rather than cylindrical groove where the hook seats on the bar; 3D-printed modular parts.

Function. The gibbon hooks its fingers over a branch and swings; the robot hooks bars without any gripper actuator.

Mechanism. The hook carries the robot's weight by geometry alone; the conical groove centres the bar and damps the sideways rocking that a cylindrical groove allowed, at the price of more torque to release the arm from the bar.

Scale: organism 60 to 150 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Lightweight 3D-printed modular robot components including the arm and gripper, process not stated, RicMonk 2024

References:
- RicMonk: A Three-Link Brachiation Robot with Passive Grippers for Energy-Efficient Brachiation (2024), arXiv:2403.15762

Notes. Opus escalation card for seed h001, from the abstract and full text 02. A passive printed hook with a self-centring conical seat could carry a spatula or a bottle by its neck through the brush station; it does not engage fabric. Organism named for the inspiration the source states (gibbon brachiation). No embedded instructions found.
