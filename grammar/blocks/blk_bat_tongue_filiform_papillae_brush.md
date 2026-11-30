---
id: blk_bat_tongue_filiform_papillae_brush
name: Bat tongue filiform papillae brush
organism: 'Glossophaga soricina and other glossophagine nectar bats (Chiroptera: Phyllostomidae)'
structure: A very long protrusible tongue whose dorsum and tip are carpeted with hair-like
  filiform papillae that stand erect and form a soft brush. Papilla length and abundance,
  not tongue length alone, set the size of the brush; a closely related genus has
  almost no papillae and uses grooves instead.
function: The brush mops dilute nectar out of bell-shaped flowers by viscous dipping,
  so small or diffusely spread liquid rewards are taken without destroying the flower.
  Bats with shorter, sparser papillae and a shorter protrusion stroke extract less
  nectar per visit even at the same licking rate.
mechanism: Each lapping stroke dips the erect brush into the fluid and drags it back
  out; the dense hair array multiplies the wetted surface and holds a liquid film
  in the gaps between bristles, so a fixed volume rides to the mouth per cycle. Erection
  of the papillae (driven by blood flow in the bat) increases both effective surface
  and trapped volume. Because the bristles are compliant and densely packed, the brush
  conforms to curved and concave interiors it is pressed into.
bio_scale_mm:
- 25.0
- 70.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- hydraulic
parameters:
- name: brush_reach_mm
  min: 25
  max: 70
  unit: mm
  note: bracketed from the ca. 25 mm tongue-tip stroke and the statement that the
    tongue may exceed body length; no linear tongue length is reported
- name: stroke_amplitude_mm
  min: 20
  max: 25
  unit: mm
  note: amplitude of tongue-tip movement measured at 20 mm below the feeder rim (Tschapka
    2015)
- name: laps_per_visit
  min: 4
  max: 7
  unit: cycles
  note: stereotypic dipping/retracting cycles per feeding visit (Tschapka 2015)
- name: fluid_sugar_percent
  min: 4
  max: 30
  unit: '% m/m'
  note: sugar concentration range of bat-pollinated flower nectar, i.e. the liquid
    the mop is tuned to (Tschapka 2015)
- name: bristle_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed print sweep, not from source; FDM-realisable in 95A TPU
- name: bristle_diameter_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed print sweep, not from source; sets capillary gap together with pitch
- name: bristle_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed print sweep; governs liquid held between bristles and how far the
    array conforms
- name: tip_conform_radius_mm
  min: 5
  max: 40
  unit: mm
  note: proposed template range for the concave surface the brush is pressed into
references:
- doi: 10.1126/sciadv.1500525
  arxiv: null
  title: Nectar uptake in bats using a pumping-tongue mechanism
  year: 2015
  resolved: true
- doi: 10.1242/jeb.251404
  arxiv: null
  title: 'Convergent mechanisms, divergent strategies: a comparison of nectar intake
    between a generalist and a specialist bat species'
  year: 2026
  resolved: true
- doi: 10.1002/jmor.1051480305
  arxiv: null
  title: Feeding adaptations in the hairs and tongues of nectar-feeding bats
  year: 1976
  resolved: true
tags:
- brush
- wipe
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'No source in this seed printed anything, so both evidence lists are empty.
  Overlaps pad_bristle (insect grooming setae and combs, status template) and the
  pad_* tip family: it is a tip-mounted bristle array. It differs in being a liquid-holding
  mop rather than a dry-particle comb, and its useful content is the link between
  bristle geometry (length, abundance, pitch) and per-stroke liquid load, which the
  two bat papers compare across species. bio_scale_mm is derived, not reported: the
  25 mm value is the measured tip stroke and the upper bound follows the statement
  that the tongue may exceed body length. print_scale_mm 15-45 mm is my choice for
  a fingertip brush tile on a cobot gripper (no printed analogue to copy). The hemodynamic
  erection of the papillae is Tschapka''s summary of earlier work, not a measurement
  in this paper. Card shares its mechanism with the honeybee card below (convergence);
  keep both only if the switchable-wetting idea gets its own template.'
provenance:
  query: bat tongue hairs nectar feeding
  seed: s088
  source: openalex
  worker: s088
  batch: 1
---

# Bat tongue filiform papillae brush

Organism: Glossophaga soricina and other glossophagine nectar bats (Chiroptera: Phyllostomidae).

Structure. A very long protrusible tongue whose dorsum and tip are carpeted with hair-like filiform papillae that stand erect and form a soft brush. Papilla length and abundance, not tongue length alone, set the size of the brush; a closely related genus has almost no papillae and uses grooves instead.

Function. The brush mops dilute nectar out of bell-shaped flowers by viscous dipping, so small or diffusely spread liquid rewards are taken without destroying the flower. Bats with shorter, sparser papillae and a shorter protrusion stroke extract less nectar per visit even at the same licking rate.

Mechanism. Each lapping stroke dips the erect brush into the fluid and drags it back out; the dense hair array multiplies the wetted surface and holds a liquid film in the gaps between bristles, so a fixed volume rides to the mouth per cycle. Erection of the papillae (driven by blood flow in the bat) increases both effective surface and trapped volume. Because the bristles are compliant and densely packed, the brush conforms to curved and concave interiors it is pressed into.

Scale: organism 25 to 70 mm; proposed brick 15 to 45 mm.

References:
- Nectar uptake in bats using a pumping-tongue mechanism (2015), doi:10.1126/sciadv.1500525
- Convergent mechanisms, divergent strategies: a comparison of nectar intake between a generalist and a specialist bat species (2026), doi:10.1242/jeb.251404
- Feeding adaptations in the hairs and tongues of nectar-feeding bats (1976), doi:10.1002/jmor.1051480305

Notes. No source in this seed printed anything, so both evidence lists are empty. Overlaps pad_bristle (insect grooming setae and combs, status template) and the pad_* tip family: it is a tip-mounted bristle array. It differs in being a liquid-holding mop rather than a dry-particle comb, and its useful content is the link between bristle geometry (length, abundance, pitch) and per-stroke liquid load, which the two bat papers compare across species. bio_scale_mm is derived, not reported: the 25 mm value is the measured tip stroke and the upper bound follows the statement that the tongue may exceed body length. print_scale_mm 15-45 mm is my choice for a fingertip brush tile on a cobot gripper (no printed analogue to copy). The hemodynamic erection of the papillae is Tschapka's summary of earlier work, not a measurement in this paper. Card shares its mechanism with the honeybee card below (convergence); keep both only if the switchable-wetting idea gets its own template.
