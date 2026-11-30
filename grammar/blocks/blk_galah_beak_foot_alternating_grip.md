---
id: blk_galah_beak_foot_alternating_grip
name: Galah beak-foot alternating grip transfer
organism: Eolophus roseicapilla (galah)
structure: 'Two gripping stations act in series along a suspended line: the closed
  beak, and a foot whose digits close over the line while the bird stands on the perch.
  In this species the foot is a mobile gripper that grabs the line, not only a clamp
  that pins it down.'
function: Reels in a vertical line about twice the bird's body length in three to
  seven alternating pulls, so a bait hanging below comes within reach without ever
  running back down. The same two-station grip is used to hold and turn food items
  while the beak works on them.
mechanism: 'The stations take the load in turn: the rearward station closes and holds
  while the forward station opens, advances along the line and re-grips, after which
  the rearward station releases; one cycle advances the medium by roughly the spacing
  between stations. Because at least one station is loaded throughout the hand-off,
  the medium cannot slip back, so the ratchet is made in time by alternating clamps
  rather than by teeth in geometry. Load travels along the line rather than across
  the grip, so each station needs only enough normal force for friction, not form
  closure.'
bio_scale_mm:
- 100.0
- 160.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- host_jaw
- passive
parameters:
- name: station_spacing_mm
  min: 20
  max: 40
  unit: mm
  note: advance per grip-and-transfer cycle at fingertip scale; derived from the source's
    line of twice body length reeled in over 3 to 7 pulls
- name: dual_load_overlap_fraction
  min: 0.35
  max: 0.6
  unit: fraction of cycle
  note: share of the cycle where both stations grip, so cloth tension never collapses
    during hand-off
- name: clamp_stroke_mm
  min: 6
  max: 18
  unit: mm
  note: opening needed to pass the medium and take up a fold of cloth ply
- name: station_tooth_pitch_mm
  min: 1.5
  max: 4
  unit: mm
  note: coarse capture teeth at each station so a woven edge is held rather than smoothed
- name: medium_gauge_over_station_width
  min: 0.02
  max: 0.15
  unit: ratio
  note: cloth or cord gauge the friction grip can hold; source gives no absolute sizes
- name: cycles_to_advance_300_mm
  min: 8
  max: 15
  unit: cycles
  note: print-scale analog of the 3 to 7 pulls the source reports for a line twice
    body length
references:
- doi: 10.1371/journal.pone.0085499
  arxiv: null
  title: 'Patterned-String Tasks: Relation between Fine Motor Skills and Visual-Spatial
    Abilities in Parrots'
  year: 2013
  resolved: true
- doi: 10.1007/s10071-022-01733-2
  arxiv: null
  title: 'Recent developments in parrot cognition: a quadrennial update'
  year: 2022
  resolved: true
tags:
- grasp
- lock
- wipe
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Class fit: cloth and sponge holding during wiping. Brick reading: two clamp
  stations in series on one fingertip pad that hand the cloth over each other, so
  the pad can pay off or take up a step of cloth mid-stroke without a second tool
  change, and always keeps the sheet tensioned. Overlaps blk_peristaltic_dual_anchor_segment_chain
  (earthworm dual anchor) and blk_beaded_string / blk_radular_one_way_cloth_feed_slot
  (one-way cloth feed): the difference is that transport here is done by two separately
  released grip stations rather than by a wave in one body or teeth in a slot, and
  the alternation can be driven passively off jaw open/close (host_jaw) as a clam-cleat.
  Also related to blk_bird_tendon_lock, which locks one station permanently; this
  card needs the opposite, both stations releasable. Sizing: the source reports only
  relative dimensions (string twice body length, 3 to 7 pulls) and no millimetre anatomy,
  so bio_scale_mm is a derived span of one transfer stroke assuming a galah at about
  350 to 370 mm body length; print_scale_mm is a fingertip module carrying both stations.
  No FDM or other print is reported by any hit, so both evidence lists are empty.
  The behavioural sources say nothing about forces, so the geometric parameters are
  proposals for a template sweep, not measured values.'
provenance:
  query: parrot beak and foot manipulation
  seed: m017
  source: openalex
  worker: m017
  batch: 3
---

# Galah beak-foot alternating grip transfer

Organism: Eolophus roseicapilla (galah).

Structure. Two gripping stations act in series along a suspended line: the closed beak, and a foot whose digits close over the line while the bird stands on the perch. In this species the foot is a mobile gripper that grabs the line, not only a clamp that pins it down.

Function. Reels in a vertical line about twice the bird's body length in three to seven alternating pulls, so a bait hanging below comes within reach without ever running back down. The same two-station grip is used to hold and turn food items while the beak works on them.

Mechanism. The stations take the load in turn: the rearward station closes and holds while the forward station opens, advances along the line and re-grips, after which the rearward station releases; one cycle advances the medium by roughly the spacing between stations. Because at least one station is loaded throughout the hand-off, the medium cannot slip back, so the ratchet is made in time by alternating clamps rather than by teeth in geometry. Load travels along the line rather than across the grip, so each station needs only enough normal force for friction, not form closure.

Scale: organism 100 to 160 mm; proposed brick 60 to 110 mm.

References:
- Patterned-String Tasks: Relation between Fine Motor Skills and Visual-Spatial Abilities in Parrots (2013), doi:10.1371/journal.pone.0085499
- Recent developments in parrot cognition: a quadrennial update (2022), doi:10.1007/s10071-022-01733-2

Notes. Class fit: cloth and sponge holding during wiping. Brick reading: two clamp stations in series on one fingertip pad that hand the cloth over each other, so the pad can pay off or take up a step of cloth mid-stroke without a second tool change, and always keeps the sheet tensioned. Overlaps blk_peristaltic_dual_anchor_segment_chain (earthworm dual anchor) and blk_beaded_string / blk_radular_one_way_cloth_feed_slot (one-way cloth feed): the difference is that transport here is done by two separately released grip stations rather than by a wave in one body or teeth in a slot, and the alternation can be driven passively off jaw open/close (host_jaw) as a clam-cleat. Also related to blk_bird_tendon_lock, which locks one station permanently; this card needs the opposite, both stations releasable. Sizing: the source reports only relative dimensions (string twice body length, 3 to 7 pulls) and no millimetre anatomy, so bio_scale_mm is a derived span of one transfer stroke assuming a galah at about 350 to 370 mm body length; print_scale_mm is a fingertip module carrying both stations. No FDM or other print is reported by any hit, so both evidence lists are empty. The behavioural sources say nothing about forces, so the geometric parameters are proposals for a template sweep, not measured values.
