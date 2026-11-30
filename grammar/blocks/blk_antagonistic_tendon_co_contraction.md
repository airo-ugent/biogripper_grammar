---
id: blk_antagonistic_tendon_co_contraction
name: Antagonistic tendon co-contraction stiffening
organism: Loxodonta africana (elephant trunk); muscular hydrostat
structure: A trunk is crossed sheets of muscle wrapped in a tough, near-inextensible
  skin around an incompressible core, with no internal rod. Any local region can shorten
  along one axis only by pulling against the sheets around it.
function: Co-contracting the opposed sheet sets locks local curvature so the organ
  can push, pry and carry load with no joint. Relaxing one set returns it to a compliant
  probe that deflects around obstacles.
mechanism: 'Bending stiffness comes from pre-tension in two opposed directions plus
  an incompressible core, so a printed segment reproduces it with two antagonistic
  tendon pairs on opposite faces of a backbone under a near-inextensible TPU skin:
  pull both and it resists bending, pull one and it bends. arXiv 1912.04473 drives
  two antagonistic pairs per segment from base stepper motors and plots tendon displacement
  against bending angle. arXiv 2608.03677 shows apparent directional stiffness rises
  about linearly with commanded stiffness gain, while arXiv 2309.04154 warns that
  tendon co-contraction without a jamming stage spans only a narrow stiffness interval.'
bio_scale_mm:
- 40.0
- 160.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- segment bodies, spool and base dock printed on a lab 3D printer with laser-cut friction
  layers; printer process and material unstated, Ouyang 2019 (arXiv 1912.04473)
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon pairs per segment
  min: 1
  max: 2
  unit: count
  note: arXiv 1912.04473 uses 2 antagonistic pairs per segment to get 3-D motion
- name: segment length
  min: 30
  max: 120
  unit: mm
  note: my range; module length is set by adding segments in 1912.04473
- name: segment outer diameter
  min: 12
  max: 30
  unit: mm
  note: my range; no dimension survives the 20k-char extract
- name: tendon offset from neutral axis
  min: 3
  max: 10
  unit: mm
  note: bending moment arm; larger offset gives more curvature per mm of tendon pull
- name: skin wall thickness
  min: 0.8
  max: 3
  unit: mm
  note: TPU 95A; must stay near-inextensible or co-contraction builds no normal force
- name: co-contraction pre-tension
  min: 5
  max: 60
  unit: N
  note: my range bounded by skin wrinkling; no force value in the extracted text
- name: segments chained per finger
  min: 1
  max: 3
  unit: count
  note: 1912.04473 chains three segments with a printed connector
references:
- doi: null
  arxiv: '1912.04473'
  title: Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer
    Jamming
  year: 2019
  resolved: true
- doi: null
  arxiv: '2309.04154'
  title: Modeling, control, and stiffness regulation of layer jamming-based continuum
    robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2608.03677'
  title: Active Stiffness Control of a Supportive Continuum Robot
  year: 2026
  resolved: true
- doi: null
  arxiv: '2401.01739'
  title: A Soft Continuum Robot with Self-Controllable Variable Curvature
  year: 2024
  resolved: true
- doi: null
  arxiv: '2212.12523'
  title: Lie Group Formulation and Sensitivity Analysis for Shape Sensing of Variable
    Curvature Continuum Robots with General String Encoder Routing
  year: 2022
  resolved: true
tags:
- stiffen
- lock
- grasp
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'The only mechanism in this seed needing no vacuum and no air, so the only
  one meeting promotion criterion 2; the brick is pure geometry (routing plus a near-inextensible
  skin). Overlap: it adds no new part shape - it is a co-contraction rule written
  into an existing template - so merge into route, return_strip or dxl_joint rather
  than open a brick. Print scale 40-120 mm is my choice for one finger segment spanning
  palm hub to tip pad, the same module span 1912.04473 chains with its connector;
  no source states a printed dimension. The trunk anchor is my abstraction: 2401.01739
  invokes the elephant trunk and ostrich neck for multi-curvature but no paper here
  reports trunk anatomy or sizes, so bio_scale_mm is an estimate. 2212.12523 is cited
  only for tendon and string routing and the minimal tendon count, not for stiffness.
  2608.03677 is largely control software; its closed-chain supportive arm (a printed
  brace strut sharing load with the operative arm, which raised its load resistance)
  is a separate lead.'
provenance:
  query: variable stiffness continuum robot
  seed: s040
  source: arxiv
  worker: s040
  batch: 1
---

# Antagonistic tendon co-contraction stiffening

Organism: Loxodonta africana (elephant trunk); muscular hydrostat.

Structure. A trunk is crossed sheets of muscle wrapped in a tough, near-inextensible skin around an incompressible core, with no internal rod. Any local region can shorten along one axis only by pulling against the sheets around it.

Function. Co-contracting the opposed sheet sets locks local curvature so the organ can push, pry and carry load with no joint. Relaxing one set returns it to a compliant probe that deflects around obstacles.

Mechanism. Bending stiffness comes from pre-tension in two opposed directions plus an incompressible core, so a printed segment reproduces it with two antagonistic tendon pairs on opposite faces of a backbone under a near-inextensible TPU skin: pull both and it resists bending, pull one and it bends. arXiv 1912.04473 drives two antagonistic pairs per segment from base stepper motors and plots tendon displacement against bending angle. arXiv 2608.03677 shows apparent directional stiffness rises about linearly with commanded stiffness gain, while arXiv 2309.04154 warns that tendon co-contraction without a jamming stage spans only a narrow stiffness interval.

Scale: organism 40 to 160 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- segment bodies, spool and base dock printed on a lab 3D printer with laser-cut friction layers; printer process and material unstated, Ouyang 2019 (arXiv 1912.04473)

References:
- Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer Jamming (2019), arXiv:1912.04473
- Modeling, control, and stiffness regulation of layer jamming-based continuum robots (2023), arXiv:2309.04154
- Active Stiffness Control of a Supportive Continuum Robot (2026), arXiv:2608.03677
- A Soft Continuum Robot with Self-Controllable Variable Curvature (2024), arXiv:2401.01739
- Lie Group Formulation and Sensitivity Analysis for Shape Sensing of Variable Curvature Continuum Robots with General String Encoder Routing (2022), arXiv:2212.12523

Notes. The only mechanism in this seed needing no vacuum and no air, so the only one meeting promotion criterion 2; the brick is pure geometry (routing plus a near-inextensible skin). Overlap: it adds no new part shape - it is a co-contraction rule written into an existing template - so merge into route, return_strip or dxl_joint rather than open a brick. Print scale 40-120 mm is my choice for one finger segment spanning palm hub to tip pad, the same module span 1912.04473 chains with its connector; no source states a printed dimension. The trunk anchor is my abstraction: 2401.01739 invokes the elephant trunk and ostrich neck for multi-curvature but no paper here reports trunk anatomy or sizes, so bio_scale_mm is an estimate. 2212.12523 is cited only for tendon and string routing and the minimal tendon count, not for stiffness. 2608.03677 is largely control software; its closed-chain supportive arm (a printed brace strut sharing load with the operative arm, which raised its load resistance) is a separate lead.
