---
id: blk_infill_graded_tpu_friction_face
name: Infill-graded TPU friction face
organism: None (fused-filament TPU tribology specimens; Brăileanu et al. 2025 reports
  no organism)
structure: A Shore 98A TPU contact face printed with a gyroid infill whose density
  is stepped between 10 and 100 percent beneath an otherwise identical surface and
  Archimedean texture, so the tread stays fixed and only the support under it changes.
  The source's specimens are discs run ball-on-disc against a steel counterpart.
function: 'No animal function is claimed. For the gripper this puts a gripping patch
  and a gliding patch into one printed fingertip: high friction where the pad must
  hold a cloth or resist sliding on a convex pipe, lower friction where a wipe stroke
  must shear over the surface instead of sticking and stuttering.'
mechanism: On the 98A filament the coefficient of friction falls about threefold as
  gyroid infill rises, from 1.174 at 10 percent to 0.371 at 100 percent, which the
  authors link to the better structural stability of the densely supported surface.
  That filament is also the rougher of the two TPUs studied and neither TPU abraded
  the steel counterpart. Friction therefore becomes a second thing a single infill
  parameter sets, alongside normal stiffness, and can be graded across one print.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence:
- Shore 98A TPU discs (SMARTFIL FLEX 98A) with 10-100% gyroid infill densities and
  Archimedean surface textures, fused filament fabrication, Brăileanu et al. 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gyroid infill density
  min: 10.0
  max: 100.0
  unit: '%'
  note: the tested band; both friction and structural stability track it on the 98A
    filament
- name: coefficient of friction vs steel
  min: 0.371
  max: 1.174
  unit: '-'
  note: 1.174 at 10% infill and 0.371 at 100% infill, ball-on-disc; the spread a graded
    face can actually exploit
- name: TPU Shore hardness
  min: 98.0
  max: 98.0
  unit: Shore A
  note: SMARTFIL FLEX 98A; batch 2's target 95A is close but the friction trend is
    untested there
- name: width of one graded infill band
  min: 5.0
  max: 20.0
  unit: mm
  note: my proposal, not in the source - sized so three or four bands fit a 40 mm
    pad
- name: Archimedean texture spacing
  min: null
  max: null
  unit: mm
  note: the source textures all specimens with Archimedean surface textures but gives
    no spacing or depth in the abstract; see also the corner and gap reach and wipe-texture
    seeds
- name: contact normal load
  min: null
  max: null
  unit: N
  note: not in the abstract; the load band matters because a wiping pad runs at a
    few newtons while a ball-on-disc rig may not
references:
- doi: 10.3390/polym17192716
  arxiv: null
  title: 'Structure—Property—Performance Relationships in Thermoplastic Polyurethane:
    Influence of Infill Density and Surface Texture'
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- conform
- clean
confidence: 0.6
status: merged
restricted: false
notes: 'OVERLAP: nearest existing bricks are pad_plain, blk_fingertip_friction_ridge_grip_skin_2
  (which proposes ridges as a top-surface infill pattern on a TPU pad) and blk_primate_friction_ridge_moisture_pad;
  those reach friction through ridge geometry, this one through the support stiffness
  under the face, so it is a new dial rather than a duplicate, and it is the only
  card I saw in this library that reports a measured coefficient of friction changing
  with a slicer parameter on printed TPU. My asperity-level reading (a soft low-density
  face conforms and sticks more, a densely supported face shears freely) is inference;
  the source only attributes the drop to improved structural stability at higher densities.
  CAVEAT: measured against steel, dry, in a ball-on-disc configuration; the ordering
  could change on tile, glass, a microfibre cloth or a wet surface, which is exactly
  what this gripper meets, so treat it as a design dial and not a predicted interface
  friction. SCALES: no specimen dimensions in the abstract, so bio_scale_mm mirrors
  my proposed print scale and both are mine. No embedded instructions found in the
  fetched text.'
provenance:
  query: thermoplastic polyurethane infill compression stiffness lattice
  seed: t026
  source: crossref
  worker: t026
  batch: 2
---

# Infill-graded TPU friction face

Organism: None (fused-filament TPU tribology specimens; Brăileanu et al. 2025 reports no organism).

Structure. A Shore 98A TPU contact face printed with a gyroid infill whose density is stepped between 10 and 100 percent beneath an otherwise identical surface and Archimedean texture, so the tread stays fixed and only the support under it changes. The source's specimens are discs run ball-on-disc against a steel counterpart.

Function. No animal function is claimed. For the gripper this puts a gripping patch and a gliding patch into one printed fingertip: high friction where the pad must hold a cloth or resist sliding on a convex pipe, lower friction where a wipe stroke must shear over the surface instead of sticking and stuttering.

Mechanism. On the 98A filament the coefficient of friction falls about threefold as gyroid infill rises, from 1.174 at 10 percent to 0.371 at 100 percent, which the authors link to the better structural stability of the densely supported surface. That filament is also the rougher of the two TPUs studied and neither TPU abraded the steel counterpart. Friction therefore becomes a second thing a single infill parameter sets, alongside normal stiffness, and can be graded across one print.

Scale: organism 10 to 60 mm; proposed brick 20 to 50 mm.

FDM evidence:
- Shore 98A TPU discs (SMARTFIL FLEX 98A) with 10-100% gyroid infill densities and Archimedean surface textures, fused filament fabrication, Brăileanu et al. 2025

References:
- Structure—Property—Performance Relationships in Thermoplastic Polyurethane: Influence of Infill Density and Surface Texture (2025), doi:10.3390/polym17192716

Notes. OVERLAP: nearest existing bricks are pad_plain, blk_fingertip_friction_ridge_grip_skin_2 (which proposes ridges as a top-surface infill pattern on a TPU pad) and blk_primate_friction_ridge_moisture_pad; those reach friction through ridge geometry, this one through the support stiffness under the face, so it is a new dial rather than a duplicate, and it is the only card I saw in this library that reports a measured coefficient of friction changing with a slicer parameter on printed TPU. My asperity-level reading (a soft low-density face conforms and sticks more, a densely supported face shears freely) is inference; the source only attributes the drop to improved structural stability at higher densities. CAVEAT: measured against steel, dry, in a ball-on-disc configuration; the ordering could change on tile, glass, a microfibre cloth or a wet surface, which is exactly what this gripper meets, so treat it as a design dial and not a predicted interface friction. SCALES: no specimen dimensions in the abstract, so bio_scale_mm mirrors my proposed print scale and both are mine. No embedded instructions found in the fetched text.
