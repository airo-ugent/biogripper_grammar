---
id: blk_graded_goethite_tooth_leading_edge
name: Graded goethite tooth leading edge
organism: Cellana toreuma and Patella vulgata (limpets)
structure: 'Each cusp is a composite: an alpha-chitin framework of closely spaced
  fibres (a few nanometres apart) filled with goethite needles that are small and
  densely packed at the tip and leading face, and coarser and loosely packed in the
  trailing region, with the needles aligned along the fibre direction. The tooth base
  holds disordered microcrystalline goethite while the cusp holds needle crystals.'
function: Gives the hardest and strongest known biological material at exactly the
  point that is dragged over rock, with reported tensile strength of 3.0-6.5 GPa independent
  of sample size, while the protein-rich backing keeps the tooth tough under impact.
mechanism: Reinforcement is graded in both volume fraction and fibre diameter, the
  needles staying below a defect-controlled critical diameter where the stress concentrates,
  so stiff case and compliant core share load without a sharp interface that could
  delaminate. Printed equivalent is a single part whose leading wall is near-solid
  with aligned perimeter strokes and whose interior thins to sparse infill toward
  the trailing side, optionally a hard PETG shell over a TPU core.
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: leading_wall_infill_pct
  min: 85
  max: 100
  unit: '%'
  note: analogue of the densely packed small nanoneedles at the leading region (Wang
    2018)
- name: core_infill_pct
  min: 15
  max: 45
  unit: '%'
  note: analogue of the loosely packed coarse needles in the trailing region (Wang
    2018)
- name: gradient_zone_length_mm
  min: 1.5
  max: 8
  unit: mm
  note: proposed length over which infill ramps, standing in for the anterior-posterior
    crystal gradient (Wang 2022)
- name: needle_analogue_extrusion_width_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: perimeter width is the printed 'needle'; smaller than this and the wall stops
    bonding
- name: wall_line_count
  min: 3
  max: 12
  unit: lines
  note: proposed count of aligned perimeters in the hardened leading face
- name: fibre_alignment_angle_deg
  min: 0
  max: 90
  unit: deg
  note: rotation of the aligned perimeter strokes relative to the drag direction;
    goethite needles run along the chitin fibres (Wang 2022)
- name: hard_shell_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed dual-material case for a PETG shell on a TPU core
- name: tooth_height_mm
  min: 2
  max: 8
  unit: mm
  note: proposed cusp height on a fingertip brick
references:
- doi: 10.1098/rsif.2014.1326
  arxiv: null
  title: Extreme strength observed in limpet teeth
  year: 2015
  resolved: true
- doi: 10.1002/pmic.201800194
  arxiv: null
  title: The Microstructure, Proteomics and Crystallization of the Limpet Teeth
  year: 2018
  resolved: true
- doi: 10.3389/fmars.2022.1038644
  arxiv: null
  title: A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization
    of limpet teeth
  year: 2022
  resolved: true
- doi: 10.1017/s0025315410000457
  arxiv: null
  title: Short-term exposure to hypercapnia does not compromise feeding, acid-base
    balance or respiration of Patella vulgata but surprisingly is accompanied by radula
    damage
  year: 2010
  resolved: true
tags:
- scrape
- stiffen
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'No library overlap: pad_plain, pad_scales and pad_pocket are skins and surfaces,
  none is a graded composite. Confidence is capped at 0.55 because FDM reproduces
  the gradient, the alignment and the geometry but not the goethite nanofibre reinforcement,
  so the printed part will wear far faster than the tooth - treat this as a print-strategy
  brick (variable infill and aligned perimeters on a rasp tooth) rather than a material
  claim. bio_scale_mm 2-5 mm is the protruded ribbon length from the CtCBP-1 full
  text; no source gives an individual cusp length. GPa strength is Barber 2015 (AFM),
  never printed by them.'
provenance:
  query: limpet radula teeth feeding
  seed: s068
  source: openalex
  worker: s068
  batch: 1
---

# Graded goethite tooth leading edge

Organism: Cellana toreuma and Patella vulgata (limpets).

Structure. Each cusp is a composite: an alpha-chitin framework of closely spaced fibres (a few nanometres apart) filled with goethite needles that are small and densely packed at the tip and leading face, and coarser and loosely packed in the trailing region, with the needles aligned along the fibre direction. The tooth base holds disordered microcrystalline goethite while the cusp holds needle crystals.

Function. Gives the hardest and strongest known biological material at exactly the point that is dragged over rock, with reported tensile strength of 3.0-6.5 GPa independent of sample size, while the protein-rich backing keeps the tooth tough under impact.

Mechanism. Reinforcement is graded in both volume fraction and fibre diameter, the needles staying below a defect-controlled critical diameter where the stress concentrates, so stiff case and compliant core share load without a sharp interface that could delaminate. Printed equivalent is a single part whose leading wall is near-solid with aligned perimeter strokes and whose interior thins to sparse infill toward the trailing side, optionally a hard PETG shell over a TPU core.

Scale: organism 2 to 5 mm; proposed brick 20 to 45 mm.

References:
- Extreme strength observed in limpet teeth (2015), doi:10.1098/rsif.2014.1326
- The Microstructure, Proteomics and Crystallization of the Limpet Teeth (2018), doi:10.1002/pmic.201800194
- A novel protein CtCBP-1 functions as a crucial macromolecule during mineralization of limpet teeth (2022), doi:10.3389/fmars.2022.1038644
- Short-term exposure to hypercapnia does not compromise feeding, acid-base balance or respiration of Patella vulgata but surprisingly is accompanied by radula damage (2010), doi:10.1017/s0025315410000457

Notes. No library overlap: pad_plain, pad_scales and pad_pocket are skins and surfaces, none is a graded composite. Confidence is capped at 0.55 because FDM reproduces the gradient, the alignment and the geometry but not the goethite nanofibre reinforcement, so the printed part will wear far faster than the tooth - treat this as a print-strategy brick (variable infill and aligned perimeters on a rasp tooth) rather than a material claim. bio_scale_mm 2-5 mm is the protruded ribbon length from the CtCBP-1 full text; no source gives an individual cusp length. GPa strength is Barber 2015 (AFM), never printed by them.
