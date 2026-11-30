---
id: blk_radius_tuned_rolling_contact_low_drag
name: Radius-tuned rolling contact low drag
organism: 'None in the source (a billiard ball rolling in a printed cradle, a teaching
  experiment). Nearest biological model: the rolling femorotibial contact of a mammalian
  knee, where a larger radius cheapens the work of moving a limb.'
structure: Two printed circle sectors forming a track that a roller rides; the distance
  between the sectors changes the effective rolling radius without changing the roller.
function: A joint that rolls instead of slides returns most of its work and moves
  a limb cheaply; a wiping fingertip that rolls over a curved panel gets its reach
  and its normal force without dragging sliding friction behind every stroke.
mechanism: Free-decay video analysis of the stringless pendulum yields the eigenfrequency
  plus the viscous-drag and rolling-friction coefficients, and because the sector
  spacing is adjustable those coefficients can be mapped against rolling radius. Hanisch
  and Ziese 2021 found rolling resistance falls as radius increases, but not as a
  simple power law - the data suggest an exponential dependence - so enlarging the
  roller pays off quickly and then saturates.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence:
- pair of circle sectors used as a stringless-pendulum cradle for a rolling ball,
  3D printed - process and filament not stated in the abstract, Hanisch & Ziese 2021
actuation:
- passive
- host_jaw
parameters:
- name: roller_radius
  min: 20
  max: 40
  unit: mm
  note: proposal around the billiard-ball roller of the source; the paper states only
    that the coefficient falls exponentially with radius
- name: sector_spacing
  min: null
  max: null
  unit: mm
  note: the adjustable dial in the source - it sets the effective rolling radius;
    no range in the abstract
- name: sector_angle
  min: null
  max: null
  unit: deg
  note: arc of the printed circle sectors that carries the roller; not reported
- name: rolling_resistance_vs_radius
  min: null
  max: null
  unit: '-'
  note: exponential decrease, per the authors' fit - the reason to buy a bigger roller
    rather than a smoother one
references:
- doi: 10.1088/1361-6404/abf220
  arxiv: null
  title: Rolling friction in a 3D printed stringless pendulum
  year: 2021
  resolved: true
tags:
- wipe
- conform
- reach
- clean
confidence: 0.5
status: verified
restricted: false
notes: Thinnest card from this seed, kept for one transferable fact - the exponential
  radius law, which the existing roller bricks do not carry. Overlaps blk_load_switched_roller_and_pad_friction
  (the same roller-versus-pad switch in a fingertip, Lee et al. 2024) and the rolling_contact
  family (blk_rolling_contact_flexure_knee_hinge, blk_interphalangeal_rolling_and_gliding).
  No FDM evidence - the abstract says only '3D printed' - and the source is a physics-teaching
  measurement, not a gripper, so this should be merged into the roller brick rather
  than promoted on its own; a TPU roller under wipe load will deform and slide, which
  is the main doubt on printability.
provenance:
  query: variable friction fingertip 3D printed
  seed: g015
  source: s2
  worker: g015
  batch: 3
---

# Radius-tuned rolling contact low drag

Organism: None in the source (a billiard ball rolling in a printed cradle, a teaching experiment). Nearest biological model: the rolling femorotibial contact of a mammalian knee, where a larger radius cheapens the work of moving a limb..

Structure. Two printed circle sectors forming a track that a roller rides; the distance between the sectors changes the effective rolling radius without changing the roller.

Function. A joint that rolls instead of slides returns most of its work and moves a limb cheaply; a wiping fingertip that rolls over a curved panel gets its reach and its normal force without dragging sliding friction behind every stroke.

Mechanism. Free-decay video analysis of the stringless pendulum yields the eigenfrequency plus the viscous-drag and rolling-friction coefficients, and because the sector spacing is adjustable those coefficients can be mapped against rolling radius. Hanisch and Ziese 2021 found rolling resistance falls as radius increases, but not as a simple power law - the data suggest an exponential dependence - so enlarging the roller pays off quickly and then saturates.

Scale: organism 15 to 60 mm; proposed brick 30 to 100 mm.

Other print evidence (not FDM):
- pair of circle sectors used as a stringless-pendulum cradle for a rolling ball, 3D printed - process and filament not stated in the abstract, Hanisch & Ziese 2021

References:
- Rolling friction in a 3D printed stringless pendulum (2021), doi:10.1088/1361-6404/abf220

Notes. Thinnest card from this seed, kept for one transferable fact - the exponential radius law, which the existing roller bricks do not carry. Overlaps blk_load_switched_roller_and_pad_friction (the same roller-versus-pad switch in a fingertip, Lee et al. 2024) and the rolling_contact family (blk_rolling_contact_flexure_knee_hinge, blk_interphalangeal_rolling_and_gliding). No FDM evidence - the abstract says only '3D printed' - and the source is a physics-teaching measurement, not a gripper, so this should be merged into the roller brick rather than promoted on its own; a TPU roller under wipe load will deform and slide, which is the main doubt on printability.
