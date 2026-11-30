---
id: blk_foot_stepped_bight_on_a_perch_anvil
name: Foot-stepped bight on a perch anvil
organism: Nymphicus hollandicus (cockatiel), also Eolophus roseicapilla (galah)
structure: In the looping technique the bird forms a bight in the line and stands
  on it, so the medium is pinched between the sole and the perch it is gripping. The
  foot only fixes the line here; it does not walk the line as the galah's does.
function: 'Gives the pulling beak an anchor to work against: the cockatiel lifts a
  rewarded line by drawing it up through the beak with body weight holding a loop
  down, and can also pin an item under the foot while the beak strips or breaks it.'
mechanism: Body weight sets a modest fixed normal load, and the bight geometry converts
  pull along the medium into a tighter wrap under the foot instead of a slide-out,
  so holding force rises with the load it is resisting. The backing surface is rough
  and the medium turns around the sole, giving a capstan-like gain over a plain straight
  line laid under a foot. Lifting the foot releases everything, so the anchor is one-way,
  instantly resettable and needs no actuator of its own.
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bight_standing_height_mm
  min: 3
  max: 14
  unit: mm
  note: how far the cloth is lifted before it turns back under the flap; deeper bight
    resists pull-out better
- name: hold_down_flap_width_mm
  min: 25
  max: 60
  unit: mm
  note: printed width of the sole-analog flap across the cloth
- name: backing_curvature_radius_mm
  min: 40
  max: 200
  unit: mm
  note: curvature of the anvil face so a concave or convex wiped surface can itself
    act as the backing
- name: flap_lip_edge_radius_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: small radius so the flap bites the cloth edge instead of planing over it
- name: sole_texture_pitch_mm
  min: 1
  max: 3
  unit: mm
  note: coarse tread on the pressing face, replacing the perch's friction
- name: hold_down_normal_force_N
  min: 2
  max: 15
  unit: N
  note: no source value; body-weight analog, kept low because the bight self-tightens
references:
- doi: 10.1371/journal.pone.0085499
  arxiv: null
  title: 'Patterned-String Tasks: Relation between Fine Motor Skills and Visual-Spatial
    Abilities in Parrots'
  year: 2013
  resolved: true
tags:
- grasp
- lock
- wipe
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Class fit: cloth and sponge holding during wiping. Brick reading: a TPU hold-down
  flap plus a rigid anvil, or the same flap with the anvil left open so the surface
  being cleaned becomes the backing; a cloth edge is tucked into a bight and the drag
  of the wipe stroke tightens it, which retains a pad with no adhesive, no hook-and-loop
  and no pocket, and releases by lifting the flap. Overlaps blk_weaver_beak_knot_loop_strand_anchor
  and blk_weaver_starter_knot_hitch_ring (bird-made loop and hitch anchors) and blk_hook_and_loop_cinch_strap_joint;
  the new element is that the load-bearing anvil is the substrate rather than the
  animal''s own grasping organ, plus a second documented bird lineage using the same
  fix-under-the-foot strategy. The source quotes Altevogt suggesting that fixing an
  item under the foot or holding it in the foot may be innate, which is why I give
  the passive option in actuation without a claimed force figure. Sizing: no absolute
  anatomy is reported, so bio_scale_mm is an estimated sole-plus-digit span for these
  two species; print_scale_mm is a pad-edge module. Nothing printed by any process
  in this batch of hits.'
provenance:
  query: parrot beak and foot manipulation
  seed: m017
  source: openalex
  worker: m017
  batch: 3
---

# Foot-stepped bight on a perch anvil

Organism: Nymphicus hollandicus (cockatiel), also Eolophus roseicapilla (galah).

Structure. In the looping technique the bird forms a bight in the line and stands on it, so the medium is pinched between the sole and the perch it is gripping. The foot only fixes the line here; it does not walk the line as the galah's does.

Function. Gives the pulling beak an anchor to work against: the cockatiel lifts a rewarded line by drawing it up through the beak with body weight holding a loop down, and can also pin an item under the foot while the beak strips or breaks it.

Mechanism. Body weight sets a modest fixed normal load, and the bight geometry converts pull along the medium into a tighter wrap under the foot instead of a slide-out, so holding force rises with the load it is resisting. The backing surface is rough and the medium turns around the sole, giving a capstan-like gain over a plain straight line laid under a foot. Lifting the foot releases everything, so the anchor is one-way, instantly resettable and needs no actuator of its own.

Scale: organism 25 to 45 mm; proposed brick 30 to 60 mm.

References:
- Patterned-String Tasks: Relation between Fine Motor Skills and Visual-Spatial Abilities in Parrots (2013), doi:10.1371/journal.pone.0085499

Notes. Class fit: cloth and sponge holding during wiping. Brick reading: a TPU hold-down flap plus a rigid anvil, or the same flap with the anvil left open so the surface being cleaned becomes the backing; a cloth edge is tucked into a bight and the drag of the wipe stroke tightens it, which retains a pad with no adhesive, no hook-and-loop and no pocket, and releases by lifting the flap. Overlaps blk_weaver_beak_knot_loop_strand_anchor and blk_weaver_starter_knot_hitch_ring (bird-made loop and hitch anchors) and blk_hook_and_loop_cinch_strap_joint; the new element is that the load-bearing anvil is the substrate rather than the animal's own grasping organ, plus a second documented bird lineage using the same fix-under-the-foot strategy. The source quotes Altevogt suggesting that fixing an item under the foot or holding it in the foot may be innate, which is why I give the passive option in actuation without a claimed force figure. Sizing: no absolute anatomy is reported, so bio_scale_mm is an estimated sole-plus-digit span for these two species; print_scale_mm is a pad-edge module. Nothing printed by any process in this batch of hits.
