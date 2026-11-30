---
id: blk_hierarchical_mushroom_tipped_fibril
name: Hierarchical mushroom-tipped fibril field
organism: Gekko gecko (tokay gecko), lamella/seta/branch/spatula hierarchy
structure: Primary setae branch into finer fibrils that end in flat spatular tips
  only about 5 nm thick; synthetic analogues place mushroom-capped fibrils on top
  of a coarser supporting post layer.
function: Holds strong, stable attachment on rough, dusty or curved surfaces where
  a flat pad or a single-level fibril array would touch only on the asperity peaks.
mechanism: Splitting one contact into many slender fibrils raises compliance so more
  tips reach the surface, and keeps stored elastic energy below the adhesion work
  so the tips stay attached. Mushroom caps move stress away from the contact edge,
  resisting cracking and hiding surface defects. Xu 2022 reports nearly 200 mN from
  a single spatula-tipped seta and a tokay resisting 20.1 N over 227 mm2 of front-foot
  pad.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: primary_post_height
  min: 2
  max: 6
  unit: mm
  note: proposed coarse analogue of the setal layer; sources report micrometre and
    nanometre levels only
- name: primary_pitch
  min: 3
  max: 8
  unit: mm
  note: proposed; the FDM-resolvable level of the hierarchy
- name: secondary_post_diameter
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed; the print floor is about one bead, so the real second level is unreachable
- name: tip_land_diameter
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; the mushroom cap printed as a bridged disc
- name: conformable_radius_of_curvature
  min: 15
  max: 150
  unit: mm
  note: proposed target range for the curved and concave spots this gripper cleans;
    no curvature radius in the sources
- name: pad_area
  min: 200
  max: 800
  unit: mm2
  note: lower bound taken from the 227 mm2 tokay front-foot adhesive area
references:
- doi: 10.1007/s11465-022-0699-x
  arxiv: null
  title: 'Learning from biological attachment devices: applications of bioinspired
    reversible adhesive methods in robotics'
  year: 2022
  resolved: true
- doi: 10.1080/19475411.2023.2168783
  arxiv: null
  title: A strong and reversible adhesive fibrillar surface based on an advanced composite
    with high strength and strong adhesion
  year: 2023
  resolved: true
- doi: 10.3390/ma18071620
  arxiv: null
  title: 'Controlled Dry Adhesion of Bio-Inspired Fibrillar Polymers: Mechanics, Strategies,
    and Recent Advances'
  year: 2025
  resolved: true
tags:
- conform
- adhere
- clean
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'Size values reported by Xu 2022 and carried into the parameters above: 100
  to 1000 spatulae per seta, equivalent separation distance 0.38 to 0.81 nm, spatular
  tips about 5 nm thick, beta-keratin modulus about 1.4 GPa, single-seta adhesion
  nearly 200 mN, 20.1 N pull resisted over 227 mm2 of front-foot pad. The review states
  mushroom-shaped fibrils outperform planar, spherical and spatulate tips, and that
  hierarchical designs trade wear resistance and tip clustering for compliance on
  rough surfaces - which is why it says hierarchical adhesives are rarely used on
  robots. Liu 2023 supports the same point from the other side: its wedge array held
  strong stable adhesion on rough as well as smooth substrates. Fabrication routes
  named by the review are photolithography, etching, demoulding from masters and two-photon
  lithography to about 300 nm resolution - none of them filament printing, so both
  evidence lists are empty (no source printed or cast this specific geometry that
  I read). OVERLAP: geometry family of pad_bristle (blk_tapered_rooted_hair_bristle_array,
  blk_string_drawn_fdm_bristle_field) and pad_core (blk_buckling_gated_printed_tpu_post_array);
  the new claim for our library is that a two-level post field is what lets a pad
  grip a curved or rough surface, which no existing pad_* brick states as its purpose.
  FDM reality: 5 nm spatulae and micrometre mushroom caps are far below print resolution,
  so an FDM version buys conformability and local compliance, not van der Waals adhesion
  - hence 0.35.'
provenance:
  query: anisotropic microwedge low-cost fabrication
  seed: g012
  source: openalex
  worker: g012
  batch: 4
---

# Hierarchical mushroom-tipped fibril field

Organism: Gekko gecko (tokay gecko), lamella/seta/branch/spatula hierarchy.

Structure. Primary setae branch into finer fibrils that end in flat spatular tips only about 5 nm thick; synthetic analogues place mushroom-capped fibrils on top of a coarser supporting post layer.

Function. Holds strong, stable attachment on rough, dusty or curved surfaces where a flat pad or a single-level fibril array would touch only on the asperity peaks.

Mechanism. Splitting one contact into many slender fibrils raises compliance so more tips reach the surface, and keeps stored elastic energy below the adhesion work so the tips stay attached. Mushroom caps move stress away from the contact edge, resisting cracking and hiding surface defects. Xu 2022 reports nearly 200 mN from a single spatula-tipped seta and a tokay resisting 20.1 N over 227 mm2 of front-foot pad.

Scale: organism 10 to 20 mm; proposed brick 20 to 40 mm.

References:
- Learning from biological attachment devices: applications of bioinspired reversible adhesive methods in robotics (2022), doi:10.1007/s11465-022-0699-x
- A strong and reversible adhesive fibrillar surface based on an advanced composite with high strength and strong adhesion (2023), doi:10.1080/19475411.2023.2168783
- Controlled Dry Adhesion of Bio-Inspired Fibrillar Polymers: Mechanics, Strategies, and Recent Advances (2025), doi:10.3390/ma18071620

Notes. Size values reported by Xu 2022 and carried into the parameters above: 100 to 1000 spatulae per seta, equivalent separation distance 0.38 to 0.81 nm, spatular tips about 5 nm thick, beta-keratin modulus about 1.4 GPa, single-seta adhesion nearly 200 mN, 20.1 N pull resisted over 227 mm2 of front-foot pad. The review states mushroom-shaped fibrils outperform planar, spherical and spatulate tips, and that hierarchical designs trade wear resistance and tip clustering for compliance on rough surfaces - which is why it says hierarchical adhesives are rarely used on robots. Liu 2023 supports the same point from the other side: its wedge array held strong stable adhesion on rough as well as smooth substrates. Fabrication routes named by the review are photolithography, etching, demoulding from masters and two-photon lithography to about 300 nm resolution - none of them filament printing, so both evidence lists are empty (no source printed or cast this specific geometry that I read). OVERLAP: geometry family of pad_bristle (blk_tapered_rooted_hair_bristle_array, blk_string_drawn_fdm_bristle_field) and pad_core (blk_buckling_gated_printed_tpu_post_array); the new claim for our library is that a two-level post field is what lets a pad grip a curved or rough surface, which no existing pad_* brick states as its purpose. FDM reality: 5 nm spatulae and micrometre mushroom caps are far below print resolution, so an FDM version buys conformability and local compliance, not van der Waals adhesion - hence 0.35.
