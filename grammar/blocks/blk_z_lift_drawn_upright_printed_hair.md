---
id: blk_z_lift_drawn_upright_printed_hair
name: Z-lift drawn upright printed hair
organism: none (upright FDM-printed hairs on a brush face)
structure: Stand-up hair-like members formed during ordinary layered FDM by deliberately
  lifting the extruder above the intended layer height while metering the extruded
  volume, so the deposited melt is pulled upward into a fibre instead of squashed
  into a flat bead. Printed structures classify into six structural categories by
  extruder height combined with extrusion amount.
function: Gives a brush face whose members stand off the surface without supports,
  post-processing or a second material, and lets a printer use what is normally a
  print error as the feature itself. No organism is involved.
mechanism: The material amount needed for a layer is computed from layer height; raising
  the nozzle above that height while over- or under-extruding changes the balance
  between the melt's grip on the surface and the pull of the moving nozzle, so the
  bead either bridges, stands, bulks or collapses. Standing members rely on the extrudate
  gripping the layer below and stretching upward rather than on a moulded profile.
bio_scale_mm:
- 0.1
- 10.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence:
- FDM hair-like and otherwise 'expressive' printed structures made by controlling
  extruder height and extrusion amount, filament not named in the abstract, Takahashi
  & Miyashita 2017
- FDM-printed hair structures planted in soft craft resin, PLA plus conductive/ferromagnetic
  iron filaments, Kamata et al. 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: extruder_height_offset_mm
  min: null
  max: null
  unit: mm
  note: the paper's independent variable, classified into six structural categories;
    the abstract gives no numeric band - needs the full text or an in-house sweep
- name: extrusion_amount_ratio
  min: null
  max: null
  unit: ratio
  note: second independent variable (extruded volume versus layer-height calculation);
    no values in the abstract
- name: hair_dia_mm
  min: 0.05
  max: 0.15
  unit: mm
  note: diameters of hairs drawn from the extrudate reported by Diak & Diak 2024 (<0.1
    mm drawn, <0.15 mm in controlled standard FDM)
- name: hair_length_mm
  min: 1.0
  max: 10.0
  unit: mm
  note: '''variable lengths'' only; the upper bound is our proposal for a fingertip
    brush, not a reported figure'
- name: layer_height_mm
  min: 0.1
  max: 0.3
  unit: mm
  note: the height band the extruder-position equation is built on for a 0.4 mm nozzle
- name: anchor_drop_required
  min: 1.0
  max: 1.0
  unit: boolean_as_1
  note: drawn hairs need extruded anchor drops at their base or they lift off; encoded
    as always-on
references:
- doi: 10.1145/3025453.3025933
  arxiv: null
  title: Expressive Fused Deposition Modeling by Controlling Extruder Height and Extrusion
    Amount
  year: 2017
  resolved: true
- doi: 10.14502/tekstilec.67.2024106
  arxiv: null
  title: Features and Limitations of Fused Deposition Modelling (FDM) in Obtaining
    Textile-like Structures
  year: 2024
  resolved: true
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: 'Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair'
  year: 2023
  resolved: true
tags:
- brush
- clean
- conform
- reach
confidence: 0.55
status: merged
restricted: false
notes: 'Overlap: pad_bristle (blk_raster_steered_printed_tpu_bristle, blk_drag_strung_single_root_bristle_field,
  blk_bridged_bristle_tuft_freed_by_cutting) - adds the parameter-control route to
  standing bristles, i.e. z-height and extrusion volume as the design variables rather
  than geometry. Measured values: none - the 2017 abstract reports a six-category
  structural classification by extruder height and extrusion amount but no forces
  or dimensions; Diak & Diak 2024 quantifies the same hair-drawing route as diameters
  below 0.1 mm with uncontrolled variability, random breakage and mandatory anchor
  drops. No brushing force or cleaning fraction in any source here. print_scale_mm
  20-45 mm = brush strip / fingertip pad footprint; bio_scale_mm records the drawn-fibre
  scale from the review because there is no organism. Doubt: the two UIST/CHI papers
  come from one group, so this is a narrow evidence base, and the six categories are
  qualitative.'
provenance:
  query: 3D printed hair-like structures fused deposition
  seed: w017
  source: openalex
  worker: w017
  batch: 4
---

# Z-lift drawn upright printed hair

Organism: none (upright FDM-printed hairs on a brush face).

Structure. Stand-up hair-like members formed during ordinary layered FDM by deliberately lifting the extruder above the intended layer height while metering the extruded volume, so the deposited melt is pulled upward into a fibre instead of squashed into a flat bead. Printed structures classify into six structural categories by extruder height combined with extrusion amount.

Function. Gives a brush face whose members stand off the surface without supports, post-processing or a second material, and lets a printer use what is normally a print error as the feature itself. No organism is involved.

Mechanism. The material amount needed for a layer is computed from layer height; raising the nozzle above that height while over- or under-extruding changes the balance between the melt's grip on the surface and the pull of the moving nozzle, so the bead either bridges, stands, bulks or collapses. Standing members rely on the extrudate gripping the layer below and stretching upward rather than on a moulded profile.

Scale: organism 0.1 to 10 mm; proposed brick 20 to 45 mm.

FDM evidence:
- FDM hair-like and otherwise 'expressive' printed structures made by controlling extruder height and extrusion amount, filament not named in the abstract, Takahashi & Miyashita 2017
- FDM-printed hair structures planted in soft craft resin, PLA plus conductive/ferromagnetic iron filaments, Kamata et al. 2023

References:
- Expressive Fused Deposition Modeling by Controlling Extruder Height and Extrusion Amount (2017), doi:10.1145/3025453.3025933
- Features and Limitations of Fused Deposition Modelling (FDM) in Obtaining Textile-like Structures (2024), doi:10.14502/tekstilec.67.2024106
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823

Notes. Overlap: pad_bristle (blk_raster_steered_printed_tpu_bristle, blk_drag_strung_single_root_bristle_field, blk_bridged_bristle_tuft_freed_by_cutting) - adds the parameter-control route to standing bristles, i.e. z-height and extrusion volume as the design variables rather than geometry. Measured values: none - the 2017 abstract reports a six-category structural classification by extruder height and extrusion amount but no forces or dimensions; Diak & Diak 2024 quantifies the same hair-drawing route as diameters below 0.1 mm with uncontrolled variability, random breakage and mandatory anchor drops. No brushing force or cleaning fraction in any source here. print_scale_mm 20-45 mm = brush strip / fingertip pad footprint; bio_scale_mm records the drawn-fibre scale from the review because there is no organism. Doubt: the two UIST/CHI papers come from one group, so this is a narrow evidence base, and the six categories are qualitative.
