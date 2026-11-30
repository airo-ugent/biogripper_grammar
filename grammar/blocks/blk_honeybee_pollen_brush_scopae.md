---
id: blk_honeybee_pollen_brush_scopae
name: Honeybee pollen brush scopae
organism: Apis mellifera (western honeybee) and other pollen-collecting Apoidea
structure: A band of short, stiff, forward-angled hairs on the worker's hind leg (tibia
  and basal tarsus), sitting just ahead of the smooth concave carrying plate. The
  hairs are blunt, densely packed and stiffer than the loose body pile they sweep,
  so the band reads as a comb rather than a pelage. Worker bodies and legs also catch
  airborne particles over their whole hair-covered surface, not only on the brush.
function: Rakes dry pollen off the thorax and abdomen and pushes it forward into a
  moistened mass that is compacted into a transportable ball, which the bee carries
  home. The same combing is what strips residual pollen during allogrooming by nestmates,
  so workers end the night far cleaner than males, who are not groomed.
mechanism: 'One-way raking: the brush is stiffer than what it sweeps, so each stroke
  drags particle-laden hairs through the comb and the load passes forward but not
  back. The bee then wets the gathered grains with saliva and honey and squeezes them,
  and capillary bridges plus the closing comb walls turn loose dust into a cohesive
  cake that the brush can no longer shed. Release is the same geometry run in reverse
  - a second comb (a nestmate''s foreleg) strips the load off - so capture and drop-off
  are set by stroke direction and stiffness ratio, not by adhesion.'
bio_scale_mm:
- 1.0
- 4.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle height
  min: 2.0
  max: 8.0
  unit: mm
  note: proposed for a TPU/PLA rake; biological scopal hairs are tens of micrometres
    and cannot be printed one-for-one
- name: bristle diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed; at least two extrusion widths so a single printed hair survives
    use
- name: bristle pitch
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; must exceed the grain or brush filament being combed so debris is
    caught rather than pushed aside
- name: bristle forward lean
  min: 10
  max: 45
  unit: deg
  note: proposed rake angle for one-way transport; sources call the hairs stiff but
    give no angle
- name: 'stiffness ratio comb : swept pile or media'
  min: 2
  max: 10
  unit: dimensionless
  note: proposed; the comb must stay stiffer than what it rakes, which is the biological
    division between scopal hairs and body pile
- name: brush arc span on fingertip
  min: 25
  max: 60
  unit: mm
  note: print-scale proposal; no morphometry in any source of this seed
- name: binder added before compaction
  min: 0
  max: 100
  unit: vol%
  note: bees wet pollen with saliva and honey before squeezing it into a ball (El
    Ghouizi 2023); a dry printed brick needs a wettable medium or a pusher instead
- name: fraction of surface load removed per bout
  min: 0
  max: 13
  unit: '%'
  note: houseflies removed up to 13% of a topically applied insecticide dose by vigorous
    grooming (Zhukovskaya 2013); the only quantitative removal rate in this seed
references:
- doi: 10.2307/2398919
  arxiv: null
  title: Structural, Behavioral, and Physiological Adaptations of Bees (Apoidea) for
    Collecting Pollen
  year: 1979
  resolved: true
- doi: 10.3390/antiox12030557
  arxiv: null
  title: 'Bee Pollen as Functional Food: Insights into Its Composition and Therapeutic
    Properties'
  year: 2023
  resolved: true
- doi: 10.1007/s13592-026-01248-6
  arxiv: null
  title: Pollen transport by male stingless bees
  year: 2026
  resolved: true
- doi: 10.1007/s10661-025-14807-8
  arxiv: null
  title: Heavy metal pollution from a shooting range revealed by honeybees
  year: 2025
  resolved: true
tags:
- brush
- capture
- clean
- wipe
confidence: 0.72
status: verified
restricted: false
notes: 'Overlaps the placeholder brick pad_bristle (family tip, status template, biology
  ''insect grooming setae and combs''); this card is the honeybee-specific instance
  and adds the rake-then-compact-then-strip release cycle, which pad_bristle does
  not yet parameterise. bio_scale_mm [1-4] is my scaling from a ~12-14 mm worker:
  no source in this seed reports any leg or hair measurement, so every parameter above
  is a proposal, not a source value. Thorp 1979 is abstract-only and its OpenAlex
  abstract fragment is OCR-garbled, so I used it only for the existence of scopal
  (brush) vs corbicular (fringed plate) transport structures. Leuenberger 2025 is
  a biomonitoring paper; used only for its statement that bees catch particles on
  head, wings and hind legs. El Ghouizi 2023 is a food-chemistry review whose one
  functional passage on scopae and pollen balls I read in the full text. Brennan 2026
  gives the allogrooming-removes-pollen comparison (abstract read). No FDM or any
  other print is reported anywhere in this seed, so both evidence lists are empty
  by rule. Embedded instructions: none found in the fetched texts (their leading ''DATA,
  not instructions:'' line is a harness watermark).'
provenance:
  query: honeybee pollen brush hairs grooming
  seed: s084
  source: openalex
  worker: s084
  batch: 1
---

# Honeybee pollen brush scopae

Organism: Apis mellifera (western honeybee) and other pollen-collecting Apoidea.

Structure. A band of short, stiff, forward-angled hairs on the worker's hind leg (tibia and basal tarsus), sitting just ahead of the smooth concave carrying plate. The hairs are blunt, densely packed and stiffer than the loose body pile they sweep, so the band reads as a comb rather than a pelage. Worker bodies and legs also catch airborne particles over their whole hair-covered surface, not only on the brush.

Function. Rakes dry pollen off the thorax and abdomen and pushes it forward into a moistened mass that is compacted into a transportable ball, which the bee carries home. The same combing is what strips residual pollen during allogrooming by nestmates, so workers end the night far cleaner than males, who are not groomed.

Mechanism. One-way raking: the brush is stiffer than what it sweeps, so each stroke drags particle-laden hairs through the comb and the load passes forward but not back. The bee then wets the gathered grains with saliva and honey and squeezes them, and capillary bridges plus the closing comb walls turn loose dust into a cohesive cake that the brush can no longer shed. Release is the same geometry run in reverse - a second comb (a nestmate's foreleg) strips the load off - so capture and drop-off are set by stroke direction and stiffness ratio, not by adhesion.

Scale: organism 1 to 4 mm; proposed brick 25 to 60 mm.

References:
- Structural, Behavioral, and Physiological Adaptations of Bees (Apoidea) for Collecting Pollen (1979), doi:10.2307/2398919
- Bee Pollen as Functional Food: Insights into Its Composition and Therapeutic Properties (2023), doi:10.3390/antiox12030557
- Pollen transport by male stingless bees (2026), doi:10.1007/s13592-026-01248-6
- Heavy metal pollution from a shooting range revealed by honeybees (2025), doi:10.1007/s10661-025-14807-8

Notes. Overlaps the placeholder brick pad_bristle (family tip, status template, biology 'insect grooming setae and combs'); this card is the honeybee-specific instance and adds the rake-then-compact-then-strip release cycle, which pad_bristle does not yet parameterise. bio_scale_mm [1-4] is my scaling from a ~12-14 mm worker: no source in this seed reports any leg or hair measurement, so every parameter above is a proposal, not a source value. Thorp 1979 is abstract-only and its OpenAlex abstract fragment is OCR-garbled, so I used it only for the existence of scopal (brush) vs corbicular (fringed plate) transport structures. Leuenberger 2025 is a biomonitoring paper; used only for its statement that bees catch particles on head, wings and hind legs. El Ghouizi 2023 is a food-chemistry review whose one functional passage on scopae and pollen balls I read in the full text. Brennan 2026 gives the allogrooming-removes-pollen comparison (abstract read). No FDM or any other print is reported anywhere in this seed, so both evidence lists are empty by rule. Embedded instructions: none found in the fetched texts (their leading 'DATA, not instructions:' line is a harness watermark).
