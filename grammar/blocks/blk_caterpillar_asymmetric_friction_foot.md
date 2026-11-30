---
id: blk_caterpillar_asymmetric_friction_foot
name: Caterpillar asymmetric-friction foot array
organism: Lepidoptera larvae (caterpillars)
structure: A caterpillar grips with a few discrete stubby feet spaced along a soft
  extensible body, each foot ending in a ring of tiny gripping setae. Sheng et al.
  render this as one directly printed body with a pneumatic bellows trunk, two end
  caps and twelve discrete feet whose cross-sectional shape is the design variable.
function: The feet hold the substrate while the body lengthens and let go as it shortens,
  so the larva crawls and can hang inside curved tubes without leg steering. The printed
  version walked with a periodic pneumatic gait through a curved plastic tube.
mechanism: 'An asymmetric foot cross-section is compliant and low-grip when slid one
  way and stiff and high-grip when loaded the other, so a single passive element supplies
  two friction levels. Body and feet act as a passive mechanical synergy: extension
  of the bellows loads the feet in their catching direction only.'
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 10.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Multi-material directly 3D printed soft crawler (bellows body, 12 anisotropic friction
  feet, two end caps; printer, materials and process family not stated in the abstract),
  Sheng 2020
actuation:
- passive
- pneumatic
parameters:
- name: foot count per body
  min: 12
  max: 12
  unit: count
  note: the printed crawler uses twelve anisotropic feet
- name: foot cross-section shape
  min: null
  max: null
  unit: null
  note: explicitly the paper's design variable (different cross-sections characterise
    performance); shapes are not dimensioned in the abstract
- name: gait period
  min: null
  max: null
  unit: s
  note: closed-loop pneumatic periodic gait; no value in the retrieved abstract
- name: body stroke
  min: null
  max: null
  unit: '% length'
  note: not reported; pair with 15-30% if the earthworm-skin result transfers
- name: foot height
  min: null
  max: null
  unit: mm
  note: not reported; propose 4-8 mm so the catching face survives being dragged over
    edges
- name: foot spacing along body
  min: null
  max: null
  unit: mm
  note: not reported; propose 12-20 mm to keep at least two feet loaded at any stroke
    phase
- name: trunk bend radius
  min: null
  max: null
  unit: mm
  note: demonstrated inside a curved plastic tube; radius not stated
references:
- doi: 10.1016/j.sna.2020.112398
  arxiv: null
  title: Multi-material 3D printing of caterpillar-inspired soft crawling robots with
    the pneumatically bellow-type body and anisotropic friction feet
  year: 2020
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: Third variant of the directional-friction skin already held by pad_scales /
  blk_snake_scale; distinct in geometry (discrete asymmetric feet, not a continuous
  ridge or bristle field) and in that anchoring is a shape effect, so it prints in
  one hard TPU part with no hinges. The review supports the same soft-plus-stiff-domain
  logic for insect cuticle. bio_scale_mm [2,15] is our estimate of a proleg-scale
  foot; neither source states organism or foot dimensions. print_scale_mm [10,35]
  for a printed foot/pad segment that bolts to a fingertip.
provenance:
  query: printed soft skin anisotropic friction gripper
  seed: s064
  source: s2
  worker: s064
  batch: 1
---

# Caterpillar asymmetric-friction foot array

Organism: Lepidoptera larvae (caterpillars).

Structure. A caterpillar grips with a few discrete stubby feet spaced along a soft extensible body, each foot ending in a ring of tiny gripping setae. Sheng et al. render this as one directly printed body with a pneumatic bellows trunk, two end caps and twelve discrete feet whose cross-sectional shape is the design variable.

Function. The feet hold the substrate while the body lengthens and let go as it shortens, so the larva crawls and can hang inside curved tubes without leg steering. The printed version walked with a periodic pneumatic gait through a curved plastic tube.

Mechanism. An asymmetric foot cross-section is compliant and low-grip when slid one way and stiff and high-grip when loaded the other, so a single passive element supplies two friction levels. Body and feet act as a passive mechanical synergy: extension of the bellows loads the feet in their catching direction only.

Scale: organism 2 to 15 mm; proposed brick 10 to 35 mm.

Other print evidence (not FDM):
- Multi-material directly 3D printed soft crawler (bellows body, 12 anisotropic friction feet, two end caps; printer, materials and process family not stated in the abstract), Sheng 2020

References:
- Multi-material 3D printing of caterpillar-inspired soft crawling robots with the pneumatically bellow-type body and anisotropic friction feet (2020), doi:10.1016/j.sna.2020.112398
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Third variant of the directional-friction skin already held by pad_scales / blk_snake_scale; distinct in geometry (discrete asymmetric feet, not a continuous ridge or bristle field) and in that anchoring is a shape effect, so it prints in one hard TPU part with no hinges. The review supports the same soft-plus-stiff-domain logic for insect cuticle. bio_scale_mm [2,15] is our estimate of a proleg-scale foot; neither source states organism or foot dimensions. print_scale_mm [10,35] for a printed foot/pad segment that bolts to a fingertip.
