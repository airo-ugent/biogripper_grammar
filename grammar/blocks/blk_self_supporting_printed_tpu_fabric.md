---
id: blk_self_supporting_printed_tpu_fabric
name: Self-supporting printed TPU fabric
organism: None reported (free-standing FDM textile-like structures in TPU, PET-G and
  nylon; the source names no organism)
structure: A draping sheet made only of printed filament - TPU, PET-G or nylon - built
  as a flexible textile-like laminate rather than a rigid plate, so the part is a
  printed fabric that can be laid over a curved pad or formed into a brush backing.
function: As a gripper element it is a thin compliant skin that conforms to a curved
  or concave surface while still carrying in-plane load, and that can be abraded repeatedly
  without the wear-out of a solid printed sheet. It also gives a printable backing
  to which bristle or scraper elements can be added in the same build.
mechanism: Load travels along the printed filament paths, so the sheet bends through
  its thin section instead of its thickness, and its strength is set by the same two
  variables the study isolates for both routes, surface smoothness and structural
  complexity, together with which filament was used. Intra-group and inter-group comparison
  of material, application conditions and design shows all three contribute, with
  tensile strength measured on the TPU, PET-G and nylon sheets.
bio_scale_mm:
- 0.4
- 120.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence:
- Textile-like structures produced from TPU, PET-G and nylon filaments and tested
  in tension, Tufan 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: filament
  min: null
  max: null
  unit: material
  note: TPU, PET-G and PA for the free-standing sheets (PLA appears in the same study
    only in the direct-to-fabric route); three chemistries compared head to head
- name: sheet thickness
  min: null
  max: null
  unit: mm
  note: not stated in the abstract; blk_fdm_printed_tpu_woven_fabric_skin reports
    0.6 mm for the same idea, so start there
- name: textile-like layout complexity
  min: null
  max: null
  unit: index
  note: '''design characteristics'' plus surface smoothness are what the study finds
    govern tensile strength; no layouts enumerated in the abstract'
- name: tensile strength of the sheet
  min: null
  max: null
  unit: N
  note: measured per material group but not reported in the abstract; Wong 2024 gives
    230 N at 647% elongation for the strongest printed TPU fabric as a scale reference
- name: abrasion cycles to failure of the face
  min: null
  max: null
  unit: cycles
  note: the measured outcome for the direct-to-fabric samples; ranking by material
    is in the paper, values are not in the abstract
references:
- doi: 10.1108/rjta-10-2025-0229
  arxiv: null
  title: Exploring the durability of fused deposition modeling (FDM) 3D printing on
    direct-to-textiles and textile-like structures
  year: 2026
  resolved: true
tags:
- wipe
- conform
- clean
- brush
confidence: 0.6
status: parked
restricted: false
notes: 'OVERLAP: this is the same mechanism as blk_fdm_printed_tpu_woven_fabric_skin
  (Wong 2024 TPU fabrics, Sapkota 2025 PLA twill), so it is filed as an evidence-addition
  card, not a new geometry. What it adds is exactly the hole that card names in its
  own notes - ''No hit printed PETG, so the PETG half of the class is unevidenced
  here'' - Tufan 2026 prints PET-G and nylon textile-like structures and abrades them,
  which extends the class to the three materials the gripper library actually templates
  in. It adds no geometry and no numbers, so it should be merged into that brick''s
  sources rather than promoted as its own brick. bio_scale_mm 0.4-120 mm is printed-part
  scale with no anatomy behind it (thin sheet to pad patch); print_scale_mm 40-110
  mm copies the existing fabric-skin brick so the two are swappable on one pad. DOUBT:
  both cards here rest on the same single 2026 abstract, so the library gains one
  independent source for the whole printed-textile line; the SSRN Diak 2024 paper
  on FDM textile-like structures would be the second, and it had no abstract. No embedded
  instructions found.'
provenance:
  query: fused deposition modeling hair-like structures
  seed: p022
  source: crossref
  worker: p022
  batch: 3
---

# Self-supporting printed TPU fabric

Organism: None reported (free-standing FDM textile-like structures in TPU, PET-G and nylon; the source names no organism).

Structure. A draping sheet made only of printed filament - TPU, PET-G or nylon - built as a flexible textile-like laminate rather than a rigid plate, so the part is a printed fabric that can be laid over a curved pad or formed into a brush backing.

Function. As a gripper element it is a thin compliant skin that conforms to a curved or concave surface while still carrying in-plane load, and that can be abraded repeatedly without the wear-out of a solid printed sheet. It also gives a printable backing to which bristle or scraper elements can be added in the same build.

Mechanism. Load travels along the printed filament paths, so the sheet bends through its thin section instead of its thickness, and its strength is set by the same two variables the study isolates for both routes, surface smoothness and structural complexity, together with which filament was used. Intra-group and inter-group comparison of material, application conditions and design shows all three contribute, with tensile strength measured on the TPU, PET-G and nylon sheets.

Scale: organism 0.4 to 120 mm; proposed brick 40 to 110 mm.

FDM evidence:
- Textile-like structures produced from TPU, PET-G and nylon filaments and tested in tension, Tufan 2026

References:
- Exploring the durability of fused deposition modeling (FDM) 3D printing on direct-to-textiles and textile-like structures (2026), doi:10.1108/rjta-10-2025-0229

Notes. OVERLAP: this is the same mechanism as blk_fdm_printed_tpu_woven_fabric_skin (Wong 2024 TPU fabrics, Sapkota 2025 PLA twill), so it is filed as an evidence-addition card, not a new geometry. What it adds is exactly the hole that card names in its own notes - 'No hit printed PETG, so the PETG half of the class is unevidenced here' - Tufan 2026 prints PET-G and nylon textile-like structures and abrades them, which extends the class to the three materials the gripper library actually templates in. It adds no geometry and no numbers, so it should be merged into that brick's sources rather than promoted as its own brick. bio_scale_mm 0.4-120 mm is printed-part scale with no anatomy behind it (thin sheet to pad patch); print_scale_mm 40-110 mm copies the existing fabric-skin brick so the two are swappable on one pad. DOUBT: both cards here rest on the same single 2026 abstract, so the library gains one independent source for the whole printed-textile line; the SSRN Diak 2024 paper on FDM textile-like structures would be the second, and it had no abstract. No embedded instructions found.
