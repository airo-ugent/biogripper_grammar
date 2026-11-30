---
id: blk_backward_raked_bristle_friction_diode
name: Backward-raked bristle friction diode
organism: Lumbricidae (earthworm), ventral setae used as a directional drag brush;
  the robotic form is the bristle pad under each segment
structure: A patch of stiff bristles is mounted on the sole of each segment, inclined
  backwards at 45 degrees with sharp side edges, so the tips lie down against the
  direction of easy travel and stand into the surface when driven the other way. Zhou
  et al. fit it under an acrylic-plated segment driven by cords and spring-steel belts;
  Das et al. print the same idea as setae-like passive features on the underside of
  the clamps that join successive TPU modules.
function: It lets the animal or the segment slide forward with little resistance while
  gripping hard against backward or sideways motion, so the anchoring metamere holds
  still on rough ground and a turning body does not sideslip. For a tool it gives
  a one-way surface with no actuation, no valves and nothing to switch.
mechanism: 'The rake angle makes friction direction-dependent rather than load-dependent:
  pulled forward the bristles bend and glide, pushed backward or laterally they dig
  in, which in the model is three separate Coulomb coefficients for tangential forward,
  tangential backward and normal directions. Because the tips are sharp, the backward
  branch ploughs into soft or granular surfaces, so the grip grows with the substrate''s
  resistance instead of with normal preload. The passive brush therefore rectifies
  an oscillating push-pull into net advance, and the same geometry on a gripper face
  rectifies a scrubbing stroke into one-directional drag.'
bio_scale_mm:
- 5.0
- 30.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- Setae-like passive structures on the module clamps of a worm robot whose modules
  were printed monolithically in TPU Shore A70 on a Prusa i3 Mk3s filament printer,
  Das, Teichmann, Speck & Tauber 2025 (arXiv 2511.01347)
other_print_evidence: []
actuation:
- passive
parameters:
- name: rake_back_deg
  min: 45
  max: 45
  unit: deg
  note: brushes tilted back 45 degrees under the segment
- name: side_edge_geometry
  min: null
  max: null
  unit: null
  note: very sharp side edges so the backward and lateral branches bite into rough
    surfaces
- name: friction_coefficient_backward_over_forward
  min: null
  max: null
  unit: null
  note: the model carries separate forward, backward and normal Coulomb coefficients;
    the paper gives symbols but no measured values
- name: normal_to_tangential_friction_ratio
  min: null
  max: null
  unit: null
  note: grip against sideslip during turning is set by the normal coefficient
- name: bristle_length_mm
  min: null
  max: null
  unit: mm
  note: not reported; the library's pad_bristle range is 2 to 8 mm bristle height
    at 1 to 3 mm pitch, which prints well in TPU 95A
- name: bristle_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported
- name: sole_coverage_fraction
  min: null
  max: null
  unit: null
  note: fraction of the segment underside carrying the brush; not reported
- name: setal_rows_per_metamere
  min: 4
  max: 4
  unit: pairs
  note: 'biology only: four ventral and lateral pairs in a crawling nightcrawler'
references:
- doi: null
  arxiv: '2303.11846'
  title: Dynamic models for Planar Peristaltic Locomotion of a Metameric Earthworm-like
    Robot
  year: 2023
  resolved: true
- doi: 10.1007/978-3-032-07448-5_15
  arxiv: '2511.01347'
  title: Design and development of an electronics-free earthworm robot
  year: 2025
  resolved: true
- doi: null
  arxiv: '1707.04084'
  title: An Earthworm-Inspired Soft Crawling Robot Controlled by Friction
  year: 2017
  resolved: true
tags:
- brush
- wipe
- reach
- conform
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'OVERLAP: overlaps pad_scales (snake ventral scales, anisotropic friction)
  most directly, and also pad_bristle (insect grooming setae and combs) and pad_tread
  (its layer-ridge and print-ridge directional friction faces, plus shark riblet facing).
  This card adds a named 45 degree backward rake on a segment sole with three friction
  coefficients in a dynamic model, and a second printed instance (TPU A70 setae-like
  clamp feet, Das 2025), so the increment over pad_scales is the raked patch as a
  foot or pad insert rather than a shingled scale field. For cleaning, use it as a
  one-way drag strip: scrubbing forward lifts debris with little resistance, pulling
  back rakes it out of a corner. MEASURED VALUES: the only numbers the sources report
  for this mechanism are the 45 degree rake, the earthworm''s four pairs of setae
  per metamere, and the fact that friction is modelled as coefficient times m g with
  a sign switch on the velocity direction. No measured N, no measured coefficient,
  and no peel or shear force on fabric or foam appears anywhere in these papers, so
  the FDM evidence that would settle the design must come from a print-and-drag test.
  Zhou et al. build their segment from two acrylic plates, two servomotors, eight
  spring-steel belts, cords and the bristles, and never claim a print, which is why
  other_print_evidence is empty. Das et al. state the whole module prints monolithically
  in TPU A70 but describe the setae-like structures on the clamp underside without
  separately naming the clamp''s own print process; that is the weaker half of the
  FDM entry and is flagged here. bio_scale_mm [5, 30] is a bracket for the setal patch
  on one metamere, not a reported measurement (the papers call the setae microscopic,
  so a single bristle is excluded by the field definition); print_scale_mm 10 to 40
  mm matches the library''s existing pad bodies.'
provenance:
  query: earthworm robot
  seed: c018
  source: arxiv
  worker: c018
  batch: 4
---

# Backward-raked bristle friction diode

Organism: Lumbricidae (earthworm), ventral setae used as a directional drag brush; the robotic form is the bristle pad under each segment.

Structure. A patch of stiff bristles is mounted on the sole of each segment, inclined backwards at 45 degrees with sharp side edges, so the tips lie down against the direction of easy travel and stand into the surface when driven the other way. Zhou et al. fit it under an acrylic-plated segment driven by cords and spring-steel belts; Das et al. print the same idea as setae-like passive features on the underside of the clamps that join successive TPU modules.

Function. It lets the animal or the segment slide forward with little resistance while gripping hard against backward or sideways motion, so the anchoring metamere holds still on rough ground and a turning body does not sideslip. For a tool it gives a one-way surface with no actuation, no valves and nothing to switch.

Mechanism. The rake angle makes friction direction-dependent rather than load-dependent: pulled forward the bristles bend and glide, pushed backward or laterally they dig in, which in the model is three separate Coulomb coefficients for tangential forward, tangential backward and normal directions. Because the tips are sharp, the backward branch ploughs into soft or granular surfaces, so the grip grows with the substrate's resistance instead of with normal preload. The passive brush therefore rectifies an oscillating push-pull into net advance, and the same geometry on a gripper face rectifies a scrubbing stroke into one-directional drag.

Scale: organism 5 to 30 mm; proposed brick 10 to 40 mm.

FDM evidence:
- Setae-like passive structures on the module clamps of a worm robot whose modules were printed monolithically in TPU Shore A70 on a Prusa i3 Mk3s filament printer, Das, Teichmann, Speck & Tauber 2025 (arXiv 2511.01347)

References:
- Dynamic models for Planar Peristaltic Locomotion of a Metameric Earthworm-like Robot (2023), arXiv:2303.11846
- Design and development of an electronics-free earthworm robot (2025), doi:10.1007/978-3-032-07448-5_15
- An Earthworm-Inspired Soft Crawling Robot Controlled by Friction (2017), arXiv:1707.04084

Notes. OVERLAP: overlaps pad_scales (snake ventral scales, anisotropic friction) most directly, and also pad_bristle (insect grooming setae and combs) and pad_tread (its layer-ridge and print-ridge directional friction faces, plus shark riblet facing). This card adds a named 45 degree backward rake on a segment sole with three friction coefficients in a dynamic model, and a second printed instance (TPU A70 setae-like clamp feet, Das 2025), so the increment over pad_scales is the raked patch as a foot or pad insert rather than a shingled scale field. For cleaning, use it as a one-way drag strip: scrubbing forward lifts debris with little resistance, pulling back rakes it out of a corner. MEASURED VALUES: the only numbers the sources report for this mechanism are the 45 degree rake, the earthworm's four pairs of setae per metamere, and the fact that friction is modelled as coefficient times m g with a sign switch on the velocity direction. No measured N, no measured coefficient, and no peel or shear force on fabric or foam appears anywhere in these papers, so the FDM evidence that would settle the design must come from a print-and-drag test. Zhou et al. build their segment from two acrylic plates, two servomotors, eight spring-steel belts, cords and the bristles, and never claim a print, which is why other_print_evidence is empty. Das et al. state the whole module prints monolithically in TPU A70 but describe the setae-like structures on the clamp underside without separately naming the clamp's own print process; that is the weaker half of the FDM entry and is flagged here. bio_scale_mm [5, 30] is a bracket for the setal patch on one metamere, not a reported measurement (the papers call the setae microscopic, so a single bristle is excluded by the field definition); print_scale_mm 10 to 40 mm matches the library's existing pad bodies.
