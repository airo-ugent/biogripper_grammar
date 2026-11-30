---
id: blk_patelliform_shell_foot_down_righting
name: Patelliform shell foot-down righting
organism: Lottia pelta (shield limpet, Asellidae/Lottiidae), with Nacella concinna
  as the shell-form comparison
structure: A low, stiff, doubly-curved conical shell carried over a flat foot, with
  the mantle cavity and viscera between them. Anything growing on the outside of the
  shell, in the source's case the algae Acrosiphonia spp. and Ulva lactuca, is added
  to the dorsal side of that dome.
function: A limpet knocked loose by a wave or a predator has to land ready to grip,
  because an animal left riding upside-down on its dome is washed away or desiccates.
  The shell is also the animal's water tank, so its height and volume set how much
  it can seal itself against aerial exposure.
mechanism: 'Righting is purely passive and set by mass and drag distribution: in the
  drop tests, animals carrying algal growth landed foot-down significantly more often
  than clean animals, with the more drag-producing alga the more effective, so a dorsal
  feature biases the tumble toward the adhesive face. The same features raise the
  hydrodynamic drag measured on a force transducer and in a flume, so orientation
  and load come from the same dorsal added roughness. Intertidal N. concinna ecomorphs
  go the same way with shell geometry rather than growth, carrying a higher shell
  volume-to-circumference ratio and losing drastically less body water on exposure
  than subtidal ones.'
bio_scale_mm:
- 20.0
- 50.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: ballast_fraction_under_pad
  min: 0.2
  max: 0.6
  unit: fraction of tip mass
  note: proposed; the biological bias is the mantle cavity and viscera under the shell
    plus dorsal growth, and no mass distribution is reported
- name: dome_height_to_aperture
  min: 0.15
  max: 0.6
  unit: ratio
  note: low patelliform cone to taller Antarctic ecomorph; the sources give a volume-to-circumference
    trend but no ratio
- name: dorsal_drag_element_area
  min: 0.1
  max: 0.5
  unit: ratio of projected shell area
  note: proposed from the epibiont result that a dorsal tuft measurably increases
    drag and biases landing; the source gives force curves, not areas
- name: body_mass_for_righting
  min: 0.5
  max: 5
  unit: g dry mass
  note: Wang et al. 2019 dry-weighs adult Lottia limatula and correlates size with
    grip metrics but the excerpt gives no absolute masses
references:
- doi: 10.1155/2014/891943
  arxiv: null
  title: 'Limpets and Their Algal Epibionts: Costs and Benefits of Acrosiphonia spp.
    and Ulva lactuca Growth'
  year: 2014
  resolved: true
- doi: 10.3354/ab00103
  arxiv: null
  title: Differences in the physiological response of inter- and subtidal Antarctic
    limpets Nacella concinna to aerial exposure
  year: 2008
  resolved: true
- doi: 10.3354/ab00714
  arxiv: null
  title: Plasticity of foot muscle and cardiac thermal limits in the limpet Lottia
    limatula from locations with differing temperatures
  year: 2019
  resolved: true
tags:
- adhere
- conform
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card of the set and reported as such: the observation is tank drops
  of live limpets carrying algae, with no robot and no print, so the brick is an inference
  that a domed tip with a ballast pocket under its pad, or a dorsal bristle tuft,
  presents its adhesive face on first contact after a bump. bio_scale_mm is taken
  from the hits that actually report size (Cellana grata size classes, Tectura persona
  to two inches) because the righting paper gives no dimensions for L. pelta. Worth
  printing anyway because it is free: a dense pocket and a dorsal tuft on an existing
  pad brick, and it pairs with the batch''s bristle and brush families, where the
  same tuft that orients the body is also the cleaning element. Overlap: blk_bistable_snap_through_wrist_orientation_latch
  orients an element actively with a snap-through and so is a different principle;
  blk_air_entrapping_underwater_mushroom_array and the gecko pad family all rely on
  the contact face itself, not on getting that face pointed at the target. The drag
  numbers in the source also warn that a dorsal tuft on a pad working under a liquid
  film adds a real shear load on the mount.'
provenance:
  query: limpet shell clamping foot
  seed: b043
  source: openalex
  worker: b043
  batch: 3
---

# Patelliform shell foot-down righting

Organism: Lottia pelta (shield limpet, Asellidae/Lottiidae), with Nacella concinna as the shell-form comparison.

Structure. A low, stiff, doubly-curved conical shell carried over a flat foot, with the mantle cavity and viscera between them. Anything growing on the outside of the shell, in the source's case the algae Acrosiphonia spp. and Ulva lactuca, is added to the dorsal side of that dome.

Function. A limpet knocked loose by a wave or a predator has to land ready to grip, because an animal left riding upside-down on its dome is washed away or desiccates. The shell is also the animal's water tank, so its height and volume set how much it can seal itself against aerial exposure.

Mechanism. Righting is purely passive and set by mass and drag distribution: in the drop tests, animals carrying algal growth landed foot-down significantly more often than clean animals, with the more drag-producing alga the more effective, so a dorsal feature biases the tumble toward the adhesive face. The same features raise the hydrodynamic drag measured on a force transducer and in a flume, so orientation and load come from the same dorsal added roughness. Intertidal N. concinna ecomorphs go the same way with shell geometry rather than growth, carrying a higher shell volume-to-circumference ratio and losing drastically less body water on exposure than subtidal ones.

Scale: organism 20 to 50 mm; proposed brick 40 to 90 mm.

References:
- Limpets and Their Algal Epibionts: Costs and Benefits of Acrosiphonia spp. and Ulva lactuca Growth (2014), doi:10.1155/2014/891943
- Differences in the physiological response of inter- and subtidal Antarctic limpets Nacella concinna to aerial exposure (2008), doi:10.3354/ab00103
- Plasticity of foot muscle and cardiac thermal limits in the limpet Lottia limatula from locations with differing temperatures (2019), doi:10.3354/ab00714

Notes. Weakest card of the set and reported as such: the observation is tank drops of live limpets carrying algae, with no robot and no print, so the brick is an inference that a domed tip with a ballast pocket under its pad, or a dorsal bristle tuft, presents its adhesive face on first contact after a bump. bio_scale_mm is taken from the hits that actually report size (Cellana grata size classes, Tectura persona to two inches) because the righting paper gives no dimensions for L. pelta. Worth printing anyway because it is free: a dense pocket and a dorsal tuft on an existing pad brick, and it pairs with the batch's bristle and brush families, where the same tuft that orients the body is also the cleaning element. Overlap: blk_bistable_snap_through_wrist_orientation_latch orients an element actively with a snap-through and so is a different principle; blk_air_entrapping_underwater_mushroom_array and the gecko pad family all rely on the contact face itself, not on getting that face pointed at the target. The drag numbers in the source also warn that a dorsal tuft on a pad working under a liquid film adds a real shear load on the mount.
