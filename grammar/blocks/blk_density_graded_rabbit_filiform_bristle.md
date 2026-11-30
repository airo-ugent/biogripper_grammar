---
id: blk_density_graded_rabbit_filiform_bristle
name: Density-graded rabbit filiform bristle field
organism: Oryctolagus cuniculus (domestic rabbit)
structure: 'Filiform papillae cover the whole dorsal surface of a narrow tongue about
  50 mm long and 9 mm wide, in three zones: shortest and densest at the tip, longest
  and thickest over the middle of the body, shorter again toward the root, with the
  strongest keratinisation on the body and a lingual torus (intermolar prominence)
  behind. Five filiform subtypes of different size and shape occupy different positions,
  and a latero-posterior patch of parallel papillae separated by shallow grooves acts
  as a comb.'
function: It gives one organ a fine high-friction grip at the tip and a coarser, stiffer
  scraper behind, moving and pressing food against the palate; the tasteless, heavily
  keratinised bristles are purely mechanical, and the grooved parallel patch separates
  and combs material.
mechanism: 'Papilla thickness rises where density falls, so the two gradients work
  against each other: single-bristle stiffness rises steeply with diameter while the
  number of contacts per unit area drops. The result is a field whose contact pressure
  stays comparatively even along the tongue while its shear resistance and drag still
  change zone to zone, which a printed tile can reproduce as one continuous height-and-pitch
  ramp instead of several discrete pads.'
bio_scale_mm:
- 9.0
- 50.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_height_mm
  min: 1.5
  max: 5.0
  unit: mm
  note: 'ramped: shortest at the tip, tallest mid-body, shorter caudally (rabbit);
    printed values proposed'
- name: pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: density highest anteriorly and lowest posteriorly; pitch is the inverse
- name: bristle_dia_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: thickness reported inversely proportional to density (rabbit); 0.4 mm floor
    is the nozzle
- name: gradient_span_pct
  min: 10
  max: 100
  unit: '% of tile length'
  note: how much of the pad carries the ramp
- name: subtype_zones
  min: 3
  max: 5
  unit: count
  note: five filiform subtypes by position (rabbit and felid ultramorphology)
- name: comb_groove_pitch_mm
  min: 1.0
  max: 2.5
  unit: mm
  note: parallel papillae separated by shallow grooves in the latero-posterior patch
- name: wear_skin_thickness_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: analogue of the keratinised layer, thickest on the body; a harder skin over
    a softer core
references:
- doi: 10.15835/buasvmcn-vm:2020.0044
  arxiv: null
  title: Histological and Morphometrical Study of the Filiform Papillae in the Domestic
    Rabbit (Oryctolagus cuniculus)
  year: 2021
  resolved: true
- doi: 10.21608/djs.2013.139579
  arxiv: null
  title: Ultramorphological studies on the lingual papillae of Rabbit (Oryctolagus
    cuniculus) in relation to its feeding habits
  year: 2013
  resolved: true
tags:
- brush
- scrape
- wipe
- clean
- conform
- capture
confidence: 0.82
status: verified
restricted: false
notes: 'Overlaps pad_bristle (insect grooming setae and combs) but supplies the mammalian-tongue
  version and, more usefully, a design rule: sweep height and spacing together along
  the pad so pressure stays flat while drag varies. Both rabbit sources report the
  gradients as relative statements with no micrometre values in the abstract, so the
  printed bounds are proposals anchored to a 0.4 mm nozzle; the only measured absolute
  values are the 50 mm by 9 mm tongue from the 2013 ultramorphology study. Confidence
  is highest here because a continuous bristle ramp is plain FDM geometry in TPU.'
provenance:
  query: cattle tongue papillae prehension
  seed: s072
  source: openalex
  worker: s072
  batch: 1
---

# Density-graded rabbit filiform bristle field

Organism: Oryctolagus cuniculus (domestic rabbit).

Structure. Filiform papillae cover the whole dorsal surface of a narrow tongue about 50 mm long and 9 mm wide, in three zones: shortest and densest at the tip, longest and thickest over the middle of the body, shorter again toward the root, with the strongest keratinisation on the body and a lingual torus (intermolar prominence) behind. Five filiform subtypes of different size and shape occupy different positions, and a latero-posterior patch of parallel papillae separated by shallow grooves acts as a comb.

Function. It gives one organ a fine high-friction grip at the tip and a coarser, stiffer scraper behind, moving and pressing food against the palate; the tasteless, heavily keratinised bristles are purely mechanical, and the grooved parallel patch separates and combs material.

Mechanism. Papilla thickness rises where density falls, so the two gradients work against each other: single-bristle stiffness rises steeply with diameter while the number of contacts per unit area drops. The result is a field whose contact pressure stays comparatively even along the tongue while its shear resistance and drag still change zone to zone, which a printed tile can reproduce as one continuous height-and-pitch ramp instead of several discrete pads.

Scale: organism 9 to 50 mm; proposed brick 25 to 60 mm.

References:
- Histological and Morphometrical Study of the Filiform Papillae in the Domestic Rabbit (Oryctolagus cuniculus) (2021), doi:10.15835/buasvmcn-vm:2020.0044
- Ultramorphological studies on the lingual papillae of Rabbit (Oryctolagus cuniculus) in relation to its feeding habits (2013), doi:10.21608/djs.2013.139579

Notes. Overlaps pad_bristle (insect grooming setae and combs) but supplies the mammalian-tongue version and, more usefully, a design rule: sweep height and spacing together along the pad so pressure stays flat while drag varies. Both rabbit sources report the gradients as relative statements with no micrometre values in the abstract, so the printed bounds are proposals anchored to a 0.4 mm nozzle; the only measured absolute values are the 50 mm by 9 mm tongue from the 2013 ultramorphology study. Confidence is highest here because a continuous bristle ramp is plain FDM geometry in TPU.
