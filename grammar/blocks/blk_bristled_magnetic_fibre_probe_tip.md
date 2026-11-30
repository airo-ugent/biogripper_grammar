---
id: blk_bristled_magnetic_fibre_probe_tip
name: Bristled magnetic fibre probe tip
organism: Felis catus (cat tongue), abstracted to a fibre end effector
structure: 'A submillimetre fibre robot whose distal end carries a rolled (Swiss roll)
  2D film that wraps two scales of structure onto the curved end face: a millimetre-scale
  magnetic thin film plus micrometre-scale papillae-like surface features.'
function: 'Gives one thin, remotely steered probe several distal jobs in minimally
  invasive work: grabbing endovascular clots, delivering liquid and sampling.'
mechanism: The papillae-like micro-roughness multiplies contact and retains fluid
  at the tip, so a compliant clot or wet tissue can be engaged and held by friction
  rather than by a closing jaw. Rolling a flat patterned film lets those features
  sit on a surface whose curvature radius is far too small to machine directly, which
  is how many functions get integrated at one distal end. An external magnetic field
  supplies both steering and the pulling force at the tip.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 3.0
- 12.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: distal feature scale
  min: 0.001
  max: 1
  unit: mm
  note: 'source describes multiscale mm-um structures: um papillae-like features integrated
    with a mm magnetic film'
- name: fibre tip size
  min: null
  max: null
  unit: mm
  note: source says submillimetre with very small curvature radius; no number in the
    abstract
- name: proposed printed tip diameter
  min: 3
  max: 12
  unit: mm
  note: my scaled-up proposal so a 0.4 mm nozzle FDM print can resolve the bristled
    field on a fingertip or wrist-mounted probe
- name: bristle height at print scale
  min: 0.5
  max: 2.5
  unit: mm
  note: borrowed from the biological target, cat papilla height 2.3 +/- 0.2 mm (Noel
    & Hu 2018)
references:
- doi: 10.1002/adfm.202309424
  arxiv: null
  title: Magnetic Fiber Robots with Multiscale Functional Structures at the Distal
    End
  year: 2023
  resolved: true
- doi: 10.1073/pnas.1809544115
  arxiv: null
  title: Cats use hollow papillae to wick saliva into fur
  year: 2018
  resolved: true
tags:
- reach
- capture
- grasp
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Why it earns a card despite the scale mismatch: it is the cat-tongue mechanism
  expressed as a reach-into-narrow-spaces effector, which pad_bristle and the other
  tip bricks do not cover, and it shows the bristle field doing the gripping itself
  (frictional engagement of soft debris) with no jaw motion. It also suggests a brick
  variant: a small-diameter probe tip carrying a bristled, fluid-retaining surface
  that mounts on a wrist or dxl_wrist and is pulled by an external field or a shaft.
  Only the abstract was available; no printing is stated anywhere in it, so both evidence
  lists are empty and the fabrication route (assembly of a rolled 2D film) is almost
  certainly microfabrication, not printing. bio_scale_mm [1, 10] reflects the abstract''s
  mm-um multiscale description plus the submillimetre fibre, not a measured biological
  dimension - the cat''s own papilla size comes from the Noel & Hu reference. Confidence
  0.3: the micrometre features are unreachable by FDM; only a 10-100x scaled bristled
  probe tip is printable, and the magnetic film is not an FDM element. No embedded
  instructions found.'
provenance:
  query: cat tongue papillae grooming 3D printed
  seed: s066
  source: s2
  worker: s066
  batch: 1
---

# Bristled magnetic fibre probe tip

Organism: Felis catus (cat tongue), abstracted to a fibre end effector.

Structure. A submillimetre fibre robot whose distal end carries a rolled (Swiss roll) 2D film that wraps two scales of structure onto the curved end face: a millimetre-scale magnetic thin film plus micrometre-scale papillae-like surface features.

Function. Gives one thin, remotely steered probe several distal jobs in minimally invasive work: grabbing endovascular clots, delivering liquid and sampling.

Mechanism. The papillae-like micro-roughness multiplies contact and retains fluid at the tip, so a compliant clot or wet tissue can be engaged and held by friction rather than by a closing jaw. Rolling a flat patterned film lets those features sit on a surface whose curvature radius is far too small to machine directly, which is how many functions get integrated at one distal end. An external magnetic field supplies both steering and the pulling force at the tip.

Scale: organism 1 to 10 mm; proposed brick 3 to 12 mm.

References:
- Magnetic Fiber Robots with Multiscale Functional Structures at the Distal End (2023), doi:10.1002/adfm.202309424
- Cats use hollow papillae to wick saliva into fur (2018), doi:10.1073/pnas.1809544115

Notes. Why it earns a card despite the scale mismatch: it is the cat-tongue mechanism expressed as a reach-into-narrow-spaces effector, which pad_bristle and the other tip bricks do not cover, and it shows the bristle field doing the gripping itself (frictional engagement of soft debris) with no jaw motion. It also suggests a brick variant: a small-diameter probe tip carrying a bristled, fluid-retaining surface that mounts on a wrist or dxl_wrist and is pulled by an external field or a shaft. Only the abstract was available; no printing is stated anywhere in it, so both evidence lists are empty and the fabrication route (assembly of a rolled 2D film) is almost certainly microfabrication, not printing. bio_scale_mm [1, 10] reflects the abstract's mm-um multiscale description plus the submillimetre fibre, not a measured biological dimension - the cat's own papilla size comes from the Noel & Hu reference. Confidence 0.3: the micrometre features are unreachable by FDM; only a 10-100x scaled bristled probe tip is printable, and the magnetic film is not an FDM element. No embedded instructions found.
