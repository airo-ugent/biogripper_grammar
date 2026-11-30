---
id: blk_undercut_cells_for_cast_silicone_skin
name: Undercut cells for cast silicone skin
organism: None (a joining-and-manufacturability study; the source names no biology)
structure: A field of small interlocking cells is printed directly onto the surface
  of a rigid thermoplastic part, together with the mould that will hold it. Uncured
  silicone is cast over the cell field so it flows around every cell and locks there
  when it vulcanises.
function: It gives a skin-safety, heat-resistant silicone face on a hard free-form
  body strongly enough for over-moulded products, airtight seals and soft pneumatic
  actuators, and lets the designer set the bond strength per location instead of accepting
  one glue line everywhere.
mechanism: Shear and peel are carried by the cell walls in compression and by geometric
  interference, not by surface chemistry, so strength scales with cell shape, size
  and density and can be thickened only where the load case asks for it. A parametric
  CAD tool applies the cell field automatically to a product surface and shows the
  theoretical strength of each cell live as the parameters change. The resulting bond
  is more than 5.5 times stronger than a commercially available primer.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Silicone cast onto a 3D-printed mould and 3D-printed interlocking structure, hybrid
  fabrication route, Rossing 2019 - the abstract says only '3D-printed' and never
  names fused filament, so it is filed here, not in fdm_evidence
actuation:
- passive
parameters:
- name: bond strength multiple over commercial primer
  min: 5.5
  max: null
  unit: x
  note: source says 'more than 5.5 times higher'; no upper value in the abstract
- name: cell shape
  min: null
  max: null
  unit: null
  note: the study's own variable; abstract gives the categories only as 'design parameters'
    resolved by theoretical modelling and physical testing
- name: cell size
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; the CAD tool parameterises it per cell
- name: cell areal density
  min: null
  max: null
  unit: per cm^2
  note: the tuning knob that the live strength preview drives; no value published
    in the abstract
- name: cell depth to skin thickness ratio
  min: null
  max: null
  unit: null
  note: not in the abstract; matters because a thin skin between cells is where a
    cast pad tears
- name: soft-side material
  min: null
  max: null
  unit: null
  note: silicone in the source; TPU or silicone for a wipe face here
- name: manufacturability constraint
  min: null
  max: null
  unit: null
  note: the paper checks that the cell field can be printed at all before testing
    it, which is the step to repeat on our machine
- name: skin depth on a fingertip
  min: 5.0
  max: 10.0
  unit: mm
  note: 'my proposal, not from the source: thick enough to conform to a curved surface,
    thin enough to cast in one pour'
references:
- doi: 10.1016/j.matdes.2019.108254
  arxiv: null
  title: Bonding between silicones and thermoplastics using 3D printed mechanical
    interlocking
  year: 2019
  resolved: true
- doi: 10.1177/14644207251389133
  arxiv: null
  title: 'Mechanical interlocking in materials joining by additive manufacturing:
    A short review'
  year: 2025
  resolved: true
tags:
- lock
- adhere
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Paired card to the double-hook interface above: that one gives the geometry
  ranking with numbers, this one gives the process (print the cells and the mould
  in one job, then cast the skin) and the per-location tuning argument. OVERLAP: same
  need as blk_printed_foam_tpu_pad_with_taped_friction, pad_plain family and the cloth/sponge-holding
  class, and shares ''anchor a compliant element into a printed bore'' with blk_bristle_anchor_rings_in_a_bore;
  differs from blk_soft_hard_bistable_composite_unit_cell, which is a bistable structural
  cell rather than a bond interface. WEAKNESSES: abstract only - the supplied text_file
  (experiments/scout/batch-03/hits/p021/02.txt) is a JPEG frame rather than paper
  text, so no cell dimension, no absolute strength and no process name are recoverable
  here; the 44 citations mean a follow-up read of the PDF should replace every null.
  Because the process is unstated, this card does not itself satisfy the FDM clause
  of the mechanism class.'
provenance:
  query: printed mechanical interlocking hooks
  seed: p021
  source: openalex
  worker: p021
  batch: 3
---

# Undercut cells for cast silicone skin

Organism: None (a joining-and-manufacturability study; the source names no biology).

Structure. A field of small interlocking cells is printed directly onto the surface of a rigid thermoplastic part, together with the mould that will hold it. Uncured silicone is cast over the cell field so it flows around every cell and locks there when it vulcanises.

Function. It gives a skin-safety, heat-resistant silicone face on a hard free-form body strongly enough for over-moulded products, airtight seals and soft pneumatic actuators, and lets the designer set the bond strength per location instead of accepting one glue line everywhere.

Mechanism. Shear and peel are carried by the cell walls in compression and by geometric interference, not by surface chemistry, so strength scales with cell shape, size and density and can be thickened only where the load case asks for it. A parametric CAD tool applies the cell field automatically to a product surface and shows the theoretical strength of each cell live as the parameters change. The resulting bond is more than 5.5 times stronger than a commercially available primer.

Scale: organism 30 to 80 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Silicone cast onto a 3D-printed mould and 3D-printed interlocking structure, hybrid fabrication route, Rossing 2019 - the abstract says only '3D-printed' and never names fused filament, so it is filed here, not in fdm_evidence

References:
- Bonding between silicones and thermoplastics using 3D printed mechanical interlocking (2019), doi:10.1016/j.matdes.2019.108254
- Mechanical interlocking in materials joining by additive manufacturing: A short review (2025), doi:10.1177/14644207251389133

Notes. Paired card to the double-hook interface above: that one gives the geometry ranking with numbers, this one gives the process (print the cells and the mould in one job, then cast the skin) and the per-location tuning argument. OVERLAP: same need as blk_printed_foam_tpu_pad_with_taped_friction, pad_plain family and the cloth/sponge-holding class, and shares 'anchor a compliant element into a printed bore' with blk_bristle_anchor_rings_in_a_bore; differs from blk_soft_hard_bistable_composite_unit_cell, which is a bistable structural cell rather than a bond interface. WEAKNESSES: abstract only - the supplied text_file (experiments/scout/batch-03/hits/p021/02.txt) is a JPEG frame rather than paper text, so no cell dimension, no absolute strength and no process name are recoverable here; the 44 citations mean a follow-up read of the PDF should replace every null. Because the process is unstated, this card does not itself satisfy the FDM clause of the mechanism class.
