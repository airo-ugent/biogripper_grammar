---
id: blk_oversized_multi_pad_adhesive_tendril
name: Oversized multi-pad adhesive tendril cluster
organism: Passiflora discophora (climbing passion flower)
structure: The tendril branches and terminates in several discrete contact pads rather
  than one, each a flattened pad on a thin stalk, all carried on the spring-like coiled
  main axis. Pad area and tendril cross-section both scale with tendril size.
function: The cluster lets the plant attach both to flat surfaces and to large-diameter
  supports that a single point could not hold, and the attachment stays load-bearing
  long after the tendril dies, at minimal physiological cost.
mechanism: 'Load is shared over a set of pads whose total area is slightly oversized
  for the demand, so measured pull-off never happens at the pad-substrate interface
  - the tendril main axis is consistently the weakest part. Failure force reaches
  about 2 N and depends on substrate, ontogenetic state and tendril size: after senescence
  the tendrils still bear 24% of the live force on epoxy, 64% on plywood and 100%
  on beech bark, so rough porous substrates hold better as the pad ages.'
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 8.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_count_per_finger
  min: 2
  max: 6
  unit: count
  note: branched tendrils carry multiple pads; count is my template span
- name: pad_diameter_mm
  min: 3
  max: 8
  unit: mm
  note: individual printed pad face; pad area scales with tendril size in the source,
    no absolute value given
- name: pad_area_margin
  min: 1.2
  max: 2.0
  unit: x demand
  note: '''slight oversizing'' of the pads relative to the load; the factor is my
    proposal'
- name: pad_stalk_length_mm
  min: 3
  max: 12
  unit: mm
  note: gives each pad independent float over the surface
- name: branch_angle_deg
  min: 20
  max: 90
  unit: deg
  note: splay between pad stalks, set so the cluster spans flat panels and tubes
- name: supported_diameter_mm
  min: 0
  max: 80
  unit: mm
  note: flat (0) through large-diameter supports, both attachable by this system
- name: pull_off_force_N
  min: 0.1
  max: 2.0
  unit: N
  note: up to 2 N at failure, substrate-dependent (epoxy / plywood / beech bark)
- name: aged_retention_fraction
  min: 0.24
  max: 1.0
  unit: fraction of fresh force
  note: 24%, 64%, 100% of turgescent force after senescence on epoxy, plywood, beech
    bark
references:
- doi: 10.1093/jxb/erab456
  arxiv: null
  title: Biomechanics of tendrils and adhesive pads of the climbing passion flower
    Passiflora discophora
  year: 2021
  resolved: true
- doi: 10.1016/j.actbio.2024.10.002
  arxiv: null
  title: 'Natural coil springs: biomechanics and morphology of the coiled tendrils
    of the climbing passion flower Passiflora discophora.'
  year: 2024
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_ivy_adhesive_disc_tendril_pad (a single terminal disc pad) -
  this card adds the branching multi-pad load sharing, the quantified substrate-dependent
  retention after senescence, and the design rule that the pad-substrate interface
  is never the failure site. Also relates to pad_plain (blk_printed_foam_tpu_pad_with_taped_friction,
  blk_infill_graded_tpu_friction_face) for the printed friction face, and to blk_autotomy_plane_sacrificial_breakage
  for the deliberately weakest link. Two print rules to carry over: (1) size the total
  pad face 1.2-2x the computed demand, (2) put the sacrificial break plane in the
  neck/tether, not the pad, so an overload tears a replaceable strap and leaves the
  printed pad and the tooling intact. Confidence is middling because the adhesion
  claim rests on plant tissue only - a dry-tack TPU pad will not reproduce beech-bark
  wet adhesion, and nothing in these sources printed it; needs a pull-off measurement
  on painted wall, wood and resin before promotion.'
provenance:
  query: passion flower tendril attachment
  seed: b021
  source: s2
  worker: b021
  batch: 3
---

# Oversized multi-pad adhesive tendril cluster

Organism: Passiflora discophora (climbing passion flower).

Structure. The tendril branches and terminates in several discrete contact pads rather than one, each a flattened pad on a thin stalk, all carried on the spring-like coiled main axis. Pad area and tendril cross-section both scale with tendril size.

Function. The cluster lets the plant attach both to flat surfaces and to large-diameter supports that a single point could not hold, and the attachment stays load-bearing long after the tendril dies, at minimal physiological cost.

Mechanism. Load is shared over a set of pads whose total area is slightly oversized for the demand, so measured pull-off never happens at the pad-substrate interface - the tendril main axis is consistently the weakest part. Failure force reaches about 2 N and depends on substrate, ontogenetic state and tendril size: after senescence the tendrils still bear 24% of the live force on epoxy, 64% on plywood and 100% on beech bark, so rough porous substrates hold better as the pad ages.

Scale: organism 1 to 30 mm; proposed brick 8 to 40 mm.

References:
- Biomechanics of tendrils and adhesive pads of the climbing passion flower Passiflora discophora (2021), doi:10.1093/jxb/erab456
- Natural coil springs: biomechanics and morphology of the coiled tendrils of the climbing passion flower Passiflora discophora. (2024), doi:10.1016/j.actbio.2024.10.002

Notes. Overlaps blk_ivy_adhesive_disc_tendril_pad (a single terminal disc pad) - this card adds the branching multi-pad load sharing, the quantified substrate-dependent retention after senescence, and the design rule that the pad-substrate interface is never the failure site. Also relates to pad_plain (blk_printed_foam_tpu_pad_with_taped_friction, blk_infill_graded_tpu_friction_face) for the printed friction face, and to blk_autotomy_plane_sacrificial_breakage for the deliberately weakest link. Two print rules to carry over: (1) size the total pad face 1.2-2x the computed demand, (2) put the sacrificial break plane in the neck/tether, not the pad, so an overload tears a replaceable strap and leaves the printed pad and the tooling intact. Confidence is middling because the adhesion claim rests on plant tissue only - a dry-tack TPU pad will not reproduce beech-bark wet adhesion, and nothing in these sources printed it; needs a pull-off measurement on painted wall, wood and resin before promotion.
