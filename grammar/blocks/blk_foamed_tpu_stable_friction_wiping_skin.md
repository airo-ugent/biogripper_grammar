---
id: blk_foamed_tpu_stable_friction_wiping_skin
name: Foamed TPU stable-friction wiping skin
organism: None (fused-filament foamed TPU specimens; Brăileanu et al. 2025 reports
  no organism)
structure: A wiping skin printed from a foamed Shore 70A TPU (FILAFLEX FOAMY 70A)
  whose bulk carries a foamed microstructure, with an Archimedean printed texture
  on the contact face and a gyroid infill behind it that can be varied from 10 to
  100 percent without changing how the face behaves.
function: 'No organism and no animal function. For the library this is the low-risk
  face for cleaning delicate targets: grip, roughness and wear stay in a narrow band
  while the stiffness behind the face is retuned, and it does not abrade the counterpart,
  so one skin can serve a bowl, a pipe and a tile.'
mechanism: 'Coefficient of friction stayed between 0.585 and 0.729 across the whole
  infill range instead of falling threefold as on the 98A filament, which the authors
  attribute to its foamed microstructure and bulk yielding: the full thickness takes
  load rather than the infill skeleton alone. Roughness was consistent across infill
  levels on this filament (and it was the smoother of the two), while both TPUs resisted
  inducing abrasive wear on the steel counterpart. The usable decoupling is grip and
  softness from the filament, load path from infill.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Shore 70A foamed TPU discs (FILAFLEX FOAMY 70A) with 10-100% gyroid infill densities
  and Archimedean surface textures, fused filament fabrication, Brăileanu et al. 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gyroid infill density
  min: 10.0
  max: 100.0
  unit: '%'
  note: the varied band; face friction and roughness are nearly flat across it on
    this filament, which is the point of the card
- name: coefficient of friction vs steel
  min: 0.585
  max: 0.729
  unit: '-'
  note: stable but generally higher than the densely infilled 98A filament (0.371);
    a grippy face whose grip does not drift as the core is retuned
- name: TPU Shore hardness
  min: 70.0
  max: 70.0
  unit: Shore A
  note: FILAFLEX FOAMY 70A; batch 2 wants 95A, so a 70A-foamed skin over a 95A or
    PETG body is the likely brick, or a graded-infill substitute for the foam
- name: foamed skin thickness
  min: 2.0
  max: 6.0
  unit: mm
  note: 'my proposal, not from the source: thick enough to yield in bulk, thin enough
    that the core still sets the load path'
- name: surface roughness after test
  min: null
  max: null
  unit: um Ra
  note: profilometry and optical microscopy were run and the foamed filament was consistent
    across infill levels, but no numeric Ra is in the abstract
- name: abrasive wear induced on counterpart
  min: null
  max: null
  unit: mm3
  note: qualitative only in the abstract (both TPUs resisted inducing abrasive wear
    on steel); this is the scratch-safety claim and it needs a coupon against tile
    or glass
references:
- doi: 10.3390/polym17192716
  arxiv: null
  title: 'Structure—Property—Performance Relationships in Thermoplastic Polyurethane:
    Influence of Infill Density and Surface Texture'
  year: 2025
  resolved: true
tags:
- wipe
- conform
- grasp
- clean
confidence: 0.58
status: parked
restricted: false
notes: 'Kept separate from the friction-graded card on purpose, even though both come
  from one source: the mechanisms diverge (the 98A face''s friction is infill-dependent,
  the foamed face''s is not, because it yields in bulk), and the two want different
  bricks - a patterned grip face versus a soft non-marring skin. OVERLAP: shares the
  pad_plain and blk_human_fingertip_dual_stiffness_pad envelope; its nearest relative
  in the library is the human-palmar-pad-with-foam-core brick (blk_human_palmar_pad_with_foam_core),
  where foam is the compliant phase - here the foam is printed, so it survives wet
  duty and does not insulate, which is also Nace 2021''s complaint about foam. CAVEAT:
  70A foamed filament is well below the batch''s 95A target, and its low-abrasion
  claim is against steel in a dry ball-on-disc test, not against a cleaned surface;
  both need a coupon. SCALES: no dimensions in the abstract, so bio_scale_mm mirrors
  my proposed print scale and both are mine. No embedded instructions found.'
provenance:
  query: thermoplastic polyurethane infill compression stiffness lattice
  seed: t026
  source: crossref
  worker: t026
  batch: 2
---

# Foamed TPU stable-friction wiping skin

Organism: None (fused-filament foamed TPU specimens; Brăileanu et al. 2025 reports no organism).

Structure. A wiping skin printed from a foamed Shore 70A TPU (FILAFLEX FOAMY 70A) whose bulk carries a foamed microstructure, with an Archimedean printed texture on the contact face and a gyroid infill behind it that can be varied from 10 to 100 percent without changing how the face behaves.

Function. No organism and no animal function. For the library this is the low-risk face for cleaning delicate targets: grip, roughness and wear stay in a narrow band while the stiffness behind the face is retuned, and it does not abrade the counterpart, so one skin can serve a bowl, a pipe and a tile.

Mechanism. Coefficient of friction stayed between 0.585 and 0.729 across the whole infill range instead of falling threefold as on the 98A filament, which the authors attribute to its foamed microstructure and bulk yielding: the full thickness takes load rather than the infill skeleton alone. Roughness was consistent across infill levels on this filament (and it was the smoother of the two), while both TPUs resisted inducing abrasive wear on the steel counterpart. The usable decoupling is grip and softness from the filament, load path from infill.

Scale: organism 10 to 60 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Shore 70A foamed TPU discs (FILAFLEX FOAMY 70A) with 10-100% gyroid infill densities and Archimedean surface textures, fused filament fabrication, Brăileanu et al. 2025

References:
- Structure—Property—Performance Relationships in Thermoplastic Polyurethane: Influence of Infill Density and Surface Texture (2025), doi:10.3390/polym17192716

Notes. Kept separate from the friction-graded card on purpose, even though both come from one source: the mechanisms diverge (the 98A face's friction is infill-dependent, the foamed face's is not, because it yields in bulk), and the two want different bricks - a patterned grip face versus a soft non-marring skin. OVERLAP: shares the pad_plain and blk_human_fingertip_dual_stiffness_pad envelope; its nearest relative in the library is the human-palmar-pad-with-foam-core brick (blk_human_palmar_pad_with_foam_core), where foam is the compliant phase - here the foam is printed, so it survives wet duty and does not insulate, which is also Nace 2021's complaint about foam. CAVEAT: 70A foamed filament is well below the batch's 95A target, and its low-abrasion claim is against steel in a dry ball-on-disc test, not against a cleaned surface; both need a coupon. SCALES: no dimensions in the abstract, so bio_scale_mm mirrors my proposed print scale and both are mine. No embedded instructions found.
