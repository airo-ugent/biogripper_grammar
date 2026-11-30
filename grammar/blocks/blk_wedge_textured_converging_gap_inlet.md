---
id: blk_wedge_textured_converging_gap_inlet
name: Wedge-textured converging gap inlet
organism: Actinopterygii (fish skin, which the source names only as an example of
  a natural low-friction surface; the study itself is CFD on engineered textures)
structure: 'An array of shallow wedge-shaped texture elements laid into one face of
  a thin film gap whose two faces converge toward the outlet. Each element is set
  by four numbers the study varies: its length along the sliding direction, its width
  across it, the angle of its taper, and the position along the face where the array
  starts.'
function: For the animal the source claims only that fish skin is a low-friction wet
  surface. In the study the same wedge texture cuts friction and increases the fluid
  carried between two sliding faces, for journal and plain bearings and, by analogy,
  any thin gap that must be slid apart.
mechanism: A converging gap dragged past a face pumps fluid into a high-pressure film
  that carries the load, and the wedge elements add pumping of their own, with a volume
  flow through the textured gap significantly above the untextured one and strongest
  perpendicular to the sliding direction, i.e. draining sideways out of the gap. The
  largest improvement comes when the array is left open at the inlet, starting at
  the leading edge rather than buried downstream. The best relative element width
  and the best absolute inlet height came out similar for all three gap shapes tested,
  which is the part a template could carry over.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: Texture element length along the sliding direction (l)
  min: null
  max: null
  unit: mm
  note: one of the four varied parameters; the abstract names it but gives no values
- name: Texture element width across the sliding direction (b)
  min: null
  max: null
  unit: mm
  note: the optimum is reported as a relative width, scaled by the gap height, and
    was similar across the three gaps
- name: Wedge flank angle of the texture element (alpha)
  min: null
  max: null
  unit: deg
  note: varied parameter; no value in the abstract
- name: Array start position from the leading edge (xstart)
  min: 0
  max: null
  unit: mm
  note: the result says an open texture at the inlet wins, so the template lower bound
    is 0, i.e. the array starts on the leading edge; no upper bound in the abstract
- name: Inlet height of the converging gap
  min: null
  max: null
  unit: mm
  note: the optimal absolute inlet height was similar for all three gap geometries
    - the single most transferable number here, and it has to be read out of the full
    text, not the abstract
- name: Nominal clearance the printed wedge must slide into
  min: 0.5
  max: 10
  unit: mm
  note: my proposal for cleaning gaps (tile joints, appliance edges); not from the
    source
- name: Printable texture floor (smallest bead that still holds a wedge flank)
  min: 0.4
  max: 1.2
  unit: mm
  note: my estimate from FDM nozzle capability, not from the source; it sets the lower
    bound on element size
references:
- doi: 10.3390/lubricants12040121
  arxiv: null
  title: A Comprehensive Numerical Study of a Wedge-Shaped Textured Convergent Oil
    Film Gap
  year: 2024
  resolved: true
tags:
- reach
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Weakest card of the seed and offered only as a design rule, not a validated
  mechanism. What it would add to the library: on a wet gap entry, keep the leading
  edge open-textured so the film can form and drain sideways instead of squeezing
  shut in front of the tip, which is the sticking and jamming mode of a wide wedge
  driven into a liquid-filled slot. The biology is a one-sentence gesture by the authors
  toward fish skins, so the organism field says exactly that and no analogy beyond
  it is claimed. No print evidence of any kind: the study is numerical CFD in full-film
  lubrication, and FDM-printed TPU or PETG flanks are far rougher than the modelled
  texture, so a printed brick may never reach the full-film regime the result depends
  on - hence 0.3. bio_scale_mm [10, 100] is a disclosed placeholder for a patch of
  fish flank; the source reports no biological dimension. Overlaps only loosely with
  blk_lotus_leaf_micro_hair_self_cleaning_skin and blk_calamistrum_antiadhesive_nanoripple_skin,
  which are dry antiadhesive microtextures rather than hydrodynamic pumpers; I found
  no existing lubrication or film-gap card in this batch''s library.'
provenance:
  query: wedge-shaped fingertip insertion gripper thin gap
  seed: c019
  source: crossref
  worker: c019
  batch: 2
---

# Wedge-textured converging gap inlet

Organism: Actinopterygii (fish skin, which the source names only as an example of a natural low-friction surface; the study itself is CFD on engineered textures).

Structure. An array of shallow wedge-shaped texture elements laid into one face of a thin film gap whose two faces converge toward the outlet. Each element is set by four numbers the study varies: its length along the sliding direction, its width across it, the angle of its taper, and the position along the face where the array starts.

Function. For the animal the source claims only that fish skin is a low-friction wet surface. In the study the same wedge texture cuts friction and increases the fluid carried between two sliding faces, for journal and plain bearings and, by analogy, any thin gap that must be slid apart.

Mechanism. A converging gap dragged past a face pumps fluid into a high-pressure film that carries the load, and the wedge elements add pumping of their own, with a volume flow through the textured gap significantly above the untextured one and strongest perpendicular to the sliding direction, i.e. draining sideways out of the gap. The largest improvement comes when the array is left open at the inlet, starting at the leading edge rather than buried downstream. The best relative element width and the best absolute inlet height came out similar for all three gap shapes tested, which is the part a template could carry over.

Scale: organism 10 to 100 mm; proposed brick 25 to 60 mm.

References:
- A Comprehensive Numerical Study of a Wedge-Shaped Textured Convergent Oil Film Gap (2024), doi:10.3390/lubricants12040121

Notes. Weakest card of the seed and offered only as a design rule, not a validated mechanism. What it would add to the library: on a wet gap entry, keep the leading edge open-textured so the film can form and drain sideways instead of squeezing shut in front of the tip, which is the sticking and jamming mode of a wide wedge driven into a liquid-filled slot. The biology is a one-sentence gesture by the authors toward fish skins, so the organism field says exactly that and no analogy beyond it is claimed. No print evidence of any kind: the study is numerical CFD in full-film lubrication, and FDM-printed TPU or PETG flanks are far rougher than the modelled texture, so a printed brick may never reach the full-film regime the result depends on - hence 0.3. bio_scale_mm [10, 100] is a disclosed placeholder for a patch of fish flank; the source reports no biological dimension. Overlaps only loosely with blk_lotus_leaf_micro_hair_self_cleaning_skin and blk_calamistrum_antiadhesive_nanoripple_skin, which are dry antiadhesive microtextures rather than hydrodynamic pumpers; I found no existing lubrication or film-gap card in this batch's library.
