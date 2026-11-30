---
id: blk_anchor_drop_printed_hairline_pile
name: Anchor-drop printed hairline pile
organism: none (FDM-printed hairline-fibre pile on a brush/wipe face)
structure: 'A dense field of very short, very fine extruded monofilament-like fibres
  (''f-fibres'') held down only at discrete molten extrudate drops, so the spans between
  anchors stay free and bend like nap instead of fusing into a plate. Reported realisation:
  a flexible skin about 0.45 mm thick carrying fibres 0.09-0.75 mm in diameter and
  under 2 mm long.'
function: 'Engineered analogue of a textile pile or brush nap: a fine compliant surface
  that can sweep loose debris from a curved face without the stiff welded-bridge behaviour
  of ordinary printed meshes. No organism was studied by the source.'
mechanism: 'Underextrusion at constant print speed starves the bead so the melt necks
  into a ''drops and hairline'' pattern: drops give base adhesion, hairlines give
  compliance. Below about 0.2 mm fibre diameter the bed contact area is too small
  and fibres detach or break during extrusion unless the part is printed vertical,
  rafted or glued. Drawn upright hairs go finer (below 0.1 mm) but with uncontrolled
  diameter variability and random breakage.'
bio_scale_mm:
- 0.09
- 2.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- FDM-extruded textile-like monofilament 'f-fibres' and drawn hair-like fibres, PLA
  named as the example filament (the flexible 0.45 mm skin is reported as achieved
  without rubber-like materials), Diak & Diak 2024
other_print_evidence:
- PolyJet-printed thread-like members ~1.3 mm diameter (reported inside Diak & Diak
  2024)
- SLS-printed structures with 0.6 mm tube size (reported inside Diak & Diak 2024)
actuation:
- passive
- host_jaw
parameters:
- name: pile_fibre_dia_mm
  min: 0.09
  max: 0.75
  unit: mm
  note: f-fibre diameters of the reported flexible skin; drawn hairs <0.1 mm, controlled
    continuous standard-FDM fibres <0.15 mm
- name: fibre_length_mm
  min: 0.2
  max: 2.0
  unit: mm
  note: short f-fibres 'less than 2 mm'; longer fine fibres thin out and break
- name: pile_skin_thickness_mm
  min: 0.45
  max: 1.0
  unit: mm
  note: ~0.45 mm flexible; non-interlaced meshes above 1 mm are reported as rigid
- name: anchor_drop_pitch_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: spacing of the extrudate drops that anchor the pile; the source requires anchor
    drops but gives no pitch - proposed template sweep, not a reported value
- name: nozzle_dia_mm
  min: 0.2
  max: 0.4
  unit: mm
  note: 0.4 mm standard; smaller nozzles make fibre thinning harder without losing
    speed or melt control
- name: layer_height_mm
  min: 0.05
  max: 0.3
  unit: mm
  note: fabric-mimicking prints run 1-5 layers at 0.05-0.2 mm; nominal D/2, usable
    0.1-0.3 mm for a 0.4 mm nozzle
- name: bed_flatness_tol_um
  min: 50.0
  max: 50.0
  unit: um
  note: beyond +/-50 um, linewidths <0.3 mm and heights 0.1-0.2 mm are unpredictable
    without a raft
- name: min_removable_height_mm
  min: 0.4
  max: 1.0
  unit: mm
  note: adhesive reliable above 1 mm structure height; removal below 0.4 mm total
    height risks damaging the pile
references:
- doi: 10.14502/tekstilec.67.2024106
  arxiv: null
  title: Features and Limitations of Fused Deposition Modelling (FDM) in Obtaining
    Textile-like Structures
  year: 2024
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.6
status: merged
restricted: false
notes: 'Overlap: pad_bristle (blk_string_drawn_fdm_bristle_field, blk_drag_strung_single_root_bristle_field,
  blk_raster_steered_printed_tpu_bristle, blk_cat_tongue_cavo_papillae_comb) - it
  restates the bristle-field mechanism but adds the FDM process window and failure
  modes the library cards lack. Values as reported: FDM extrusion fibre diameter 1-2
  mm; PolyJet 1.3 mm; SLS 0.6 mm; feasibility target >=0.1 mm (textile monofilaments
  0.01-0.05 mm / 10-50 um, threads 0.05-0.5 mm, fabric-like fibres 0.1-0.4 mm); flexible
  skin ~0.45 mm thick with 0.09-0.75 mm fibres; drawn hairs <0.1 mm diameter; controlled
  continuous fibres <0.15 mm with length limited only by bed size; PLA example uniform
  fibre 0.4 mm wide x 0.2 mm high; input filament 1.75 or 2.85 mm; breakage/detachment
  below 0.2 mm diameter. No brushing, wiping or cleaning-fraction figure exists in
  this source. bio_scale_mm is the printed functional unit (one fibre plus its anchor)
  because no organism is involved. print_scale_mm 15-40 mm chosen as a pad face or
  brush strip inside the existing pad_bristle 8-30 mm envelope. DefeXtiles is cited
  as reference [15] inside the review and I did not see its own abstract, so it is
  named but not referenced. Residual doubt: the excerpt stops before the underextrusion
  ratio r is quantified, so the flow-reduction sweep is unbracketed and must be found
  in-house.'
provenance:
  query: 3D printed hair-like structures fused deposition
  seed: w017
  source: openalex
  worker: w017
  batch: 4
---

# Anchor-drop printed hairline pile

Organism: none (FDM-printed hairline-fibre pile on a brush/wipe face).

Structure. A dense field of very short, very fine extruded monofilament-like fibres ('f-fibres') held down only at discrete molten extrudate drops, so the spans between anchors stay free and bend like nap instead of fusing into a plate. Reported realisation: a flexible skin about 0.45 mm thick carrying fibres 0.09-0.75 mm in diameter and under 2 mm long.

Function. Engineered analogue of a textile pile or brush nap: a fine compliant surface that can sweep loose debris from a curved face without the stiff welded-bridge behaviour of ordinary printed meshes. No organism was studied by the source.

Mechanism. Underextrusion at constant print speed starves the bead so the melt necks into a 'drops and hairline' pattern: drops give base adhesion, hairlines give compliance. Below about 0.2 mm fibre diameter the bed contact area is too small and fibres detach or break during extrusion unless the part is printed vertical, rafted or glued. Drawn upright hairs go finer (below 0.1 mm) but with uncontrolled diameter variability and random breakage.

Scale: organism 0.09 to 2 mm; proposed brick 15 to 40 mm.

FDM evidence:
- FDM-extruded textile-like monofilament 'f-fibres' and drawn hair-like fibres, PLA named as the example filament (the flexible 0.45 mm skin is reported as achieved without rubber-like materials), Diak & Diak 2024

Other print evidence (not FDM):
- PolyJet-printed thread-like members ~1.3 mm diameter (reported inside Diak & Diak 2024)
- SLS-printed structures with 0.6 mm tube size (reported inside Diak & Diak 2024)

References:
- Features and Limitations of Fused Deposition Modelling (FDM) in Obtaining Textile-like Structures (2024), doi:10.14502/tekstilec.67.2024106

Notes. Overlap: pad_bristle (blk_string_drawn_fdm_bristle_field, blk_drag_strung_single_root_bristle_field, blk_raster_steered_printed_tpu_bristle, blk_cat_tongue_cavo_papillae_comb) - it restates the bristle-field mechanism but adds the FDM process window and failure modes the library cards lack. Values as reported: FDM extrusion fibre diameter 1-2 mm; PolyJet 1.3 mm; SLS 0.6 mm; feasibility target >=0.1 mm (textile monofilaments 0.01-0.05 mm / 10-50 um, threads 0.05-0.5 mm, fabric-like fibres 0.1-0.4 mm); flexible skin ~0.45 mm thick with 0.09-0.75 mm fibres; drawn hairs <0.1 mm diameter; controlled continuous fibres <0.15 mm with length limited only by bed size; PLA example uniform fibre 0.4 mm wide x 0.2 mm high; input filament 1.75 or 2.85 mm; breakage/detachment below 0.2 mm diameter. No brushing, wiping or cleaning-fraction figure exists in this source. bio_scale_mm is the printed functional unit (one fibre plus its anchor) because no organism is involved. print_scale_mm 15-40 mm chosen as a pad face or brush strip inside the existing pad_bristle 8-30 mm envelope. DefeXtiles is cited as reference [15] inside the review and I did not see its own abstract, so it is named but not referenced. Residual doubt: the excerpt stops before the underextrusion ratio r is quantified, so the flow-reduction sweep is unbracketed and must be found in-house.
