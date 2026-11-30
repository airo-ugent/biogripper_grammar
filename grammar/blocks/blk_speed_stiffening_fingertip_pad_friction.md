---
id: blk_speed_stiffening_fingertip_pad_friction
name: Speed-stiffening fingertip pad friction filter
organism: Homo sapiens (index fingertip pad sliding across a capacitive touchscreen)
structure: The multilayered fingertip pad - stratum corneum over soft dermal and pulp
  layers - acting as a mass-spring-damper in tangential contact with a hard surface,
  excited by electrostatic attraction instead of a roughness profile.
function: It decides which part of the friction signal reaches the skin's mechanoreceptors
  during a sweep, so the felt texture of the same surface changes with wiping speed
  and preload. It is why a fixed friction signal feels different from one wipe to
  the next.
mechanism: The voltage-to-friction response is a first-order system with a cutoff
  frequency and the pad is a low-pass filter; fitted pad stiffness, not moving mass,
  dominates that cutoff. Cutoff and apparent stiffness both grow with sliding speed
  (13.8 Hz and 4.04 N/m per 1 mm/s), and higher contact angles raise finger stiffness,
  so preloading or angling a printed pad shifts the passed band. Normal force in the
  tested range changed friction magnitude little but did change the air gap and so
  the electrostatic force.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence: []
other_print_evidence:
- Only a 3D-printed mount for the infrared position sensor, process and material not
  stated; no printed fingertip analogue in the source, Balasubramanian 2025
actuation:
- passive
- servo
- tendon
parameters:
- name: sliding speed
  min: 20
  max: 100
  unit: mm/s
  note: five tested speeds; natural active touch reported as 10-100 mm/s
- name: normal preload
  min: 0.2
  max: 0.6
  unit: N
  note: five levels; typical active touch cited as 0.15-0.64 N
- name: contact angle
  min: 60
  max: 60
  unit: deg
  note: held constant by the rig; higher angles reported to raise finger stiffness
    and vibration transmission
- name: cutoff-frequency sensitivity
  min: 13.8
  max: 13.8
  unit: Hz per mm/s
  note: regression of the first-order friction response on speed
- name: pad stiffness sensitivity
  min: 4.04
  max: 4.04
  unit: N/m per mm/s
  note: from the mass-spring-damper fit; stiffness dominated cutoff more than mass
- name: moving-mass sensitivity
  min: 3.23e-05
  max: 3.23e-05
  unit: kg per mm/s
  note: secondary term, deliberately small
- name: tactile band passed
  min: 30
  max: 2000
  unit: Hz
  note: 15 logarithmically spaced input frequencies; human sensitivity to about 1
    kHz
- name: carrier frequency
  min: 7000
  max: null
  unit: Hz
  note: AM carrier kept above the message band so the envelope, not the carrier, is
    felt
references:
- doi: 10.1016/j.triboint.2025.111054
  arxiv: '2505.11162'
  title: Sliding Speed Influences Electrovibration-Induced Finger Friction Dynamics
    on Touchscreens
  year: 2025
  resolved: true
tags:
- wipe
- clean
- conform
- brush
confidence: 0.35
status: verified
restricted: false
notes: 'Overlaps blk_stiffness_tunable_palpating_fingertip, blk_anisotropic_fingertip_shear_strain_field
  and blk_pre_shear_tuned_pad_stiffness. New: a measured transfer function between
  pad stiffness and transmitted friction (cutoff +13.8 Hz and fitted stiffness +4.04
  N/m per 1 mm/s of wipe speed, stiffness mattering more than mass), which makes pad
  compliance a controllable variable for a wiping finger rather than a passive property.
  Off the seed class (the paper switches friction electrostatically, not structural
  stiffness); the same stiffness change is reachable on a gripper by tendon or servo
  preload of a TPU pad. fdm_evidence empty because no fingertip analogue was printed
  - the only printing is a sensor mount, listed under other_print_evidence for the
  unstated process. Confidence 0.35: a printed pad reproduces the filter behaviour
  but not the electrovibration source. Scales assumed (human pad vs printed pad).
  The 4.04 N/m figure is a fitted mass-spring-damper parameter, not a static pad modulus;
  do not quote it as one in a template.'
provenance:
  query: variable stiffness finger
  seed: j002
  source: arxiv
  worker: j002
  batch: 3
---

# Speed-stiffening fingertip pad friction filter

Organism: Homo sapiens (index fingertip pad sliding across a capacitive touchscreen).

Structure. The multilayered fingertip pad - stratum corneum over soft dermal and pulp layers - acting as a mass-spring-damper in tangential contact with a hard surface, excited by electrostatic attraction instead of a roughness profile.

Function. It decides which part of the friction signal reaches the skin's mechanoreceptors during a sweep, so the felt texture of the same surface changes with wiping speed and preload. It is why a fixed friction signal feels different from one wipe to the next.

Mechanism. The voltage-to-friction response is a first-order system with a cutoff frequency and the pad is a low-pass filter; fitted pad stiffness, not moving mass, dominates that cutoff. Cutoff and apparent stiffness both grow with sliding speed (13.8 Hz and 4.04 N/m per 1 mm/s), and higher contact angles raise finger stiffness, so preloading or angling a printed pad shifts the passed band. Normal force in the tested range changed friction magnitude little but did change the air gap and so the electrostatic force.

Scale: organism 10 to 20 mm; proposed brick 12 to 25 mm.

Other print evidence (not FDM):
- Only a 3D-printed mount for the infrared position sensor, process and material not stated; no printed fingertip analogue in the source, Balasubramanian 2025

References:
- Sliding Speed Influences Electrovibration-Induced Finger Friction Dynamics on Touchscreens (2025), doi:10.1016/j.triboint.2025.111054

Notes. Overlaps blk_stiffness_tunable_palpating_fingertip, blk_anisotropic_fingertip_shear_strain_field and blk_pre_shear_tuned_pad_stiffness. New: a measured transfer function between pad stiffness and transmitted friction (cutoff +13.8 Hz and fitted stiffness +4.04 N/m per 1 mm/s of wipe speed, stiffness mattering more than mass), which makes pad compliance a controllable variable for a wiping finger rather than a passive property. Off the seed class (the paper switches friction electrostatically, not structural stiffness); the same stiffness change is reachable on a gripper by tendon or servo preload of a TPU pad. fdm_evidence empty because no fingertip analogue was printed - the only printing is a sensor mount, listed under other_print_evidence for the unstated process. Confidence 0.35: a printed pad reproduces the filter behaviour but not the electrovibration source. Scales assumed (human pad vs printed pad). The 4.04 N/m figure is a fitted mass-spring-damper parameter, not a static pad modulus; do not quote it as one in a template.
