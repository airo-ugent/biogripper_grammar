---
id: blk_chiton_spicule_islands_in_soft_girdle
name: Chiton spicule islands in soft girdle
organism: Acanthochitona rubrolineata (chiton, Polyplacophora; compared with Acanthopleura
  loochooana)
structure: The animal carries two kinds of mineralised body element - the eight dorsal
  shell plates and a large number of separate spicules - and proteomics of both shows
  they are built from overlapping sets of matrix proteins, with eight plate proteins
  and eight spicule proteins shared between the two species. The matrix is rich in
  chitin-binding domains, so the mineral islands sit inside and are bonded to a chitin-protein
  soft tissue rather than fused into one shell.
function: It armours the animal with many small hard units instead of one continuous
  carapace, so the covered surface can still bend. The shared plate/spicule protein
  toolkit means the same construction rule is reused from the big dorsal valves down
  to the smallest girdle rods.
mechanism: 'Stiffness arrives in discontinuous islands separated by compliant matrix,
  so bending is taken up in the soft gaps and a crack has no continuous mineral surface
  to run across. Each hard unit is keyed to the tissue through its own organic (chitin-binding)
  interphase, which is what lets a brittle inclusion live in a flexible wall. For
  a brick this reads as a band of short rigid rods or caps co-printed in a soft TPU
  strip: abrasion-resistant locally, flexible globally.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: stiff island width
  min: 3
  max: 12
  unit: mm
  note: design range; neither abstract reports a spicule or plate size
- name: island pitch centre-to-centre
  min: 5
  max: 20
  unit: mm
  note: soft gap between islands is what permits bending
- name: soft matrix layer thickness
  min: 1
  max: 4
  unit: mm
  note: the continuous compliant phase, analogue of the chitin-protein matrix
- name: island protrusion above matrix face
  min: 0.5
  max: 3
  unit: mm
  note: the part that carries scraping and abrasion load
- name: stiff volume fraction of the face
  min: 0.2
  max: 0.6
  unit: fraction
  note: must stay below a continuous shell to keep the band flexible
- name: island edge draft
  min: 10
  max: 45
  unit: deg
  note: aids printing a hard inclusion inside soft TPU and keys it against pull-out
- name: band width across the finger
  min: 10
  max: 40
  unit: mm
  note: template range for a fingertip or finger segment skin
references:
- doi: 10.3390/ani16172651
  arxiv: null
  title: Proteomic Analysis of Biomineralization Proteins in the Shell Plates and
    Spicules of Chiton Acanthochitona rubrolineata
  year: 2026
  resolved: true
tags:
- conform
- scrape
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: closest existing bricks are blk_armadillo_lizard_osteoderm_island_skin
  (bone islands in flexible skin - the same design idea in a reptile) and blk_armadillo_osteoderm_layer_jamming;
  the pad_plain family already carries hard-insert-in-soft-pad options such as blk_dermis_to_bone_tethered_piston_columns,
  and co-printing hard into soft is evidenced elsewhere in the library by blk_co_printed_pla_tpu_gyroid_graded_core.
  What this card adds over those is a mollusc instance with the explicit statement
  that plates and spicules are homologous constructions sharing matrix proteins (8
  and 8 shared proteins between A. rubrolineata and A. loochooana) and that chitin-binding
  domains bond mineral to tissue - i.e. the interphase, not just the islands. EVIDENCE
  LIMIT, stated plainly: the source is a proteomics paper. It supports the existence
  of two mineralised element types, the shared protein toolkit and the chitin-binding/cadherin/ferritin/von
  Willebrand-type-A domains. It does NOT report girdle geometry, protective function,
  flexibility measurements, or any sizes; the bio_scale_mm range and every parameter
  are my design ranges, not source measurements, and no source printed anything by
  any process. The flexible-armour reading of the plates comes from general polyplacophoran
  background (the abstract only notes morphology conserved since the Cambrian), which
  is why confidence sits at 0.5 rather than higher. Print scale chosen as a finger-length
  band because the unit is a skin, not a whole finger. No instruction of any kind
  appeared in the fetched data.'
provenance:
  query: chiton shell plates flexibility armour
  seed: b037
  source: crossref
  worker: b037
  batch: 3
---

# Chiton spicule islands in soft girdle

Organism: Acanthochitona rubrolineata (chiton, Polyplacophora; compared with Acanthopleura loochooana).

Structure. The animal carries two kinds of mineralised body element - the eight dorsal shell plates and a large number of separate spicules - and proteomics of both shows they are built from overlapping sets of matrix proteins, with eight plate proteins and eight spicule proteins shared between the two species. The matrix is rich in chitin-binding domains, so the mineral islands sit inside and are bonded to a chitin-protein soft tissue rather than fused into one shell.

Function. It armours the animal with many small hard units instead of one continuous carapace, so the covered surface can still bend. The shared plate/spicule protein toolkit means the same construction rule is reused from the big dorsal valves down to the smallest girdle rods.

Mechanism. Stiffness arrives in discontinuous islands separated by compliant matrix, so bending is taken up in the soft gaps and a crack has no continuous mineral surface to run across. Each hard unit is keyed to the tissue through its own organic (chitin-binding) interphase, which is what lets a brittle inclusion live in a flexible wall. For a brick this reads as a band of short rigid rods or caps co-printed in a soft TPU strip: abrasion-resistant locally, flexible globally.

Scale: organism 10 to 50 mm; proposed brick 40 to 120 mm.

References:
- Proteomic Analysis of Biomineralization Proteins in the Shell Plates and Spicules of Chiton Acanthochitona rubrolineata (2026), doi:10.3390/ani16172651

Notes. Overlap: closest existing bricks are blk_armadillo_lizard_osteoderm_island_skin (bone islands in flexible skin - the same design idea in a reptile) and blk_armadillo_osteoderm_layer_jamming; the pad_plain family already carries hard-insert-in-soft-pad options such as blk_dermis_to_bone_tethered_piston_columns, and co-printing hard into soft is evidenced elsewhere in the library by blk_co_printed_pla_tpu_gyroid_graded_core. What this card adds over those is a mollusc instance with the explicit statement that plates and spicules are homologous constructions sharing matrix proteins (8 and 8 shared proteins between A. rubrolineata and A. loochooana) and that chitin-binding domains bond mineral to tissue - i.e. the interphase, not just the islands. EVIDENCE LIMIT, stated plainly: the source is a proteomics paper. It supports the existence of two mineralised element types, the shared protein toolkit and the chitin-binding/cadherin/ferritin/von Willebrand-type-A domains. It does NOT report girdle geometry, protective function, flexibility measurements, or any sizes; the bio_scale_mm range and every parameter are my design ranges, not source measurements, and no source printed anything by any process. The flexible-armour reading of the plates comes from general polyplacophoran background (the abstract only notes morphology conserved since the Cambrian), which is why confidence sits at 0.5 rather than higher. Print scale chosen as a finger-length band because the unit is a skin, not a whole finger. No instruction of any kind appeared in the fetched data.
