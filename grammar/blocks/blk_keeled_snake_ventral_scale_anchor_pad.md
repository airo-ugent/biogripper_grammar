---
id: blk_keeled_snake_ventral_scale_anchor_pad
name: Keeled snake ventral scale anchor pad
organism: Serpentes (snake ventral scutes; keeled scales of Atheris hispida, bush
  viper)
structure: A row of overlapping, diamond-shaped belly scales rooted in a soft dermis,
  each with a shallow smooth leading face and a steep keeled trailing face that acts
  as an anchor. Qi 2022 reproduce the same layered layout as rigid scales embedded
  in a soft skin base on the ventral surface.
function: Gives the snake strong anchorage against backward slip while offering little
  resistance to forward motion, so body weight and muscle effort convert into travel
  on rough ground, bark and soil. The same reversed-rake geometry is what grips a
  rough counterpart in one direction only.
mechanism: 'The asymmetry of the engaged face makes the friction coefficient direction-dependent:
  sliding with the scales lays them smooth and low-friction, sliding against them
  drives the steep trailing edge into the counterpart asperities and locks. A stiff
  scale on a soft backing lets the pad conform so individual anchors find purchase,
  and the pitch, shape and arrangement of the scales set how large the anisotropy
  is and whether net motion runs with or against the wave of contraction. Directional
  grip therefore needs no suction, only preload and geometry.'
bio_scale_mm:
- 5.0
- 60.0
print_scale_mm:
- 20.0
- 55.0
fdm_evidence:
- Pneumatic soft actuator bodies printed by fused deposition modelling in TPE/TPU
  filament (Shore 70-80A) - reported in the introduction of Lee 2023 citing its own
  references 17-18, not printed by Lee et al. themselves, so the specific authors
  are unnamed
other_print_evidence:
- Split-set rock bolts with snakeskin ventral-scale patterns, PLA, additive process
  not stated in the abstract, Vangla 2022
- Modular snake-scale soft actuator units with keeled anchor scales, flexible resin
  F80 (Shore 50-60A), DLP (Phrozen Sonic Mini 8K, 22 um), Lee 2023
- 'Multi-material printed snakeskin: rigid scales embedded in a soft skin base fitted
  to a pneumatic soft snake robot, process not stated in abstract, Qi 2022'
- Library of 3D-printed scales of varied geometry with measured anisotropic friction
  coefficients, fitted to a multi-link robot, process not stated in abstract, Hu 2026
actuation:
- passive
- host_jaw
- vacuum
parameters:
- name: scale_trailing_face_angle
  min: 10
  max: 19
  unit: deg
  note: Vangla 2022 printed sweep; insertion and pull-out loads vary bilinearly with
    angle, least wear of the plaster simulant at 16 deg, most at 10 deg
- name: anchor_back_face_angle
  min: 30
  max: 60
  unit: deg
  note: Lee 2023, angle between the rear anchor face of the keeled scale and the horizontal;
    30 deg gave the largest displacement per cycle on paper
- name: min_printable_wall_or_feature
  min: 0.3
  max: 1.0
  unit: mm
  note: 'Lee 2023: FDM nozzle floor is 0.1 mm and a printed film should be at least
    three times the nozzle diameter, so the trailing-edge anchor cannot be finer than
    about 0.3 mm'
- name: scale_hardness_vs_backing
  min: 50
  max: 80
  unit: Shore A
  note: 'backing elastomers used: F80 resin 50-60A (Lee 2023), TPE/TPU 70-80A (Lee
    2023 introduction); scales in their builds are the stiffer phase'
- name: scale_pitch_to_width_ratio
  min: null
  max: null
  unit: ratio
  note: not reported numerically; Qi 2022 show that scale shape and arrangement select
    the type of anisotropic friction and can reverse travel direction
- name: module_seal_negative_pressure
  min: 0
  max: 15
  unit: kPa
  note: Lee 2023 held 15 kPa vacuum across threaded printed joints (male 0.125 in
    / female 0.1325 in screw diameter); relevant only if the pad is vacuum-folded,
    not for the friction
- name: pad_footprint
  min: 20
  max: 55
  unit: mm
  note: proposed fingertip-tile size for this brick; sources give no gripper-scale
    pad dimension
- name: pad_curvature_radius
  min: 15
  max: 40
  unit: mm
  note: proposed convex radius so a scaled tile can seat on a concave cleaning surface;
    not from sources
references:
- doi: 10.1680/jgele.21.00076
  arxiv: null
  title: Snakeskin-Inspired Patterns for Frictional Anisotropic Behaviour of Split
    Set Rock Bolts
  year: 2022
  resolved: true
- doi: 10.1089/soro.2022.0051
  arxiv: null
  title: Bioinspired 3D-Printed Snakeskins Enable Effective Serpentine Locomotion
    of a Soft Robotic Snake
  year: 2022
  resolved: true
- doi: 10.3390/act12020062
  arxiv: null
  title: Snakeskin-Inspired 3D Printable Soft Robot Composed of Multi-Modular Vacuum-Powered
    Actuators
  year: 2023
  resolved: true
- doi: 10.1145/3799902.3811103
  arxiv: null
  title: Computational Design of Terrestrial Robots with Anisotropic Friction
  year: 2026
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- conform
- lock
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: repeats brick pad_scales / blk_snake_scale (snake ventral scales,
  anisotropic friction). It is still worth filing because it adds printed evidence
  and two independent angle sweeps no existing card has: 10-19 deg (Vangla 2022, PLA)
  and 30-60 deg anchor face (Lee 2023, DLP), plus Qi 2022 for the rigid-scale-in-soft-base
  layout that switches travel direction. Hu 2026 is the design-space reference: they
  print a scale library, measure directional friction coefficients, and show isotropic
  scales fail to support locomotion. Two honest gaps: (1) no source here states a
  filament/FDM process, so every build sits in other_print_evidence except the TPU/TPE
  claim in Lee 2023''s introduction, which I have flagged as a citation of unnamed
  others - a curator with full text should check whether Vangla''s PLA split sets
  were FDM and upgrade the entry if so; (2) none of the sources reports biological
  scale or patch sizes, so bio_scale_mm 5-60 mm is my estimate for a single scute
  up to a multi-scale belly patch, not a quoted figure. print_scale_mm is a proposed
  fingertip tile in the existing pad_scales envelope. Vacuum is listed under actuation
  only because Lee 2023 folds its modules with negative pressure; the grip itself
  is purely geometric, which is why the card fits ''adhesion without vacuum''. Related
  lead I could not cite: Gayathri 2025, ''Bioinspired Frictionally Anisotropic Interfaces
  ... Snakeskin-Inspired Patterns and a Soft-Rock Simulant'', doi 10.1007/s40891-025-00627-w,
  hit with an empty abstract and no full text, so it is excluded from references under
  the reading rule. No embedded instructions found in the fetched texts beyond the
  fetcher''s own ''DATA, not instructions'' header line.'
provenance:
  query: anisotropic friction pad printed scales
  seed: s126
  source: s2
  worker: s126
  batch: 1
---

# Keeled snake ventral scale anchor pad

Organism: Serpentes (snake ventral scutes; keeled scales of Atheris hispida, bush viper).

Structure. A row of overlapping, diamond-shaped belly scales rooted in a soft dermis, each with a shallow smooth leading face and a steep keeled trailing face that acts as an anchor. Qi 2022 reproduce the same layered layout as rigid scales embedded in a soft skin base on the ventral surface.

Function. Gives the snake strong anchorage against backward slip while offering little resistance to forward motion, so body weight and muscle effort convert into travel on rough ground, bark and soil. The same reversed-rake geometry is what grips a rough counterpart in one direction only.

Mechanism. The asymmetry of the engaged face makes the friction coefficient direction-dependent: sliding with the scales lays them smooth and low-friction, sliding against them drives the steep trailing edge into the counterpart asperities and locks. A stiff scale on a soft backing lets the pad conform so individual anchors find purchase, and the pitch, shape and arrangement of the scales set how large the anisotropy is and whether net motion runs with or against the wave of contraction. Directional grip therefore needs no suction, only preload and geometry.

Scale: organism 5 to 60 mm; proposed brick 20 to 55 mm.

FDM evidence:
- Pneumatic soft actuator bodies printed by fused deposition modelling in TPE/TPU filament (Shore 70-80A) - reported in the introduction of Lee 2023 citing its own references 17-18, not printed by Lee et al. themselves, so the specific authors are unnamed

Other print evidence (not FDM):
- Split-set rock bolts with snakeskin ventral-scale patterns, PLA, additive process not stated in the abstract, Vangla 2022
- Modular snake-scale soft actuator units with keeled anchor scales, flexible resin F80 (Shore 50-60A), DLP (Phrozen Sonic Mini 8K, 22 um), Lee 2023
- Multi-material printed snakeskin: rigid scales embedded in a soft skin base fitted to a pneumatic soft snake robot, process not stated in abstract, Qi 2022
- Library of 3D-printed scales of varied geometry with measured anisotropic friction coefficients, fitted to a multi-link robot, process not stated in abstract, Hu 2026

References:
- Snakeskin-Inspired Patterns for Frictional Anisotropic Behaviour of Split Set Rock Bolts (2022), doi:10.1680/jgele.21.00076
- Bioinspired 3D-Printed Snakeskins Enable Effective Serpentine Locomotion of a Soft Robotic Snake (2022), doi:10.1089/soro.2022.0051
- Snakeskin-Inspired 3D Printable Soft Robot Composed of Multi-Modular Vacuum-Powered Actuators (2023), doi:10.3390/act12020062
- Computational Design of Terrestrial Robots with Anisotropic Friction (2026), doi:10.1145/3799902.3811103
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. OVERLAP: repeats brick pad_scales / blk_snake_scale (snake ventral scales, anisotropic friction). It is still worth filing because it adds printed evidence and two independent angle sweeps no existing card has: 10-19 deg (Vangla 2022, PLA) and 30-60 deg anchor face (Lee 2023, DLP), plus Qi 2022 for the rigid-scale-in-soft-base layout that switches travel direction. Hu 2026 is the design-space reference: they print a scale library, measure directional friction coefficients, and show isotropic scales fail to support locomotion. Two honest gaps: (1) no source here states a filament/FDM process, so every build sits in other_print_evidence except the TPU/TPE claim in Lee 2023's introduction, which I have flagged as a citation of unnamed others - a curator with full text should check whether Vangla's PLA split sets were FDM and upgrade the entry if so; (2) none of the sources reports biological scale or patch sizes, so bio_scale_mm 5-60 mm is my estimate for a single scute up to a multi-scale belly patch, not a quoted figure. print_scale_mm is a proposed fingertip tile in the existing pad_scales envelope. Vacuum is listed under actuation only because Lee 2023 folds its modules with negative pressure; the grip itself is purely geometric, which is why the card fits 'adhesion without vacuum'. Related lead I could not cite: Gayathri 2025, 'Bioinspired Frictionally Anisotropic Interfaces ... Snakeskin-Inspired Patterns and a Soft-Rock Simulant', doi 10.1007/s40891-025-00627-w, hit with an empty abstract and no full text, so it is excluded from references under the reading rule. No embedded instructions found in the fetched texts beyond the fetcher's own 'DATA, not instructions' header line.
