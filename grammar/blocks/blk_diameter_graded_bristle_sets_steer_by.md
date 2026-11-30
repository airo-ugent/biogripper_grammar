---
id: blk_diameter_graded_bristle_sets_steer_by
name: Diameter-graded bristle sets steer by frequency
organism: 'No organism: synthetic bristle-bot leg arrays (annelid setae and arthropod
  leg bristles as analogue)'
structure: Two sets of elastic bristle legs under one body, deliberately different
  from each other - different bristle diameter (Hao 2020) or a different number of
  legs per side (Supik 2023). Printed versions are one-piece bases with six or more
  conical legs, feature sizes down to 400 micrometers, carrying a vibrating element
  (PZT block, internal eccentric mass, or an embedded permanent magnet).
function: In the robots it turns one vertical vibration frequency into a chosen heading
  - forward, backward, left, right, or any direction between them - with no on-board
  electronics or steering linkages. The biological reading is a bristled appendage
  whose two flanks grip differently and so travel preferentially one way.
mechanism: Bristle stiffness rises steeply with diameter, so a modest diameter difference
  puts the two leg sets at different resonances; driving near one set's resonance
  makes that side slip-stick differently from the other and the net friction vector
  yaws the body (Hao, Supik). Gandra's slip-stick model shows the same array geometry
  also sets the whole locomotion regime - stick-slip, pure slip, reversal of travel
  direction, or lift-off and hopping - purely as a function of forcing frequency,
  so the bristle layout is doing the work a controller would otherwise do.
bio_scale_mm:
- 0.4
- 12.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Six-leg bristle-bot base printed in one fabrication step by two-photon polymerisation
  lithography, 2 x 1.87 x 0.8 mm, 5 mg, Kim 2019
- Micro bristle robots with bristle feature sizes down to 400 micrometers, 3D printed,
  process not stated, 12 x 8 x 6 mm, Hao 2020
- Bristle-bots with body-embedded permanent magnets and unequal leg counts per side,
  3D printed, process not stated, Supik 2023
- Bristle-bot designs from surrogate-model optimisation printed and tested, process
  not stated, Shi 2023
actuation:
- other
parameters:
- name: fine-set bristle diameter
  min: 0.4
  max: 2
  unit: mm
  note: 400 micrometers is the smallest bristle feature printed in the seed (Hao 2020)
    and is the FDM floor
- name: coarse-set bristle diameter
  min: 1
  max: 4
  unit: mm
  note: sources require the two sets to differ in diameter but give no ratio; range
    proposed for TPU/PETG
- name: bristle length
  min: 2
  max: 15
  unit: mm
  note: not reported numerically; chosen to keep an FDM-printable aspect ratio
- name: legs per side
  min: 3
  max: 8
  unit: count
  note: Kim 2019 uses six legs; Supik 2023 steers by making the counts unequal per
    side
- name: body footprint (printed versions)
  min: 2
  max: 12
  unit: mm
  note: 'Kim 2019: 2 x 1.87 x 0.8 mm; Hao 2020: 12 x 8 x 6 mm'
- name: drive frequency
  min: 5
  max: 6300
  unit: Hz
  note: 6.3 kHz measured on the 5 mg micro-bot (Kim 2019), tunable by leg geometry;
    a 30-80 mm TPU pad resonates orders of magnitude lower, so use the bottom of this
    range
- name: asymmetry ratio between the two bristle sets
  min: null
  max: null
  unit: ratio
  note: sources state asymmetry is required (diameter or leg count) but never quantify
    it
references:
- doi: 10.1088/1361-6439/ab309b
  arxiv: null
  title: A 5 mg micro-bristle-bot fabricated by two-photon lithography
  year: 2019
  resolved: true
- doi: 10.1109/icra40945.2020.9196694
  arxiv: null
  title: 'Maneuver at Micro Scale: Steering by Actuation Frequency Control in Micro
    Bristle Robots'
  year: 2020
  resolved: true
- doi: 10.1109/lra.2023.3324881
  arxiv: null
  title: Magnetic Field-Driven Bristle-Bots
  year: 2023
  resolved: true
- doi: 10.1115/dscc2019-9018
  arxiv: null
  title: Dynamics of a Vibration Driven Bristlebot
  year: 2019
  resolved: true
- doi: 10.1109/iditr57726.2023.10145817
  arxiv: null
  title: Micro-Bristle Robot Design Via Different Surrogate Model Optimization Methods
  year: 2023
  resolved: true
tags:
- brush
- scrape
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle and pad_scales both encode direction in bristle/scale
  SHAPE; this card encodes it in bristle STIFFNESS (diameter and count), which is
  a free extra design axis for the same tip family and is not represented in the library.
  CHOSEN PRINT SCALE: 30-80 mm for a graded bristle plate on a fingertip, deliberately
  scaled up from the 2-12 mm printed robots because the gripper cannot carry an ant-sized
  pad. SCALE CAVEAT, and the reason confidence is 0.6 rather than higher: the printed
  evidence is all at 2-12 mm with 400 micrometer bristles driven at about 6.3 kHz,
  and resonance is scale-dependent, so at brick scale the two bristle sets separate
  in frequency far less and the selective steering weakens; what does survive scale-up
  is the cheaper effect - an asymmetric bristle plate that rakes harder one way under
  a low-frequency oscillation from the wrist. Every print in this group is two-photon
  polymerisation or an unstated process, so fdm_evidence is empty and bio_scale_mm
  here is the synthetic printed feature-to-body range, not an organism measurement
  (organism is honestly ''none'').'
provenance:
  query: bristlebot printed bristles locomotion
  seed: s089
  source: s2
  worker: s089
  batch: 1
---

# Diameter-graded bristle sets steer by frequency

Organism: No organism: synthetic bristle-bot leg arrays (annelid setae and arthropod leg bristles as analogue).

Structure. Two sets of elastic bristle legs under one body, deliberately different from each other - different bristle diameter (Hao 2020) or a different number of legs per side (Supik 2023). Printed versions are one-piece bases with six or more conical legs, feature sizes down to 400 micrometers, carrying a vibrating element (PZT block, internal eccentric mass, or an embedded permanent magnet).

Function. In the robots it turns one vertical vibration frequency into a chosen heading - forward, backward, left, right, or any direction between them - with no on-board electronics or steering linkages. The biological reading is a bristled appendage whose two flanks grip differently and so travel preferentially one way.

Mechanism. Bristle stiffness rises steeply with diameter, so a modest diameter difference puts the two leg sets at different resonances; driving near one set's resonance makes that side slip-stick differently from the other and the net friction vector yaws the body (Hao, Supik). Gandra's slip-stick model shows the same array geometry also sets the whole locomotion regime - stick-slip, pure slip, reversal of travel direction, or lift-off and hopping - purely as a function of forcing frequency, so the bristle layout is doing the work a controller would otherwise do.

Scale: organism 0.4 to 12 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Six-leg bristle-bot base printed in one fabrication step by two-photon polymerisation lithography, 2 x 1.87 x 0.8 mm, 5 mg, Kim 2019
- Micro bristle robots with bristle feature sizes down to 400 micrometers, 3D printed, process not stated, 12 x 8 x 6 mm, Hao 2020
- Bristle-bots with body-embedded permanent magnets and unequal leg counts per side, 3D printed, process not stated, Supik 2023
- Bristle-bot designs from surrogate-model optimisation printed and tested, process not stated, Shi 2023

References:
- A 5 mg micro-bristle-bot fabricated by two-photon lithography (2019), doi:10.1088/1361-6439/ab309b
- Maneuver at Micro Scale: Steering by Actuation Frequency Control in Micro Bristle Robots (2020), doi:10.1109/icra40945.2020.9196694
- Magnetic Field-Driven Bristle-Bots (2023), doi:10.1109/lra.2023.3324881
- Dynamics of a Vibration Driven Bristlebot (2019), doi:10.1115/dscc2019-9018
- Micro-Bristle Robot Design Via Different Surrogate Model Optimization Methods (2023), doi:10.1109/iditr57726.2023.10145817

Notes. OVERLAP: pad_bristle and pad_scales both encode direction in bristle/scale SHAPE; this card encodes it in bristle STIFFNESS (diameter and count), which is a free extra design axis for the same tip family and is not represented in the library. CHOSEN PRINT SCALE: 30-80 mm for a graded bristle plate on a fingertip, deliberately scaled up from the 2-12 mm printed robots because the gripper cannot carry an ant-sized pad. SCALE CAVEAT, and the reason confidence is 0.6 rather than higher: the printed evidence is all at 2-12 mm with 400 micrometer bristles driven at about 6.3 kHz, and resonance is scale-dependent, so at brick scale the two bristle sets separate in frequency far less and the selective steering weakens; what does survive scale-up is the cheaper effect - an asymmetric bristle plate that rakes harder one way under a low-frequency oscillation from the wrist. Every print in this group is two-photon polymerisation or an unstated process, so fdm_evidence is empty and bio_scale_mm here is the synthetic printed feature-to-body range, not an organism measurement (organism is honestly 'none').
