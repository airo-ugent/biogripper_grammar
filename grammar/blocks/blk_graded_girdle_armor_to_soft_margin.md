---
id: blk_graded_girdle_armor_to_soft_margin
name: Graded girdle armor to soft margin
organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae)
structure: From the body side of the girdle out to its free edge, the middle fibrous
  layer thins from ca. 200 um to ca. 10 um and the dorsal hook scales shrink in step
  with it. There is no boundary between an armoured zone and a soft zone - tile size,
  tile height and backing thickness all graduate along the skirt.
function: The graduation keeps the skirt protective over the body yet lets the margin
  wrinkle, seal and conform at the edge, which is also where the inhalant and exhalent
  water channels open. For the animal it removes the need for an articulated hinge
  inside a load-bearing armour.
mechanism: Bending stiffness falls with both tile size and backing thickness, so imposed
  curvature concentrates in the thin distal strip instead of at a discrete joint,
  and the margin folds rather than lifting off the surface. The gradient is one continuous
  part, not an assembly. In a print the same thing is a wall-thickness and tile-coverage
  ramp, which is exactly what a wiping pad needs to run over a concave surface without
  a hard edge catching.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- The chiton-inspired printed armour is parametric, so scale geometry is varied deliberately,
  but the specific proximo-distal grading is not in the extracted text (multi-material
  3D printing, process unstated), Connors et al. 2019
actuation:
- passive
- host_jaw
parameters:
- name: fibrous backing thickness (biology)
  min: 0.01
  max: 0.2
  unit: mm
  note: ca. 10 um at the distal girdle margin to ca. 200 um at the body side
- name: printed backing thickness
  min: 0.8
  max: 5
  unit: mm
  note: proposed TPU wall ramp along the same run
- name: tile length gradation (biology)
  min: 0.1
  max: 0.5
  unit: mm
  note: dorsal scales shrink from proximal to distal margins
- name: printed tile length gradation
  min: 2
  max: 8
  unit: mm
  note: proposed, matched to the backing ramp
- name: gradient run
  min: 10
  max: 40
  unit: mm
  note: proposed distance over which thickness and coverage fall on a finger side
    or pad
- name: morphometric stations along the band
  min: 1
  max: 8
  unit: count
  note: the source samples scale geometry at 8 positions from body to margin; a template
    could sweep the same 8 stations
references:
- doi: 10.1038/s41467-019-13215-0
  arxiv: null
  title: Bioinspired design of flexible armor based on chiton scales
  year: 2019
  resolved: true
tags:
- conform
- stiffen
- wipe
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: blk_curvature_graded_armor_tile_thickness (nearest existing brick
  - it grades tile thickness against curvature, this one grades tile size and backing
  together on a soft skirt), blk_infill_graded_tpu_friction_face in pad_plain, blk_constant_lumen_instrument_bore_through/taper
  family for graded stiffness, blk_armadillo_lizard_osteoderm_island_skin. This is
  the easiest card in the set to realise in one TPU/PETG print (no undercut, no second
  material strictly required), hence the highest confidence here. Chosen print_scale_mm
  20-80 mm as an armour band with a soft lip along a finger side or the perimeter
  of a wiping pad.'
provenance:
  query: chiton girdle scales
  seed: b036
  source: openalex
  worker: b036
  batch: 3
---

# Graded girdle armor to soft margin

Organism: Rhyssoplax canariensis (chiton; Chitonidae, subfamily Chitoninae).

Structure. From the body side of the girdle out to its free edge, the middle fibrous layer thins from ca. 200 um to ca. 10 um and the dorsal hook scales shrink in step with it. There is no boundary between an armoured zone and a soft zone - tile size, tile height and backing thickness all graduate along the skirt.

Function. The graduation keeps the skirt protective over the body yet lets the margin wrinkle, seal and conform at the edge, which is also where the inhalant and exhalent water channels open. For the animal it removes the need for an articulated hinge inside a load-bearing armour.

Mechanism. Bending stiffness falls with both tile size and backing thickness, so imposed curvature concentrates in the thin distal strip instead of at a discrete joint, and the margin folds rather than lifting off the surface. The gradient is one continuous part, not an assembly. In a print the same thing is a wall-thickness and tile-coverage ramp, which is exactly what a wiping pad needs to run over a concave surface without a hard edge catching.

Scale: organism 1 to 20 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- The chiton-inspired printed armour is parametric, so scale geometry is varied deliberately, but the specific proximo-distal grading is not in the extracted text (multi-material 3D printing, process unstated), Connors et al. 2019

References:
- Bioinspired design of flexible armor based on chiton scales (2019), doi:10.1038/s41467-019-13215-0

Notes. Overlap: blk_curvature_graded_armor_tile_thickness (nearest existing brick - it grades tile thickness against curvature, this one grades tile size and backing together on a soft skirt), blk_infill_graded_tpu_friction_face in pad_plain, blk_constant_lumen_instrument_bore_through/taper family for graded stiffness, blk_armadillo_lizard_osteoderm_island_skin. This is the easiest card in the set to realise in one TPU/PETG print (no undercut, no second material strictly required), hence the highest confidence here. Chosen print_scale_mm 20-80 mm as an armour band with a soft lip along a finger side or the perimeter of a wiping pad.
