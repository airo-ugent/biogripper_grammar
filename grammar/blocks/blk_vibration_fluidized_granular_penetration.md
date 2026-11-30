---
id: blk_vibration_fluidized_granular_penetration
name: Vibration-fluidized granular penetration tip
organism: None reported (mechanically vibrated fingertip in granular media; Patel
  et al. as cited by Zhou et al. 2024)
structure: A tactile fingertip that drives its own mechanical vibration while it advances
  into a bed of loose grains, so the medium yields around the sensor instead of resisting
  it. It appears in this seed's paper only as prior art used to reach buried objects
  and identify them with a GelSight surface.
function: It lets a sensing tip penetrate deeper into a cluttered or granular bed
  than a non-vibrated tip of the same size, and thereby touch and classify an object
  that is still buried.
mechanism: 'The source claims only that vibration fluidizes the granular media and
  permits deeper penetration. The physical gloss is mine and not from the paper: cyclic
  loading collapses the force chains beside the penetrator so the grains flow past
  it and the lateral pressure drops. For a printed brick the mechanism is a vibrating
  spine or pad shell behind a compliant tip, with the tip kept replaceable.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- servo
- pneumatic
parameters:
- name: excitation frequency
  min: null
  max: null
  unit: Hz
  note: not given in the one clause this seed's paper devotes to the device
- name: excitation amplitude
  min: null
  max: null
  unit: mm
  note: not reported; would have to be swept in a template study
- name: bed depth penetrated
  min: null
  max: null
  unit: mm
  note: the source's rice-bed depth is one of the numerals lost in extraction
- name: tip diameter
  min: 5
  max: 15
  unit: mm
  note: proposed for a vibrating tip behind a replaceable pad
- name: grain size range of medium
  min: 2
  max: 8
  unit: mm
  note: proposed sweep spanning rice to coarse debris; no source values
references:
- doi: null
  arxiv: '2408.00610'
  title: In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper
  year: 2024
  resolved: true
tags:
- reach
- clean
- capture
confidence: 0.4
status: rejected
restricted: false
notes: 'Weakest card in the set and flagged as such: the whole mechanism rests on
  a single related-work clause in a paper I read, and the underlying Patel et al.
  study was not available to me, so no print evidence, no organism and no parameters
  can be honestly attached. It has no direct overlap with existing bricks - the nearest
  are blk_granular_jamming_growing_spine and blk_caddisfly_granular_case_armour, both
  of which use grains as structure rather than as a medium to penetrate. Kept because
  fluidizing a debris bed to retrieve something buried maps onto the cleaning mission
  (clearing a gap packed with particulate). Recommended follow-up for the orchestrator:
  fetch the Patel et al. vibration-fluidization paper directly if another seed can
  reach it. bio_scale_mm and print_scale_mm are proposals, not source figures.'
provenance:
  query: singulation scooping tactile
  seed: f01
  source: arxiv
  worker: f01
  batch: 2
---

# Vibration-fluidized granular penetration tip

Organism: None reported (mechanically vibrated fingertip in granular media; Patel et al. as cited by Zhou et al. 2024).

Structure. A tactile fingertip that drives its own mechanical vibration while it advances into a bed of loose grains, so the medium yields around the sensor instead of resisting it. It appears in this seed's paper only as prior art used to reach buried objects and identify them with a GelSight surface.

Function. It lets a sensing tip penetrate deeper into a cluttered or granular bed than a non-vibrated tip of the same size, and thereby touch and classify an object that is still buried.

Mechanism. The source claims only that vibration fluidizes the granular media and permits deeper penetration. The physical gloss is mine and not from the paper: cyclic loading collapses the force chains beside the penetrator so the grains flow past it and the lateral pressure drops. For a printed brick the mechanism is a vibrating spine or pad shell behind a compliant tip, with the tip kept replaceable.

Scale: organism 5 to 20 mm; proposed brick 15 to 40 mm.

References:
- In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper (2024), arXiv:2408.00610

Notes. Weakest card in the set and flagged as such: the whole mechanism rests on a single related-work clause in a paper I read, and the underlying Patel et al. study was not available to me, so no print evidence, no organism and no parameters can be honestly attached. It has no direct overlap with existing bricks - the nearest are blk_granular_jamming_growing_spine and blk_caddisfly_granular_case_armour, both of which use grains as structure rather than as a medium to penetrate. Kept because fluidizing a debris bed to retrieve something buried maps onto the cleaning mission (clearing a gap packed with particulate). Recommended follow-up for the orchestrator: fetch the Patel et al. vibration-fluidization paper directly if another seed can reach it. bio_scale_mm and print_scale_mm are proposals, not source figures.
