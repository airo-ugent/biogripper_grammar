---
id: blk_fdm_grown_pla_twining_anchor
name: FDM-grown PLA twining anchor
organism: Stem-twining climbers (Hattermann, Rowe et al. 2022 twiner category), mimicked
  by the FiloBot growing robot
structure: A tubular stem-like body built up from deposited thermoplastic layers,
  whose wall layout is set during deposition, plus a sensorised apical head that plots
  the material; the biological model is a self-supporting searcher shoot that later
  wraps a support.
function: Wraps a vertical support and uses it as an anchorage point, which escapes
  the mechanical stress of self-support, cuts construction energy and material, and
  lets the body cross voids and continue growing.
mechanism: Differential deposition of the molten bead tunes mass and stiffness along
  the body from three controls - melt temperature, plotting speed and feeding speed
  - so the same machine produces a light compliant fast-grown body that twines onto
  a support or a tougher dense body that self-supports across a gap. The body's continued
  apical growth then closes the helix around the support and keeps the wrap in tension,
  so holding force comes from the growth load rather than an actuator. Del Dottore
  et al. use this to climb vertical supports and to anchor before crossing a gap.
bio_scale_mm:
- 100.0
- 2500.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- FiloBot stem-like body printed at its own tip by fused deposition modelling in PLA
  thermoplastic filament, Del Dottore 2024
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: deposited layer height h
  min: null
  max: null
  unit: mm
  note: one of the three growth controls; figure reports it versus straight growth
    but the text I read gives no range
- name: deposited layer width w
  min: null
  max: null
  unit: mm
  note: paired with h to set wall density and mass
- name: extrusion temperature
  min: null
  max: null
  unit: degC
  note: tune T with the two speeds to switch between light and tough body
- name: plotting speed
  min: null
  max: null
  unit: mm/s
  note: sets differential deposition around the tube
- name: filament feed speed
  min: null
  max: null
  unit: mm/s
  note: sets material per layer
- name: achieved curvature radius r_c
  min: null
  max: null
  unit: mm
  note: bending produced by differential deposition over n layers
- name: searcher reach (gap span)
  min: 100
  max: 2500
  unit: mm
  note: source-reported range of maximum reach per climber species
- name: body stiffness class
  min: null
  max: null
  unit: null
  note: light-and-fast for twining versus tough-and-dense for self-support
references:
- doi: 10.1126/scirobotics.adi5908
  arxiv: null
  title: A growing soft robot with climbing plant-inspired adaptive behaviors for
    navigation in unstructured environments
  year: 2024
  resolved: true
- doi: 10.3389/ffgc.2022.836247
  arxiv: null
  title: 'Mind the Gap: Reach and Mechanical Diversity of Searcher Shoots in Climbing
    Plants'
  year: 2022
  resolved: true
tags:
- wrap
- adhere
- reach
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the mechanism itself repeats blk_twining_vine_helical_stem_wrap and
  blk_twining_stem_differential_growth_helix, and the growth mode repeats blk_tip_eversion_growth_of_vine_shoots.
  I kept it for the two things those cards do not have: a genuine FDM/filament evidence
  line (PLA, fused deposition modelling, Del Dottore 2024) and an explicit parameter
  set (temperature, plotting speed, feed speed) that maps onto a template which varies
  infill along one brick to grade stiffness. bio_scale_mm is source-reported as searcher-shoot
  reach, 0.1 to 2.5 m in Hattermann et al.; print_scale_mm [60, 150] is what a gripper-scale
  brick or grown segment can realistically be, so this brick is a down-scaled analogue,
  not a same-size copy. Confidence 0.6 because the anchorage depends on the growth
  action that closes the wrap - a static print gives the variable-stiffness tube but
  not the self-tightening.'
provenance:
  query: climbing plant hooks attachment mechanics
  seed: r122
  source: openalex
  worker: r122
  batch: 2
---

# FDM-grown PLA twining anchor

Organism: Stem-twining climbers (Hattermann, Rowe et al. 2022 twiner category), mimicked by the FiloBot growing robot.

Structure. A tubular stem-like body built up from deposited thermoplastic layers, whose wall layout is set during deposition, plus a sensorised apical head that plots the material; the biological model is a self-supporting searcher shoot that later wraps a support.

Function. Wraps a vertical support and uses it as an anchorage point, which escapes the mechanical stress of self-support, cuts construction energy and material, and lets the body cross voids and continue growing.

Mechanism. Differential deposition of the molten bead tunes mass and stiffness along the body from three controls - melt temperature, plotting speed and feeding speed - so the same machine produces a light compliant fast-grown body that twines onto a support or a tougher dense body that self-supports across a gap. The body's continued apical growth then closes the helix around the support and keeps the wrap in tension, so holding force comes from the growth load rather than an actuator. Del Dottore et al. use this to climb vertical supports and to anchor before crossing a gap.

Scale: organism 100 to 2500 mm; proposed brick 60 to 150 mm.

FDM evidence:
- FiloBot stem-like body printed at its own tip by fused deposition modelling in PLA thermoplastic filament, Del Dottore 2024

References:
- A growing soft robot with climbing plant-inspired adaptive behaviors for navigation in unstructured environments (2024), doi:10.1126/scirobotics.adi5908
- Mind the Gap: Reach and Mechanical Diversity of Searcher Shoots in Climbing Plants (2022), doi:10.3389/ffgc.2022.836247

Notes. Overlap: the mechanism itself repeats blk_twining_vine_helical_stem_wrap and blk_twining_stem_differential_growth_helix, and the growth mode repeats blk_tip_eversion_growth_of_vine_shoots. I kept it for the two things those cards do not have: a genuine FDM/filament evidence line (PLA, fused deposition modelling, Del Dottore 2024) and an explicit parameter set (temperature, plotting speed, feed speed) that maps onto a template which varies infill along one brick to grade stiffness. bio_scale_mm is source-reported as searcher-shoot reach, 0.1 to 2.5 m in Hattermann et al.; print_scale_mm [60, 150] is what a gripper-scale brick or grown segment can realistically be, so this brick is a down-scaled analogue, not a same-size copy. Confidence 0.6 because the anchorage depends on the growth action that closes the wrap - a static print gives the variable-stiffness tube but not the self-tightening.
