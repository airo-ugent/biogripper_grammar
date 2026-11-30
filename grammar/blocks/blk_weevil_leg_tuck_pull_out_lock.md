---
id: blk_weevil_leg_tuck_pull_out_lock
name: Weevil leg-tuck pull-out lock
organism: 'Weevils (Curculionidae: Trigonopterus oblongus; early-diverging Caridae:
  Car pini), retracted mesoleg base trapped in the coxal socket'
structure: 'The locking side of the same joint: a helical ridge on the trochanter
  seated in the coxal internal thread, inside a socket whose wall opening admits the
  process only at the tucked angle, so the retracted position is bounded by hard cuticle
  stops.'
function: Holds a folded leg pressed against the body through a motionless thanatosis
  posture with no muscle effort, and resists pull-out when the leg is gripped or dragged,
  keeping the animal anchored in a crevice.
mechanism: 'An axial pull on the leg drives the ridge against the thread flank, and
  because the helix lead angle is shallower than the friction angle the resulting
  normal force times friction exceeds the pull, so the joint cannot back-drive and
  the lock is geometric rather than spring- or tension-based. Engaging is an active
  rotate-and-push stroke that sets the depth, with the socket and wall opening as
  the end stops. In a print this gives a power-off hold: the held state costs nothing
  and only the transition costs torque.'
bio_scale_mm:
- 0.1
- 1.5
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: lead_angle_deg
  min: 4
  max: 15
  unit: deg
  note: PROPOSED. Must sit under arctan of the friction coefficient of the printed
    thread pair to be non-backdrivable; the source measures winding angle but reports
    no numbers in the accessible excerpt.
- name: pull_out_hold_target_N
  min: 20
  max: 100
  unit: N
  note: DESIGN TARGET, not measured anywhere. The paper reports no forces; a printed
    thread lock of this class needs a bench pull-out test before any number is real.
- name: engagement_turns
  min: 1
  max: 3
  unit: turns
  note: PROPOSED. Trades release stroke against pull-out capacity.
- name: release_rotation_deg
  min: 20
  max: 180
  unit: deg
  note: PROPOSED rotation needed to unseat the lock before axial withdrawal; follows
    from pitch and stroke.
- name: thread_flank_angle_deg
  min: 30
  max: 60
  unit: deg
  note: PROPOSED trapezoidal flank for a printed load thread; steeper flanks lower
    the back-drive threshold, which is the opposite of what a lock wants.
- name: tuck_travel_mm
  min: 3
  max: 15
  unit: mm
  note: PROPOSED axial retraction of one digit; the source fitted axial span metric
    has no values in the accessible text.
- name: stop_wall_thickness_mm
  min: 1.2
  max: 3
  unit: mm
  note: PROPOSED for the socket end stop that plays the role of the biological wall
    opening, so it survives thread normal loads in PLA or PETG.
references:
- doi: 10.64898/2026.08.21.746137
  arxiv: null
  title: Evolutionary diversification of the biological screw joint in weevils
  year: 2026
  resolved: true
tags:
- lock
- conform
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Deliberate second cut of the same biological joint as the first card, isolated
  as a lock brick instead of a transmission brick; merge them if the library allows
  only one screw-joint entry. Same caveats apply: no FDM or other printing evidence
  in the seed (empty lists by rule, so the class test FDM evidence decides will likely
  reject it), bioRxiv excerpt cut at 20,000 characters before any geometry or force
  measurement, bio_scale_mm an estimate rather than a reported dimension, and every
  parameter flagged PROPOSED or DESIGN TARGET. The locking and thanatosis function
  is cited by Hein et al. to their reference 24, which I did not read, so the association
  is second-hand and no kinematic or force measurement is claimed for it. Overlap:
  existing locks are ratchet (avian tendon lock, needs cable tension), intervertebral
  (boss-and-recess, needs a mating stroke) and jamming_string (tendon jamming), all
  tension-powered, whereas a shallow-helix screw lock holds with no tendon and no
  pretension; it would join the lock family and could reuse the vertebra or finger_root
  envelope. It does not restate tip_bistable, pad_bristle, pad_microspine, pad_scales,
  pad_tread or tip_nail_scoop, and it is not one of the four excluded snap mechanisms.
  The other nine hits for this seed are human orthopaedic work (Lapidus and first-MTP
  arthrodesis with nitinol staples and screws, syndesmotic screw-suture stabilisation
  and screw fatigue life, pedicle screw and SCFE fixation) plus one simulation-only
  quadruped knee ball-screw transmission; none carded, because they are implants and
  transmissions with no insect, plant, reptile or mollusc mechanism and none printed
  a bio-inspired part by FDM. That transmission paper reports a maximum knee torque
  magnification factor of nearly 7.66 from Adams simulation, not from a print.'
provenance:
  query: weevil leg screw joint
  seed: c028
  source: s2
  worker: c028
  batch: 4
---

# Weevil leg-tuck pull-out lock

Organism: Weevils (Curculionidae: Trigonopterus oblongus; early-diverging Caridae: Car pini), retracted mesoleg base trapped in the coxal socket.

Structure. The locking side of the same joint: a helical ridge on the trochanter seated in the coxal internal thread, inside a socket whose wall opening admits the process only at the tucked angle, so the retracted position is bounded by hard cuticle stops.

Function. Holds a folded leg pressed against the body through a motionless thanatosis posture with no muscle effort, and resists pull-out when the leg is gripped or dragged, keeping the animal anchored in a crevice.

Mechanism. An axial pull on the leg drives the ridge against the thread flank, and because the helix lead angle is shallower than the friction angle the resulting normal force times friction exceeds the pull, so the joint cannot back-drive and the lock is geometric rather than spring- or tension-based. Engaging is an active rotate-and-push stroke that sets the depth, with the socket and wall opening as the end stops. In a print this gives a power-off hold: the held state costs nothing and only the transition costs torque.

Scale: organism 0.1 to 1.5 mm; proposed brick 15 to 45 mm.

References:
- Evolutionary diversification of the biological screw joint in weevils (2026), doi:10.64898/2026.08.21.746137

Notes. Deliberate second cut of the same biological joint as the first card, isolated as a lock brick instead of a transmission brick; merge them if the library allows only one screw-joint entry. Same caveats apply: no FDM or other printing evidence in the seed (empty lists by rule, so the class test FDM evidence decides will likely reject it), bioRxiv excerpt cut at 20,000 characters before any geometry or force measurement, bio_scale_mm an estimate rather than a reported dimension, and every parameter flagged PROPOSED or DESIGN TARGET. The locking and thanatosis function is cited by Hein et al. to their reference 24, which I did not read, so the association is second-hand and no kinematic or force measurement is claimed for it. Overlap: existing locks are ratchet (avian tendon lock, needs cable tension), intervertebral (boss-and-recess, needs a mating stroke) and jamming_string (tendon jamming), all tension-powered, whereas a shallow-helix screw lock holds with no tendon and no pretension; it would join the lock family and could reuse the vertebra or finger_root envelope. It does not restate tip_bistable, pad_bristle, pad_microspine, pad_scales, pad_tread or tip_nail_scoop, and it is not one of the four excluded snap mechanisms. The other nine hits for this seed are human orthopaedic work (Lapidus and first-MTP arthrodesis with nitinol staples and screws, syndesmotic screw-suture stabilisation and screw fatigue life, pedicle screw and SCFE fixation) plus one simulation-only quadruped knee ball-screw transmission; none carded, because they are implants and transmissions with no insect, plant, reptile or mollusc mechanism and none printed a bio-inspired part by FDM. That transmission paper reports a maximum knee torque magnification factor of nearly 7.66 from Adams simulation, not from a print.
