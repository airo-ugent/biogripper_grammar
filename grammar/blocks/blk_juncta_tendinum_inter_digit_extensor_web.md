---
id: blk_juncta_tendinum_inter_digit_extensor_web
name: Juncta tendinum inter-digit extensor web
organism: Homo sapiens (human hand, extensor digitorum slips to digits 2-5)
structure: The extensor digitorum slips passing over the dorsum of the metacarpals
  are joined by transverse tendinous bridges and a diamond-shaped network, with the
  index and little fingers each also having a dedicated muscle slip. The result is
  one interconnected dorsal sheet feeding four fingers.
function: Sharing pull between neighbours lets a single muscle belly extend several
  fingers and lets the fingers spread or close without an actuator each. It also keeps
  a finger extending when its own slip is lost.
mechanism: 'This is a redundant elastic load path: tension distributes according to
  network geometry and stiffness, so a blocked or overloaded slip sheds force to its
  neighbours, which is exactly how the interconnected network is solved from 3-D posture
  by minimising total potential energy. Clinically the redundancy is strong enough
  to hide injury - a complete laceration of the common extensor over the dorsum still
  allows the digit to extend through the bridges, so extension must be tested against
  resistance. For a printed hand one tendon line becomes distributed extension across
  the knuckles, traded away against independent control of the coupled fingers.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: slips bridged
  min: 2
  max: 4
  unit: count
  note: number of finger extensor lines tied into one network
- name: bridge spacing along the knuckle row
  min: 15
  max: 35
  unit: mm
  note: adult-hand estimate; not dimensioned in the sources
- name: lateral band load share
  min: 0.17
  max: 0.67
  unit: fraction
  note: empirical split, 1/6 of long extensor up to 2/3 of lumbrical pull (Hu 2014)
- name: terminal tendon load share
  min: 0.33
  max: 1.0
  unit: fraction
  note: sum of both lateral bands (Hu 2014)
- name: working line load
  min: 19
  max: 29
  unit: N
  note: measured finger extensor tension range (Ketchum, in Griffin 2012)
- name: web band width
  min: 3
  max: 8
  unit: mm
  note: design value for a printed bridging strap
references:
- doi: 10.1097/01.eem.0000288585.73769.7c
  arxiv: null
  title: All Dorsal Hand and Finger Lacerations Have Extensor Tendon Injuries
  year: 2001
  resolved: true
- doi: 10.1155/2014/743460
  arxiv: null
  title: Biomechanical Analysis of Force Distribution in Human Finger Extensor Mechanisms
  year: 2014
  resolved: true
- doi: 10.2174/1874325001206010036
  arxiv: null
  title: Management of Extensor Tendon Injuries
  year: 2012
  resolved: true
tags:
- grasp
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps route (single-line tendon routing) and palm (the hub the web would
  mount to); distinct from ratchet, which is a passive locking tendon, and from jamming_string,
  which switches stiffness rather than distributing force. Value for the library is
  fault tolerance: one stalled or snapped line does not drop a finger. Scale numbers
  are adult-hand estimates because none of the abstracts dimension the bridges; the
  bond-graph model of this rhombus network (Vaz and Singh 2009) is in the hit list
  but carries no DOI or arXiv id, so it cannot be cited per the schema and is left
  out. print_scale chosen as a dorsal bridge spanning two to four finger roots on
  a multi-finger gripper.'
provenance:
  query: human finger extensor mechanism tendon
  seed: s173
  source: openalex
  worker: s173
  batch: 1
---

# Juncta tendinum inter-digit extensor web

Organism: Homo sapiens (human hand, extensor digitorum slips to digits 2-5).

Structure. The extensor digitorum slips passing over the dorsum of the metacarpals are joined by transverse tendinous bridges and a diamond-shaped network, with the index and little fingers each also having a dedicated muscle slip. The result is one interconnected dorsal sheet feeding four fingers.

Function. Sharing pull between neighbours lets a single muscle belly extend several fingers and lets the fingers spread or close without an actuator each. It also keeps a finger extending when its own slip is lost.

Mechanism. This is a redundant elastic load path: tension distributes according to network geometry and stiffness, so a blocked or overloaded slip sheds force to its neighbours, which is exactly how the interconnected network is solved from 3-D posture by minimising total potential energy. Clinically the redundancy is strong enough to hide injury - a complete laceration of the common extensor over the dorsum still allows the digit to extend through the bridges, so extension must be tested against resistance. For a printed hand one tendon line becomes distributed extension across the knuckles, traded away against independent control of the coupled fingers.

Scale: organism 40 to 90 mm; proposed brick 60 to 120 mm.

References:
- All Dorsal Hand and Finger Lacerations Have Extensor Tendon Injuries (2001), doi:10.1097/01.eem.0000288585.73769.7c
- Biomechanical Analysis of Force Distribution in Human Finger Extensor Mechanisms (2014), doi:10.1155/2014/743460
- Management of Extensor Tendon Injuries (2012), doi:10.2174/1874325001206010036

Notes. Overlaps route (single-line tendon routing) and palm (the hub the web would mount to); distinct from ratchet, which is a passive locking tendon, and from jamming_string, which switches stiffness rather than distributing force. Value for the library is fault tolerance: one stalled or snapped line does not drop a finger. Scale numbers are adult-hand estimates because none of the abstracts dimension the bridges; the bond-graph model of this rhombus network (Vaz and Singh 2009) is in the hit list but carries no DOI or arXiv id, so it cannot be cited per the schema and is left out. print_scale chosen as a dorsal bridge spanning two to four finger roots on a multi-finger gripper.
