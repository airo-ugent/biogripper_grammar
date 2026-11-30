---
id: blk_cape_sundew_tape_spring_snap_gripper
name: Cape sundew tape-spring snap gripper
organism: Drosera capensis (Cape sundew), leaf blade and tentacle closure; secondarily
  Octopoda arm basal scales
structure: Three fingers on a reconfigurable palm whose radial spacing is set by a
  crank-slider linkage, so all finger roots slide outward together. Each finger is
  a retractable variable-length beam backed by a pair of prestressed tape springs.
function: The sundew closes its blade over prey in two dimensions and the octopus
  rescales its arm through basal segmentation; the robot copies both by picking a
  grasp geometry first, then closing without further energy.
mechanism: One centralised cable triggers all three fingers at once; each prestressed
  tape spring passes its snap-through threshold, releases stored elastic energy and
  curls the finger to the second stable state. The closed state is a structural equilibrium,
  so holding costs zero power, and palm diameter and finger length are set independently
  before the snap, giving a decoupled workspace.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: palm_diameter_mm
  min: 90
  max: 160
  unit: mm
  note: measured workspace, synchronous radial spacing
- name: finger_length_mm
  min: 0
  max: 135
  unit: mm
  note: retractable fingers; a printable finger starts near 40 mm
- name: closure_time_ms
  min: 0
  max: 60
  unit: ms
  note: measured closure below 60 ms in all configurations - the snap time for this
    class
- name: payload_to_weight_ratio
  min: 1
  max: 18.75
  unit: '-'
  note: measured 18.75
- name: grasp_success_pct
  min: 100
  max: 100
  unit: '%'
  note: damage-free static grasp of 19 objects of diverse geometry, material, mass
- name: snap_trigger_force_n
  min: null
  max: null
  unit: N
  note: prestress level and trigger force not reported - the sweep a printed template
    must fill
references:
- doi: 10.1088/1748-3190/aea958
  arxiv: null
  title: A bioinspired bistable robotic gripper with decoupled palm and finger reconfiguration
  year: 2026
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- lock
- stiffen
- capture
- reach
confidence: 0.62
status: verified
restricted: false
notes: 'Best card of the seed: a bistable tape spring used as a finger, with measured
  snap time (under 60 ms) and payload ratio 18.75. Overlap: device-level cousin of
  tip_bistable (flytrap snap), not a restatement - a straight strip snapping to a
  curled state, plus a reconfigurable palm that pushes the existing palm brick (diameter_mm
  50-90) to 90-160 mm. No print process is stated in the abstract, so both evidence
  lists are empty per the no-inference rule. Confidence capped: printed PETG/PLA bistability
  needs an asymmetric two-filament lay-up. bio_scale_mm [10,30] is my estimate of
  a D. capensis blade; the source reports no biological size. print_scale_mm from
  the source''s own tested hardware. No embedded instructions in this text.'
provenance:
  query: bistable tape spring gripper
  seed: s011
  source: openalex
  worker: s011
  batch: 4
---

# Cape sundew tape-spring snap gripper

Organism: Drosera capensis (Cape sundew), leaf blade and tentacle closure; secondarily Octopoda arm basal scales.

Structure. Three fingers on a reconfigurable palm whose radial spacing is set by a crank-slider linkage, so all finger roots slide outward together. Each finger is a retractable variable-length beam backed by a pair of prestressed tape springs.

Function. The sundew closes its blade over prey in two dimensions and the octopus rescales its arm through basal segmentation; the robot copies both by picking a grasp geometry first, then closing without further energy.

Mechanism. One centralised cable triggers all three fingers at once; each prestressed tape spring passes its snap-through threshold, releases stored elastic energy and curls the finger to the second stable state. The closed state is a structural equilibrium, so holding costs zero power, and palm diameter and finger length are set independently before the snap, giving a decoupled workspace.

Scale: organism 10 to 30 mm; proposed brick 60 to 160 mm.

References:
- A bioinspired bistable robotic gripper with decoupled palm and finger reconfiguration (2026), doi:10.1088/1748-3190/aea958
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. Best card of the seed: a bistable tape spring used as a finger, with measured snap time (under 60 ms) and payload ratio 18.75. Overlap: device-level cousin of tip_bistable (flytrap snap), not a restatement - a straight strip snapping to a curled state, plus a reconfigurable palm that pushes the existing palm brick (diameter_mm 50-90) to 90-160 mm. No print process is stated in the abstract, so both evidence lists are empty per the no-inference rule. Confidence capped: printed PETG/PLA bistability needs an asymmetric two-filament lay-up. bio_scale_mm [10,30] is my estimate of a D. capensis blade; the source reports no biological size. print_scale_mm from the source's own tested hardware. No embedded instructions in this text.
