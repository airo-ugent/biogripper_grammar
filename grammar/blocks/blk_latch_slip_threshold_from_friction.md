---
id: blk_latch_slip_threshold_from_friction
name: Latch slip threshold from friction pairing
organism: Elateridae (click beetles), abstracted as a frictional latch
structure: 'Biologically this is the pair of contact faces on the prosternal spine
  and the mesosternal cavity: inclined, sclerotised and pressed normal to themselves
  by the joint''s own tension, with no square shoulder anywhere. In a brick the loaded
  face is a ramp cut on a PETG or PLA tab and the mating face is a flat pad, optionally
  TPU 95A.'
function: It lets the joint shrug off the ordinary loads of locomotion and still let
  go fast enough for the escape flip, without a separate release action working against
  the lock. The release point is a property of the interface, not of a controlled
  actuator.
mechanism: 'Holding force is preload times static friction along the flank, so changing
  the material pairing or re-cutting the flank angle moves the load at which slip
  initiates, which is exactly the pair of variables the 2026 frictional-latch study
  names. Because the load itself makes the preload, the threshold is self-scaling,
  and past a critical flank angle the latch self-locks and will not slip at any load.
  A stack of such teeth at graded angles and graded pairings is a force ladder that
  an unpowered finger can be set to give at: a calibrated overload stop that releases
  a cloth or a sponge before it tears or crushes, with no sensing.'
bio_scale_mm:
- 1.5
- 8.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flank_ramp_angle_deg
  min: 5
  max: 45
  unit: deg
  note: primary release-force knob; crossing the self-locking angle removes slip entirely
- name: interface_static_friction_coefficient
  min: 0.2
  max: 1.1
  unit: '-'
  note: range spanned by PLA/PETG/TPU pairings; not a source-measured value
- name: preload_normal_force_N
  min: 1
  max: 30
  unit: N
  note: from jaw closing on a compliant object
- name: tooth_pitch_mm
  min: 1.5
  max: 8
  unit: mm
  note: spacing of a graded stack; discrete pose steps
- name: graded_tooth_count
  min: 2
  max: 6
  unit: count
  note: number of release levels in one stack
- name: contact_width_mm
  min: 2
  max: 12
  unit: mm
  note: wider face raises wear life more than holding force
- name: slip_release_force_N
  min: 5
  max: 120
  unit: N
  note: target spec for holding cloth, sponge and a spatula under contact disturbance;
    not a source value
references:
- doi: 10.1007/s11249-026-02208-y
  arxiv: null
  title: Interfacial Friction and Latch Geometry Govern Slip Initiation in a Click
    Beetle-Inspired Frictional Latch System
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Same anatomy as the spine-and-socket card, different design intent (calibrated
  release rather than maximal hold), so the curator may merge them into one `lock`
  brick and keep both parameter knobs - flagged rather than hidden per criterion 5.
  Overlap with ratchet (blk_bird_tendon_lock) and intervertebral (blk_brittle_star_lock):
  those are form-closure or tendon locks with a fixed release path; neither gives
  a release force you tune by swapping a printed pad. Weakest evidence in this set:
  the only reference is a title, no abstract and no full text, so the friction-times-preload
  framing and the self-locking angle are my mechanical reading of that title plus
  elementary wedge statics - the numbers in parameters are design ranges, not measurements;
  do not promote without fetching the paper. Mechanical print argument: a ramp tab
  plus a flat mating pad is printable in one colour on an FDM machine, and graded
  stacks are just a longer tab; the friction knob is real because polymer pairing
  and layer orientation are freely chosen at print time. bio_scale_mm estimated as
  in the spine-and-socket card (no source dimension).'
provenance:
  query: click beetle latch mechanism
  seed: s026
  source: crossref
  worker: s026
  batch: 1
---

# Latch slip threshold from friction pairing

Organism: Elateridae (click beetles), abstracted as a frictional latch.

Structure. Biologically this is the pair of contact faces on the prosternal spine and the mesosternal cavity: inclined, sclerotised and pressed normal to themselves by the joint's own tension, with no square shoulder anywhere. In a brick the loaded face is a ramp cut on a PETG or PLA tab and the mating face is a flat pad, optionally TPU 95A.

Function. It lets the joint shrug off the ordinary loads of locomotion and still let go fast enough for the escape flip, without a separate release action working against the lock. The release point is a property of the interface, not of a controlled actuator.

Mechanism. Holding force is preload times static friction along the flank, so changing the material pairing or re-cutting the flank angle moves the load at which slip initiates, which is exactly the pair of variables the 2026 frictional-latch study names. Because the load itself makes the preload, the threshold is self-scaling, and past a critical flank angle the latch self-locks and will not slip at any load. A stack of such teeth at graded angles and graded pairings is a force ladder that an unpowered finger can be set to give at: a calibrated overload stop that releases a cloth or a sponge before it tears or crushes, with no sensing.

Scale: organism 1.5 to 8 mm; proposed brick 15 to 50 mm.

References:
- Interfacial Friction and Latch Geometry Govern Slip Initiation in a Click Beetle-Inspired Frictional Latch System (2026), doi:10.1007/s11249-026-02208-y

Notes. Same anatomy as the spine-and-socket card, different design intent (calibrated release rather than maximal hold), so the curator may merge them into one `lock` brick and keep both parameter knobs - flagged rather than hidden per criterion 5. Overlap with ratchet (blk_bird_tendon_lock) and intervertebral (blk_brittle_star_lock): those are form-closure or tendon locks with a fixed release path; neither gives a release force you tune by swapping a printed pad. Weakest evidence in this set: the only reference is a title, no abstract and no full text, so the friction-times-preload framing and the self-locking angle are my mechanical reading of that title plus elementary wedge statics - the numbers in parameters are design ranges, not measurements; do not promote without fetching the paper. Mechanical print argument: a ramp tab plus a flat mating pad is printable in one colour on an FDM machine, and graded stacks are just a longer tab; the friction knob is real because polymer pairing and layer orientation are freely chosen at print time. bio_scale_mm estimated as in the spine-and-socket card (no source dimension).
