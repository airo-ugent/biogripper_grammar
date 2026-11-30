---
id: blk_granular_jamming_growing_spine
name: Granular-jamming growing spine
organism: Muscular hydrostats (Octopoda arm, elephant trunk) and plant root tip growth
structure: A spine that runs inside the robot's own hollow inner channel can grow
  and retract through the tip, and its stiffness comes from milli-size particles (glass
  bubbles) packed in a tube along its length. Curvature is set continuously along
  the spine rather than at discrete hinges.
function: The animal analogue is a hydrostat that stiffens one region while another
  stays soft, extended at the tip by root-like growth; the robot uses it to reach
  around obstacles and then load a chosen curve.
mechanism: Suction drawn through the sealed particle tube pulls the grains into contact,
  so inter-particle friction locks the spine in whatever curvature it held while soft;
  releasing the vacuum restores growth and re-curving. arXiv 2401.01739 (SCoReS) reports
  segment-level continuous variable curvature from micro-particle granular jamming
  with no external force or machine element, validated by beam theory and FEA and
  shown grasping fruit in different configurations. arXiv 2402.12315 adds a Cosserat
  rod model using a combined stiffness for the jammed spine that matches experiment
  to 3.3 percent of robot length, and arXiv 2501.02410 shows the fibre-jamming sibling
  holding its shape with low contact force in confined spaces.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- pneumatic
- passive
- other
parameters:
- name: particle diameter
  min: 0.1
  max: 1.0
  unit: mm
  note: milli-size glass bubbles per arXiv 2401.01739 abstract; no size given for
    arXiv 2402.12315
- name: jamming tube inner diameter
  min: 6
  max: 20
  unit: mm
  note: my range; must fit the robot's hollow inner channel
- name: particle fill fraction
  min: 40
  max: 70
  unit: percent
  note: my range; packing density sets the jammed modulus
- name: spine length in segment
  min: 60
  max: 200
  unit: mm
  note: my range; no dimension in the abstracts
- name: achieved curvature radius
  min: 30
  max: 300
  unit: mm
  note: continuous curvature range implied by the variable-curvature claim, not a
    reported figure
- name: negative pressure
  min: -90
  max: 0
  unit: kPa
  note: granular jamming set-point; no value survives the abstract
- name: channel membrane wall thickness
  min: 0.4
  max: 1.5
  unit: mm
  note: TPU 95A liner that must not bulge when the grains jam
- name: model error vs robot length
  min: 3.3
  max: 3.3
  unit: percent
  note: 'arXiv 2402.12315: Cosserat rod match; a shape-prediction figure, not a stiffness
    figure'
references:
- doi: 10.1109/lra.2024.3352359
  arxiv: '2401.01739'
  title: A Soft Continuum Robot with Self-Controllable Variable Curvature
  year: 2024
  resolved: true
- doi: 10.1109/robosoft60065.2024.10522028
  arxiv: '2402.12315'
  title: Cosserat Rod Modeling and Validation for a Soft Continuum Robot with Self-Controllable
    Variable Curvature
  year: 2024
  resolved: true
- doi: 10.1109/tmech.2025.3568801
  arxiv: '2501.02410'
  title: 'JammingSnake: A follow-the-leader continuum robot with variable stiffness
    based on fiber jamming'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2608.03677'
  title: Active Stiffness Control of a Supportive Continuum Robot
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- reach
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: particle-jamming sibling of jamming_string (beaded-string) and of
  the laminate card, so the curator should promote at most one jamming family member;
  2608.03677''s introduction is the source of the particle / layer / fibre taxonomy
  I use to separate them. Fails criterion 2 as published (vacuum), and a sealed loose-particle
  bag is a fouling and leak risk for a gripper that works round cloth and water -
  flagged rather than hidden. Value over jamming_string is that the lock is PROGRAMMABLE
  along the length: one stroke sets which curve holds, which is what a wiping pad
  needs to stay flush on a concave target. Both evidence lists are empty: no abstract
  states any printing process or material, and print_scale_mm 60-150 mm is my choice
  for a finger or reach-extension carrying an internal particle tube. The hydrostat
  and root-growth anchors are my abstraction; 2401.01739 itself cites the elephant
  trunk and ostrich neck for multi-curvature but reports no organism dimensions, so
  bio_scale_mm is an estimate. 2501.02410 is cited for the fibre-jamming sibling and
  its confined-space shape holding, not for particles.'
provenance:
  query: variable stiffness continuum robot
  seed: s040
  source: arxiv
  worker: s040
  batch: 1
---

# Granular-jamming growing spine

Organism: Muscular hydrostats (Octopoda arm, elephant trunk) and plant root tip growth.

Structure. A spine that runs inside the robot's own hollow inner channel can grow and retract through the tip, and its stiffness comes from milli-size particles (glass bubbles) packed in a tube along its length. Curvature is set continuously along the spine rather than at discrete hinges.

Function. The animal analogue is a hydrostat that stiffens one region while another stays soft, extended at the tip by root-like growth; the robot uses it to reach around obstacles and then load a chosen curve.

Mechanism. Suction drawn through the sealed particle tube pulls the grains into contact, so inter-particle friction locks the spine in whatever curvature it held while soft; releasing the vacuum restores growth and re-curving. arXiv 2401.01739 (SCoReS) reports segment-level continuous variable curvature from micro-particle granular jamming with no external force or machine element, validated by beam theory and FEA and shown grasping fruit in different configurations. arXiv 2402.12315 adds a Cosserat rod model using a combined stiffness for the jammed spine that matches experiment to 3.3 percent of robot length, and arXiv 2501.02410 shows the fibre-jamming sibling holding its shape with low contact force in confined spaces.

Scale: organism 20 to 80 mm; proposed brick 60 to 150 mm.

References:
- A Soft Continuum Robot with Self-Controllable Variable Curvature (2024), doi:10.1109/lra.2024.3352359
- Cosserat Rod Modeling and Validation for a Soft Continuum Robot with Self-Controllable Variable Curvature (2024), doi:10.1109/robosoft60065.2024.10522028
- JammingSnake: A follow-the-leader continuum robot with variable stiffness based on fiber jamming (2025), doi:10.1109/tmech.2025.3568801
- Active Stiffness Control of a Supportive Continuum Robot (2026), arXiv:2608.03677

Notes. Overlap: particle-jamming sibling of jamming_string (beaded-string) and of the laminate card, so the curator should promote at most one jamming family member; 2608.03677's introduction is the source of the particle / layer / fibre taxonomy I use to separate them. Fails criterion 2 as published (vacuum), and a sealed loose-particle bag is a fouling and leak risk for a gripper that works round cloth and water - flagged rather than hidden. Value over jamming_string is that the lock is PROGRAMMABLE along the length: one stroke sets which curve holds, which is what a wiping pad needs to stay flush on a concave target. Both evidence lists are empty: no abstract states any printing process or material, and print_scale_mm 60-150 mm is my choice for a finger or reach-extension carrying an internal particle tube. The hydrostat and root-growth anchors are my abstraction; 2401.01739 itself cites the elephant trunk and ostrich neck for multi-curvature but reports no organism dimensions, so bio_scale_mm is an estimate. 2501.02410 is cited for the fibre-jamming sibling and its confined-space shape holding, not for particles.
