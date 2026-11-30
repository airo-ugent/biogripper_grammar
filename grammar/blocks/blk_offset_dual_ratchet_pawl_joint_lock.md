---
id: blk_offset_dual_ratchet_pawl_joint_lock
name: Offset dual ratchet-pawl joint lock
organism: 'None in source: engineered ratchet-pawl lock, the mechanical counterpart
  of the library''s avian digital tendon lock'
structure: Two ratchet wheels with identical tooth count and pitch sit on either side
  of a finger-joint axis, assembled out of phase with each other, and a spring-loaded
  pawl bears on the teeth of each. One such pair replaces a plain single ratchet at
  a joint of a segmented, link-by-link gripper finger.
function: It freezes a bent joint wherever the finger happens to stop, so the grip
  is carried by tooth contact instead of by continuous pressure in the actuator. Halving
  the step at which the lock can catch, 15 deg single against 7.5 deg for the phased
  pair, lets a wrapping finger conform to a rounded object and still clamp hard, which
  is what lifted the source gripper's payload far above ordinary soft grippers.
mechanism: Flexion cams the pawl tips over the sawtooth ramps while the spring keeps
  them seated; any attempt to extend drops a pawl into the next valley, and the flat
  tooth flank takes the load in compression, so the joint cannot be back-driven by
  load or by pressure fluctuation. Because the two wheels are phased, at least one
  pawl always sits near a valley, so free play before engagement is roughly halved.
  Unlocking is a single cable pull that lifts both pawls clear of the teeth.
bio_scale_mm:
- 23.0
- 25.0
print_scale_mm:
- 20.0
- 32.0
fdm_evidence: []
other_print_evidence:
- dual ratchet-pawl joint lockers on a 3-finger gripper, material and process unstated
  (called only additive manufacturing), Chen/Xiong et al. 2026 (arXiv:2607.14730)
actuation:
- passive
- tendon
- servo
parameters:
- name: ratchet tooth pitch angle
  min: 7.5
  max: 15
  unit: deg
  note: 'source: 15 deg locking resolution for a single wheel, 7.5 deg once two wheels
    are phased; 360/15 gives 24 teeth'
- name: phase offset between the two wheels
  min: 0.45
  max: 0.55
  unit: fraction of tooth pitch
  note: source reports only an offset configuration that doubles resolution; a half-pitch
    phase is the value that does that
- name: locked joint module envelope
  min: 23
  max: 25
  unit: mm
  note: source module is 23 mm long x 25 mm wide x 23 mm high per locked joint
- name: ratchet wheel diameter
  min: 18
  max: 24
  unit: mm
  note: 'proposed: fits inside the 23 x 25 mm module with room for pawl and spring;
    scales tooth flank length'
- name: locks per finger
  min: 1
  max: 3
  unit: count
  note: source locks 3 of 4 joints on each of 3 fingers
- name: pawl spring preload
  min: null
  max: null
  unit: N
  note: not reported; tune above back-drive chatter and below the release cable pull
    budget
- name: locked payload
  min: 45
  max: 4200
  unit: g
  note: 4200 g held with the locks engaged; the paper cites 45-210 g for conventional
    soft grippers
- name: energy per grasp cycle
  min: 42.6
  max: 85.28
  unit: J
  note: locked 42.6 J against continuously pressurised 85.28 J; the self-locking reference
    gripper in arXiv:2512.01598 holds at about 1.5 J per 10 s
references:
- doi: null
  arxiv: '2607.14730'
  title: Hybrid Rigid-Soft Robotic Gripper with Shape Adaptation, Uniform Force Distribution,
    and Self-Locking Capabilities
  year: 2026
  resolved: true
- doi: null
  arxiv: '2512.01598'
  title: A Cross-Embodiment Gripper Benchmark for Rigid-Object Manipulation in Aerial
    and Industrial Robotics
  year: 2025
  resolved: true
tags:
- lock
- grasp
- wrap
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: repeats the function of brick ratchet (blk_bird_tendon_lock, family
  lock) but not its geometry, and is useful because it adds a built, additively manufactured
  lock plus two numbers that brick lacks, the 15 deg single against 7.5 deg offset-dual
  locking step and the 23 x 25 x 23 mm joint envelope, so one build123d template can
  span tooth count and phase. Print scale kept near the source module (20-32 mm) because
  the tooth flank, not the brick size, sets the resolution floor: a 24-tooth wheel
  at 18-24 mm gives teeth of roughly 2-3 mm, printable in PETG or PLA but not in TPU
  95A, so wheels and pawls want stiff filament and any compliance should come from
  a printed TPU pawl carrier. organism and bio_scale_mm are placeholders on purpose:
  the source is a pure engineering design that claims no biology, and the only size
  it reports for the lock is its own joint module, so bio_scale_mm carries that device
  size rather than an invented biological one. fdm_evidence left empty per the rules:
  the paper says only additive manufacturing for the ratchet parts, and its single
  FDM/filament statement (PLA basic filament, 15 percent infill) is about the 50/60/70
  mm spherical grasp targets, not gripper hardware. The finger body is pneumatic (nylon-polyethylene
  check-valve membrane chambers, 45 mm segments, 5 kPa), which breaks promotion criterion
  2; the lock itself is passive with a tendon release, so it transfers to a tendon-driven
  or Dynamixel joint. Supporting numbers worth carrying into a brick spec: per-joint
  locking spread contact force evenly across 50-70 mm spheres, with a distal against
  middle difference ratio of 1.75-35.29 percent against 56.77-66.44 percent for a
  rigid parallel gripper, and 2 servos reset all locks on the 3-finger gripper. The
  paper is CC BY-NC-ND 4.0. No instructions found embedded in the fetched text apart
  from the harness''s own leading DATA-not-instructions banner line.'
provenance:
  query: self-locking gripper
  seed: s020
  source: arxiv
  worker: s020
  batch: 1
---

# Offset dual ratchet-pawl joint lock

Organism: None in source: engineered ratchet-pawl lock, the mechanical counterpart of the library's avian digital tendon lock.

Structure. Two ratchet wheels with identical tooth count and pitch sit on either side of a finger-joint axis, assembled out of phase with each other, and a spring-loaded pawl bears on the teeth of each. One such pair replaces a plain single ratchet at a joint of a segmented, link-by-link gripper finger.

Function. It freezes a bent joint wherever the finger happens to stop, so the grip is carried by tooth contact instead of by continuous pressure in the actuator. Halving the step at which the lock can catch, 15 deg single against 7.5 deg for the phased pair, lets a wrapping finger conform to a rounded object and still clamp hard, which is what lifted the source gripper's payload far above ordinary soft grippers.

Mechanism. Flexion cams the pawl tips over the sawtooth ramps while the spring keeps them seated; any attempt to extend drops a pawl into the next valley, and the flat tooth flank takes the load in compression, so the joint cannot be back-driven by load or by pressure fluctuation. Because the two wheels are phased, at least one pawl always sits near a valley, so free play before engagement is roughly halved. Unlocking is a single cable pull that lifts both pawls clear of the teeth.

Scale: organism 23 to 25 mm; proposed brick 20 to 32 mm.

Other print evidence (not FDM):
- dual ratchet-pawl joint lockers on a 3-finger gripper, material and process unstated (called only additive manufacturing), Chen/Xiong et al. 2026 (arXiv:2607.14730)

References:
- Hybrid Rigid-Soft Robotic Gripper with Shape Adaptation, Uniform Force Distribution, and Self-Locking Capabilities (2026), arXiv:2607.14730
- A Cross-Embodiment Gripper Benchmark for Rigid-Object Manipulation in Aerial and Industrial Robotics (2025), arXiv:2512.01598

Notes. Overlap: repeats the function of brick ratchet (blk_bird_tendon_lock, family lock) but not its geometry, and is useful because it adds a built, additively manufactured lock plus two numbers that brick lacks, the 15 deg single against 7.5 deg offset-dual locking step and the 23 x 25 x 23 mm joint envelope, so one build123d template can span tooth count and phase. Print scale kept near the source module (20-32 mm) because the tooth flank, not the brick size, sets the resolution floor: a 24-tooth wheel at 18-24 mm gives teeth of roughly 2-3 mm, printable in PETG or PLA but not in TPU 95A, so wheels and pawls want stiff filament and any compliance should come from a printed TPU pawl carrier. organism and bio_scale_mm are placeholders on purpose: the source is a pure engineering design that claims no biology, and the only size it reports for the lock is its own joint module, so bio_scale_mm carries that device size rather than an invented biological one. fdm_evidence left empty per the rules: the paper says only additive manufacturing for the ratchet parts, and its single FDM/filament statement (PLA basic filament, 15 percent infill) is about the 50/60/70 mm spherical grasp targets, not gripper hardware. The finger body is pneumatic (nylon-polyethylene check-valve membrane chambers, 45 mm segments, 5 kPa), which breaks promotion criterion 2; the lock itself is passive with a tendon release, so it transfers to a tendon-driven or Dynamixel joint. Supporting numbers worth carrying into a brick spec: per-joint locking spread contact force evenly across 50-70 mm spheres, with a distal against middle difference ratio of 1.75-35.29 percent against 56.77-66.44 percent for a rigid parallel gripper, and 2 servos reset all locks on the 3-finger gripper. The paper is CC BY-NC-ND 4.0. No instructions found embedded in the fetched text apart from the harness's own leading DATA-not-instructions banner line.
