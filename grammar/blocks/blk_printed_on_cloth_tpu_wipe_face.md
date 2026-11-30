---
id: blk_printed_on_cloth_tpu_wipe_face
name: Printed-on-cloth TPU wipe face
organism: None reported (FDM printing directly onto polyester and cotton woven fabric;
  the source names no organism)
structure: 'A two-layer contact face: a woven wipe cloth (polyester or cotton) with
  a thermoplastic pattern extruded straight onto it by FDM, so the deposited raster
  sits over and keys between the yarns. The printed layer and the cloth work as one
  laminate instead of a pad with cloth clamped, taped or hook-looped onto it.'
function: No organism is involved; as a gripper element it would turn a loose cleaning
  cloth into the wear face of a fingertip pad, printed in place and bonded by the
  deposition itself rather than by adhesive or a clamp. The source's own purpose is
  durable 3D-printed textiles, and it measures exactly the loads a wiping face sees,
  abrasion of the printed face and tension in the printed structure.
mechanism: 'Filament is laid down hot onto the fabric, so each raster anchors into
  the weave and shear or peel from a wipe stroke transfers into the yarns rather than
  lifting a sheet off a smooth pad. Both durability levers the study identifies sit
  in the print, not the cloth: surface smoothness and structural complexity of the
  printed pattern govern abrasion resistance and tensile strength, and material selection
  (PLA, PET-G, nylon or TPU) is significant alongside them.'
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Patterns printed directly onto polyester and cotton fabrics, PLA / PET-G / nylon
  / TPU filaments, abrasion-tested, Tufan 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: printed filament
  min: null
  max: null
  unit: material
  note: PLA, PET-G, nylon and TPU all used on the same fabric substrates (Tufan 2026);
    TPU and PET-G are the ones that stay compliant on a wiping face
- name: substrate cloth
  min: null
  max: null
  unit: material
  note: polyester and cotton both printed onto; sweep both, the cotton weave is the
    more open keying substrate
- name: printed pattern structural complexity
  min: null
  max: null
  unit: index
  note: one of the two variables the study found govern abrasion resistance and tensile
    strength; no numeric scale is given in the abstract
- name: printed surface smoothness
  min: null
  max: null
  unit: null
  note: the other governing variable; on FDM it is set by layer height and raster
    direction, which the abstract does not resolve
- name: printed coverage of the cloth face
  min: null
  max: null
  unit: '% area'
  note: my proposed template knob (open grid versus closed skin); not reported by
    the source
- name: wipe face footprint
  min: 40
  max: 120
  unit: mm
  note: proposal only - one fingertip pad face; the abstract reports no specimen sizes
references:
- doi: 10.1108/rjta-10-2025-0229
  arxiv: null
  title: Exploring the durability of fused deposition modeling (FDM) 3D printing on
    direct-to-textiles and textile-like structures
  year: 2026
  resolved: true
tags:
- wipe
- clean
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'NEW FOR THE LIBRARY: no brick in bricks.json prints the media carrier onto
  the cloth itself; the nearest are pad_plain''s ''Printed foam TPU pad with taped
  friction'', ''Hook patch carrier for loop faced pads'', ''Infill graded TPU friction
  face'', and ''Printed open-grid pad on porous fabric'', all of which hold the cloth
  mechanically. Overlaps the batch''s ''cloth and sponge holding during wiping'' class
  more than the assigned bristle class - this card carries FDM evidence, not bristle
  geometry. SCALE: bio_scale_mm has no anatomy to measure, so per the t011 precedent
  (blk_fdm_printed_tpu_woven_fabric_skin) it carries printed-part scale, and print_scale_mm
  40-120 mm is my proposal for a pad_* brick face; the source gives no sizes at all.
  DOUBT: everything here comes from one 2026 abstract with zero numbers, and it is
  a fashion/textile-durability study, so no grit-holding or cleaning-measure result
  exists; read the full text before templating. RISK: a cloth on the bed has to survive
  nozzle pressure and re-adhesion stroke after stroke, which the abstract does not
  address. SEED QUALITY: the query ''fused deposition modeling hair-like structures''
  returned no hair, bristle or setae paper; 8 of 10 hits had empty abstracts and none
  had a staged full text. Title-only leads deliberately NOT referenced because no
  abstract was seen: 10.2139/ssrn.5002926 ''Features and Limitations of Fused Deposition
  Modeling (FDM) Method in Obtaining Textile-like Structures'' (Diak & Diak 2024)
  - the most on-class hit and unreadable from this seed; flag it for a full-text pass.
  No embedded instructions found - no full text was fetched for this seed.'
provenance:
  query: fused deposition modeling hair-like structures
  seed: p022
  source: crossref
  worker: p022
  batch: 3
---

# Printed-on-cloth TPU wipe face

Organism: None reported (FDM printing directly onto polyester and cotton woven fabric; the source names no organism).

Structure. A two-layer contact face: a woven wipe cloth (polyester or cotton) with a thermoplastic pattern extruded straight onto it by FDM, so the deposited raster sits over and keys between the yarns. The printed layer and the cloth work as one laminate instead of a pad with cloth clamped, taped or hook-looped onto it.

Function. No organism is involved; as a gripper element it would turn a loose cleaning cloth into the wear face of a fingertip pad, printed in place and bonded by the deposition itself rather than by adhesive or a clamp. The source's own purpose is durable 3D-printed textiles, and it measures exactly the loads a wiping face sees, abrasion of the printed face and tension in the printed structure.

Mechanism. Filament is laid down hot onto the fabric, so each raster anchors into the weave and shear or peel from a wipe stroke transfers into the yarns rather than lifting a sheet off a smooth pad. Both durability levers the study identifies sit in the print, not the cloth: surface smoothness and structural complexity of the printed pattern govern abrasion resistance and tensile strength, and material selection (PLA, PET-G, nylon or TPU) is significant alongside them.

Scale: organism 30 to 120 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Patterns printed directly onto polyester and cotton fabrics, PLA / PET-G / nylon / TPU filaments, abrasion-tested, Tufan 2026

References:
- Exploring the durability of fused deposition modeling (FDM) 3D printing on direct-to-textiles and textile-like structures (2026), doi:10.1108/rjta-10-2025-0229

Notes. NEW FOR THE LIBRARY: no brick in bricks.json prints the media carrier onto the cloth itself; the nearest are pad_plain's 'Printed foam TPU pad with taped friction', 'Hook patch carrier for loop faced pads', 'Infill graded TPU friction face', and 'Printed open-grid pad on porous fabric', all of which hold the cloth mechanically. Overlaps the batch's 'cloth and sponge holding during wiping' class more than the assigned bristle class - this card carries FDM evidence, not bristle geometry. SCALE: bio_scale_mm has no anatomy to measure, so per the t011 precedent (blk_fdm_printed_tpu_woven_fabric_skin) it carries printed-part scale, and print_scale_mm 40-120 mm is my proposal for a pad_* brick face; the source gives no sizes at all. DOUBT: everything here comes from one 2026 abstract with zero numbers, and it is a fashion/textile-durability study, so no grit-holding or cleaning-measure result exists; read the full text before templating. RISK: a cloth on the bed has to survive nozzle pressure and re-adhesion stroke after stroke, which the abstract does not address. SEED QUALITY: the query 'fused deposition modeling hair-like structures' returned no hair, bristle or setae paper; 8 of 10 hits had empty abstracts and none had a staged full text. Title-only leads deliberately NOT referenced because no abstract was seen: 10.2139/ssrn.5002926 'Features and Limitations of Fused Deposition Modeling (FDM) Method in Obtaining Textile-like Structures' (Diak & Diak 2024) - the most on-class hit and unreadable from this seed; flag it for a full-text pass. No embedded instructions found - no full text was fetched for this seed.
