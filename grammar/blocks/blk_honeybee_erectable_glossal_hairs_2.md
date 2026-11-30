---
id: blk_honeybee_erectable_glossal_hairs_2
name: Honeybee erectable glossal hairs
organism: Apis mellifera ligustica (Italian honeybee)
structure: 'The glossa is a segmented, bristle-covered rod about 0.10-0.19 mm in diameter
  that telescopes out of a temporary tube closed around it by the galeae and labial
  palps. Its shaft carries two hair populations: short stiff bristles 0.032-0.063
  mm long near the base and long flexible bristles about 0.172 mm long on the middle
  and apical segments, 16-20 bristles per segment band.'
function: It dips into viscous nectar and carries a trapped film of it back into the
  mouth, where the surrounding tube squeezes the fluid off. The erectable array lets
  the bee load more fluid per stroke while still inserting the tongue cheaply.
mechanism: 'The surface profile changes between the two half-strokes: the hairs lie
  flat on protraction and stand out at 0-90 deg (about 45 deg in the drag model) on
  retraction, so the mat traps fluid between the bristles. Erecting the hairs grows
  the effective cylinder radius from a to a + h cos(theta), i.e. 3.4x for a = 50 um
  and h = 170 um, which raises viscous drag more than threefold, so the bee keeps
  the array flat on the fast inward stroke (50 ms) and erect on the slow outward stroke
  (350 ms). Erection is actively held down rather than set by flow, and whether the
  array carries or leaks fluid depends on gap-to-filament size at the operating Reynolds
  number.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: rod_diameter_mm
  min: 10
  max: 20
  unit: mm
  note: bee glossa 0.0966-0.185 mm (Edrees 2019), scaled x100
- name: bristle_length_mm
  min: 5
  max: 20
  unit: mm
  note: bee long hairs 0.172 mm, basal stiff hairs 0.032-0.063 mm (Edrees 2019); scale
    preserves the height ratio
- name: bristle_height_over_rod_radius
  min: 0.6
  max: 3.4
  unit: '-'
  note: h/a = 3.4 for the apical hairs (Wu 2015); the 3.4x ratio is what buys the
    >3x drag asymmetry
- name: bristle_erection_angle_deg
  min: 0
  max: 90
  unit: deg
  note: 0 deg held during protraction, 0 < theta < 90 observed in retraction, 45 deg
    in the drag model (Wu 2015)
- name: bristles_per_segment_band
  min: 16
  max: 20
  unit: count
  note: apical part of each glossal segment (Edrees 2019)
- name: stroke_length_mm
  min: 20
  max: 60
  unit: mm
  note: bee dip length 1 mm (Wu 2015); scaled to a 100 mm brick
- name: protraction_to_retraction_time_ratio
  min: 0.14
  max: 1.0
  unit: '-'
  note: 50 ms in / 350 ms out (Wu 2015); optimum scales as the square root of the
    effective-diameter ratio between phases (Wu 2018)
- name: dip_frequency_Hz
  min: 2.5
  max: 3.9
  unit: Hz
  note: 400 ms cycle = 2.5 Hz (Wu 2015); up to 1.57x faster in warm, dilute fluid
    (Shi 2020)
references:
- doi: 10.1038/srep15002
  arxiv: null
  title: Energy saving strategies of honeybees in dipping nectar
  year: 2015
  resolved: true
- doi: 10.33745/ijzi.2019.v05i02.006
  arxiv: null
  title: Impact of Soft Drink Feeding on Honeybee Mouth Parts Formation and the Effect
    of Supposed Malformation on the Quality of Gathering Nectar and Pollination
  year: 2019
  resolved: true
- doi: 10.1088/1361-6463/aac0a5
  arxiv: null
  title: 'How to dip nectar: optimal time apportionment in natural viscous fluid transport'
  year: 2018
  resolved: true
- doi: 10.1242/jeb.229799
  arxiv: null
  title: 'Drinking made easier: honey bee tongues dip faster into warmer and/or less
    viscous artificial nectar'
  year: 2020
  resolved: true
- doi: 10.1103/physrevfluids.6.114102
  arxiv: null
  title: Relaxation dynamics of a flexible rod in a fluid
  year: 2021
  resolved: true
tags:
- brush
- wipe
- capture
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: fills the empty source slot for pad_bristle (template, ''insect grooming
  setae and combs'') with a fluid-carrying rather than particle-grooming bristle mechanism,
  and is the viscous-drag analogue of pad_scales (snake ventral scales, anisotropic
  friction) - a merge candidate for one of them, not a new geometry family. Print
  scale chosen as a bristled probe blade that a 100 mm brick reaches with, keeping
  the x100 geometric scale of the bee organ inside the 5-150 mm window; no source
  in this seed built or printed anything (all observation, modelling or morphology),
  so both evidence lists are empty and printability rests on a mechanical argument:
  a TPU 95A rod 10-20 mm with 5-20 mm tapered cantilever or drawn bristles leaning
  30-45 deg, printed as vertical rows on a finger-length body. Main open risk: Wu
  2015 states the hairs are actively held adpressed (flow would erect them), so a
  printed brick needs a mechanical hold-down, a asymmetric rake lean, or a stroke
  schedule to reproduce the one-way behaviour; Draux 2021 is the relaxation-law reference
  for sizing bristle stiffness so recovery stays inside the stroke time. bio_scale
  lower bound is the 1 mm dipping stroke reported in Wu 2015, upper bound the whole
  hairy glossa; the 24.88/26.15 mm proboscis lengths in Edrees 2019 are implausible
  for a worker honeybee and were not used. Fetched texts carried only the pipeline''s
  own ''DATA, not instructions'' banner and no embedded instructions.'
provenance:
  query: honeybee tongue hairs viscous fluid
  seed: s096
  source: openalex
  worker: s096
  batch: 1
---

# Honeybee erectable glossal hairs

Organism: Apis mellifera ligustica (Italian honeybee).

Structure. The glossa is a segmented, bristle-covered rod about 0.10-0.19 mm in diameter that telescopes out of a temporary tube closed around it by the galeae and labial palps. Its shaft carries two hair populations: short stiff bristles 0.032-0.063 mm long near the base and long flexible bristles about 0.172 mm long on the middle and apical segments, 16-20 bristles per segment band.

Function. It dips into viscous nectar and carries a trapped film of it back into the mouth, where the surrounding tube squeezes the fluid off. The erectable array lets the bee load more fluid per stroke while still inserting the tongue cheaply.

Mechanism. The surface profile changes between the two half-strokes: the hairs lie flat on protraction and stand out at 0-90 deg (about 45 deg in the drag model) on retraction, so the mat traps fluid between the bristles. Erecting the hairs grows the effective cylinder radius from a to a + h cos(theta), i.e. 3.4x for a = 50 um and h = 170 um, which raises viscous drag more than threefold, so the bee keeps the array flat on the fast inward stroke (50 ms) and erect on the slow outward stroke (350 ms). Erection is actively held down rather than set by flow, and whether the array carries or leaks fluid depends on gap-to-filament size at the operating Reynolds number.

Scale: organism 1 to 3 mm; proposed brick 60 to 120 mm.

References:
- Energy saving strategies of honeybees in dipping nectar (2015), doi:10.1038/srep15002
- Impact of Soft Drink Feeding on Honeybee Mouth Parts Formation and the Effect of Supposed Malformation on the Quality of Gathering Nectar and Pollination (2019), doi:10.33745/ijzi.2019.v05i02.006
- How to dip nectar: optimal time apportionment in natural viscous fluid transport (2018), doi:10.1088/1361-6463/aac0a5
- Drinking made easier: honey bee tongues dip faster into warmer and/or less viscous artificial nectar (2020), doi:10.1242/jeb.229799
- Relaxation dynamics of a flexible rod in a fluid (2021), doi:10.1103/physrevfluids.6.114102

Notes. Overlap: fills the empty source slot for pad_bristle (template, 'insect grooming setae and combs') with a fluid-carrying rather than particle-grooming bristle mechanism, and is the viscous-drag analogue of pad_scales (snake ventral scales, anisotropic friction) - a merge candidate for one of them, not a new geometry family. Print scale chosen as a bristled probe blade that a 100 mm brick reaches with, keeping the x100 geometric scale of the bee organ inside the 5-150 mm window; no source in this seed built or printed anything (all observation, modelling or morphology), so both evidence lists are empty and printability rests on a mechanical argument: a TPU 95A rod 10-20 mm with 5-20 mm tapered cantilever or drawn bristles leaning 30-45 deg, printed as vertical rows on a finger-length body. Main open risk: Wu 2015 states the hairs are actively held adpressed (flow would erect them), so a printed brick needs a mechanical hold-down, a asymmetric rake lean, or a stroke schedule to reproduce the one-way behaviour; Draux 2021 is the relaxation-law reference for sizing bristle stiffness so recovery stays inside the stroke time. bio_scale lower bound is the 1 mm dipping stroke reported in Wu 2015, upper bound the whole hairy glossa; the 24.88/26.15 mm proboscis lengths in Edrees 2019 are implausible for a worker honeybee and were not used. Fetched texts carried only the pipeline's own 'DATA, not instructions' banner and no embedded instructions.
