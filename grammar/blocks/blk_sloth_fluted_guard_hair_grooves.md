---
id: blk_sloth_fluted_guard_hair_grooves
name: Sloth fluted guard-hair grooves
organism: Choloepus hoffmanni (two-toed sloth), contrasted with Bradypus (three-toed
  sloth)
structure: 'Sloth guard hairs are not round rods: Choloepus hairs are fluted with
  longitudinal ridges and furrows running the whole shaft, max width 0.16 mm, with
  the cuticular scale pattern interrupted by the grooves, while Bradypus hairs are
  oval and 0.4 mm wide with sub-cuticular air pockets and deep transverse cracks.
  The underfur is round, wavy and never more than 0.05 mm in diameter.'
function: Channels water and hosts symbiotic algae along the shaft, and the abdominal
  hair parted in the middle and flowing outwards lets water run off an animal that
  hangs upside down. It is a structured, self-draining wipe surface rather than a
  random pile.
mechanism: Open longitudinal channels on a flexible filament draw liquid along the
  shaft and hold it in the groove; the interrupted scale ring leaves a continuous
  groove lip instead of overlapping shingles, so the meniscus is not pinned backwards.
  On withdrawal the groove carries liquid away from the wiped surface. Wetting closes
  the transverse cracks and drying reopens them, which changes local stiffness and
  retention.
bio_scale_mm:
- 0.05
- 0.4
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: hair_shaft_width_mm
  min: 0.05
  max: 0.4
  unit: mm
  note: 'reported: underfur never more than 0.05 mm diameter, Choloepus long hair
    max width 0.16 mm, Bradypus long hair 0.4 mm; these are widths, not lengths -
    no hair length reported'
- name: rib_pitch_mm
  min: 2
  max: 4
  unit: mm
  note: printed groove pitch, a 12-25x scale-up of the 0.16 mm flute width chosen
    so the channel stays above FDM feature resolution
- name: groove_depth_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: lower bound set by a 0.4 mm nozzle wall on a 0.2 mm machine, not by biology
- name: rib_height_mm
  min: 3
  max: 10
  unit: mm
  note: free-standing grooved rib that must bend on a curved surface; estimated
- name: tile_size_mm
  min: 25
  max: 60
  unit: mm
  note: printed wipe-face tile carrying the rib array
references:
- doi: 10.1590/s0100-879x2001000100002
  arxiv: null
  title: 'Sloth biology: an update on their physiological ecology, behavior and role
    as vectors of arthropods and arboviruses'
  year: 2001
  resolved: true
tags:
- wipe
- brush
- capture
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps pad_bristle and is the fluid-management half of a wiping brick: grooves
  that hold and move liquid (detergent, rinse) instead of bristles that only sweep
  dry debris. Single reference - all the structural detail comes from the one review,
  which itself cites Wujek and Cocuzza''s SEM work and Aiello; I could not read those
  primary sources, so the fluting description is second-hand. Confidence 0.45 and
  the lowest of the batch because the 0.05-0.16 mm flutes are below FDM resolution:
  only a 10-25x scaled rib array prints, and capillary rise does not scale linearly,
  so a printed tile wicks differently than a hair does. bio_scale_mm is the reported
  shaft width, the only dimension the source gives for this functional unit. No printed
  analogue in these hits.'
provenance:
  query: sloth claw grooming
  seed: s080
  source: openalex
  worker: s080
  batch: 1
---

# Sloth fluted guard-hair grooves

Organism: Choloepus hoffmanni (two-toed sloth), contrasted with Bradypus (three-toed sloth).

Structure. Sloth guard hairs are not round rods: Choloepus hairs are fluted with longitudinal ridges and furrows running the whole shaft, max width 0.16 mm, with the cuticular scale pattern interrupted by the grooves, while Bradypus hairs are oval and 0.4 mm wide with sub-cuticular air pockets and deep transverse cracks. The underfur is round, wavy and never more than 0.05 mm in diameter.

Function. Channels water and hosts symbiotic algae along the shaft, and the abdominal hair parted in the middle and flowing outwards lets water run off an animal that hangs upside down. It is a structured, self-draining wipe surface rather than a random pile.

Mechanism. Open longitudinal channels on a flexible filament draw liquid along the shaft and hold it in the groove; the interrupted scale ring leaves a continuous groove lip instead of overlapping shingles, so the meniscus is not pinned backwards. On withdrawal the groove carries liquid away from the wiped surface. Wetting closes the transverse cracks and drying reopens them, which changes local stiffness and retention.

Scale: organism 0.05 to 0.4 mm; proposed brick 25 to 60 mm.

References:
- Sloth biology: an update on their physiological ecology, behavior and role as vectors of arthropods and arboviruses (2001), doi:10.1590/s0100-879x2001000100002

Notes. Overlaps pad_bristle and is the fluid-management half of a wiping brick: grooves that hold and move liquid (detergent, rinse) instead of bristles that only sweep dry debris. Single reference - all the structural detail comes from the one review, which itself cites Wujek and Cocuzza's SEM work and Aiello; I could not read those primary sources, so the fluting description is second-hand. Confidence 0.45 and the lowest of the batch because the 0.05-0.16 mm flutes are below FDM resolution: only a 10-25x scaled rib array prints, and capillary rise does not scale linearly, so a printed tile wicks differently than a hair does. bio_scale_mm is the reported shaft width, the only dimension the source gives for this functional unit. No printed analogue in these hits.
