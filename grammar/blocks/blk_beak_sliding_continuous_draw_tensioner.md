---
id: blk_beak_sliding_continuous_draw_tensioner
name: Beak-sliding continuous draw tensioner
organism: Nymphicus hollandicus (cockatiel)
structure: The beak closes on the line once and the medium slides through the gap
  between the two keratinised jaws while the head draws it up; the foot, if used at
  all, only steps on a loop and never re-grips along the line.
function: Brings a suspended reward up while the beak stays shut on the line, trading
  the extra cycles of foot-over-foot transport for continuous sliding, and letting
  the bird keep hold of a line it cannot see the far end of.
mechanism: 'Grip is by interference: the jaws pinch the medium below its pull-out
  load, so drag is set by the normal force the beak sustains times the contact path,
  and the line pays off at a near-constant tension instead of in stick-slip steps.
  Because the station slides rather than indexing, the tension it can hold is capped
  by that pinch force, and it cannot deliver an exact length per cycle. The same station
  can be switched to a fixed one by opening the jaws, so a single element gives both
  slip and hold.'
bio_scale_mm:
- 20.0
- 35.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: slit_gap_over_cloth_thickness
  min: 0.6
  max: 0.9
  unit: ratio
  note: interference of the draw slit; below this the cloth is released, above it
    the station jams and the cloth tears
- name: draw_channel_length_mm
  min: 15
  max: 45
  unit: mm
  note: printed length of the channel the cloth slides along, the analog of the closed
    jaw line
- name: wrap_angle_deg
  min: 90
  max: 270
  unit: deg
  note: contact wrap of the cloth around the station, giving capstan gain on a fixed
    pinch
- name: entry_flare_angle_deg
  min: 20
  max: 60
  unit: deg
  note: funnel at both ends so a cloth edge feeds in without folding
- name: interference_lip_height_mm
  min: 0.8
  max: 3
  unit: mm
  note: flexible TPU lip that sets the pinch, tunable by inflating or thin wall
- name: pay_off_drag_N
  min: 1
  max: 8
  unit: N
  note: no source value; set so the cloth feeds without tearing and without dropping
    a wet pad
references:
- doi: 10.1371/journal.pone.0085499
  arxiv: null
  title: 'Patterned-String Tasks: Relation between Fine Motor Skills and Visual-Spatial
    Abilities in Parrots'
  year: 2013
  resolved: true
tags:
- wipe
- clean
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Class fit: cloth and sponge holding during wiping. Brick reading: a pay-off
  brake on the fingertip, a slit saddle through which the cloth slides under drag,
  so a wiping pad presents a fresh face each stroke while the gripper never opens
  and the sheet stays tensioned over a curved surface. Deliberately the contrast card
  to ''Galah beak-foot alternating grip transfer'': the source found the two species
  differed in beak-foot coordination yet both solved the same task, with the galah
  slower per trial but scoring higher on relative efficiency, which maps to stepwise
  indexing (exact advance, more cycles) versus continuous slip (fewer parts, no metered
  advance). A template could carry both, one station sliding and one locking. Overlaps
  blk_constrictor_loop_against_high_friction_pad and blk_latch_slip_threshold_from_friction_pairing
  on the slip threshold idea, and blk_radular_one_way_cloth_feed_slot on cloth advance,
  but is bidirectional rather than one-way. Sizing: beak-station length estimated
  for a cockatiel, not reported by the source; the reported sliding behaviour gives
  no force or gap values. No printed evidence of any process in these hits.'
provenance:
  query: parrot beak and foot manipulation
  seed: m017
  source: openalex
  worker: m017
  batch: 3
---

# Beak-sliding continuous draw tensioner

Organism: Nymphicus hollandicus (cockatiel).

Structure. The beak closes on the line once and the medium slides through the gap between the two keratinised jaws while the head draws it up; the foot, if used at all, only steps on a loop and never re-grips along the line.

Function. Brings a suspended reward up while the beak stays shut on the line, trading the extra cycles of foot-over-foot transport for continuous sliding, and letting the bird keep hold of a line it cannot see the far end of.

Mechanism. Grip is by interference: the jaws pinch the medium below its pull-out load, so drag is set by the normal force the beak sustains times the contact path, and the line pays off at a near-constant tension instead of in stick-slip steps. Because the station slides rather than indexing, the tension it can hold is capped by that pinch force, and it cannot deliver an exact length per cycle. The same station can be switched to a fixed one by opening the jaws, so a single element gives both slip and hold.

Scale: organism 20 to 35 mm; proposed brick 25 to 55 mm.

References:
- Patterned-String Tasks: Relation between Fine Motor Skills and Visual-Spatial Abilities in Parrots (2013), doi:10.1371/journal.pone.0085499

Notes. Class fit: cloth and sponge holding during wiping. Brick reading: a pay-off brake on the fingertip, a slit saddle through which the cloth slides under drag, so a wiping pad presents a fresh face each stroke while the gripper never opens and the sheet stays tensioned over a curved surface. Deliberately the contrast card to 'Galah beak-foot alternating grip transfer': the source found the two species differed in beak-foot coordination yet both solved the same task, with the galah slower per trial but scoring higher on relative efficiency, which maps to stepwise indexing (exact advance, more cycles) versus continuous slip (fewer parts, no metered advance). A template could carry both, one station sliding and one locking. Overlaps blk_constrictor_loop_against_high_friction_pad and blk_latch_slip_threshold_from_friction_pairing on the slip threshold idea, and blk_radular_one_way_cloth_feed_slot on cloth advance, but is bidirectional rather than one-way. Sizing: beak-station length estimated for a cockatiel, not reported by the source; the reported sliding behaviour gives no force or gap values. No printed evidence of any process in these hits.
