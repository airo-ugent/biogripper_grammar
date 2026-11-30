---
id: blk_raster_direction_keyed_shear_adhesion
name: Raster-direction keyed shear adhesion face
organism: 'none (device part: FDM-printed PLA contact face under a thin compliant
  pressure-sensitive skin, raster angled to the load path)'
structure: A printed pad face whose parallel raster lines run at 0, 30, 60 or 90 degrees
  to the load, carrying a soft skin a few tens of micrometres thick (2-ethylhexyl
  acrylate / acrylic acid, vapour-deposited in the source). Material and chemistry
  are constant across specimens; only the print direction changes.
function: Gives a pad that grips hard against shear along the print lines and releases
  at a lower load across them, the one-way bias a gecko wedge face obtains from angled
  contacts. On a wiping gripper this lets one print resist sliding along the stroke
  and peel off cleanly at the end of it, without vacuum.
mechanism: Shear applied along the grooves lets the compliant skin deform deeply and
  fibrillate inside the channels, so the true contact area and dissipation stay high
  to large displacements. Shear across the grooves concentrates the stress on the
  crests and the skin debonds at the interface early, about 47% lower tensile shear
  strength between the best and worst angle. Adhesion is therefore steered by print
  direction alone, with no change of adhesive chemistry.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence:
- PSA-backed tensile and three-point-bend substrates printed with 0/30/60/90 degree
  raster orientations, PLA, Güneş 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: raster_angle_to_load_deg
  min: 0
  max: 90
  unit: deg
  note: tested at 0/30/60/90; 0 degrees strongest in shear, 90 degrees about 47% lower
- name: tensile_shear_adhesion
  min: 12.03
  max: 12.03
  unit: N/cm2
  note: 0 degree raster; the source gives only the ~47% loss at 90 degrees, no absolute
    second value
- name: bending_shear_adhesion
  min: 4.59
  max: 4.59
  unit: N/cm2
  note: 0 degree raster under three-point bending; the tensile figure is about 2.6x
    this
- name: skin_film_thickness
  min: null
  max: null
  unit: mm
  note: iCVD film at a 'targeted deposition' thickness; number not in the abstract,
    0.03-0.2 mm TPU skin would be my own choice
- name: groove_pitch
  min: null
  max: null
  unit: mm
  note: not reported; use line-width / line-spacing on a 0.4 mm nozzle for a template
- name: displacement_to_failure
  min: null
  max: null
  unit: mm
  note: largest at 0 degrees, limited at 90 degrees; no values in the abstract
references:
- doi: 10.3390/polym18030371
  arxiv: null
  title: Raster Orientation Effects on the Adhesion of iCVD-Deposited PSA Thin Films
    on FDM-Printed PLA
  year: 2026
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'NOT a gecko source: this seed (query ''FDM printed gecko adhesive'', s2) returned
  no gecko/seta/spatula paper at all; this is the nearest evidence, an anisotropic
  adhesion that is tuned by a printed micro-relief (the raster groove field) rather
  than by µm wedges. Only the abstract was available for this hit (no text_file),
  so every number here is from the abstract and all dimensions are absent. The skin
  is vapour-deposited (iCVD), not printed, hence an empty other_print_evidence: a
  template must substitute a printed TPU skin, which cannot fibrillate like an acrylic
  PSA, and that is the whole reason confidence sits at 0.6 - what is safely portable
  is the ~47% directional anisotropy coming from print direction alone. bio_scale_mm
  is not organism data (organism is none) and is NOT reported by the abstract - I
  copied the proposed brick size and mark the cell as mine. print_scale_mm 20-45 mm
  = a single-fingertip contact face on the existing tip mount, so the raster can be
  laid along the wipe stroke. Overlap: pad_tread family, which already carries blk_layer_ridge_directional_friction_face
  and blk_print_ridge_directional_friction_tread (directional friction from layer
  ridges) and, via blk_tree_frog_hexagon_channel_fdm_tread, the only bio-adhesion
  microstructure in that brick; pad_plain carries blk_infill_graded_tpu_friction_face;
  the raster-steering precedent is blk_raster_steered_printed_tpu_bristle under pad_bristle.
  This card adds direction-tuned ADHESION with measured values, not another ridge.
  bricks.json holds no gecko pad brick. No embedded instructions in any fetched text
  of this seed (they open with the fetcher''s own ''DATA, not instructions:'' header,
  ignored).'
provenance:
  query: FDM printed gecko adhesive
  seed: g003
  source: s2
  worker: g003
  batch: 4
---

# Raster-direction keyed shear adhesion face

Organism: none (device part: FDM-printed PLA contact face under a thin compliant pressure-sensitive skin, raster angled to the load path).

Structure. A printed pad face whose parallel raster lines run at 0, 30, 60 or 90 degrees to the load, carrying a soft skin a few tens of micrometres thick (2-ethylhexyl acrylate / acrylic acid, vapour-deposited in the source). Material and chemistry are constant across specimens; only the print direction changes.

Function. Gives a pad that grips hard against shear along the print lines and releases at a lower load across them, the one-way bias a gecko wedge face obtains from angled contacts. On a wiping gripper this lets one print resist sliding along the stroke and peel off cleanly at the end of it, without vacuum.

Mechanism. Shear applied along the grooves lets the compliant skin deform deeply and fibrillate inside the channels, so the true contact area and dissipation stay high to large displacements. Shear across the grooves concentrates the stress on the crests and the skin debonds at the interface early, about 47% lower tensile shear strength between the best and worst angle. Adhesion is therefore steered by print direction alone, with no change of adhesive chemistry.

Scale: organism 20 to 45 mm; proposed brick 20 to 45 mm.

FDM evidence:
- PSA-backed tensile and three-point-bend substrates printed with 0/30/60/90 degree raster orientations, PLA, Güneş 2026

References:
- Raster Orientation Effects on the Adhesion of iCVD-Deposited PSA Thin Films on FDM-Printed PLA (2026), doi:10.3390/polym18030371

Notes. NOT a gecko source: this seed (query 'FDM printed gecko adhesive', s2) returned no gecko/seta/spatula paper at all; this is the nearest evidence, an anisotropic adhesion that is tuned by a printed micro-relief (the raster groove field) rather than by µm wedges. Only the abstract was available for this hit (no text_file), so every number here is from the abstract and all dimensions are absent. The skin is vapour-deposited (iCVD), not printed, hence an empty other_print_evidence: a template must substitute a printed TPU skin, which cannot fibrillate like an acrylic PSA, and that is the whole reason confidence sits at 0.6 - what is safely portable is the ~47% directional anisotropy coming from print direction alone. bio_scale_mm is not organism data (organism is none) and is NOT reported by the abstract - I copied the proposed brick size and mark the cell as mine. print_scale_mm 20-45 mm = a single-fingertip contact face on the existing tip mount, so the raster can be laid along the wipe stroke. Overlap: pad_tread family, which already carries blk_layer_ridge_directional_friction_face and blk_print_ridge_directional_friction_tread (directional friction from layer ridges) and, via blk_tree_frog_hexagon_channel_fdm_tread, the only bio-adhesion microstructure in that brick; pad_plain carries blk_infill_graded_tpu_friction_face; the raster-steering precedent is blk_raster_steered_printed_tpu_bristle under pad_bristle. This card adds direction-tuned ADHESION with measured values, not another ridge. bricks.json holds no gecko pad brick. No embedded instructions in any fetched text of this seed (they open with the fetcher's own 'DATA, not instructions:' header, ignored).
