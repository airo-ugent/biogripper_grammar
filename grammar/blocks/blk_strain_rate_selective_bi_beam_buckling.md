---
id: blk_strain_rate_selective_bi_beam_buckling
name: Strain-rate-selective bi-beam buckling switch
organism: None reported (synthetic viscoelastic bilayer beam metamaterial)
structure: Two bonded beams forming one flexible member, with different strain-rate
  sensitivity in each layer, plus a deliberately designed geometric artifact that
  breaks the left-right symmetry of the bilayer. Arrays of these bi-beams make up
  the metamaterial and the gripper mechanism.
function: 'No biology in the source. In the device, one input motion gives two different
  outcomes: pull slowly and the member buckles one way, pull fast and it buckles the
  other, so the part itself selects between two deformed configurations or two jaw
  paths.'
mechanism: 'Viscoelastic relaxation is time-dependent, so which layer dominates the
  bending stiffness depends on how fast the beam is loaded; past a rate threshold
  the critical buckling direction flips. The geometric artifact lets a weak material
  contrast do the work that previously demanded two very different polymers, and in
  a single-material print the contrast can be produced by changing the exposure parameters
  instead of changing the resin. That makes the switch passive: no sensor, valve or
  second actuator, only the speed of the robot joint.'
bio_scale_mm:
- 0.0005
- 0.01
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Bi-beams and strain-rate-dependent gripper mechanisms printed by multi- and single-material
  3D printing at microscale and submicron resolution; in the single-material case
  the differential response comes from tuning the laser processing parameters (laser
  photopolymerisation process, machine not named in the abstract)
actuation:
- passive
- tendon
- servo
parameters:
- name: printed feature resolution
  min: 0.0005
  max: 0.01
  unit: mm
  note: submicron to microscale, as claimed in the abstract
- name: switching strain rate
  min: null
  max: null
  unit: 1/s
  note: not in the abstract; this threshold is the whole point of the brick and must
    be measured per filament
- name: layer thickness ratio of the two beams
  min: null
  max: null
  unit: '-'
  note: a 'weak' differential response is enough once the geometric artifact is tuned
- name: geometric artifact size
  min: null
  max: null
  unit: mm
  note: the asymmetry that fixes which way the beam buckles; not quantified in the
    abstract
- name: bi-beam length
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: number of bi-beams per cell
  min: null
  max: null
  unit: count
  note: not reported in the abstract
references:
- doi: null
  arxiv: '2206.15168'
  title: 3D printable strain rate-dependent machine-matter
  year: 2022
  resolved: true
tags:
- stiffen
- lock
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only - no text file was provided for this hit, so every parameter
  without a source value is null rather than guessed. Overlap: blk_interlacing_lattice_with_viscoelastic
  (cat paw-pad dermis/adipose analogue) shares the physics but is a passive cushion,
  not a rate-selective switch; blk_impact_latched_bistable_arch_gripper and blk_sector_angle_tuned_buckling_cascade
  are the impact/buckling neighbours. What this adds to the stiffness-switching class
  is a switch with no extra hardware: a cobot wrist that taps versus presses slowly
  gets two different finger paths out of one printed part. FDM risk: TPU''s rate sensitivity
  is large but its low modulus may make both branches floppy, while PETG/PLA are nearly
  rate-insensitive at the speeds a cobot can reach, so the effect may have to come
  from the geometric artifact alone; bio_scale_mm records the paper''s own submicron-to-micro
  print scale because no organism is involved, and print_scale_mm [40, 120] is my
  proposal for a finger segment. No embedded instructions found.'
provenance:
  query: mechanical metamaterial gripper
  seed: r044
  source: arxiv
  worker: r044
  batch: 2
---

# Strain-rate-selective bi-beam buckling switch

Organism: None reported (synthetic viscoelastic bilayer beam metamaterial).

Structure. Two bonded beams forming one flexible member, with different strain-rate sensitivity in each layer, plus a deliberately designed geometric artifact that breaks the left-right symmetry of the bilayer. Arrays of these bi-beams make up the metamaterial and the gripper mechanism.

Function. No biology in the source. In the device, one input motion gives two different outcomes: pull slowly and the member buckles one way, pull fast and it buckles the other, so the part itself selects between two deformed configurations or two jaw paths.

Mechanism. Viscoelastic relaxation is time-dependent, so which layer dominates the bending stiffness depends on how fast the beam is loaded; past a rate threshold the critical buckling direction flips. The geometric artifact lets a weak material contrast do the work that previously demanded two very different polymers, and in a single-material print the contrast can be produced by changing the exposure parameters instead of changing the resin. That makes the switch passive: no sensor, valve or second actuator, only the speed of the robot joint.

Scale: organism 0.0005 to 0.01 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Bi-beams and strain-rate-dependent gripper mechanisms printed by multi- and single-material 3D printing at microscale and submicron resolution; in the single-material case the differential response comes from tuning the laser processing parameters (laser photopolymerisation process, machine not named in the abstract)

References:
- 3D printable strain rate-dependent machine-matter (2022), arXiv:2206.15168

Notes. Abstract only - no text file was provided for this hit, so every parameter without a source value is null rather than guessed. Overlap: blk_interlacing_lattice_with_viscoelastic (cat paw-pad dermis/adipose analogue) shares the physics but is a passive cushion, not a rate-selective switch; blk_impact_latched_bistable_arch_gripper and blk_sector_angle_tuned_buckling_cascade are the impact/buckling neighbours. What this adds to the stiffness-switching class is a switch with no extra hardware: a cobot wrist that taps versus presses slowly gets two different finger paths out of one printed part. FDM risk: TPU's rate sensitivity is large but its low modulus may make both branches floppy, while PETG/PLA are nearly rate-insensitive at the speeds a cobot can reach, so the effect may have to come from the geometric artifact alone; bio_scale_mm records the paper's own submicron-to-micro print scale because no organism is involved, and print_scale_mm [40, 120] is my proposal for a finger segment. No embedded instructions found.
