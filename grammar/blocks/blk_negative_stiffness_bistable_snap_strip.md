---
id: blk_negative_stiffness_bistable_snap_strip
name: Negative-stiffness bistable snap-strip band
organism: none (five-unit compliant bistable snap band, wrist orthosis)
structure: A row of five identical curved-beam snap units joined end to end into a
  flexible band that bridges a moving joint. Each unit is sized from a target force-stroke
  curve whose negative-stiffness middle branch connects two high-stiffness ends.
function: Resists small unwanted motions strongly yet releases smoothly above a set
  load, filtering vibration while still allowing the intended stroke; as a brick it
  damps chatter during a wipe and opens only over threshold.
mechanism: At either stable state the unit is stiff, so small displacements cannot
  cross the barrier; above the threshold force the negative-stiffness branch takes
  over and the unit snaps to its mirrored state at nearly constant effort. The barrier
  energy is the integral of the force-displacement curve over the positive-force region,
  so geometry sets both trigger force and the effort the driver must pay. Raising
  joint stiffness and link angle increases attenuation but also the transition energy,
  and in the worst simulated configurations it reaches 150 J, which is unusable.
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Five-unit bistable compliant band in ABS, 3D printing named but printer and process
  not stated in the retrieved text, Mohammadi 2025
actuation:
- passive
- host_jaw
parameters:
- name: units_in_series
  min: 3
  max: 5
  unit: count
  note: Five in the source band; the count divides total travel into per-unit strokes.
- name: stroke_per_unit
  min: 4
  max: 6
  unit: mm
  note: 4 mm per unit for 20 mm of wrist stretch, 6 mm per unit for a 30 mm voluntary
    amplitude.
- name: band_travel
  min: 20
  max: 30
  unit: mm
  note: Stretch the band must pass for intended motion.
- name: threshold_force
  min: 20
  max: 20
  unit: N
  note: 'Design example: tremor force maximum +/- 10 N, transition force set at about
    twice it for safety.'
- name: residual_amplitude_per_unit
  min: 0.15
  max: 0.2
  unit: mm
  note: Target after attenuation, from 1 mm per unit (5 mm total) before fitting.
- name: transition_energy_ceiling
  min: null
  max: 150
  unit: J
  note: Worst simulated configurations reach 150 J and were rejected; treat as a ceiling,
    not a target.
- name: band_mass
  min: 27
  max: 27
  unit: g
  note: Printed device mass reported with the 87.11 % tremor-power reduction.
references:
- doi: 10.1016/j.jmbbm.2025.107006
  arxiv: null
  title: 3D-printed programmable bistable mechanisms for customized wearable devices
    in tremor attenuation
  year: 2025
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- stiffen
- conform
- lock
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Values from the retrieved full text: five units; 20 mm wrist stretch needing
  4 mm stroke per unit; 30 mm voluntary amplitude needing 6 mm per unit; tremor force
  maximum +/- 10 N with transition force set near twice that (about 20 N); tremor
  displacement 5 mm total (1 mm per unit) reduced to 0.15-0.2 mm per unit for 80 %
  attenuation; up to 87.11 % tremor-power reduction at 27 g device mass; simulated
  hand mass 0.45 kg; worst-case transition energy 150 J. The transferable part is
  the design procedure: a target stiffness curve inverts to a unit geometry, exactly
  what a parameterised brick template needs. No printed unit was measured for snap
  force in newtons and no snap time in ms is given; the excerpt stops before the fabrication
  section, so the ABS build sits in other_print_evidence and belongs in fdm_evidence
  only if the full text names a filament printer. Overlap: the bistable counterpart
  of return_strip (a monotonic restoring strip); nothing in the library covers a multi-unit
  snap band that filters small displacements, and it does not restate tip_bistable.'
provenance:
  query: 3D printed bistable curved beam snap-through force
  seed: s010
  source: openalex
  worker: s010
  batch: 4
---

# Negative-stiffness bistable snap-strip band

Organism: none (five-unit compliant bistable snap band, wrist orthosis).

Structure. A row of five identical curved-beam snap units joined end to end into a flexible band that bridges a moving joint. Each unit is sized from a target force-stroke curve whose negative-stiffness middle branch connects two high-stiffness ends.

Function. Resists small unwanted motions strongly yet releases smoothly above a set load, filtering vibration while still allowing the intended stroke; as a brick it damps chatter during a wipe and opens only over threshold.

Mechanism. At either stable state the unit is stiff, so small displacements cannot cross the barrier; above the threshold force the negative-stiffness branch takes over and the unit snaps to its mirrored state at nearly constant effort. The barrier energy is the integral of the force-displacement curve over the positive-force region, so geometry sets both trigger force and the effort the driver must pay. Raising joint stiffness and link angle increases attenuation but also the transition energy, and in the worst simulated configurations it reaches 150 J, which is unusable.

Scale: organism 60 to 120 mm; proposed brick 50 to 110 mm.

Other print evidence (not FDM):
- Five-unit bistable compliant band in ABS, 3D printing named but printer and process not stated in the retrieved text, Mohammadi 2025

References:
- 3D-printed programmable bistable mechanisms for customized wearable devices in tremor attenuation (2025), doi:10.1016/j.jmbbm.2025.107006
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. Values from the retrieved full text: five units; 20 mm wrist stretch needing 4 mm stroke per unit; 30 mm voluntary amplitude needing 6 mm per unit; tremor force maximum +/- 10 N with transition force set near twice that (about 20 N); tremor displacement 5 mm total (1 mm per unit) reduced to 0.15-0.2 mm per unit for 80 % attenuation; up to 87.11 % tremor-power reduction at 27 g device mass; simulated hand mass 0.45 kg; worst-case transition energy 150 J. The transferable part is the design procedure: a target stiffness curve inverts to a unit geometry, exactly what a parameterised brick template needs. No printed unit was measured for snap force in newtons and no snap time in ms is given; the excerpt stops before the fabrication section, so the ABS build sits in other_print_evidence and belongs in fdm_evidence only if the full text names a filament printer. Overlap: the bistable counterpart of return_strip (a monotonic restoring strip); nothing in the library covers a multi-unit snap band that filters small displacements, and it does not restate tip_bistable.
