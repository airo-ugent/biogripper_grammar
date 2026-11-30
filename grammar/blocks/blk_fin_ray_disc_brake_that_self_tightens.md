---
id: blk_fin_ray_disc_brake_that_self_tightens
name: Fin-ray disc brake that self-tightens
organism: Beaufortia kweichowensis (Guizhou hillstream loach, Gastromyzontidae), the
  eleven pectoral and pelvic fin rays spanning the attachment disc
structure: Eleven fin rays form the movable floor of the disc and can either adduct
  flat against the rock or spread and lift. Micro-CT of the same fish loaded in the
  two directions found 4 rays off the substrate when adducted and 8 rays raised, with
  several ray roots lifted, in the expanded state.
function: Shear resistance is strongly directional, so the fish points its head into
  the flow (angle to the incoming jet mostly under 10 degrees) to hold and turns sideways
  to let go, which suits an animal that rests on steep rock and climbs upstream.
mechanism: 'A horizontal load in the holding direction expands the rays, which increases
  disc volume, drops the internal pressure, raises the normal force and therefore
  the friction mu*FN that opposes the load - the pad tightens itself as the pull grows,
  and the effect needs no actuator. Load it the other way and the rays adduct and
  lift, so both the seal and the friction collapse and detachment is quick. The brake
  is much stronger wet than submerged: 1.3 N of shear wet against 0.15 N underwater
  even with a 30 g overload, more than ten times the fish''s own weight.'
bio_scale_mm:
- 28.9
- 33.7
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: ray_count
  min: 8.0
  max: 12.0
  unit: count
  note: 'source: 11 fin rays in the tested fish'
- name: lifted_ray_fraction
  min: 0.36
  max: 0.73
  unit: fraction
  note: 'source: 4 of 11 rays off the substrate adducted, 8 of 11 expanded'
- name: ray_pitch_mm
  min: 2.5
  max: 6.0
  unit: mm
  note: proposed; printed slat spacing over the pad footprint
- name: ray_lift_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed lift that sets the volume change and so the pressure drop
- name: stroke_direction_window_deg
  min: 0.0
  max: 20.0
  unit: deg
  note: 'source: the fish held with theta under 10 degrees to the oncoming flow; shear
    falls steeply from 0 to 180 degrees'
- name: shear_hold_N
  min: 0.15
  max: 1.3
  unit: N
  note: 'source: wet against underwater shear with a 30 g overload; scale with pad
    area, not body weight'
- name: pad_footprint_diameter_mm
  min: 35.0
  max: 70.0
  unit: mm
  note: proposed fingertip size, deliberately larger than the 29-34 mm source disc
    so each ray prints above 1.5 mm
- name: max_target_roughness_mm
  min: 0.031
  max: 0.063
  unit: mm
  note: 'source: the same disc failed to adhere above about 63 um roughness'
references:
- doi: 10.1038/srep37221
  arxiv: null
  title: The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae
  year: 2016
  resolved: true
tags:
- adhere
- wipe
- scrape
- lock
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: same directional-friction family as pad_scales (blk_snake_scale)
  and blk_angled_bristle_array_anisotropic, and the same slat-on-backing idea as blk_remora_disc_lamella_slats.
  The new claim, and the reason to keep it separate, is the coupling direction: shear
  in one sense increases pad volume, which increases normal force, so the holding
  force grows with the load instead of fighting it, and rotation of the pad about
  its own axis (a wrist the gripper already has, no extra actuator) selects hold versus
  release. That is close to the brief''s wipe-and-hold tip and to releasing a stuck
  scraper after a push stroke. Only the abstract-level mechanism was available for
  the remora cards; here the full text gave measured forces, the ray counts and the
  30 g overload. No print evidence by any process, so the class-(b) FDM gate is unmet
  and this is a template candidate at best. Shares its single reference with the micro-bubble
  card above - dedupe check needed.'
provenance:
  query: remora adhesive disc spinules friction
  seed: g020
  source: openalex
  worker: g020
  batch: 3
---

# Fin-ray disc brake that self-tightens

Organism: Beaufortia kweichowensis (Guizhou hillstream loach, Gastromyzontidae), the eleven pectoral and pelvic fin rays spanning the attachment disc.

Structure. Eleven fin rays form the movable floor of the disc and can either adduct flat against the rock or spread and lift. Micro-CT of the same fish loaded in the two directions found 4 rays off the substrate when adducted and 8 rays raised, with several ray roots lifted, in the expanded state.

Function. Shear resistance is strongly directional, so the fish points its head into the flow (angle to the incoming jet mostly under 10 degrees) to hold and turns sideways to let go, which suits an animal that rests on steep rock and climbs upstream.

Mechanism. A horizontal load in the holding direction expands the rays, which increases disc volume, drops the internal pressure, raises the normal force and therefore the friction mu*FN that opposes the load - the pad tightens itself as the pull grows, and the effect needs no actuator. Load it the other way and the rays adduct and lift, so both the seal and the friction collapse and detachment is quick. The brake is much stronger wet than submerged: 1.3 N of shear wet against 0.15 N underwater even with a 30 g overload, more than ten times the fish's own weight.

Scale: organism 28.9 to 33.7 mm; proposed brick 35 to 70 mm.

References:
- The Adhesive System and Anisotropic Shear Force of Guizhou Gastromyzontidae (2016), doi:10.1038/srep37221

Notes. Overlap: same directional-friction family as pad_scales (blk_snake_scale) and blk_angled_bristle_array_anisotropic, and the same slat-on-backing idea as blk_remora_disc_lamella_slats. The new claim, and the reason to keep it separate, is the coupling direction: shear in one sense increases pad volume, which increases normal force, so the holding force grows with the load instead of fighting it, and rotation of the pad about its own axis (a wrist the gripper already has, no extra actuator) selects hold versus release. That is close to the brief's wipe-and-hold tip and to releasing a stuck scraper after a push stroke. Only the abstract-level mechanism was available for the remora cards; here the full text gave measured forces, the ray counts and the 30 g overload. No print evidence by any process, so the class-(b) FDM gate is unmet and this is a template candidate at best. Shares its single reference with the micro-bubble card above - dedupe check needed.
