---
id: blk_permeability_switched_needle_and_suction
name: Permeability-switched needle and suction grip
organism: None named by the source (microneedle-versus-suction finger for fabric handling;
  the library's counterpart is the hinged microspine array in a soft pad, from caterpillar
  and cockroach leg spines)
structure: A single soft fingertip that carries both an array of short penetrating
  needles and a sealed suction surface, in a compliant body that spreads load over
  its own cross-section, with an air-pressure sensor in the vacuum regulator that
  reads the tip and the fabric's air flow together.
function: 'Handles fabrics of either kind in one tool: it lifts a single layer from
  a stack by pinching with the needles when the cloth passes air, and by suction when
  it does not, choosing the mode before gripping from the permeability the sensor
  measures.'
mechanism: 'Needle grip works because the points enter the yarn loops and the loops
  bear on the barbs, so shear resistance comes from the fabric''s own structure rather
  than from friction; suction grip works only if the cloth is close to airtight, since
  a permeable weave cannot hold a pressure difference. Reported performance: 95% single-layer
  separation on air-permeable fabrics by pinching and 100% on non-air-permeable fabrics
  by suction, 0.65 s actuation, up to 50 N pressing force at the tip without damage
  to cloth or gripper, and 10,000 actuation cycles. For a cleaning gripper this is
  the difference between a dry knit, which can be hooked, and a soaked or film-backed
  pad, which has to be lifted by suction or by a much larger press force.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
- host_jaw
parameters:
- name: gripping modes in one fingertip
  min: 2
  max: 2
  unit: count
  note: pinching and suction, selected by measured air permeability
- name: single-layer separation success, air-permeable fabric
  min: 95
  max: 95
  unit: '%'
  note: pinch mode
- name: single-layer separation success, non-air-permeable fabric
  min: 100
  max: 100
  unit: '%'
  note: suction mode
- name: mode actuation time
  min: 0.65
  max: 0.65
  unit: s
  note: reported as 'as short as 0.65 s' for the two gripping modes
- name: allowable pressing force at tip
  min: 50
  max: 50
  unit: N
  note: compliant body distributes stress and endures this without damaging fabric
    or gripper
- name: actuation cycles demonstrated
  min: 10000
  max: 10000
  unit: count
  note: durability figure; relevant because printed hooks are the wear part
- name: needle (spine) penetration depth into cloth
  min: null
  max: null
  unit: mm
  note: not in the abstract; a template would sweep it against fabric thickness to
    avoid visible puncture
- name: needle array pitch
  min: null
  max: null
  unit: mm
  note: not in the abstract; must sit below the yarn-loop spacing of the target cloth
references:
- doi: 10.1109/tmech.2023.3334246
  arxiv: null
  title: Multifunctional Soft Gripper With Microneedles and Integrated Sensing for
    Robotic Fabric Handling
  year: 2024
  resolved: true
tags:
- grasp
- adhere
- capture
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: pad_microspine family brick blk_pad_microspine and its cards ''Hinged
  microspine array in soft pad'', ''Dual-track rotary microspine grasper'', plus ''Needle
  array carrier for foam pads'' (blk_needle_array_carrier_for_foam_pads), ''Needle
  anchor with suction-sealed backing ring'' (blk_needle_anchor_with_suction_sealed),
  ''Hook puncture anchor in foam'' and ''Bond-speed-dependent needle penetration force''.
  The needle-versus-suction idea is therefore partly mined; the new content is the
  permeability test used to choose the mode with the same pressure sensor that measures
  contact, and the durability/pressing-force figures for a fingertip that must be
  pressed hard during wiping. I could not confirm which paper blk_needle_array_carrier_for_foam_pads
  came from - the library index carries only id, name, organism, status, no references
  - so treat this as possibly the same source with a different emphasis. bio_scale_mm
  [5,20] is my estimate of a spine-field contact patch on an insect tarsus, not a
  source measurement, because the source names no organism. No printed evidence in
  this source, hence empty evidence lists; confidence is moderate because FDM-printed
  hooks must be stiff enough to pierce a knit while the pad that carries them stays
  compliant, which wants either mixed durometry or insert moulding rather than one
  print.'
provenance:
  query: bioinspired fabric gripper pinch
  seed: m008
  source: s2
  worker: m008
  batch: 3
---

# Permeability-switched needle and suction grip

Organism: None named by the source (microneedle-versus-suction finger for fabric handling; the library's counterpart is the hinged microspine array in a soft pad, from caterpillar and cockroach leg spines).

Structure. A single soft fingertip that carries both an array of short penetrating needles and a sealed suction surface, in a compliant body that spreads load over its own cross-section, with an air-pressure sensor in the vacuum regulator that reads the tip and the fabric's air flow together.

Function. Handles fabrics of either kind in one tool: it lifts a single layer from a stack by pinching with the needles when the cloth passes air, and by suction when it does not, choosing the mode before gripping from the permeability the sensor measures.

Mechanism. Needle grip works because the points enter the yarn loops and the loops bear on the barbs, so shear resistance comes from the fabric's own structure rather than from friction; suction grip works only if the cloth is close to airtight, since a permeable weave cannot hold a pressure difference. Reported performance: 95% single-layer separation on air-permeable fabrics by pinching and 100% on non-air-permeable fabrics by suction, 0.65 s actuation, up to 50 N pressing force at the tip without damage to cloth or gripper, and 10,000 actuation cycles. For a cleaning gripper this is the difference between a dry knit, which can be hooked, and a soaked or film-backed pad, which has to be lifted by suction or by a much larger press force.

Scale: organism 5 to 20 mm; proposed brick 15 to 40 mm.

References:
- Multifunctional Soft Gripper With Microneedles and Integrated Sensing for Robotic Fabric Handling (2024), doi:10.1109/tmech.2023.3334246

Notes. Overlap: pad_microspine family brick blk_pad_microspine and its cards 'Hinged microspine array in soft pad', 'Dual-track rotary microspine grasper', plus 'Needle array carrier for foam pads' (blk_needle_array_carrier_for_foam_pads), 'Needle anchor with suction-sealed backing ring' (blk_needle_anchor_with_suction_sealed), 'Hook puncture anchor in foam' and 'Bond-speed-dependent needle penetration force'. The needle-versus-suction idea is therefore partly mined; the new content is the permeability test used to choose the mode with the same pressure sensor that measures contact, and the durability/pressing-force figures for a fingertip that must be pressed hard during wiping. I could not confirm which paper blk_needle_array_carrier_for_foam_pads came from - the library index carries only id, name, organism, status, no references - so treat this as possibly the same source with a different emphasis. bio_scale_mm [5,20] is my estimate of a spine-field contact patch on an insect tarsus, not a source measurement, because the source names no organism. No printed evidence in this source, hence empty evidence lists; confidence is moderate because FDM-printed hooks must be stiff enough to pierce a knit while the pad that carries them stays compliant, which wants either mixed durometry or insert moulding rather than one print.
