---
id: blk_monofilament_tendon_in_printed_canals
name: Monofilament tendon in printed canals
organism: Homo sapiens (finger flexor tendon gliding inside the digital canal)
structure: 'A printed multi-link digit: segmented phalanges on rotational joints with
  a channel cast through them, carrying one nylon monofilament from a base servo to
  the fingertip. Passive elastic force, not an antagonistic cable, returns the finger
  when tension is released.'
function: Converts one rotary servo stroke into flexion of the whole phalanx chain
  while keeping the cable guided, so five independent servos produce open hand, fist,
  pinch, grab, point and half-flexion gestures.
mechanism: The servo pulls the line; the canal walls hold its path along the segments
  and the smooth monofilament keeps that path low-friction, so no slack or breakage
  appeared even with all five servos switching in parallel. Joint angle is set by
  a three-band servo calibration (about 90 deg open, 45 deg half-flexed, 0 deg closed)
  tried out by eye, repeatable to about 5 deg. The loop is open, so the same command
  yields a different posture once the fingertip meets an object.
bio_scale_mm:
- 68.9
- 69.3
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Prosthetic hand structure and finger components printed in PLA, process unstated
  (named only as additive manufacturing), Kohli et al. 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon diameter
  min: 0.52
  max: 0.52
  unit: mm
  note: nylon monofilament fishing line, chosen for tensile strength, some elasticity
    and a low-friction surface
- name: tendon breaking force
  min: 22
  max: 22
  unit: kg
  note: 48.7 lb; peak motor load stayed inside it
- name: servo calibration bands
  min: 0
  max: 90
  unit: deg
  note: 0 fully closed, 45 half-flexed, 90 fully extended
- name: angular tolerance of a commanded posture
  min: -5
  max: 5
  unit: deg
  note: from servo response scatter and tendon tension
- name: finger length
  min: 68.9
  max: 69.3
  unit: mm
  note: mean for men and women, Grant Medical College series cited by the paper
- name: hand length
  min: 161.9
  max: 186.2
  unit: mm
  note: women to men; mean about 179 mm, used to scale the printed digits 1:1
- name: hand breadth
  min: 82.2
  max: 82.2
  unit: mm
  note: mean, sets the palm width a finger-row brick must bolt to
- name: full five-finger flexion time
  min: 7
  max: 8
  unit: s
  note: sequence time at 5 V, 5 A on five MG996R high-torque servos
references:
- doi: null
  arxiv: '2608.25222'
  title: Development of a Voice-Controlled Tendon-Driven Bionic Hand
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.88
status: merged
restricted: false
notes: 'Overlaps blk_finger_flexor_sheath_annular_pulleys, blk_fibrous_flexor_tendon_sheath
  and blk_carpal_tunnel_tendon_guide, which are anatomy cards with no print evidence;
  this card''s value is a printed, servo-driven instance plus a specific cable spec
  (0.52 mm nylon monofilament, 22 kg) and a three-position calibration recipe. The
  print evidence sits in other_print_evidence, not fdm_evidence, on purpose: PLA is
  named but the source never says filament or FDM, and the rule forbids inferring
  the process. Recorded doubts: no joint or force feedback, so grip force cannot adapt
  and the authors report slippage and inconsistent grip across objects; filament fatigue
  and elongation were not measured.'
provenance:
  query: servo tendon hand
  seed: v011
  source: arxiv
  worker: v011
  batch: 2
---

# Monofilament tendon in printed canals

Organism: Homo sapiens (finger flexor tendon gliding inside the digital canal).

Structure. A printed multi-link digit: segmented phalanges on rotational joints with a channel cast through them, carrying one nylon monofilament from a base servo to the fingertip. Passive elastic force, not an antagonistic cable, returns the finger when tension is released.

Function. Converts one rotary servo stroke into flexion of the whole phalanx chain while keeping the cable guided, so five independent servos produce open hand, fist, pinch, grab, point and half-flexion gestures.

Mechanism. The servo pulls the line; the canal walls hold its path along the segments and the smooth monofilament keeps that path low-friction, so no slack or breakage appeared even with all five servos switching in parallel. Joint angle is set by a three-band servo calibration (about 90 deg open, 45 deg half-flexed, 0 deg closed) tried out by eye, repeatable to about 5 deg. The loop is open, so the same command yields a different posture once the fingertip meets an object.

Scale: organism 68.9 to 69.3 mm; proposed brick 60 to 100 mm.

Other print evidence (not FDM):
- Prosthetic hand structure and finger components printed in PLA, process unstated (named only as additive manufacturing), Kohli et al. 2026

References:
- Development of a Voice-Controlled Tendon-Driven Bionic Hand (2026), arXiv:2608.25222

Notes. Overlaps blk_finger_flexor_sheath_annular_pulleys, blk_fibrous_flexor_tendon_sheath and blk_carpal_tunnel_tendon_guide, which are anatomy cards with no print evidence; this card's value is a printed, servo-driven instance plus a specific cable spec (0.52 mm nylon monofilament, 22 kg) and a three-position calibration recipe. The print evidence sits in other_print_evidence, not fdm_evidence, on purpose: PLA is named but the source never says filament or FDM, and the rule forbids inferring the process. Recorded doubts: no joint or force feedback, so grip force cannot adapt and the authors report slippage and inconsistent grip across objects; filament fatigue and elongation were not measured.
