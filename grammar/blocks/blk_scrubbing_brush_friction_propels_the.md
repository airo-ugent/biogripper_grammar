---
id: blk_scrubbing_brush_friction_propels_the
name: Scrubbing brush friction propels the robot
organism: none; rotating scrubbing brush in contact with the cleaned surface under
  a mobile cleaning robot
structure: A mobile cleaning robot whose scrubbing brush load case is modelled with
  the LuGre dynamic friction law, i.e. the brush is treated as deflectable bristles
  with a pre-sliding stiffness rather than as a passive drag element.
function: Brush-surface friction contributes to forward propulsion instead of only
  resisting it, so the robot tracks its path with less input torque while the brush
  stays loaded.
mechanism: 'As the loaded bristles alternately stick and slip, the friction term acquires
  a sign that can be exploited: a sliding-mode controller with an unscented-Kalman
  state and parameter estimator computes that friction force and feeds it into the
  tracking law. The benefit is shown in numerical simulation only.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: bristle_rake_deg
  min: null
  max: null
  unit: deg
  note: the rake that would make brush drag propulsive; no value in the abstract
- name: brush_normal_load_n
  min: null
  max: null
  unit: N
  note: not reported in the abstract
- name: bristle_pre_sliding_stiffness
  min: null
  max: null
  unit: N/mm
  note: LuGre bristle stiffness parameter; value not given in the abstract
references:
- doi: 10.1109/ro-man46459.2019.8956312
  arxiv: null
  title: Tracking Control Incorporating Friction Estimation of a Cleaning Robot with
    a Scrubbing Brush
  year: 2019
  resolved: true
tags:
- brush
- wipe
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: pad_bristle (its source blk_bristle_layout_switches_translation_to
  already turns translation into spin) and pad_tread (blk_layer_ridge_directional_friction_face,
  blk_print_ridge_directional_friction_tread) - this card adds only the claim that
  a loaded brush can carry the robot forward, which is a control-side justification
  for raking printed bristles. Doubts: the propulsive-direction reading is my interpretation
  of ''the positive influence of brush friction on robot propulsion''; the abstract
  gives no force, no geometry, and results are numerical simulations, not measurements.
  No FDM or print statement of any kind, so the FDM gate for this mechanism class
  is unmet. bio_scale_mm and print_scale_mm are 0/null placeholders - the source reports
  no dimensions.'
provenance:
  query: dishwashing robot scrubbing
  seed: k008
  source: s2
  worker: k008
  batch: 4
---

# Scrubbing brush friction propels the robot

Organism: none; rotating scrubbing brush in contact with the cleaned surface under a mobile cleaning robot.

Structure. A mobile cleaning robot whose scrubbing brush load case is modelled with the LuGre dynamic friction law, i.e. the brush is treated as deflectable bristles with a pre-sliding stiffness rather than as a passive drag element.

Function. Brush-surface friction contributes to forward propulsion instead of only resisting it, so the robot tracks its path with less input torque while the brush stays loaded.

Mechanism. As the loaded bristles alternately stick and slip, the friction term acquires a sign that can be exploited: a sliding-mode controller with an unscented-Kalman state and parameter estimator computes that friction force and feeds it into the tracking law. The benefit is shown in numerical simulation only.

Scale: organism 0 to 0 mm; proposed brick 40 to 80 mm.

References:
- Tracking Control Incorporating Friction Estimation of a Cleaning Robot with a Scrubbing Brush (2019), doi:10.1109/ro-man46459.2019.8956312

Notes. Overlap: pad_bristle (its source blk_bristle_layout_switches_translation_to already turns translation into spin) and pad_tread (blk_layer_ridge_directional_friction_face, blk_print_ridge_directional_friction_tread) - this card adds only the claim that a loaded brush can carry the robot forward, which is a control-side justification for raking printed bristles. Doubts: the propulsive-direction reading is my interpretation of 'the positive influence of brush friction on robot propulsion'; the abstract gives no force, no geometry, and results are numerical simulations, not measurements. No FDM or print statement of any kind, so the FDM gate for this mechanism class is unmet. bio_scale_mm and print_scale_mm are 0/null placeholders - the source reports no dimensions.
