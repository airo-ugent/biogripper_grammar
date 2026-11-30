---
id: blk_knitted_origami_stiff_panel_soft_crease
name: Knitted origami stiff-panel soft-crease programming
organism: 'None (machine-knit textile realisation of origami panel-hinge design: Miura-ori,
  Yoshimura and Kresling patterns)'
structure: 'A single fabric sheet whose crease lines and surrounding panels are written
  in different stitches and yarns: purl rows and columns, tuck stitches that add local
  thickness, and crossing twist stitches make mountain, valley and diagonal folds,
  while heat-fusible yarn inside the panels and plain acrylic yarn along the creases
  set the stiffness contrast.'
function: It reproduces a paper crease pattern as a wearable, structurally reliable
  skin that folds in the intended direction and resists unintended bending, curling
  and out-of-plane buckling, demonstrated on Miura-ori, Yoshimura and Kresling tessellations
  and on a locomoting wearable Kaleidocycle robot.
mechanism: 'Fold direction comes from asymmetry and from a shifted neutral axis: a
  row of purl stitches along the course makes a mountain fold, a column of purl along
  the wale a valley fold, tuck stitches thicken the local material and reverse that
  sense, and twist stitches give the diagonal creases. Adding heat-fusible yarn only
  in panel regions raises panel stiffness by up to about 4.9 times while leaving the
  crease soft, which removes edge curl and stops the sheet buckling away from its
  creases. Measured folding moments per unit crease length give directionality ratios
  from about 1.16 for plain jersey up to 4.38 for a patterned vertical mountain fold.'
bio_scale_mm:
- 50.0
- 300.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: stiffening phase content in panels by weight
  min: 52
  max: 54.2
  unit: '% of yarn weight'
  note: 52% used in this study; the prior work it quotes reports a 4.9x stiffness
    gain at 54.2% heat-fusible yarn
- name: panel-to-crease stiffness ratio
  min: 1
  max: 4.9
  unit: ratio
  note: upper value from the prior work quoted in the fetched text
- name: fold directionality ratio (forward over backward peak moment)
  min: 1.02
  max: 4.38
  unit: ratio
  note: range across the 20 tested conditions; unpatterned jersey is 1.16 (mountain)
    and 0.86 (valley)
- name: peak folding moment per unit crease length
  min: 0.025
  max: 0.21
  unit: as reported, unit glyph stripped from the fetched text
  note: normalized by crease length so specimens of different size compare
- name: crease-adjacent exclusion band for stiff material
  min: 1
  max: 1
  unit: stitch spacings
  note: stiff yarn is placed at least one stitch away from the fold along the wale
    so the crease stays soft
- name: crease orientation set
  min: 4
  max: 4
  unit: count
  note: horizontal, vertical, +45 deg and -45 deg diagonal folds
- name: pattern feature size
  min: 2
  max: 2
  unit: stitch cells
  note: a tuck feature is two cells tall and a twist two cells wide, so the minimum
    crease feature is 2 cells
references:
- doi: null
  arxiv: '2511.01272'
  title: Design and Fabrication of Origami-Inspired Knitted Fabrics for Soft Robotics
  year: 2025
  resolved: true
tags:
- conform
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'Nothing was printed in this source (Silver Reed SK840 knitting machine with
  ribber and intarsia carriage), so both evidence lists are empty; the card''s value
  is the design rule, which transfers to FDM as a directional living hinge: alternate
  stiff and compliant bands in one part (dual-extrusion, or variable wall thickness
  and infill density) and bias the crease by shifting its neutral axis with local
  thickness so it folds toward the programmed side. bio_scale_mm is my own reading
  of a fabric crease-panel specimen (the fetched text gives no sizes, and there is
  no organism); print_scale_mm is a printed hinge-strip or pad-facet proposal. Overlap:
  this is the closest fit to the existing non-biological flexure brick and should
  be treated as an addition to it (measured panel-to-crease stiffness contrast plus
  fold directionality), and it supplies the stiffness contrast that cards 2 to 4 quietly
  assume. Doubt: printed creases are far thicker than a yarn hinge, so the reported
  directionality ratios will not carry over numerically; only the mechanism transfers.
  Paper is CC BY 4.0. No embedded instructions found.'
provenance:
  query: Yoshimura origami robot
  seed: s195
  source: arxiv
  worker: s195
  batch: 1
---

# Knitted origami stiff-panel soft-crease programming

Organism: None (machine-knit textile realisation of origami panel-hinge design: Miura-ori, Yoshimura and Kresling patterns).

Structure. A single fabric sheet whose crease lines and surrounding panels are written in different stitches and yarns: purl rows and columns, tuck stitches that add local thickness, and crossing twist stitches make mountain, valley and diagonal folds, while heat-fusible yarn inside the panels and plain acrylic yarn along the creases set the stiffness contrast.

Function. It reproduces a paper crease pattern as a wearable, structurally reliable skin that folds in the intended direction and resists unintended bending, curling and out-of-plane buckling, demonstrated on Miura-ori, Yoshimura and Kresling tessellations and on a locomoting wearable Kaleidocycle robot.

Mechanism. Fold direction comes from asymmetry and from a shifted neutral axis: a row of purl stitches along the course makes a mountain fold, a column of purl along the wale a valley fold, tuck stitches thicken the local material and reverse that sense, and twist stitches give the diagonal creases. Adding heat-fusible yarn only in panel regions raises panel stiffness by up to about 4.9 times while leaving the crease soft, which removes edge curl and stops the sheet buckling away from its creases. Measured folding moments per unit crease length give directionality ratios from about 1.16 for plain jersey up to 4.38 for a patterned vertical mountain fold.

Scale: organism 50 to 300 mm; proposed brick 20 to 60 mm.

References:
- Design and Fabrication of Origami-Inspired Knitted Fabrics for Soft Robotics (2025), arXiv:2511.01272

Notes. Nothing was printed in this source (Silver Reed SK840 knitting machine with ribber and intarsia carriage), so both evidence lists are empty; the card's value is the design rule, which transfers to FDM as a directional living hinge: alternate stiff and compliant bands in one part (dual-extrusion, or variable wall thickness and infill density) and bias the crease by shifting its neutral axis with local thickness so it folds toward the programmed side. bio_scale_mm is my own reading of a fabric crease-panel specimen (the fetched text gives no sizes, and there is no organism); print_scale_mm is a printed hinge-strip or pad-facet proposal. Overlap: this is the closest fit to the existing non-biological flexure brick and should be treated as an addition to it (measured panel-to-crease stiffness contrast plus fold directionality), and it supplies the stiffness contrast that cards 2 to 4 quietly assume. Doubt: printed creases are far thicker than a yarn hinge, so the reported directionality ratios will not carry over numerically; only the mechanism transfers. Paper is CC BY 4.0. No embedded instructions found.
