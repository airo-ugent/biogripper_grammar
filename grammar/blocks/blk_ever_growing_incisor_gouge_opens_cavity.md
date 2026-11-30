---
id: blk_ever_growing_incisor_gouge_opens_cavity
name: Ever-growing incisor gouge opens cavity access
organism: Daubentonia madagascariensis (aye-aye)
structure: 'A pair of rodent-like, ever-growing (hypselodont) anterior teeth driven
  by a masticatory apparatus that DiceCT shows is overbuilt: every one of eight muscles
  has larger volume and physiological cross-sectional area than the same muscle in
  a similarly sized generalist lemur (Eulemur mongoz), with longer fascicles in several
  adductors, and an unusual lateral pterygoid, the jaw-protrusion muscle.'
function: The aye-aye gnaws through bark and wood to open the larval gallery its tap
  located, so that the slender third digit can then enter. Gouging and tap-foraging
  together define its dietary niche, and Dickinson et al. read the overbuilt musculature
  as the force budget that makes this extreme subsistence strategy work.
mechanism: Protrusion of the jaw by the reoriented lateral pterygoid puts the chisel
  edge onto the substrate and adduction drives it home, so the closing stroke is converted
  into a forward digging bite; because the teeth keep growing, the worn edge is renewed
  rather than repaired. The result is a wear-tolerant leading edge that can be rammed
  repeatedly into hardwood without losing its geometry.
bio_scale_mm:
- 8.0
- 20.0
print_scale_mm:
- 10.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
- other
parameters:
- name: tooth edge included angle
  min: 20
  max: 40
  unit: deg
  note: Proposed template for a printed chisel lip; no edge angle in the sources.
- name: gouge width (leading edge)
  min: 3
  max: 12
  unit: mm
  note: Proposed; sized to open a bore just wide enough for a slender probe.
- name: protrusion stroke of the edge ahead of the pad
  min: 2
  max: 10
  unit: mm
  note: Proposed template for the slide that carries the edge; Dickinson reports protrusion
    as the critical jaw motion but gives no stroke.
- name: number of jaw muscles overbuilt relative to a generalist
  min: 8
  max: 8
  unit: count
  note: 'Sourced: Dickinson 2019 reconstructed eight masticatory muscles, all larger
    in volume and PCSA than in Eulemur mongoz.'
- name: muscle volume / PCSA ratio to a generalist lemur
  min: null
  max: null
  unit: '-'
  note: Sourced only qualitatively ('absolutely and relatively larger'); the numbers
    are in the full text, which I did not have.
- name: ram force at the edge
  min: 5
  max: 40
  unit: N
  note: Proposed; upper bound set by what a PETG edge can dig into soft wood without
    chipping.
- name: edge regrind / advance increment
  min: 0.5
  max: 3
  unit: mm
  note: Proposed; the printed stand-in for continuous growth is advancing a blade
    in a slot, as in the lantern-tooth brick.
references:
- doi: 10.1002/ar.24303
  arxiv: null
  title: DiceCT Analysis of the Extreme Gouging Adaptations Within the Masticatory
    Apparatus of the Aye-Aye (Daubentonia madagascariensis)
  year: 2019
  resolved: true
- doi: 10.1101/2024.12.13.628352
  arxiv: null
  title: Unprecedented female mutation bias in aye-ayes
  year: 2024
  resolved: true
- doi: 10.21203/rs.3.rs-9624485/v1
  arxiv: null
  title: 'Aye-Aye Optimizer (AAO): A Bio-Inspired Metaheuristic Algorithm Based on
    the Percussive Foraging Strategy'
  year: 2026
  resolved: true
tags:
- scrape
- clean
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps heavily on the self-renewal half: blk_chiton_magnetite_capped_self_sharpening_tooth,
  blk_sliding_lantern_tooth_blade, blk_advancing_radular_tooth_row_ribbon and blk_graded_goethite_tooth_leading_edge
  already cover a worn edge that is renewed by advance, and this card adds NO printed
  evidence and NO new numeric parameter for that idea. Its distinct contribution is
  the access-opening step for gap reach: a protrusive gouge driven by jaw closure
  that enlarges the mouth of a cavity so the slender probe finger can enter, with
  Dickinson as the force-side evidence that protrusion plus big adductors is what
  makes it work. Honest caveat: the sources are comparative anatomy with no millimetre
  values, so bio_scale_mm [8,20] mm is my estimate for the anterior tooth pair and
  print_scale_mm [10,35] mm is the printed gouge insert sized to sit on a fingertip
  ahead of the pad; the FDM part is a consumable PETG/TPU-sheathed blade in a slide,
  and 0.5 confidence reflects that a filament edge digs wood poorly and wears, which
  is exactly the problem the biological ever-growth solves by advancing.'
provenance:
  query: aye-aye third finger foraging
  seed: c013
  source: openalex
  worker: c013
  batch: 2
---

# Ever-growing incisor gouge opens cavity access

Organism: Daubentonia madagascariensis (aye-aye).

Structure. A pair of rodent-like, ever-growing (hypselodont) anterior teeth driven by a masticatory apparatus that DiceCT shows is overbuilt: every one of eight muscles has larger volume and physiological cross-sectional area than the same muscle in a similarly sized generalist lemur (Eulemur mongoz), with longer fascicles in several adductors, and an unusual lateral pterygoid, the jaw-protrusion muscle.

Function. The aye-aye gnaws through bark and wood to open the larval gallery its tap located, so that the slender third digit can then enter. Gouging and tap-foraging together define its dietary niche, and Dickinson et al. read the overbuilt musculature as the force budget that makes this extreme subsistence strategy work.

Mechanism. Protrusion of the jaw by the reoriented lateral pterygoid puts the chisel edge onto the substrate and adduction drives it home, so the closing stroke is converted into a forward digging bite; because the teeth keep growing, the worn edge is renewed rather than repaired. The result is a wear-tolerant leading edge that can be rammed repeatedly into hardwood without losing its geometry.

Scale: organism 8 to 20 mm; proposed brick 10 to 35 mm.

References:
- DiceCT Analysis of the Extreme Gouging Adaptations Within the Masticatory Apparatus of the Aye-Aye (Daubentonia madagascariensis) (2019), doi:10.1002/ar.24303
- Unprecedented female mutation bias in aye-ayes (2024), doi:10.1101/2024.12.13.628352
- Aye-Aye Optimizer (AAO): A Bio-Inspired Metaheuristic Algorithm Based on the Percussive Foraging Strategy (2026), doi:10.21203/rs.3.rs-9624485/v1

Notes. Overlaps heavily on the self-renewal half: blk_chiton_magnetite_capped_self_sharpening_tooth, blk_sliding_lantern_tooth_blade, blk_advancing_radular_tooth_row_ribbon and blk_graded_goethite_tooth_leading_edge already cover a worn edge that is renewed by advance, and this card adds NO printed evidence and NO new numeric parameter for that idea. Its distinct contribution is the access-opening step for gap reach: a protrusive gouge driven by jaw closure that enlarges the mouth of a cavity so the slender probe finger can enter, with Dickinson as the force-side evidence that protrusion plus big adductors is what makes it work. Honest caveat: the sources are comparative anatomy with no millimetre values, so bio_scale_mm [8,20] mm is my estimate for the anterior tooth pair and print_scale_mm [10,35] mm is the printed gouge insert sized to sit on a fingertip ahead of the pad; the FDM part is a consumable PETG/TPU-sheathed blade in a slide, and 0.5 confidence reflects that a filament edge digs wood poorly and wears, which is exactly the problem the biological ever-growth solves by advancing.
