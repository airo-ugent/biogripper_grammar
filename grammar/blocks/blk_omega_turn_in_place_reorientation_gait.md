---
id: blk_omega_turn_in_place_reorientation_gait
name: Omega-turn in-place reorientation gait
organism: Caenorhabditis elegans (nematode) turning behaviour, prescribed for limbless
  robots
structure: 'The body is held as a free-standing Omega (W-shaped) loop made of two
  superposed curved waves: one short pivot arc at the head end and one long arc spanning
  the rest of the chain, with the joint-angle envelope and the wave''s spatial period
  modulated along the body rather than uniform.'
function: Buys a large heading change inside a space too tight for a lateral swing
  arc - the end of a burrow, a rock pile, an inside corner. For a gripper it means
  a slender probe can re-aim its tip pad or brush without withdrawing, which is what
  S2/S4 (concave bowl, inside corner) need once the body is already inserted.
mechanism: Two traveling waves of chosen amplitude and spatial frequency are superposed
  so the drag impulses along the loop no longer cancel fore-aft, giving net yaw with
  near-zero translation; amplitude modulation, set from a geometric relation between
  joint angle and the loop shape, controls how fast the turn proceeds, and frequency
  modulation lets a chain with fewer internal joints reach the same loop shape a long
  chain would get for free. The joints are run compliantly, so unmodelled substrate
  stiffness (granular media, rock piles) is absorbed as deflection instead of spoiling
  the commanded shape. Turning is therefore robust and tunable rather than repeatable
  to a precise angle.
bio_scale_mm:
- 0.3
- 1.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: joint-angle amplitude envelope
  min: 10
  max: 45
  unit: deg
  note: PROPOSED; the paper's amplitude modulation is set geometrically and is the
    primary turn-rate dial
- name: wave spatial frequency
  min: 0.5
  max: 2.0
  unit: waves per chain
  note: PROPOSED; frequency modulation is what makes the gait work with few joints
- name: superposed wave count
  min: 2
  max: 2
  unit: count
  note: the two-wave template is the defining feature
- name: internal joint count
  min: 4
  max: 10
  unit: count
  note: source explicitly targets desirable turning with fewer internal DOF
- name: heading change per gait cycle
  min: 30
  max: 180
  unit: deg
  note: PROPOSED; in-plane reorientation target
- name: swept turning diameter to chain length
  min: 0.5
  max: 1.5
  unit: ratio
  note: PROPOSED; the figure that decides whether the turn fits the gap
- name: joint passive compliance
  min: 0.1
  max: 2.0
  unit: N-m/rad
  note: PROPOSED; compliant control is used to absorb unmodelled environment effects
references:
- doi: null
  arxiv: '2202.01417'
  title: Generalized Omega Turn Gait Enables Agile Limbless Robot Turning in Complex
    Environments
  year: 2022
  resolved: true
tags:
- reach
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'CAVEAT FOR CURATOR: this is a geometric/control template borrowed from nematode
  turning, not an anatomy, so the printable brick is the joint envelope (a short chain
  whose joint amplitudes taper along a two-wave shape) plus deliberately compliant
  joints; I would promote it as a gait/controller note attached to an existing chain
  brick (vertebra or jamming_string) rather than as a standalone tip brick. OVERLAP:
  no existing brick; complements blk_snake_scale and blk_beaded_string chains by supplying
  the in-place reorientation they lack. Only the abstract was available (no full text
  in this seed), so no joint or body dimensions are source-reported: bio_scale_mm
  is C. elegans adult body length from general knowledge, and print_scale_mm is a
  4-6 joint TPU/PETG knuckle chain that turns within a 150 mm envelope. Built (not
  printed) limbless-robot hardware validates the gait in granular media and rock piles,
  which supports the mechanical argument but gives no filament evidence.'
provenance:
  query: snake robot confined spaces
  seed: s138
  source: arxiv
  worker: s138
  batch: 1
---

# Omega-turn in-place reorientation gait

Organism: Caenorhabditis elegans (nematode) turning behaviour, prescribed for limbless robots.

Structure. The body is held as a free-standing Omega (W-shaped) loop made of two superposed curved waves: one short pivot arc at the head end and one long arc spanning the rest of the chain, with the joint-angle envelope and the wave's spatial period modulated along the body rather than uniform.

Function. Buys a large heading change inside a space too tight for a lateral swing arc - the end of a burrow, a rock pile, an inside corner. For a gripper it means a slender probe can re-aim its tip pad or brush without withdrawing, which is what S2/S4 (concave bowl, inside corner) need once the body is already inserted.

Mechanism. Two traveling waves of chosen amplitude and spatial frequency are superposed so the drag impulses along the loop no longer cancel fore-aft, giving net yaw with near-zero translation; amplitude modulation, set from a geometric relation between joint angle and the loop shape, controls how fast the turn proceeds, and frequency modulation lets a chain with fewer internal joints reach the same loop shape a long chain would get for free. The joints are run compliantly, so unmodelled substrate stiffness (granular media, rock piles) is absorbed as deflection instead of spoiling the commanded shape. Turning is therefore robust and tunable rather than repeatable to a precise angle.

Scale: organism 0.3 to 1 mm; proposed brick 80 to 150 mm.

References:
- Generalized Omega Turn Gait Enables Agile Limbless Robot Turning in Complex Environments (2022), arXiv:2202.01417

Notes. CAVEAT FOR CURATOR: this is a geometric/control template borrowed from nematode turning, not an anatomy, so the printable brick is the joint envelope (a short chain whose joint amplitudes taper along a two-wave shape) plus deliberately compliant joints; I would promote it as a gait/controller note attached to an existing chain brick (vertebra or jamming_string) rather than as a standalone tip brick. OVERLAP: no existing brick; complements blk_snake_scale and blk_beaded_string chains by supplying the in-place reorientation they lack. Only the abstract was available (no full text in this seed), so no joint or body dimensions are source-reported: bio_scale_mm is C. elegans adult body length from general knowledge, and print_scale_mm is a 4-6 joint TPU/PETG knuckle chain that turns within a 150 mm envelope. Built (not printed) limbless-robot hardware validates the gait in granular media and rock piles, which supports the mechanical argument but gives no filament evidence.
