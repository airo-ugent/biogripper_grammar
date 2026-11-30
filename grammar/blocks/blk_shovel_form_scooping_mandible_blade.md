---
id: blk_shovel_form_scooping_mandible_blade
name: Shovel-form scooping mandible blade
organism: Cataglyphis longipedem (harvester ant; spelled Cataglyphus in the source),
  Formicinae
structure: A broad, flattened, scoop-shaped mandible blade with a wide concave face
  and only coarse apical teeth instead of a fine saw, its cuticle heavily sclerotized
  so a thin plate acts as a stiff shovel.
function: 'Serves solitary scavenging and nest maintenance in arid ground: pushing
  into, lifting, scraping and carrying loose soil and debris without chipping the
  edge.'
mechanism: Blade width spreads the normal load over a large area, lowering bearing
  pressure so the edge skims and lifts granular substrate rather than digging in and
  abrading. Sclerotization raises bending stiffness without adding thickness, so a
  thin concave shell still transmits a scraping load. The pair closes as a shallow
  bucket, trapping the loose load between two opposed concave faces.
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: blade width
  min: 8
  max: 30
  unit: mm
  note: proposed at print scale; width is the parameter that sets bearing pressure
- name: blade length
  min: 12
  max: 40
  unit: mm
  note: proposed
- name: concave face depth
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed; sag of the scoop, sets carried granular volume
- name: wall thickness at blade
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed; keep at or above 3 perimeters so the face is monocoque, not infill
- name: working edge radius
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; blunt (upper end) for scraping curved surfaces, sharp (lower) for
    breaking crust
- name: apical tooth count
  min: 0
  max: 4
  unit: count
  note: source describes a shovel with no fine dentition; coarse teeth only
- name: edge band infill
  min: 40
  max: 100
  unit: '%'
  note: proposed substitute for sclerotization - gradient infill to stiffen a thin
    blade
references:
- doi: 10.1101/2021.08.26.457866
  arxiv: null
  title: Comparative analysis of mandible morphology in four ant species with different
    foraging and nesting habits
  year: 2021
  resolved: true
tags:
- scrape
- clean
- grasp
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: shares the scooping intent with the tip_nail_scoop family (blk_human_fingertip_scoop_under_wedge,
  blk_primate_fingernail_scooping_edge), blk_fish_mouth_scooping_chamber, blk_teleost_jaws_scoop_pinch_from_substrate
  and blk_bee_labellum_bristled_scoop_tip. The distinct claim is shovelling a granular
  medium: a wide low-bearing-pressure blade whose stiffness comes from material (sclerotization,
  here replaced by gradient infill or a harder filament band) rather than thickness,
  which is the case our wipe pads and scrapers need on curved concave surfaces. Source
  is comparative morphology only (SEM plus EDX zinc content); it reports no forces,
  angles or dimensions, so bio_scale_mm is my estimate and the edge-radius and infill
  values are proposals. Highest-confidence card of this seed because the geometry
  is trivially FDM-printable, but it is the least ''mechanism''-like: no moving part,
  so actuation is host_jaw/passive only.'
provenance:
  query: ant mandible grasping
  seed: b007
  source: crossref
  worker: b007
  batch: 3
---

# Shovel-form scooping mandible blade

Organism: Cataglyphis longipedem (harvester ant; spelled Cataglyphus in the source), Formicinae.

Structure. A broad, flattened, scoop-shaped mandible blade with a wide concave face and only coarse apical teeth instead of a fine saw, its cuticle heavily sclerotized so a thin plate acts as a stiff shovel.

Function. Serves solitary scavenging and nest maintenance in arid ground: pushing into, lifting, scraping and carrying loose soil and debris without chipping the edge.

Mechanism. Blade width spreads the normal load over a large area, lowering bearing pressure so the edge skims and lifts granular substrate rather than digging in and abrading. Sclerotization raises bending stiffness without adding thickness, so a thin concave shell still transmits a scraping load. The pair closes as a shallow bucket, trapping the loose load between two opposed concave faces.

Scale: organism 0.5 to 4 mm; proposed brick 25 to 60 mm.

References:
- Comparative analysis of mandible morphology in four ant species with different foraging and nesting habits (2021), doi:10.1101/2021.08.26.457866

Notes. Overlap: shares the scooping intent with the tip_nail_scoop family (blk_human_fingertip_scoop_under_wedge, blk_primate_fingernail_scooping_edge), blk_fish_mouth_scooping_chamber, blk_teleost_jaws_scoop_pinch_from_substrate and blk_bee_labellum_bristled_scoop_tip. The distinct claim is shovelling a granular medium: a wide low-bearing-pressure blade whose stiffness comes from material (sclerotization, here replaced by gradient infill or a harder filament band) rather than thickness, which is the case our wipe pads and scrapers need on curved concave surfaces. Source is comparative morphology only (SEM plus EDX zinc content); it reports no forces, angles or dimensions, so bio_scale_mm is my estimate and the edge-radius and infill values are proposals. Highest-confidence card of this seed because the geometry is trivially FDM-printable, but it is the least 'mechanism'-like: no moving part, so actuation is host_jaw/passive only.
