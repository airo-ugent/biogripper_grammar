---
id: blk_fff_strands_keyed_into_fabric_backing
name: FFF strands keyed into fabric backing
organism: none; fused-filament polymer printed directly onto a knitted, woven or non-woven
  textile backing taped flush to the bed
structure: 'Thermoplastic strands, layers and surface patterns laid straight onto
  cloth with no raft, no brim and no supports: single-layer and double-layer sheets
  0.1-0.35 mm thick over a 30 mm x 30 mm footprint, on 60 mm x 60 mm fabric pieces,
  tested with PP, TPU, PETG and nylon filament against nylon, polyester, PP cloth
  and a 0.55 mm silver-metallised polyamide(78 %)/elastane(22 %) conductive knit.'
function: Produces an adhesive-free, wash-durable bond between a printed plastic part
  and a cloth layer - the fabrication route that lets a hook or pile brick fuse itself
  into a terry, microfibre or open-cell-foam backing, the cloth supplying the loop
  field and the print supplying the hooks and the stiffening.
mechanism: 'Bonding is mechanical interlock plus thermal bonding: the molten strand
  is squeezed into the yarn interstices and through the porous thickness of the fabric
  and keys there as it cools, which the authors credit for PP''s unexpectedly strong
  grip on a low-surface-energy knit. Matching polymer-fibre chemistry strengthens
  it (PP on PP, nylon on nylon, similar polarity), while TPU''s viscoelasticity and
  moderate polarity bond it to polyester at an optimised 230 C nozzle. The nozzle-to-platform
  Z distance sets the first-layer squish and therefore the keying depth (0.15 mm optimal),
  and because it governs every layer above it, it is the single knob for a hook array
  printed on cloth.'
bio_scale_mm:
- 0.55
- 30.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- PP, TPU, PETG and nylon printed directly onto nylon, polyester, PP and silver-metallised
  polyamide-elastane conductive fabric by fused filament fabrication (Sovol V01 with
  1.75 mm filament, Ultimaker 2+ with 2.85 mm filament, Mosaic Element HT for large
  area; 0.40 mm nozzle), Babu 2025
- FDM (fused deposition modelling, extrusion of molten thermoplastic through a heated
  nozzle) surface patterns printed on textile fabrics on an Ultimaker printer, filament
  grade not named, Alsabhi 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: z_offset_mm
  min: 0.15
  max: 0.15
  unit: mm
  note: optimal nozzle-to-platform distance for first-layer adhesion on fabric (Babu
    2025); Alsabhi 2023 studied the same 'initial setting distance' as the governing
    print parameter
- name: layer_height_mm
  min: 0.1
  max: 0.35
  unit: mm
  note: printed layer thickness range used on cloth, single and double layer
- name: nozzle_diameter_mm
  min: 0.4
  max: 0.4
  unit: mm
  note: same nozzle for every fabric prototype
- name: filament_diameter_mm
  min: 1.75
  max: 2.85
  unit: mm
  note: 1.75 mm on the small machine, 2.85 mm on the Ultimaker 2+
- name: backing_thickness_mm
  min: 0.55
  max: 2.6
  unit: mm
  note: 0.55 mm conductive knit (Babu 2025); up to 2.6 mm porous textile dielectric
    (Tavares 2025) if a thick terry or foam backing is used
- name: nozzle_temp_c
  min: 230
  max: 230
  unit: C
  note: optimised TPU setting that gave good adhesion to polyester fabric; keep at
    or below this against synthetic pile or the backing melts and shrinks
- name: patch_size_mm
  min: 25
  max: 355
  unit: mm
  note: 30 x 30 mm prototypes and 2.5 x 2.5 cm (625 mm2) device pieces; large-area
    printing demonstrated on a 355 x 355 mm build
- name: printed_layer_config
  min: 1
  max: 2
  unit: layers
  note: single-layer vs double-layer printing, each at 0.1-0.35 mm / 0.1-0.3 mm
references:
- doi: 10.1016/j.nanoen.2025.111218
  arxiv: null
  title: Direct 3D-printed triboactive polymer layers on stretchable conductive fabric
    for high-performance T-TENGs
  year: 2025
  resolved: true
- doi: 10.1007/s12221-023-00357-8
  arxiv: null
  title: 3D Printing Based on Material Extrusion to Create Surface Patterns on Textile
    Fabrics
  year: 2023
  resolved: true
tags:
- adhere
- lock
- clean
- capture
confidence: 0.85
status: rejected
restricted: false
notes: 'This is the FDM evidence that decides the class: hooks, pile and ribs can
  be printed directly onto microfibre/terry/foam with an ordinary filament printer,
  no adhesive, and the pattern survives washing (''excellent durability to washing'',
  Alsabhi 2023). Overlaps pad_plain (blk_printed_foam_tpu_pad_with_taped_friction)
  - difference: the cloth is bonded by the print itself instead of taped on, so a
  worn face can be reprinted over the same backing. Measured values recorded from
  the sources: Z offset 0.15 mm optimal; TPU on polyester at 230 C; 0.40 mm nozzle;
  layer height 0.1-0.35 mm; conductive knit 0.55 mm thick, <2 ohm/sq, 78 % polyamide
  / 22 % elastane; PP Young''s modulus 1.5-2 GPa; EcoFlex counter-layer cured 4 h
  at room temperature; tensile to ISO 1421:2016 Method 1 (strip) and peel to DIN EN
  ISO 11339:2005-08 T. Hook peel force and adhesion strength in N or N/mm are NOT
  in the fetched excerpt - the text is cut at the first results sentence, so the peel
  numbers still need the full text or Figure/Table S1-S3. Non-mechanical outputs of
  that device (193.3 V, 17 uA, 2043 mW/m2 triboelectric) are irrelevant to the brick
  and only show the printed layer stayed bonded and washable. Alsabhi 2023 gives a
  method for assessing attachment strength at the printed-object/fabric interface,
  which is the test rig to reuse here.'
provenance:
  query: printed hooks textile attachment
  seed: h004
  source: s2
  worker: h004
  batch: 4
---

# FFF strands keyed into fabric backing

Organism: none; fused-filament polymer printed directly onto a knitted, woven or non-woven textile backing taped flush to the bed.

Structure. Thermoplastic strands, layers and surface patterns laid straight onto cloth with no raft, no brim and no supports: single-layer and double-layer sheets 0.1-0.35 mm thick over a 30 mm x 30 mm footprint, on 60 mm x 60 mm fabric pieces, tested with PP, TPU, PETG and nylon filament against nylon, polyester, PP cloth and a 0.55 mm silver-metallised polyamide(78 %)/elastane(22 %) conductive knit.

Function. Produces an adhesive-free, wash-durable bond between a printed plastic part and a cloth layer - the fabrication route that lets a hook or pile brick fuse itself into a terry, microfibre or open-cell-foam backing, the cloth supplying the loop field and the print supplying the hooks and the stiffening.

Mechanism. Bonding is mechanical interlock plus thermal bonding: the molten strand is squeezed into the yarn interstices and through the porous thickness of the fabric and keys there as it cools, which the authors credit for PP's unexpectedly strong grip on a low-surface-energy knit. Matching polymer-fibre chemistry strengthens it (PP on PP, nylon on nylon, similar polarity), while TPU's viscoelasticity and moderate polarity bond it to polyester at an optimised 230 C nozzle. The nozzle-to-platform Z distance sets the first-layer squish and therefore the keying depth (0.15 mm optimal), and because it governs every layer above it, it is the single knob for a hook array printed on cloth.

Scale: organism 0.55 to 30 mm; proposed brick 30 to 60 mm.

FDM evidence:
- PP, TPU, PETG and nylon printed directly onto nylon, polyester, PP and silver-metallised polyamide-elastane conductive fabric by fused filament fabrication (Sovol V01 with 1.75 mm filament, Ultimaker 2+ with 2.85 mm filament, Mosaic Element HT for large area; 0.40 mm nozzle), Babu 2025
- FDM (fused deposition modelling, extrusion of molten thermoplastic through a heated nozzle) surface patterns printed on textile fabrics on an Ultimaker printer, filament grade not named, Alsabhi 2023

References:
- Direct 3D-printed triboactive polymer layers on stretchable conductive fabric for high-performance T-TENGs (2025), doi:10.1016/j.nanoen.2025.111218
- 3D Printing Based on Material Extrusion to Create Surface Patterns on Textile Fabrics (2023), doi:10.1007/s12221-023-00357-8

Notes. This is the FDM evidence that decides the class: hooks, pile and ribs can be printed directly onto microfibre/terry/foam with an ordinary filament printer, no adhesive, and the pattern survives washing ('excellent durability to washing', Alsabhi 2023). Overlaps pad_plain (blk_printed_foam_tpu_pad_with_taped_friction) - difference: the cloth is bonded by the print itself instead of taped on, so a worn face can be reprinted over the same backing. Measured values recorded from the sources: Z offset 0.15 mm optimal; TPU on polyester at 230 C; 0.40 mm nozzle; layer height 0.1-0.35 mm; conductive knit 0.55 mm thick, <2 ohm/sq, 78 % polyamide / 22 % elastane; PP Young's modulus 1.5-2 GPa; EcoFlex counter-layer cured 4 h at room temperature; tensile to ISO 1421:2016 Method 1 (strip) and peel to DIN EN ISO 11339:2005-08 T. Hook peel force and adhesion strength in N or N/mm are NOT in the fetched excerpt - the text is cut at the first results sentence, so the peel numbers still need the full text or Figure/Table S1-S3. Non-mechanical outputs of that device (193.3 V, 17 uA, 2043 mW/m2 triboelectric) are irrelevant to the brick and only show the printed layer stayed bonded and washable. Alsabhi 2023 gives a method for assessing attachment strength at the printed-object/fabric interface, which is the test rig to reuse here.
