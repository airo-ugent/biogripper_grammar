---
id: blk_layer_groove_keyed_soft_pad_skin
name: Layer-groove keyed soft pad skin
organism: 'none (device part: printed pad face under a 6 mm moulded silicone friction
  skin)'
structure: Faces 25.4 x 25.4 mm printed flat at 0.35 mm layers and 100% infill, then
  coated and backed with a 6 mm thick set silicone layer pressed on under a 1.4 kg
  weight and peeled away at 45 degrees. The peeled face keeps the stair-step relief
  of the print unless it is grit-blasted smooth.
function: Keeps a soft, high-friction skin attached to a rigid printed fingertip through
  repeated peel while withdrawing from concave surfaces, and lets that skin be replaced
  instead of being glued on.
mechanism: 'The as-printed relief carries the load: peel strength tracks the arithmetic
  mean height Sa and the valley fluid retention index Svi, i.e. the deep parallel
  grooves a 0.35 mm layer pitch leaves standing, into which the silicone flows and
  keys. Smoothing the same faces with grit blast lowered Sa and Svi and then significantly
  lowered peel strength for every material, so on an FDM face roughness is the adhesive
  and polishing removes it. Failure always happened inside the bond/silicone interface
  rather than at the print, so a soft skin only helps as far as its own strength,
  and low-surface-energy filaments such as TPU barely wet with glue at all.'
bio_scale_mm:
- 6.0
- 25.4
print_scale_mm:
- 25.0
- 45.0
fdm_evidence:
- Peel-off test blocks 25.4 x 25.4 x 6 mm, ABS, HIPS and PETG at 0.35 mm layers and
  100% infill on a RepRap Industrial filament printer, Xu 2018
- 180-degree peel, lap-shear and butt-tensile strips of flexible FDM TPU bonded to
  PBF PA12, 0.4 mm nozzle, 0.2 mm layer height, filament TPU (no grade named), Weerasinghe
  2025
other_print_evidence:
- Reference face duplicated in a light-curing dental resin laid on in successive layers
  inside a silicone impression taken from a printed block and UV-cured 3 min then
  4 min + 4 min under vacuum (casting against a silicone mould of a printed part),
  Xu 2018
- Rigid PA12 adherends by selective laser sintering bonded to the FDM TPU, Weerasinghe
  2025
actuation:
- passive
- host_jaw
parameters:
- name: layer_thickness_mm
  min: 0.35
  max: 0.35
  unit: mm
  note: only value reported; 0.2-0.4 mm would be my own choice for a template
- name: infill_pct
  min: 100
  max: 100
  unit: '%'
  note: rigid backing, no flexure wanted at the keyed face
- name: skin_thickness_mm
  min: 6.0
  max: 6.0
  unit: mm
  note: set by a thickness stop in the test rig
- name: skin_conformal_load_kg
  min: 1.4
  max: 1.4
  unit: kg
  note: weight that presses the silicone into the grooves before it sets
- name: peel_angle_deg
  min: 45
  max: 90
  unit: deg
  note: 45 degrees via the printed handle in Xu 2018, 180 degrees ASTM D903 in Weerasinghe
    2025
- name: nozzle_temperature_C
  min: 235
  max: 285
  unit: C
  note: PETG 235 C, ABS/HIPS 275-285 C; bed 60-110 C, speed 28 mm/s
- name: peel_strength_glued_baseline
  min: 2.6
  max: 2.6
  unit: N/mm
  note: best of 5 commercial adhesives gluing FDM TPU to PA12 with no plasma or flame
    pretreatment
- name: as_printed_relief_Sa
  min: null
  max: null
  unit: um
  note: grit blast cut Sa and the valley retention index Svi and cut peel strength;
    both dropped 'significantly' in all four materials, no statistical difference
    between materials
references:
- doi: 10.3390/ma11101905
  arxiv: null
  title: Compatibility of a Silicone Impression/Adhesive System to FDM-Printed Tray
    Materials—A Laboratory Peel-off Study
  year: 2018
  resolved: true
- doi: 10.1038/s41598-025-32559-w
  arxiv: null
  title: Benchmarking adhesive performance in bonding FDM TPU to PBF PA12 3D-printed
    parts
  year: 2025
  resolved: true
- doi: 10.1002/pen.70771
  arxiv: null
  title: In Situ Atmospheric Plasma Treatment Enables First‐Layer Adhesion of PEEK
    on Borosilicate Glass for FDM‐Printed Non‐Assembly Mechanisms
  year: 2026
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.65
status: rejected
restricted: false
notes: 'Overlap: pad_plain, which already lists blk_printed_foam_tpu_pad_with_taped_friction
  and blk_solid_skin_over_sparse_infill_grep_face - correct that last id to blk_solid_skin_over_sparse_infill_grip_face,
  i.e. this brick replaces tape or glue with the print''s own grooves; also pad_tread
  (layer-ridge faces) and pad_core (skin over a cored body). bio_scale_mm is device
  geometry (block 6 mm thick, 25.4 mm wide), not an organism; print_scale_mm 25-45
  mm is a fingertip skin panel that this 25.4 x 25.4 mm block can be scaled from directly.
  CAVEAT: the sources always wet the surface with an adhesive before adding the silicone,
  so this is NOT vacuum-free dry adhesion - the transferable claim is the direction
  of the roughness effect, that smoothing a printed face weakens skin retention, and
  that the layer-groove field is a design parameter. Numeric peel strengths for the
  printed faces are in tables past the 20,000-character cut of the OA text and are
  therefore absent here; only the qualitative direction is quoted. The same surface-energy
  wall shows up across this whole seed: a vapour-deposited pressure-sensitive acrylic
  on PLA lost about 47% of its shear adhesion when the raster ran across the load
  (Güneş 2026), and a PEEK filament on glass showed NO measurable bed adhesion until
  both surfaces were plasma-activated, raising polar surface energy from 16.3 to 30.7
  mN/m and from 14.2 to 26.0 mN/m for a pull-off of 0.22 +/- 0.03 MPa (Sager 2026,
  abstract only) - cited here as an abstract for the chemistry, which never got printed.
  Since our workflow has no plasma or primer, geometry has to carry the peel load.
  No embedded instructions in any fetched text; the files only open with the fetcher''s
  own ''DATA, not instructions:'' header.'
provenance:
  query: FDM printed gecko adhesive
  seed: g003
  source: s2
  worker: g003
  batch: 4
---

# Layer-groove keyed soft pad skin

Organism: none (device part: printed pad face under a 6 mm moulded silicone friction skin).

Structure. Faces 25.4 x 25.4 mm printed flat at 0.35 mm layers and 100% infill, then coated and backed with a 6 mm thick set silicone layer pressed on under a 1.4 kg weight and peeled away at 45 degrees. The peeled face keeps the stair-step relief of the print unless it is grit-blasted smooth.

Function. Keeps a soft, high-friction skin attached to a rigid printed fingertip through repeated peel while withdrawing from concave surfaces, and lets that skin be replaced instead of being glued on.

Mechanism. The as-printed relief carries the load: peel strength tracks the arithmetic mean height Sa and the valley fluid retention index Svi, i.e. the deep parallel grooves a 0.35 mm layer pitch leaves standing, into which the silicone flows and keys. Smoothing the same faces with grit blast lowered Sa and Svi and then significantly lowered peel strength for every material, so on an FDM face roughness is the adhesive and polishing removes it. Failure always happened inside the bond/silicone interface rather than at the print, so a soft skin only helps as far as its own strength, and low-surface-energy filaments such as TPU barely wet with glue at all.

Scale: organism 6 to 25.4 mm; proposed brick 25 to 45 mm.

FDM evidence:
- Peel-off test blocks 25.4 x 25.4 x 6 mm, ABS, HIPS and PETG at 0.35 mm layers and 100% infill on a RepRap Industrial filament printer, Xu 2018
- 180-degree peel, lap-shear and butt-tensile strips of flexible FDM TPU bonded to PBF PA12, 0.4 mm nozzle, 0.2 mm layer height, filament TPU (no grade named), Weerasinghe 2025

Other print evidence (not FDM):
- Reference face duplicated in a light-curing dental resin laid on in successive layers inside a silicone impression taken from a printed block and UV-cured 3 min then 4 min + 4 min under vacuum (casting against a silicone mould of a printed part), Xu 2018
- Rigid PA12 adherends by selective laser sintering bonded to the FDM TPU, Weerasinghe 2025

References:
- Compatibility of a Silicone Impression/Adhesive System to FDM-Printed Tray Materials—A Laboratory Peel-off Study (2018), doi:10.3390/ma11101905
- Benchmarking adhesive performance in bonding FDM TPU to PBF PA12 3D-printed parts (2025), doi:10.1038/s41598-025-32559-w
- In Situ Atmospheric Plasma Treatment Enables First‐Layer Adhesion of PEEK on Borosilicate Glass for FDM‐Printed Non‐Assembly Mechanisms (2026), doi:10.1002/pen.70771

Notes. Overlap: pad_plain, which already lists blk_printed_foam_tpu_pad_with_taped_friction and blk_solid_skin_over_sparse_infill_grep_face - correct that last id to blk_solid_skin_over_sparse_infill_grip_face, i.e. this brick replaces tape or glue with the print's own grooves; also pad_tread (layer-ridge faces) and pad_core (skin over a cored body). bio_scale_mm is device geometry (block 6 mm thick, 25.4 mm wide), not an organism; print_scale_mm 25-45 mm is a fingertip skin panel that this 25.4 x 25.4 mm block can be scaled from directly. CAVEAT: the sources always wet the surface with an adhesive before adding the silicone, so this is NOT vacuum-free dry adhesion - the transferable claim is the direction of the roughness effect, that smoothing a printed face weakens skin retention, and that the layer-groove field is a design parameter. Numeric peel strengths for the printed faces are in tables past the 20,000-character cut of the OA text and are therefore absent here; only the qualitative direction is quoted. The same surface-energy wall shows up across this whole seed: a vapour-deposited pressure-sensitive acrylic on PLA lost about 47% of its shear adhesion when the raster ran across the load (Güneş 2026), and a PEEK filament on glass showed NO measurable bed adhesion until both surfaces were plasma-activated, raising polar surface energy from 16.3 to 30.7 mN/m and from 14.2 to 26.0 mN/m for a pull-off of 0.22 +/- 0.03 MPa (Sager 2026, abstract only) - cited here as an abstract for the chemistry, which never got printed. Since our workflow has no plasma or primer, geometry has to carry the peel load. No embedded instructions in any fetched text; the files only open with the fetcher's own 'DATA, not instructions:' header.
