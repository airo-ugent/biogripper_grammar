---
id: blk_rate_contrast_dry_self_cleaning_pad
name: Rate-contrast dry self-cleaning pad
organism: Gekko gecko (tokay gecko), Gekkonidae; replicated as glass-fibre spatulae
structure: Stiff keratin fibrils that touch the wall only at flat terminal tips, run
  through a full attach-and-detach cycle every tens of milliseconds, with any contaminating
  particle squeezed between hair tip and wall.
function: Sheds captured particles instead of building up a felt layer, so the pad
  keeps working on dusty surfaces; this is the property that makes a dry adhesive
  usable on a gripper that sweeps debris while wiping.
mechanism: Adhesion between a particle and a substrate is rate-dependent, rising 10-50
  per cent in dry nitrogen and 15-70 per cent in humid air as retraction speed goes
  from 0.02 to 156 µm/s, while a single gecko seta or spatula pulls off at the same
  force at any speed. During a fast step the particle therefore lets go of the wall
  first and the contact crack leaves it behind, so self-cleaning comes from the dynamic
  contrast rather than chemistry. The shape of the contact area, not the material,
  gives the flat rate response, since FIB-milled glass spatulae reproduced it, and
  cyclic attachment/detachment eventually fatigues the setae.
bio_scale_mm:
- 0.11
- 14.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Artificial gecko spatulae made from glass fibres by focused ion beam and cycled
  in an AFM, Xu 2013
actuation:
- passive
- servo
- host_jaw
parameters:
- name: detachment speed
  min: 0.02
  max: 156
  unit: µm/s
  note: the tested AFM retraction window; a printed pad should be peeled at the fast
    end of this so the particle contrast appears
- name: particle adhesion gain with speed
  min: 10
  max: 70
  unit: per cent
  note: 10-50 per cent in dry nitrogen, 15-70 per cent in humid air
- name: fibril pull-off rate sensitivity
  min: 0
  max: 0
  unit: per cent
  note: measured as rate independent for both seta and spatula; this zero is the design
    target
- name: tip flatness or contact-area shape
  min: null
  max: null
  unit: mm
  note: the dissertation attributes the rate independence to the shape of the contact
    area; print a flat-topped or pancake tip rather than a sphere
- name: fibril diameter
  min: 0.4
  max: 1.5
  unit: mm
  note: stiff tips shed particles; soft ones engulf them, which matches the bulk-modulus
    argument in Zhou et al. 2013
- name: cycle count to failure
  min: null
  max: null
  unit: count
  note: fatigue of a single seta under cyclic attachment/detachment was measured but
    the number is outside the captured text; test our own prints in cycles, not in
    one pull
- name: cleaning stroke rate
  min: 1
  max: 10
  unit: Hz
  note: inferred bracket from step intervals of tens of milliseconds in Zhou et al.
    2013; flagged as an inference, not a source number
- name: particle diameter
  min: null
  max: null
  unit: mm
  note: micro-sized polystyrene, SiO2 and Al2O3 particles were used; no usable range
    survives in the captured text
references:
- doi: 10.12794/metadc407812
  arxiv: null
  title: Dynamic Adhesion and Self-cleaning Mechanisms of Gecko Setae and Spatulae
  year: 2013
  resolved: true
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
tags:
- clean
- adhere
- brush
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Overlaps blk_self_cleaning_beetle_hairy_pad (beetle hairy pad, physical shedding),
  blk_lotus_leaf_micro_hair_self_cleaning_skin (rain-washed, wet route) and blk_directional_microprotrusion_particle
  (chafer particle transport). This card''s distinct content is a dry, rate-based
  cleaning rule: cycle the pad fast and give the tips a flat, rate-independent contact
  so dirt is the weak link. The one printed parameter entry above marked as inferred
  is the stroke-rate bracket. Doubt on record: the contrast lives in nanonewton contacts,
  so the printed analogue will shed dust by geometry and airflow far more weakly.'
provenance:
  query: gecko setae directional adhesion mechanics
  seed: g017
  source: openalex
  worker: g017
  batch: 3
---

# Rate-contrast dry self-cleaning pad

Organism: Gekko gecko (tokay gecko), Gekkonidae; replicated as glass-fibre spatulae.

Structure. Stiff keratin fibrils that touch the wall only at flat terminal tips, run through a full attach-and-detach cycle every tens of milliseconds, with any contaminating particle squeezed between hair tip and wall.

Function. Sheds captured particles instead of building up a felt layer, so the pad keeps working on dusty surfaces; this is the property that makes a dry adhesive usable on a gripper that sweeps debris while wiping.

Mechanism. Adhesion between a particle and a substrate is rate-dependent, rising 10-50 per cent in dry nitrogen and 15-70 per cent in humid air as retraction speed goes from 0.02 to 156 µm/s, while a single gecko seta or spatula pulls off at the same force at any speed. During a fast step the particle therefore lets go of the wall first and the contact crack leaves it behind, so self-cleaning comes from the dynamic contrast rather than chemistry. The shape of the contact area, not the material, gives the flat rate response, since FIB-milled glass spatulae reproduced it, and cyclic attachment/detachment eventually fatigues the setae.

Scale: organism 0.11 to 14 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Artificial gecko spatulae made from glass fibres by focused ion beam and cycled in an AFM, Xu 2013

References:
- Dynamic Adhesion and Self-cleaning Mechanisms of Gecko Setae and Spatulae (2013), doi:10.12794/metadc407812
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5

Notes. Overlaps blk_self_cleaning_beetle_hairy_pad (beetle hairy pad, physical shedding), blk_lotus_leaf_micro_hair_self_cleaning_skin (rain-washed, wet route) and blk_directional_microprotrusion_particle (chafer particle transport). This card's distinct content is a dry, rate-based cleaning rule: cycle the pad fast and give the tips a flat, rate-independent contact so dirt is the weak link. The one printed parameter entry above marked as inferred is the stroke-rate bracket. Doubt on record: the contrast lives in nanonewton contacts, so the printed analogue will shed dust by geometry and airflow far more weakly.
