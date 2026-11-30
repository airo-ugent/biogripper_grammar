---
id: blk_unguitractor_plate_claw_pull_lock
name: Unguitractor plate claw pull-lock
organism: Insecta pretarsus, seal louse Echinophthirius horridus and human head louse
  Pediculus humanus capitis as the studied pair
structure: Both claws of a tarsus hang from one internal pull-plate, the unguitractor,
  which the single claw retractor muscle acts on through the claw tendon. In the seal
  louse the tendon is shortened and an extra set of leg muscles is added on a fused
  tibiotarsus.
function: One actuator closes both hooks together and releases them together, and
  the plate distributes load between the pair so whichever claw meets resistance first
  does not carry the whole pull. It stabilises the grip by friction and delays the
  claw's return, cutting the effort needed to hold a gripping posture.
mechanism: 'Pulling the plate tensions both claws at once and wedges the closed claw
  against its socket, so substrate resistance feeds back as frictional stabilisation
  rather than as extra tendon load. The lock is explicitly not passive self-locking:
  the claw cannot stay bent without baseline tension and springs back fast once activity
  stops, so holding takes a small standing preload with instant release on demand.
  For a brick this is a displacement-driven, low-duty holding element, the opposite
  trade to a ratchet that keeps grip with zero power.'
bio_scale_mm:
- 0.02
- 0.3
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: pull-plate travel
  min: 0.5
  max: 3.0
  unit: mm
  note: printed; shared stroke that closes both claws of the pair
- name: paired claw spacing
  min: 1.0
  max: 6.0
  unit: mm
  note: printed; sets the two-fibre capture span of one element
- name: baseline holding preload
  min: 0.1
  max: 0.5
  unit: fraction of peak hold force
  note: 'source: frictional stabilisation supports but does not replace active control,
    and detachment is rapid when tension ceases; fraction is my proposal'
- name: wedge angle at claw base
  min: 5
  max: 20
  unit: deg
  note: printed; governs how much of the pull becomes frictional stabilisation
- name: plate compliance
  min: 40
  max: 80
  unit: Shore A
  note: printed; the membrane that joins and load-shares the claw pair
- name: tendon routing length
  min: 5
  max: 40
  unit: mm
  note: printed; the seal louse shortened claw tendon is the force-transmission adaptation
- name: return delay
  min: null
  max: null
  unit: s
  note: source reports delayed return of the claw under substrate resistance but gives
    no time constant in the text I read
references:
- doi: 10.1038/s41598-025-32804-2
  arxiv: null
  title: 'Functional morphology of the leg musculature in the marine seal louse: adaptations
    for high-performance attachment to diving hosts'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- stiffen
- capture
confidence: 0.62
status: verified
restricted: false
notes: 'Third card built on the same seed paper but a different element: this one
  is the actuation and load-sharing hardware (unguitractor plate, retractor tendon,
  extra leg muscles, fused tibiotarsus), whereas the seal-louse snap-hook card is
  the terminal geometry. Overlaps blk_paired_elastically_connected_pretarsal (paired
  claws joined by a flexible membrane) and sits near blk_bird_tendon_lock / ratchet
  and blk_insect_claw_frictional_self_lock_on. The load-bearing distinction worth
  keeping: the source states the unguitractor apparatus modulates but does not replace
  muscular control, so any printed version needs standing preload, not a true passive
  lock - a correction to a naive tendon-lock reading of insect claws. bio_scale_mm
  [0.02, 0.3] is my estimate for a pretarsus; the paper gives no mm dimension for
  it. print_scale_mm 25-60 mm is a finger phalanx segment housing the plate and both
  claws. No print evidence in the source.'
provenance:
  query: ectoparasite claw attachment host hair
  seed: o016
  source: openalex
  worker: o016
  batch: 2
---

# Unguitractor plate claw pull-lock

Organism: Insecta pretarsus, seal louse Echinophthirius horridus and human head louse Pediculus humanus capitis as the studied pair.

Structure. Both claws of a tarsus hang from one internal pull-plate, the unguitractor, which the single claw retractor muscle acts on through the claw tendon. In the seal louse the tendon is shortened and an extra set of leg muscles is added on a fused tibiotarsus.

Function. One actuator closes both hooks together and releases them together, and the plate distributes load between the pair so whichever claw meets resistance first does not carry the whole pull. It stabilises the grip by friction and delays the claw's return, cutting the effort needed to hold a gripping posture.

Mechanism. Pulling the plate tensions both claws at once and wedges the closed claw against its socket, so substrate resistance feeds back as frictional stabilisation rather than as extra tendon load. The lock is explicitly not passive self-locking: the claw cannot stay bent without baseline tension and springs back fast once activity stops, so holding takes a small standing preload with instant release on demand. For a brick this is a displacement-driven, low-duty holding element, the opposite trade to a ratchet that keeps grip with zero power.

Scale: organism 0.02 to 0.3 mm; proposed brick 25 to 60 mm.

References:
- Functional morphology of the leg musculature in the marine seal louse: adaptations for high-performance attachment to diving hosts (2025), doi:10.1038/s41598-025-32804-2

Notes. Third card built on the same seed paper but a different element: this one is the actuation and load-sharing hardware (unguitractor plate, retractor tendon, extra leg muscles, fused tibiotarsus), whereas the seal-louse snap-hook card is the terminal geometry. Overlaps blk_paired_elastically_connected_pretarsal (paired claws joined by a flexible membrane) and sits near blk_bird_tendon_lock / ratchet and blk_insect_claw_frictional_self_lock_on. The load-bearing distinction worth keeping: the source states the unguitractor apparatus modulates but does not replace muscular control, so any printed version needs standing preload, not a true passive lock - a correction to a naive tendon-lock reading of insect claws. bio_scale_mm [0.02, 0.3] is my estimate for a pretarsus; the paper gives no mm dimension for it. print_scale_mm 25-60 mm is a finger phalanx segment housing the plate and both claws. No print evidence in the source.
