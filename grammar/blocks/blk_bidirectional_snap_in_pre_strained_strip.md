---
id: blk_bidirectional_snap_in_pre_strained_strip
name: Bidirectional snap in pre-strained strip
organism: none (clamped, pre-strained liquid crystalline elastomer strip)
structure: A thin strip clamped at both ends and installed with an imposed strain
  so it buckles into one of two mirror-image arches; illumination locally drives the
  nematic-to-isotropic contraction of the liquid crystalline elastomer. Studied with
  a semi-analytical model plus finite-element simulations.
function: A two-state toggle that can be snapped up or down on demand and left in
  whichever state it reached, so the shape persists with no power, and in one pre-strain
  regime removing the light erases the buckling and returns the strip flat so a new
  shape can be written. That is a re-programmable tactile or latch element for a fingertip
  brick.
mechanism: Photo-induced strain changes the natural length of the illuminated region,
  and the snap-through is triggered and its direction chosen by tuning light intensity
  and the area and position of the illuminated patch, giving a quick release of stored
  potential energy in the chosen direction. On removal of the field the strip settles
  into one of the two stable buckled states, which is how the state is stored; the
  pre-strain sets whether both states survive or the flat state wins.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: prestrain
  min: 0.05
  max: 0.4
  unit: '-'
  note: imposed installation strain; source varies it but the abstract gives no range,
    band proposed
- name: clamp_span_mm
  min: 30
  max: 80
  unit: mm
  note: proposed
- name: strip_thickness_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: proposed; source calls the sample thin
- name: illuminated_length_fraction
  min: 0.05
  max: 0.5
  unit: '-'
  note: the direction-selection knob, realised in a print as which region you poke
    or heat
- name: light_intensity_mW_per_cm2
  min: null
  max: null
  unit: mW/cm^2
  note: threshold for triggering; no value in the abstract
references:
- doi: 10.1039/d4sm00037d
  arxiv: null
  title: Achieving controllable and reversible snap-through in pre-strained strips
    of liquid crystalline elastomers
  year: 2024
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- lock
- conform
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: relative to tip_bistable the new content is direction-selectable
  snap-through and two-state retention, i.e. a toggle that remembers, which suits
  a fingertip that must present one of two faces. Abstract only (no text file for
  this hit), so no snap force, no snap time, no threshold values. No print evidence
  of any process, modelling study. The LCE itself is not a filament, so a PLA/PETG
  equivalent keeps the clamped pre-strained geometry and replaces light with local
  mechanical or thermal actuation; hence 0.5, geometry reproducible, material not.
  bio_scale_mm is my estimate.'
provenance:
  query: snap-through time bistable strip dynamics
  seed: s012
  source: openalex
  worker: s012
  batch: 4
---

# Bidirectional snap in pre-strained strip

Organism: none (clamped, pre-strained liquid crystalline elastomer strip).

Structure. A thin strip clamped at both ends and installed with an imposed strain so it buckles into one of two mirror-image arches; illumination locally drives the nematic-to-isotropic contraction of the liquid crystalline elastomer. Studied with a semi-analytical model plus finite-element simulations.

Function. A two-state toggle that can be snapped up or down on demand and left in whichever state it reached, so the shape persists with no power, and in one pre-strain regime removing the light erases the buckling and returns the strip flat so a new shape can be written. That is a re-programmable tactile or latch element for a fingertip brick.

Mechanism. Photo-induced strain changes the natural length of the illuminated region, and the snap-through is triggered and its direction chosen by tuning light intensity and the area and position of the illuminated patch, giving a quick release of stored potential energy in the chosen direction. On removal of the field the strip settles into one of the two stable buckled states, which is how the state is stored; the pre-strain sets whether both states survive or the flat state wins.

Scale: organism 10 to 50 mm; proposed brick 30 to 80 mm.

References:
- Achieving controllable and reversible snap-through in pre-strained strips of liquid crystalline elastomers (2024), doi:10.1039/d4sm00037d
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. OVERLAP: relative to tip_bistable the new content is direction-selectable snap-through and two-state retention, i.e. a toggle that remembers, which suits a fingertip that must present one of two faces. Abstract only (no text file for this hit), so no snap force, no snap time, no threshold values. No print evidence of any process, modelling study. The LCE itself is not a filament, so a PLA/PETG equivalent keeps the clamped pre-strained geometry and replaces light with local mechanical or thermal actuation; hence 0.5, geometry reproducible, material not. bio_scale_mm is my estimate.
