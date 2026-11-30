---
id: blk_graded_pressure_lip_for_soft_reversal
name: Graded-pressure lip for soft reversal
organism: none (flat wiper blade rubber strip, stroke-reversal edge)
structure: One elastomer lip on a spring rail whose unloaded profile is deliberately
  non-symmetric along the span, so the line pressure varies from point to point instead
  of being equal everywhere.
function: Makes the edge roll over progressively at the turn of each stroke instead
  of snapping in one knock, which cuts the impact force and the vertical vibration
  the whole blade then carries into the surface it is cleaning.
mechanism: 'At reversal the lip must invert, and a uniform band inverts everywhere
  at once, which is the loudest case. Introducing a spanwise pressure gradient makes
  the tilt start where pressure is lowest and march along the strip, so the same inversion
  is spread in time. Two blades built to the same procedure, one uniform and one non-uniform,
  were pressure-mapped and then run on a wiper rig: the non-uniform blade showed substantially
  smaller vertical vibration over the entire strip. Stick-slip is the companion loss
  mode - vibration peaks at stroke start and end, chatter sits at 7.65-7.85 Hz, reversal
  knock below 500 Hz and squeal near 1000 Hz, and higher contact force gives higher
  vibration.'
bio_scale_mm:
- 300.0
- 760.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: end_to_mid_pressure_ratio
  min: 1.0
  max: 1.5
  unit: '-'
  note: the quiet blade is the deliberately non-uniform one; set by the rail's unloaded
    profile
- name: stroke_speed
  min: 1.8
  max: 2.8
  unit: rad/s
  note: intermittent (1.8, 4 s idle) to fast (2.8); fastest gave most vibration and
    noise
- name: chatter_frequency
  min: 7.65
  max: 7.85
  unit: Hz
  note: rose monotonically with stroke speed
- name: reversal_noise_ceiling
  min: 0
  max: 500
  unit: Hz
  note: reversal knock is an impact below 500 Hz; running noise below 600 Hz
- name: squeal_frequency
  min: 1000
  max: 1000
  unit: Hz
  note: stick-slip squeal on the rising stroke, the most annoying component
- name: windscreen_tilt_deg
  min: 29
  max: 30
  unit: deg
  note: surface angle of the two tested cars; typical car sweep angle 67 deg
- name: blade_length_in
  min: 16
  max: 20
  unit: inch
  note: right/left pairs 18/16 and 20/17 on the tested cars
references:
- doi: 10.5050/ksnve.2012.22.10.974
  arxiv: null
  title: A Study on the Attenuation of Flip-over Vibration in the Flat Blade Windshield
    Wiper
  year: 2012
  resolved: true
- doi: 10.15282/ijame.16.1.2019.25.0487
  arxiv: null
  title: Dynamic Behaviour and Characteristics of Rubber Blade Car Performance
  year: 2019
  resolved: true
- doi: 10.11650/tjm/201206
  arxiv: null
  title: Geometric Analysis of the Vibration of Rubber Wiper Blade
  year: 2020
  resolved: true
- doi: 10.1088/1742-6596/3190/1/012020
  arxiv: null
  title: Surface-line contact TPA - Windscreen sensitivity on acoustic transfer at
    wiper blade positions
  year: 2026
  resolved: true
- doi: 10.14419/ijet.v7i3.17.16630
  arxiv: null
  title: Contact Force and Dynamic Behavior of Automobile Wiper Blade System
  year: 2018
  resolved: true
tags:
- wipe
- scrape
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'This is the reversal/noise control for the same brick family as cards 1 and
  2, kept separate because it is a different design target: card 1 optimises where
  the pressure goes, this one optimises when the lip flips. Lee 2012 (abstract in
  full, Korean and English) is the primary evidence: non-uniform press distribution
  introduced along the strip, gradual tilting-over induced, knocking force reduced,
  two blades developed and their pressure maps confirmed against intent, vertical
  vibration of the non-uniform blade substantially smaller than the uniform blade
  over the entire rubber strip; no numeric force or acceleration values appear in
  the abstract. Mohamad 2019 supplies the measured vibration side (7.65-7.85 Hz chatter,
  1.8-2.8 rad/s, squeal about 1000 Hz, reversal noise below 500 Hz, vibration highest
  at stroke start and end attributed to stick-slip and negative velocity-friction,
  higher blade stiffness in the afternoon giving larger amplitude, an aged hardened
  blade fluctuating where a new blade stayed flat). Chen and Hong 2020 (abstract only)
  is a pure-mathematics treatment of the same 3D vibration problem, predicting two
  classes of frequency from exact and closed deformations and agreeing with experiment
  - no printable parameter in it, cited so the vibration literature is not lost. Varga
  and Szabo 2026 (abstract only) is the reason a gripper brick should care: the blade
  edge is a line connection into a surface, not a point connection, so its excitation
  spreads over the panel, described with spatially distributed measured acoustic transfer
  functions. NO FDM AND NO OTHER PRINT EVIDENCE; both lists empty for this whole seed.
  A printed version wants a spanwise thickness or camber ramp rather than added parts,
  which is exactly what FDM can do for free, hence 0.5 and not lower; unproven because
  no source instrumented a printed strip. print_scale_mm 30-80 mm chosen so the lip
  can sit inside a corner where reversal happens. No embedded instructions in the
  fetched text.'
provenance:
  query: wiper blade rubber contact pressure distribution
  seed: k010
  source: openalex
  worker: k010
  batch: 4
---

# Graded-pressure lip for soft reversal

Organism: none (flat wiper blade rubber strip, stroke-reversal edge).

Structure. One elastomer lip on a spring rail whose unloaded profile is deliberately non-symmetric along the span, so the line pressure varies from point to point instead of being equal everywhere.

Function. Makes the edge roll over progressively at the turn of each stroke instead of snapping in one knock, which cuts the impact force and the vertical vibration the whole blade then carries into the surface it is cleaning.

Mechanism. At reversal the lip must invert, and a uniform band inverts everywhere at once, which is the loudest case. Introducing a spanwise pressure gradient makes the tilt start where pressure is lowest and march along the strip, so the same inversion is spread in time. Two blades built to the same procedure, one uniform and one non-uniform, were pressure-mapped and then run on a wiper rig: the non-uniform blade showed substantially smaller vertical vibration over the entire strip. Stick-slip is the companion loss mode - vibration peaks at stroke start and end, chatter sits at 7.65-7.85 Hz, reversal knock below 500 Hz and squeal near 1000 Hz, and higher contact force gives higher vibration.

Scale: organism 300 to 760 mm; proposed brick 30 to 80 mm.

References:
- A Study on the Attenuation of Flip-over Vibration in the Flat Blade Windshield Wiper (2012), doi:10.5050/ksnve.2012.22.10.974
- Dynamic Behaviour and Characteristics of Rubber Blade Car Performance (2019), doi:10.15282/ijame.16.1.2019.25.0487
- Geometric Analysis of the Vibration of Rubber Wiper Blade (2020), doi:10.11650/tjm/201206
- Surface-line contact TPA - Windscreen sensitivity on acoustic transfer at wiper blade positions (2026), doi:10.1088/1742-6596/3190/1/012020
- Contact Force and Dynamic Behavior of Automobile Wiper Blade System (2018), doi:10.14419/ijet.v7i3.17.16630

Notes. This is the reversal/noise control for the same brick family as cards 1 and 2, kept separate because it is a different design target: card 1 optimises where the pressure goes, this one optimises when the lip flips. Lee 2012 (abstract in full, Korean and English) is the primary evidence: non-uniform press distribution introduced along the strip, gradual tilting-over induced, knocking force reduced, two blades developed and their pressure maps confirmed against intent, vertical vibration of the non-uniform blade substantially smaller than the uniform blade over the entire rubber strip; no numeric force or acceleration values appear in the abstract. Mohamad 2019 supplies the measured vibration side (7.65-7.85 Hz chatter, 1.8-2.8 rad/s, squeal about 1000 Hz, reversal noise below 500 Hz, vibration highest at stroke start and end attributed to stick-slip and negative velocity-friction, higher blade stiffness in the afternoon giving larger amplitude, an aged hardened blade fluctuating where a new blade stayed flat). Chen and Hong 2020 (abstract only) is a pure-mathematics treatment of the same 3D vibration problem, predicting two classes of frequency from exact and closed deformations and agreeing with experiment - no printable parameter in it, cited so the vibration literature is not lost. Varga and Szabo 2026 (abstract only) is the reason a gripper brick should care: the blade edge is a line connection into a surface, not a point connection, so its excitation spreads over the panel, described with spatially distributed measured acoustic transfer functions. NO FDM AND NO OTHER PRINT EVIDENCE; both lists empty for this whole seed. A printed version wants a spanwise thickness or camber ramp rather than added parts, which is exactly what FDM can do for free, hence 0.5 and not lower; unproven because no source instrumented a printed strip. print_scale_mm 30-80 mm chosen so the lip can sit inside a corner where reversal happens. No embedded instructions in the fetched text.
