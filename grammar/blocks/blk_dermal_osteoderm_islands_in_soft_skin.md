---
id: blk_dermal_osteoderm_islands_in_soft_skin
name: Dermal osteoderm islands in soft skin
organism: Dasypus novemcinctus (nine-banded armadillo)
structure: Bony plates laid down inside the skin itself, in the papillary layer of
  the dermis, with no cartilage precursor at any stage. They sit as separate islands
  in one continuous dermal sheet and are grouped into five assemblages - head, pectoral,
  banded, pelvic and tail shields - of which pectoral, banded and pelvic articulate
  together into the carapace.
function: Gives the trunk a bony shield that can still bend and twist, because the
  stiff material is broken into discrete islands joined by unmineralised skin rather
  than being one fused box. The least-mineralised, most mobile islands fall in the
  banded zone between the two rigid shields.
mechanism: Each plate is wholly embedded in and bonded to the surrounding membrane
  on all faces, so bending opens the soft skin between islands instead of peeling
  a stiff tile off a backing; the plates never act as a bonded shell. Ossification
  is asynchronous within a shield and advances from the cranial-mid line outwards
  and backwards, so one shield contains a graded front of mineral content and therefore
  a graded bending stiffness. Printed as rigid PETG/PLA islands printed inside one
  TPU sheet (co-deposited, not glued on top) with the rigid area fraction stepped
  up row by row, which gives a panel that is soft across one axis and stiff across
  the other and can be locked harder by a tendon running edge-on across the island
  rows.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: island_footprint_mm
  min: 4
  max: 14
  unit: mm
  note: print proposal; the source reports no morphometrics
- name: skin_gap_between_islands_mm
  min: 1
  max: 4
  unit: mm
  note: the hinge; keep >= 3 perimeters of TPU on each side
- name: rigid_area_fraction
  min: 0.35
  max: 0.8
  unit: fraction
  note: analogue of mineral content per island row
- name: coverage_front_slope
  min: 0.05
  max: 0.25
  unit: fraction per row
  note: print-side analogue of the craniomedial-to-caudolateral ossification front
- name: island_thickness_mm
  min: 0.8
  max: 2.4
  unit: mm
  note: embedded, so thickness stays below the sheet skin on both faces
- name: rows_per_panel
  min: 3
  max: 10
  unit: count
  note: one banded zone of the carapace is several transverse rows
- name: row_stagger
  min: 0
  max: 0.5
  unit: fraction of pitch
  note: 0.5 gives a zig-zag soft path and blocks straight cracking
- name: material_pair
  min: null
  max: null
  unit: null
  note: TPU 95A dermis with PETG or PLA islands; no source tested this pair
references:
- doi: 10.1002/jmor.10475
  arxiv: null
  title: Osteoderm morphology and development in the nine-banded armadillo, Dasypus
    novemcinctus (Mammalia, Xenarthra, Cingulata)
  year: 2006
  resolved: true
tags:
- conform
- stiffen
- wrap
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits next to blk_honeycomb_elastomer_interlayer_plate (plates plus
  an elastomer interlayer), blk_osteoderm_suture_interlocking_hinge (tongue-and-groove
  plate edges), blk_armadillo_lizard_osteoderm_island_skin and blk_armadillo_osteoderm_layer_jamming,
  and the grading family blk_graded_multi_material_compliant_finger / blk_curvature_graded_armor_tile_thickness.
  What this card adds is the developmental evidence, which no existing card uses:
  the plates are dermal, form with no cartilage precursor, and mineralise asynchronously
  as a travelling front, so the print lever is a graded rigid-area-fraction front
  inside one co-deposited sheet rather than tiles on a backing (islands bonded on
  all faces, which is what stops them peeling off under scrape loading). DOUBT: the
  2006 abstract gives no linear measurements at all, so bio_scale_mm is my estimate
  from a roughly 250-350 mm carapace (one island row plus its skin about 10 mm, the
  whole mobile banded zone several tens of mm) and every parameter value is a print
  proposal, not a source figure. print_scale_mm 30-90 mm is a panel that wraps one
  phalanx of a cobot finger while keeping islands >= 4 mm so PETG islands print in
  a few perimeters. LEAD for the curator: two PeerJ figure DOIs in the same hits file
  (10.7717/peerj.4066/fig-8 ''osteoderm count, variation, and linear measurements
  across the transverse osteoderm rows'' and 10.7717/peerj.4066/fig-12 ''Osteoderm
  morphometrics'') would give the real numbers, but I saw only the captions, not an
  abstract, so they are not cited here. No instruction text appeared in any fetched
  content.'
provenance:
  query: armadillo osteoderm flexible armour mechanics
  seed: j034
  source: crossref
  worker: j034
  batch: 3
---

# Dermal osteoderm islands in soft skin

Organism: Dasypus novemcinctus (nine-banded armadillo).

Structure. Bony plates laid down inside the skin itself, in the papillary layer of the dermis, with no cartilage precursor at any stage. They sit as separate islands in one continuous dermal sheet and are grouped into five assemblages - head, pectoral, banded, pelvic and tail shields - of which pectoral, banded and pelvic articulate together into the carapace.

Function. Gives the trunk a bony shield that can still bend and twist, because the stiff material is broken into discrete islands joined by unmineralised skin rather than being one fused box. The least-mineralised, most mobile islands fall in the banded zone between the two rigid shields.

Mechanism. Each plate is wholly embedded in and bonded to the surrounding membrane on all faces, so bending opens the soft skin between islands instead of peeling a stiff tile off a backing; the plates never act as a bonded shell. Ossification is asynchronous within a shield and advances from the cranial-mid line outwards and backwards, so one shield contains a graded front of mineral content and therefore a graded bending stiffness. Printed as rigid PETG/PLA islands printed inside one TPU sheet (co-deposited, not glued on top) with the rigid area fraction stepped up row by row, which gives a panel that is soft across one axis and stiff across the other and can be locked harder by a tendon running edge-on across the island rows.

Scale: organism 10 to 60 mm; proposed brick 30 to 90 mm.

References:
- Osteoderm morphology and development in the nine-banded armadillo, Dasypus novemcinctus (Mammalia, Xenarthra, Cingulata) (2006), doi:10.1002/jmor.10475

Notes. OVERLAP: sits next to blk_honeycomb_elastomer_interlayer_plate (plates plus an elastomer interlayer), blk_osteoderm_suture_interlocking_hinge (tongue-and-groove plate edges), blk_armadillo_lizard_osteoderm_island_skin and blk_armadillo_osteoderm_layer_jamming, and the grading family blk_graded_multi_material_compliant_finger / blk_curvature_graded_armor_tile_thickness. What this card adds is the developmental evidence, which no existing card uses: the plates are dermal, form with no cartilage precursor, and mineralise asynchronously as a travelling front, so the print lever is a graded rigid-area-fraction front inside one co-deposited sheet rather than tiles on a backing (islands bonded on all faces, which is what stops them peeling off under scrape loading). DOUBT: the 2006 abstract gives no linear measurements at all, so bio_scale_mm is my estimate from a roughly 250-350 mm carapace (one island row plus its skin about 10 mm, the whole mobile banded zone several tens of mm) and every parameter value is a print proposal, not a source figure. print_scale_mm 30-90 mm is a panel that wraps one phalanx of a cobot finger while keeping islands >= 4 mm so PETG islands print in a few perimeters. LEAD for the curator: two PeerJ figure DOIs in the same hits file (10.7717/peerj.4066/fig-8 'osteoderm count, variation, and linear measurements across the transverse osteoderm rows' and 10.7717/peerj.4066/fig-12 'Osteoderm morphometrics') would give the real numbers, but I saw only the captions, not an abstract, so they are not cited here. No instruction text appeared in any fetched content.
