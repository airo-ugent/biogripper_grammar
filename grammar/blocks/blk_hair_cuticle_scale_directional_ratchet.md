---
id: blk_hair_cuticle_scale_directional_ratchet
name: Hair cuticle scale directional ratchet
organism: Mammalia (natural brush hair; the source names no species, only 'natural
  hair' and its squamae)
structure: Each hair shaft is wrapped in overlapping cuticle cells (squamae) that
  stand proud of the surface and lie root-to-tip like shingles; a natural brush is
  a dense bundle of such shafts, all aligned.
function: For the animal the imbricate sheath gives the shaft its protective coat
  and its directional friction, which is why combed hair feels slick one way and catches
  the other. In the source's process the same shingled shaft shears a polymer solution
  into an aligned film.
mechanism: 'Drawing the brush across a wet electroactive polymer makes the scale edges
  act as a ratchet of micro-gateways: the fluid passes readily with the scales and
  is restricted against them, so each stroke aligns chain backbones and caps nanofibril
  aggregate growth. Charge transport rose up to 5.7 times over unprinted films. Backbone
  alignment alone did not guarantee the anisotropy, so the effect sits in the gate
  geometry rather than in simply having fibres.'
bio_scale_mm:
- 0.05
- 20.0
print_scale_mm:
- 5.0
- 30.0
fdm_evidence:
- hair-like filaments printed by FDM in PLA, conductive filament and magnetic iron
  filament (Kamata 2023), which shows a printed bristle can be the shaft but not the
  shingled skin; no scaled cuticle ratchet was printed in this seed
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: ratchet step pitch
  min: null
  max: null
  unit: mm
  note: Wang 2017 reports no cuticle dimensions; the FDM bead-and-layer pitch near
    0.2 mm is the printable floor, so a scaled ratchet needs a much coarser step than
    the biological one
- name: step height
  min: null
  max: null
  unit: mm
  note: not reported by the source; the effect is credited to squamae orientation,
    with no geometry quantified in the abstract
- name: bristle length
  min: 5
  max: 30
  unit: mm
  note: my printable assumption; neither source states hair lengths
- name: shear stroke rate
  min: 60
  max: 60
  unit: strokes per min
  note: the ratchet needs a steady draw; the brushing rigs in this seed run 60 reciprocal
    strokes per min (Oliveira 2025)
- name: anisotropy gain
  min: 5.7
  max: 5.7
  unit: x charge transport
  note: the reported ceiling from aligned natural-brush printing (Wang 2017); quoted
    as the payoff scale of the geometry, not as a gripper target
references:
- doi: 10.1073/pnas.1713634114
  arxiv: null
  title: Aggregation control in natural brush-printed conjugated polymer films and
    implications for enhancing charge transport
  year: 2017
  resolved: true
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects
  year: 2023
  resolved: true
- doi: 10.1038/s41598-025-21212-1
  arxiv: null
  title: Effect of prolonged brushing with different agents on surface characteristics
    of conventional and 3D-printed denture resins
  year: 2025
  resolved: true
tags:
- brush
- clean
- wipe
- scrape
- reach
confidence: 0.4
status: rejected
restricted: false
notes: 'The seed''s one genuine animal bristle mechanism with directional friction:
  shingled cuticle scales as a one-way pump. Proposed brick is an upscaled ratchet
  texture on bristle or scraper flanks so a wipe stroke moves fluid and debris along
  the field in one direction, which is a self-clearing route for a cleaning gripper.
  Overlaps blk_snake_scale (anisotropic friction from overlapping scales), blk_bat_fur_divaricate_hair_scales,
  blk_apical_ratchet_of_inclined_needle_hairs and blk_wavy_steep_set_hair_loop_substrate;
  it does not add printed evidence to any of them, which is the main weakness of this
  card - confidence is low and the class requirement for FDM evidence is met only
  indirectly through Kamata 2023''s printed hair. The mechanism transfer is also indirect:
  in Wang 2017 the ratchet works on a polymer fluid film during printing, not on a
  cleaned surface, and the authors explicitly warn that fibre alignment by itself
  does not produce the anisotropy. bio_scale_mm is my assumption for a hair shaft
  (diameter to length), since the abstract gives no dimensions.'
provenance:
  query: 3D printed brush bristles
  seed: p017
  source: openalex
  worker: p017
  batch: 3
---

# Hair cuticle scale directional ratchet

Organism: Mammalia (natural brush hair; the source names no species, only 'natural hair' and its squamae).

Structure. Each hair shaft is wrapped in overlapping cuticle cells (squamae) that stand proud of the surface and lie root-to-tip like shingles; a natural brush is a dense bundle of such shafts, all aligned.

Function. For the animal the imbricate sheath gives the shaft its protective coat and its directional friction, which is why combed hair feels slick one way and catches the other. In the source's process the same shingled shaft shears a polymer solution into an aligned film.

Mechanism. Drawing the brush across a wet electroactive polymer makes the scale edges act as a ratchet of micro-gateways: the fluid passes readily with the scales and is restricted against them, so each stroke aligns chain backbones and caps nanofibril aggregate growth. Charge transport rose up to 5.7 times over unprinted films. Backbone alignment alone did not guarantee the anisotropy, so the effect sits in the gate geometry rather than in simply having fibres.

Scale: organism 0.05 to 20 mm; proposed brick 5 to 30 mm.

FDM evidence:
- hair-like filaments printed by FDM in PLA, conductive filament and magnetic iron filament (Kamata 2023), which shows a printed bristle can be the shaft but not the shingled skin; no scaled cuticle ratchet was printed in this seed

References:
- Aggregation control in natural brush-printed conjugated polymer films and implications for enhancing charge transport (2017), doi:10.1073/pnas.1713634114
- Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects (2023), doi:10.1145/3586182.3615823
- Effect of prolonged brushing with different agents on surface characteristics of conventional and 3D-printed denture resins (2025), doi:10.1038/s41598-025-21212-1

Notes. The seed's one genuine animal bristle mechanism with directional friction: shingled cuticle scales as a one-way pump. Proposed brick is an upscaled ratchet texture on bristle or scraper flanks so a wipe stroke moves fluid and debris along the field in one direction, which is a self-clearing route for a cleaning gripper. Overlaps blk_snake_scale (anisotropic friction from overlapping scales), blk_bat_fur_divaricate_hair_scales, blk_apical_ratchet_of_inclined_needle_hairs and blk_wavy_steep_set_hair_loop_substrate; it does not add printed evidence to any of them, which is the main weakness of this card - confidence is low and the class requirement for FDM evidence is met only indirectly through Kamata 2023's printed hair. The mechanism transfer is also indirect: in Wang 2017 the ratchet works on a polymer fluid film during printing, not on a cleaned surface, and the authors explicitly warn that fibre alignment by itself does not produce the anisotropy. bio_scale_mm is my assumption for a hair shaft (diameter to length), since the abstract gives no dimensions.
