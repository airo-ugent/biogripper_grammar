---
id: blk_graded_mineral_cusp_leading_edge
name: Graded mineral cusp leading edge
organism: Cellana toreuma (limpet), radular tooth cusp and its mineralised base
structure: The cusp is a chitin framework infiltrated with goethite needles and amorphous
  hydrated silica. Small needle-like goethite crystals are densely packed at the tip
  and leading region, big needles resembling chemically synthesised goethite are loosely
  packed in the trailing region, and the tooth base holds microcrystalline, disordered
  goethite.
function: 'It lets the animal grind and scrape rock for endolithic algae without breaking
  the tool: the front edge resists wear while the softer base carries the load and
  stops a crack. The abrupt change in amino-acid composition, together with formation
  of a chitinous fibre network, marks where a tooth starts to mature.'
mechanism: Hardness and stiffness run as a gradient along the scraping direction,
  with the hardest, most tightly packed aligned needles exactly where contact stress
  peaks at the leading edge. Needle alignment along the chitin fibres makes the cusp
  anisotropic, so a crack reaching the loosely packed trailing region or the disordered
  base meets tougher, less brittle material and blunts. Maturation is progressive
  along the ribbon, so at any moment the same organ holds soft new teeth, half-hard
  teeth and fully hardened worn teeth.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: working_band_length_mm
  min: 2
  max: 5
  unit: mm
  note: 'Wang 2022: exposed radula length; the printed brick scales this to a fingertip
    segment'
- name: graduated_face_layers
  min: 2
  max: 5
  unit: count
  note: proposed print stack standing in for leading-edge / trailing / base packing
    contrast (Wang 2018, Wang 2022)
- name: dense_skin_perimeters
  min: 2
  max: 8
  unit: count
  note: proposed; how the hard leading edge would be printed (full-perimeter skin)
- name: infill_gradation_pct
  min: 20
  max: 100
  unit: '%'
  note: proposed print span for the soft-to-hard gradient; no source gives a printed
    value
- name: fibre_alignment_angle_deg
  min: 0
  max: 90
  unit: deg
  note: proposed; print analogue of needles aligned along chitin fibres (Wang 2022).
    Raster-steering a printed TPU bristle is already in the library under pad_bristle
- name: chitin_fibre_spacing_nm
  min: 1
  max: 10
  unit: nm
  note: Wang 2022 reports closely spaced ordered chitin fibres with only a few nanometres
    between adjacent fibres (Patella, after Sone 2007); far below FDM resolution,
    listed to mark what cannot be carried over
references:
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
- doi: 10.1002/pmic.201800194
  arxiv: null
  title: The Microstructure, Proteomics and Crystallization of the Limpet Teeth
  year: 2018
  resolved: true
- doi: 10.1016/j.jsb.2015.09.021
  arxiv: null
  title: 'The giant keyhole limpet radular teeth: A naturally-grown harvest machine'
  year: 2015
  resolved: true
tags:
- scrape
- stiffen
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'NO FDM EVIDENCE: the seed''s papers are microscopy, proteomics and X-ray work;
  nothing was printed, so this card documents a print-transferable architecture (hard
  skin over a tough graded core) rather than a proven filament build. Reported values
  with units: cusp crystals smaller anterior and larger posterior; dense small nanoneedles
  at the tip and leading region versus loosely packed big needles trailing (Wang 2018);
  tooth base microcrystalline/superparamagnetic disordered goethite (Wang 2022, after
  St Pierre 1986); chitin fibres a few nm apart; radula exposed 2-5 mm; shell length
  3-4 cm. Wang 2022''s introduction also notes ferrihydrite deposited on the chiton
  cusp converts to magnetite within only a few rows of teeth (Stegbauer 2021, cited
  there; not read, so not referenced here) - that staged hardening along one organ
  is the biological warrant for a graded printed tip. OVERLAP: the same hard-edge-on-soft-body
  idea already sits in tip_nail_scoop (blk_soft_tpu_fingertip_with_embedded_nail,
  blk_duck_lingual_nail_hard_backed_soft_tip) and the stiff-core/soft-skin split echoes
  pad_core; this card adds a continuous along-edge gradient and a fibre-alignment
  direction, which neither states. What is NOT transferable is chemistry: goethite
  at room temperature is the papers'' own biomimetic promise, not a filament property.
  Confidence held at 0.5 because the geometry prints easily in two materials while
  the wear performance will not scale.'
provenance:
  query: limpet radula teeth scraping
  seed: k019
  source: s2
  worker: k019
  batch: 4
---

# Graded mineral cusp leading edge

Organism: Cellana toreuma (limpet), radular tooth cusp and its mineralised base.

Structure. The cusp is a chitin framework infiltrated with goethite needles and amorphous hydrated silica. Small needle-like goethite crystals are densely packed at the tip and leading region, big needles resembling chemically synthesised goethite are loosely packed in the trailing region, and the tooth base holds microcrystalline, disordered goethite.

Function. It lets the animal grind and scrape rock for endolithic algae without breaking the tool: the front edge resists wear while the softer base carries the load and stops a crack. The abrupt change in amino-acid composition, together with formation of a chitinous fibre network, marks where a tooth starts to mature.

Mechanism. Hardness and stiffness run as a gradient along the scraping direction, with the hardest, most tightly packed aligned needles exactly where contact stress peaks at the leading edge. Needle alignment along the chitin fibres makes the cusp anisotropic, so a crack reaching the loosely packed trailing region or the disordered base meets tougher, less brittle material and blunts. Maturation is progressive along the ribbon, so at any moment the same organ holds soft new teeth, half-hard teeth and fully hardened worn teeth.

Scale: organism 2 to 5 mm; proposed brick 12 to 30 mm.

References:
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644
- The Microstructure, Proteomics and Crystallization of the Limpet Teeth (2018), doi:10.1002/pmic.201800194
- The giant keyhole limpet radular teeth: A naturally-grown harvest machine (2015), doi:10.1016/j.jsb.2015.09.021

Notes. NO FDM EVIDENCE: the seed's papers are microscopy, proteomics and X-ray work; nothing was printed, so this card documents a print-transferable architecture (hard skin over a tough graded core) rather than a proven filament build. Reported values with units: cusp crystals smaller anterior and larger posterior; dense small nanoneedles at the tip and leading region versus loosely packed big needles trailing (Wang 2018); tooth base microcrystalline/superparamagnetic disordered goethite (Wang 2022, after St Pierre 1986); chitin fibres a few nm apart; radula exposed 2-5 mm; shell length 3-4 cm. Wang 2022's introduction also notes ferrihydrite deposited on the chiton cusp converts to magnetite within only a few rows of teeth (Stegbauer 2021, cited there; not read, so not referenced here) - that staged hardening along one organ is the biological warrant for a graded printed tip. OVERLAP: the same hard-edge-on-soft-body idea already sits in tip_nail_scoop (blk_soft_tpu_fingertip_with_embedded_nail, blk_duck_lingual_nail_hard_backed_soft_tip) and the stiff-core/soft-skin split echoes pad_core; this card adds a continuous along-edge gradient and a fibre-alignment direction, which neither states. What is NOT transferable is chemistry: goethite at room temperature is the papers' own biomimetic promise, not a filament property. Confidence held at 0.5 because the geometry prints easily in two materials while the wear performance will not scale.
