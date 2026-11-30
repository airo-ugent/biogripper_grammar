---
id: blk_wettable_claw_pins_water_meniscus
name: Wettable claw pins water meniscus
organism: Galerucella nymphaeae (water-lily beetle, Chrysomelidae) - tarsus-to-claw
  junction
structure: Body and legs clothed in short water-repellent setae that trap a plastron
  air film, ending in a smooth, wettable pair of curved tarsal claws that stay submerged
  while the tarsus immediately above them stays dry.
function: 'Tethers the beetle to the air-water interface during interfacial flight:
  the pinned meniscus opposes its weight on the wing upstroke and the wing lift on
  the downstroke, so it skims in a near-flat plane at up to 0.5 m/s without sinking
  or being pulled off.'
mechanism: Water wets the claw but not the hairy tarsus, so the three-phase contact
  line sits fixed on that wettability boundary and cannot slide up or down the claw.
  Surface tension along the pinned line then gives a restoring force that scales with
  the length of the line times the number of engaged legs, less body weight, and -
  unlike suction - it pulls back in both normal directions. Differential wetting,
  not shape or glue, is the load-bearing element.
bio_scale_mm:
- 0.3
- 3.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: contact-line radius at the joint
  min: null
  max: null
  unit: mm
  note: the source defines the restoring force through this radius but the numeral
    is inside a stripped equation span; it is the linear scaling term, so the printed
    analogue is the perimeter of the wetted feature
- name: engaged anchor points
  min: 2
  max: 4
  unit: count
  note: four legs carry the interface load in normal interfacial flight; scales directly
    to claw pairs per fingertip
- name: wettable feature count per leg
  min: 2
  max: 2
  unit: count
  note: the paired claws of one tarsus
- name: wettability contrast of the pad face
  min: 0
  max: 1
  unit: fraction
  note: 'my design variable, not the source''s: air-trapping rough area versus fully
    wetted claw area'
- name: setal texture feature size
  min: null
  max: null
  unit: mm
  note: plastron-holding setae shown by electron microscopy only; no measurement in
    the extract
- name: sustained speed along the interface
  min: 0
  max: 0.5
  unit: m/s
  note: shows the anchor holds under dynamic load, not drag-out
- name: free-surface film thickness needed
  min: null
  max: null
  unit: mm
  note: unstated; a working print needs enough liquid to form a meniscus, which bounds
    use to wet wiping rather than dry grasping
references:
- doi: null
  arxiv: '1405.2298'
  title: Surface Tension dominates Insect Flight on Fluid Interfaces
  year: 2014
  resolved: true
tags:
- adhere
- lock
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: adjacent to blk_tree_frog_wet_capillary_toe_pad and blk_honeybee_switchable_wetting_hair_mat
  (wet capillary and switchable-wetting adhesion) and to blk_air_entrapping_underwater_mushroom_array
  plus blk_beetle_hairy_tarsal_adhesive_pad (Chrysomelidae plastron and tarsal hairs
  - same beetle family, opposite job). The distinct idea is a single pinned contact
  line at a protruding wettable claw, giving bidirectional normal restraint on a free
  surface instead of a distributed pad suction. DATA QUALITY: numerals carried by
  MathJax were lost in this arXiv HTML extract - body length, contact-line radius,
  restoring force and wingbeat frequency all read blank. BIO SCALE is therefore a
  bounded inference: the text gives interfacial speeds up to 0.5 m/s at over fifty
  body lengths per second, so body length is under ~10 mm and a tarsus-plus-claws
  unit is a few mm; treat 0.3-3 mm as inferred, and the restoring-force formula is
  quoted qualitatively only. NO PRINT: neither paper built this, so both evidence
  lists are empty and this card is a proposal, not a demonstration. FDM is plausible
  only as geometry plus texture - a rough, air-trapping TPU pad face for the dry part
  and a smooth wettable PLA or PETG claw tip piercing the film - which is why confidence
  is 0.35; the physics needs a continuous liquid surface, so it suits bracing while
  scraping a soapy or flooded curved surface, not dry adhesion, and fouling of the
  rough face by detergent or debris is the main risk I would test first.'
provenance:
  query: insect claw
  seed: b011
  source: arxiv
  worker: b011
  batch: 3
---

# Wettable claw pins water meniscus

Organism: Galerucella nymphaeae (water-lily beetle, Chrysomelidae) - tarsus-to-claw junction.

Structure. Body and legs clothed in short water-repellent setae that trap a plastron air film, ending in a smooth, wettable pair of curved tarsal claws that stay submerged while the tarsus immediately above them stays dry.

Function. Tethers the beetle to the air-water interface during interfacial flight: the pinned meniscus opposes its weight on the wing upstroke and the wing lift on the downstroke, so it skims in a near-flat plane at up to 0.5 m/s without sinking or being pulled off.

Mechanism. Water wets the claw but not the hairy tarsus, so the three-phase contact line sits fixed on that wettability boundary and cannot slide up or down the claw. Surface tension along the pinned line then gives a restoring force that scales with the length of the line times the number of engaged legs, less body weight, and - unlike suction - it pulls back in both normal directions. Differential wetting, not shape or glue, is the load-bearing element.

Scale: organism 0.3 to 3 mm; proposed brick 15 to 50 mm.

References:
- Surface Tension dominates Insect Flight on Fluid Interfaces (2014), arXiv:1405.2298

Notes. OVERLAP: adjacent to blk_tree_frog_wet_capillary_toe_pad and blk_honeybee_switchable_wetting_hair_mat (wet capillary and switchable-wetting adhesion) and to blk_air_entrapping_underwater_mushroom_array plus blk_beetle_hairy_tarsal_adhesive_pad (Chrysomelidae plastron and tarsal hairs - same beetle family, opposite job). The distinct idea is a single pinned contact line at a protruding wettable claw, giving bidirectional normal restraint on a free surface instead of a distributed pad suction. DATA QUALITY: numerals carried by MathJax were lost in this arXiv HTML extract - body length, contact-line radius, restoring force and wingbeat frequency all read blank. BIO SCALE is therefore a bounded inference: the text gives interfacial speeds up to 0.5 m/s at over fifty body lengths per second, so body length is under ~10 mm and a tarsus-plus-claws unit is a few mm; treat 0.3-3 mm as inferred, and the restoring-force formula is quoted qualitatively only. NO PRINT: neither paper built this, so both evidence lists are empty and this card is a proposal, not a demonstration. FDM is plausible only as geometry plus texture - a rough, air-trapping TPU pad face for the dry part and a smooth wettable PLA or PETG claw tip piercing the film - which is why confidence is 0.35; the physics needs a continuous liquid surface, so it suits bracing while scraping a soapy or flooded curved surface, not dry adhesion, and fouling of the rough face by detergent or debris is the main risk I would test first.
