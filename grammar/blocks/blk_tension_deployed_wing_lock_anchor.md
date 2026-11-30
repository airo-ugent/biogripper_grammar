---
id: blk_tension_deployed_wing_lock_anchor
name: Tension-deployed wing lock anchor
organism: None (orthopaedic suture anchor; the biological precedent it exploits is
  a tendon anchoring into cortical bone)
structure: A short Ti6Al4V anchor carrying a pair of wings that swing outward when
  a knob at its top is driven, inserted through a plain 5 mm hole with no tapping,
  with a suture threaded through it acting as the tendon. Tested in artificial bone
  surrogates and in a 3D-printed anatomical coracoclavicular ligament reconstruction
  model.
function: Keeps a continuously loaded tendon attached where the bone is porous and
  thin, by bearing on the far cortex instead of relying on friction along the hole
  wall - the same problem as holding a cleaning medium in soft, open-cell foam that
  pulls out axially.
mechanism: 'Tension in the suture plus the knob converts an axial pull into radial
  wing deployment behind the cortical shell, so the pull-out load path becomes compression
  on bone. The lock tightens with use: fixation strength rose 25-56% after cyclic
  loading, and static pull-out reached 581 N in normal and 377 N in osteoporotic surrogate,
  roughly double the fixation of a hook plate in the printed model.'
bio_scale_mm:
- 5.0
- 15.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence:
- 3D-printed anatomical coracoclavicular ligament reconstruction model used as the
  test socket, process and material not stated; the anchor itself is Ti6Al4V, Tsai
  2025
actuation:
- tendon
- other
parameters:
- name: insertion hole diameter
  min: 5
  max: 5
  unit: mm
  note: no tapping; the bore a cord-driven lock is pushed through and deployed behind
- name: static pull-out strength
  min: 377
  max: 581
  unit: N
  note: osteoporotic to normal bone surrogate, matched groups of three
- name: fixation strength gain after cyclic loading
  min: 25
  max: 56
  unit: '%'
  note: the lock self-seats, which is the behaviour a cloth-holding barb wants
- name: wing deployment travel
  min: null
  max: null
  unit: null
  note: not given in the abstract; knob-driven, ratio unknown
- name: deployed span behind the far face
  min: null
  max: null
  unit: null
  note: not given; needed before this can become a printed template
references:
- doi: 10.3390/jfb16100379
  arxiv: null
  title: 'Short Expandable-Wing Suture Anchor for Osteoporotic and Small Bone Fixation:
    Validation in a 3D-Printed Coracoclavicular Reconstruction Model'
  year: 2025
  resolved: true
tags:
- lock
- capture
- grasp
- adhere
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Weak biological grounding and no FDM evidence, so confidence is low and this
  needs a printed version before promotion. Kept because the cord-to-radial-deployment
  conversion is a clean, quantified release-and-recapture lock: a TPU or PETG barb
  cluster inside a hollow fingertip or pad, opened by the same cord that tensions
  it, would anchor into cloth, sponge or foam for wiping, which is the ''cloth and
  sponge holding during wiping'' class. Compare blk_one_way_tendon_clutch_isometric_hold,
  blk_spring_pawl_with_cable_release, blk_self_locking_tendon_clutch_power_off and
  blk_particle_fibre_jamming_self_lock, all of which lock axially but none of which
  deploy radially behind a face. bio_scale_mm is the implant and hole scale, not an
  organism measurement - stated here so the value is not mistaken for anatomy.'
provenance:
  query: multistable 3D printed mechanism gripper tendon
  seed: j036
  source: s2
  worker: j036
  batch: 3
---

# Tension-deployed wing lock anchor

Organism: None (orthopaedic suture anchor; the biological precedent it exploits is a tendon anchoring into cortical bone).

Structure. A short Ti6Al4V anchor carrying a pair of wings that swing outward when a knob at its top is driven, inserted through a plain 5 mm hole with no tapping, with a suture threaded through it acting as the tendon. Tested in artificial bone surrogates and in a 3D-printed anatomical coracoclavicular ligament reconstruction model.

Function. Keeps a continuously loaded tendon attached where the bone is porous and thin, by bearing on the far cortex instead of relying on friction along the hole wall - the same problem as holding a cleaning medium in soft, open-cell foam that pulls out axially.

Mechanism. Tension in the suture plus the knob converts an axial pull into radial wing deployment behind the cortical shell, so the pull-out load path becomes compression on bone. The lock tightens with use: fixation strength rose 25-56% after cyclic loading, and static pull-out reached 581 N in normal and 377 N in osteoporotic surrogate, roughly double the fixation of a hook plate in the printed model.

Scale: organism 5 to 15 mm; proposed brick 12 to 40 mm.

Other print evidence (not FDM):
- 3D-printed anatomical coracoclavicular ligament reconstruction model used as the test socket, process and material not stated; the anchor itself is Ti6Al4V, Tsai 2025

References:
- Short Expandable-Wing Suture Anchor for Osteoporotic and Small Bone Fixation: Validation in a 3D-Printed Coracoclavicular Reconstruction Model (2025), doi:10.3390/jfb16100379

Notes. Weak biological grounding and no FDM evidence, so confidence is low and this needs a printed version before promotion. Kept because the cord-to-radial-deployment conversion is a clean, quantified release-and-recapture lock: a TPU or PETG barb cluster inside a hollow fingertip or pad, opened by the same cord that tensions it, would anchor into cloth, sponge or foam for wiping, which is the 'cloth and sponge holding during wiping' class. Compare blk_one_way_tendon_clutch_isometric_hold, blk_spring_pawl_with_cable_release, blk_self_locking_tendon_clutch_power_off and blk_particle_fibre_jamming_self_lock, all of which lock axially but none of which deploy radially behind a face. bio_scale_mm is the implant and hole scale, not an organism measurement - stated here so the value is not mistaken for anatomy.
