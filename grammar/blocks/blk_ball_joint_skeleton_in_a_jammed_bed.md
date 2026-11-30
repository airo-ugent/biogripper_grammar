---
id: blk_ball_joint_skeleton_in_a_jammed_bed
name: Ball-joint skeleton in a jammed bed
organism: None reported (engineered granular jamming; the internal joint chain is
  the library's vertebra idea rendered as ball sockets)
structure: A soft robotic hand with a rigid skeleton of ball joints inside it and
  particles coupled around that skeleton, so the fingers wrap the object and the granular
  fill presses onto the joint chain when compacted.
function: 'Adds stiffness, attitude retention and dynamic stability to a soft hand
  without giving up adaptability: 29.4% stiffness over the same design without a ball-jointed
  skeleton, 217.7% higher single-finger fingertip force, embrace grasping up 110.56%
  and fingertip grasping up 280.2%, demonstrated on daily food and tools.'
mechanism: Evacuating the void space between particles loads them against the skeleton,
  so interparticle and particle-skeleton friction arrests relative motion and the
  finger stops re-shaping; the ball joints let the wrap conform in the first place,
  then the jammed fill freezes that pose. Releasing the vacuum returns compliance,
  so one hand alternates between adaptive wrapping and rigid holding.
bio_scale_mm:
- 60.0
- 130.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- pneumatic
- passive
parameters:
- name: stiffness gain from the skeleton
  min: 29.4
  max: 29.4
  unit: '%'
  note: 'source: versus the same design without a ball-jointed skeleton'
- name: single-finger fingertip force gain
  min: 217.7
  max: 217.7
  unit: '%'
  note: source-reported
- name: embrace grasp gain
  min: 110.56
  max: 110.56
  unit: '%'
  note: source-reported
- name: fingertip grasp gain
  min: 280.2
  max: 280.2
  unit: '%'
  note: source-reported
- name: particle diameter
  min: 2
  max: 6
  unit: mm
  note: not reported; proposed so the fill is larger than a printed wall stack and
    cannot leak through a 3-wall envelope
- name: ball joint diameter
  min: 6
  max: 20
  unit: mm
  note: proposed; per finger joint, set by the segment it sits in
- name: skeleton joints per finger
  min: 3
  max: 4
  unit: count
  note: not reported; proposed at human-finger joint count
- name: compaction vacuum
  min: null
  max: null
  unit: kPa
  note: not in the abstract
references:
- doi: 10.1115/1.4067868
  arxiv: null
  title: A Variable Stiffness Soft Robotic Hand Featuring Ball Jointed Skeleton Coupled
    With Particles
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- grasp
- wrap
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: granular jamming itself is covered by blk_soft_particle_bed_wraps_then_jams
  and blk_particle_fibre_jamming_self_lock, and ball-joint chains by blk_ball_and_socket_digit_root_for_borehole,
  blk_decoupled_parallel_ball_pivot_wrist and blk_narrow_corridor_ball_and_socket_tendon;
  blk_jamming_string (brick) and blk_tendon_driven_finger_with_jamming_sheath cover
  the tendon-jammed alternative. What this card adds is the controlled comparison,
  which the existing cards lack: an identical hand with and without the internal skeleton,
  giving +29.4% stiffness and +217.7% fingertip force from the skeleton alone - the
  strongest published argument in this batch for pairing a printed vertebra/ball chain
  with a jamming skin rather than picking one. All four percentages are the abstract''s
  own, quoted against a baseline the abstract does not describe further, and they
  are relative gains, not absolute stiffness, so they cannot be plotted against the
  N/mm numbers on the gallium card. EVIDENCE: abstract only; fabrication is unstated,
  so both evidence lists are empty and confidence 0.55 is about printing the skeleton
  and the envelope, not about the published build. Vacuum is the actuation the abstract
  implies for clogging; ''pneumatic'' covers positive pressure if the envelope is
  inflated rather than evacuated.'
provenance:
  query: variable stiffness joint locking pin soft robotic finger
  seed: j017
  source: s2
  worker: j017
  batch: 3
---

# Ball-joint skeleton in a jammed bed

Organism: None reported (engineered granular jamming; the internal joint chain is the library's vertebra idea rendered as ball sockets).

Structure. A soft robotic hand with a rigid skeleton of ball joints inside it and particles coupled around that skeleton, so the fingers wrap the object and the granular fill presses onto the joint chain when compacted.

Function. Adds stiffness, attitude retention and dynamic stability to a soft hand without giving up adaptability: 29.4% stiffness over the same design without a ball-jointed skeleton, 217.7% higher single-finger fingertip force, embrace grasping up 110.56% and fingertip grasping up 280.2%, demonstrated on daily food and tools.

Mechanism. Evacuating the void space between particles loads them against the skeleton, so interparticle and particle-skeleton friction arrests relative motion and the finger stops re-shaping; the ball joints let the wrap conform in the first place, then the jammed fill freezes that pose. Releasing the vacuum returns compliance, so one hand alternates between adaptive wrapping and rigid holding.

Scale: organism 60 to 130 mm; proposed brick 60 to 140 mm.

References:
- A Variable Stiffness Soft Robotic Hand Featuring Ball Jointed Skeleton Coupled With Particles (2025), doi:10.1115/1.4067868

Notes. OVERLAP: granular jamming itself is covered by blk_soft_particle_bed_wraps_then_jams and blk_particle_fibre_jamming_self_lock, and ball-joint chains by blk_ball_and_socket_digit_root_for_borehole, blk_decoupled_parallel_ball_pivot_wrist and blk_narrow_corridor_ball_and_socket_tendon; blk_jamming_string (brick) and blk_tendon_driven_finger_with_jamming_sheath cover the tendon-jammed alternative. What this card adds is the controlled comparison, which the existing cards lack: an identical hand with and without the internal skeleton, giving +29.4% stiffness and +217.7% fingertip force from the skeleton alone - the strongest published argument in this batch for pairing a printed vertebra/ball chain with a jamming skin rather than picking one. All four percentages are the abstract's own, quoted against a baseline the abstract does not describe further, and they are relative gains, not absolute stiffness, so they cannot be plotted against the N/mm numbers on the gallium card. EVIDENCE: abstract only; fabrication is unstated, so both evidence lists are empty and confidence 0.55 is about printing the skeleton and the envelope, not about the published build. Vacuum is the actuation the abstract implies for clogging; 'pneumatic' covers positive pressure if the envelope is inflated rather than evacuated.
