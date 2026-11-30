---
id: blk_directional_friction_self_aligns_pushed
name: Directional friction self-aligns pushed sheets
organism: None in source (a robot arm pushing a block over plywood, ABS, Delrin and
  polyurethane); snake ventral-scale friction is the nearest biological analogue and
  is already held as pad_scales
structure: A pad or backing face whose coefficient of friction has one or two easy
  axes, worked by repeated straight strokes against a sheet, film or cloth that is
  free to rotate.
function: Repeated strokes drive the object to a fixed heading instead of scattering
  it, which is the difference between a predictable wipe and a wandering one, and
  they make the outcome of a push deterministic rather than stochastic.
mechanism: Friction torque depends on heading relative to the easy axis, so most headings
  are unstable and a push-and-return cycle funnels the object into a stable direction;
  the authors reproduce the apparently multimodal, stochastic spread of a 2000-push
  dataset with a deterministic anisotropic law plus the biased initial conditions
  that cycle creates. Near-isotropic polyurethane showed no stable heading and its
  orientation kept drifting, while plywood, ABS and Delrin locked onto one or two
  directions and wore visible tracks under the repeated pushes. The practical consequence
  for a gripper is that a patterned face will steer a compliant sheet into a known
  orientation on a straight stroke, whereas a plain soft pad will not.
bio_scale_mm:
- 50.0
- 200.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- passive
parameters:
- name: stroke length
  min: 150
  max: 150
  unit: mm
  note: the push distance of the analysed dataset
- name: stroke speed
  min: 20
  max: 20
  unit: mm/s
  note: as collected in the analysed dataset
- name: number of cycles
  min: 1
  max: 2000
  unit: '-'
  note: convergence is a cycle effect; ABS sat on one heading for roughly 150 cycles
    before jumping to a second stable direction
- name: stable heading count
  min: 0
  max: 2
  unit: '-'
  note: plywood one, ABS at least two, Delrin one (less stable), polyurethane none
- name: friction anisotropy magnitude
  min: null
  max: null
  unit: '-'
  note: the fitted law is a curve of mu versus heading; no hard/easy ratio is given
    in the extract
- name: eccentricity of the return drag point
  min: null
  max: null
  unit: mm
  note: the off-centre drag ring that closes the push-pull loop in the experiment;
    the mechanism needs both half-strokes
- name: wear drift
  min: null
  max: null
  unit: '-'
  note: ABS and Delrin friction shifted measurably after hundreds of pushes in the
    same track, which is a re-calibration requirement for a printed TPU face
references:
- doi: 10.1109/lra.2018.2851026
  arxiv: '1802.10089'
  title: 'Friction Variability in Planar Pushing Data: Anisotropic Friction and Data-collection
    Bias'
  year: 2018
  resolved: true
tags:
- wipe
- grasp
- lock
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Full text read (truncated at ~20k characters, before the model equations),
  but the extracted tables lost their column headers to the HTML conversion, so I
  quote the qualitative comparison (anisotropic fit closely reproduces the observed
  heading histograms, an isotropic homogeneous Coulomb law cannot) rather than per-material
  RMSEs. bio_scale_mm is the source''s sliding workspace, not an organism; print_scale_mm
  is my choice for a palm or pad face that drags a sheet. Overlap: blk_passive_self_aligning_wiper_wrist_pad
  (self-alignment by geometry rather than by friction), blk_bristle_layout_switches_translation_to_spin,
  blk_pre_grasp_sliding_of_a_thin_sheet, blk_substrate_anvil_wedge_grasp_of_limp_sheets,
  pad_scales. New for the library: it is the only brick in this class stated at MANIPULATION
  scale (heading convergence of a pushed object), and its negative result is the useful
  half - a near-isotropic polyurethane interface produced no stable direction, so
  an untextured soft TPU pad cannot be expected to self-align a cloth. It also carries
  a method warning for our own data collection: any repeated push-pull friction dataset
  will be biased toward the anisotropic easy directions. No printing process is stated
  for any of the four materials (ABS is named only as a material), so nothing goes
  in fdm_evidence even though printed objects are plausible there.'
provenance:
  query: anisotropic friction
  seed: g005
  source: arxiv
  worker: g005
  batch: 3
---

# Directional friction self-aligns pushed sheets

Organism: None in source (a robot arm pushing a block over plywood, ABS, Delrin and polyurethane); snake ventral-scale friction is the nearest biological analogue and is already held as pad_scales.

Structure. A pad or backing face whose coefficient of friction has one or two easy axes, worked by repeated straight strokes against a sheet, film or cloth that is free to rotate.

Function. Repeated strokes drive the object to a fixed heading instead of scattering it, which is the difference between a predictable wipe and a wandering one, and they make the outcome of a push deterministic rather than stochastic.

Mechanism. Friction torque depends on heading relative to the easy axis, so most headings are unstable and a push-and-return cycle funnels the object into a stable direction; the authors reproduce the apparently multimodal, stochastic spread of a 2000-push dataset with a deterministic anisotropic law plus the biased initial conditions that cycle creates. Near-isotropic polyurethane showed no stable heading and its orientation kept drifting, while plywood, ABS and Delrin locked onto one or two directions and wore visible tracks under the repeated pushes. The practical consequence for a gripper is that a patterned face will steer a compliant sheet into a known orientation on a straight stroke, whereas a plain soft pad will not.

Scale: organism 50 to 200 mm; proposed brick 60 to 150 mm.

References:
- Friction Variability in Planar Pushing Data: Anisotropic Friction and Data-collection Bias (2018), doi:10.1109/lra.2018.2851026

Notes. Full text read (truncated at ~20k characters, before the model equations), but the extracted tables lost their column headers to the HTML conversion, so I quote the qualitative comparison (anisotropic fit closely reproduces the observed heading histograms, an isotropic homogeneous Coulomb law cannot) rather than per-material RMSEs. bio_scale_mm is the source's sliding workspace, not an organism; print_scale_mm is my choice for a palm or pad face that drags a sheet. Overlap: blk_passive_self_aligning_wiper_wrist_pad (self-alignment by geometry rather than by friction), blk_bristle_layout_switches_translation_to_spin, blk_pre_grasp_sliding_of_a_thin_sheet, blk_substrate_anvil_wedge_grasp_of_limp_sheets, pad_scales. New for the library: it is the only brick in this class stated at MANIPULATION scale (heading convergence of a pushed object), and its negative result is the useful half - a near-isotropic polyurethane interface produced no stable direction, so an untextured soft TPU pad cannot be expected to self-align a cloth. It also carries a method warning for our own data collection: any repeated push-pull friction dataset will be biased toward the anisotropic easy directions. No printing process is stated for any of the four materials (ABS is named only as a material), so nothing goes in fdm_evidence even though printed objects are plausible there.
