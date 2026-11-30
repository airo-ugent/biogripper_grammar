---
id: blk_spine_impact_click_release_indicator
name: Spine-impact click release indicator
organism: Elateridae (click beetles)
structure: At release the prosternal spine travels a short clearance and strikes the
  wall of the mesosternal cavity, so the joint's own hard parts form an anvil behind
  the latch. The impact is what the animal is named for.
function: It announces that the flip happened and limits how far the two thoracic
  segments rotate once the latch lets go. For a gripper it means the locked and released
  states of an unpowered latch are audible and positively stopped without any sensor
  or extra part.
mechanism: When slip starts, the spine is accelerated across the overshoot gap by
  the stored elastic energy and hits the stop, converting the tail of the release
  into an impact and a pressure pulse. Because that stop is load-bearing, the latch
  flank no longer has to carry the pull-out load alone, which is where a printed latch
  would otherwise chip. A brick version is a 0.5-2.5 mm overshoot gap against a thick
  stop rib on the mating segment, giving an audible snap on release and a hard travel
  limit for the joint.
bio_scale_mm:
- 2.0
- 8.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: overshoot_gap_mm
  min: 0.5
  max: 2.5
  unit: mm
  note: free travel between latch slip and impact; sets click loudness and wear
- name: stop_rib_thickness_mm
  min: 1.5
  max: 4
  unit: mm
  note: wall stacks needed to survive repeated impact in PETG
- name: stop_face_width_mm
  min: 3
  max: 12
  unit: mm
  note: anvil width
- name: release_angular_travel_deg
  min: 3
  max: 20
  unit: deg
  note: joint rotation absorbed by the stop
- name: impact_energy_mJ
  min: 1
  max: 80
  unit: mJ
  note: energy left after the useful snap; design target, not a source value
references:
- doi: 10.1088/2058-7058/34/03/08
  arxiv: null
  title: Spring and latch mechanism flings click beetles into the air
  year: 2021
  resolved: true
- doi: 10.1109/rcar65431.2025.11139521
  arxiv: null
  title: A Snap Mechanism Imitating the Thoracic Joint of a Click Beetle
  year: 2025
  resolved: true
tags:
- lock
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'LOW SOURCE SUPPORT - keep only if the verifier confirms it. Neither reference
  states that the sound is an impact: the Physics World abstract describes elastic
  recoil flinging the beetle into the air, and the RCAR hit is title only. The impact-click
  account is standard elaterid morphology and the obvious origin of the common name,
  but it is my background knowledge, not evidence from this hit set, and if the click
  is instead produced by a rub or a dedicated stridulatory structure this card''s
  structure sentence is wrong. The engineering value that survives either way is the
  load-bearing stop behind a frictional latch (protects the flank from chipping, the
  usual FDM failure) plus a sensorless audible lock-state cue. No existing brick covers
  release feedback: intervertebral and ratchet are holds with no stop or cue, tip_bistable
  changes state silently. Suggested fetch for the verifier: the 2025 IEEE RCAR snap
  mechanism - an imitation of this joint would report whether it clicks and how it
  was built; if FDM, that becomes this card''s first fdm_evidence entry. No source
  dimensions; all numbers are design ranges.'
provenance:
  query: click beetle latch mechanism
  seed: s026
  source: crossref
  worker: s026
  batch: 1
---

# Spine-impact click release indicator

Organism: Elateridae (click beetles).

Structure. At release the prosternal spine travels a short clearance and strikes the wall of the mesosternal cavity, so the joint's own hard parts form an anvil behind the latch. The impact is what the animal is named for.

Function. It announces that the flip happened and limits how far the two thoracic segments rotate once the latch lets go. For a gripper it means the locked and released states of an unpowered latch are audible and positively stopped without any sensor or extra part.

Mechanism. When slip starts, the spine is accelerated across the overshoot gap by the stored elastic energy and hits the stop, converting the tail of the release into an impact and a pressure pulse. Because that stop is load-bearing, the latch flank no longer has to carry the pull-out load alone, which is where a printed latch would otherwise chip. A brick version is a 0.5-2.5 mm overshoot gap against a thick stop rib on the mating segment, giving an audible snap on release and a hard travel limit for the joint.

Scale: organism 2 to 8 mm; proposed brick 12 to 40 mm.

References:
- Spring and latch mechanism flings click beetles into the air (2021), doi:10.1088/2058-7058/34/03/08
- A Snap Mechanism Imitating the Thoracic Joint of a Click Beetle (2025), doi:10.1109/rcar65431.2025.11139521

Notes. LOW SOURCE SUPPORT - keep only if the verifier confirms it. Neither reference states that the sound is an impact: the Physics World abstract describes elastic recoil flinging the beetle into the air, and the RCAR hit is title only. The impact-click account is standard elaterid morphology and the obvious origin of the common name, but it is my background knowledge, not evidence from this hit set, and if the click is instead produced by a rub or a dedicated stridulatory structure this card's structure sentence is wrong. The engineering value that survives either way is the load-bearing stop behind a frictional latch (protects the flank from chipping, the usual FDM failure) plus a sensorless audible lock-state cue. No existing brick covers release feedback: intervertebral and ratchet are holds with no stop or cue, tip_bistable changes state silently. Suggested fetch for the verifier: the 2025 IEEE RCAR snap mechanism - an imitation of this joint would report whether it clicks and how it was built; if FDM, that becomes this card's first fdm_evidence entry. No source dimensions; all numbers are design ranges.
