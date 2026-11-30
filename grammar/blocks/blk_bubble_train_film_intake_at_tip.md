---
id: blk_bubble_train_film_intake_at_tip
name: Bubble-train film intake at tip
organism: Lepidoptera (butterflies and moths with a coilable proboscis)
structure: A narrow sealed twin-wall tube with a small terminal opening, run from
  a pump in the head, whose tip is pressed against the wet surface while the coiled
  organ delivers it into the gap.
function: Besides drawing a continuous column out of a pool, it can take up thin liquid
  films as trains of bubbles, which widens the wet surfaces a coilable proboscis can
  drink from - films on crevice walls included.
mechanism: Pulling one continuous column through a very narrow bore fights viscous
  drag at the meniscus; drawing the liquid instead as discrete slugs separated by
  air breaks that drag, so a film can be removed at lower driving pressure. The coil-and-uncoil
  reach is what places the tip inside the crevice where the film sits. Imaging plus
  fluid-mechanical modelling of the intake support bubble-train uptake as the ancestral
  mode of lepidopteran drinking.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 8.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- hydraulic
- passive
parameters:
- name: inner bore
  min: null
  max: null
  unit: mm
  note: bore not numeric in retrieved material; a printed brick needs at least ~1
    mm to survive printing and to pass bubbles, which is far above the insect's canal
- name: terminal opening
  min: null
  max: null
  unit: mm
  note: unmeasured here; propose a slot cut into the tip so it can skim a film in
    a corner
- name: slug-bubble spacing
  min: null
  max: null
  unit: mm
  note: governs whether intake runs as a train or a column; model result, no printed
    value in what I retrieved
- name: intake mode boundary
  min: null
  max: null
  unit: null
  note: continuous column from pools versus bubble trains from films; the switch depends
    on bore, speed and surface film thickness
- name: coil turns upstream of intake
  min: 1
  max: 4
  unit: turns
  note: the same organ must stay coiled for stowage, so the intake geometry must survive
    bending (arXiv 1311.1555)
references:
- doi: 10.1098/rspb.2024.0903
  arxiv: null
  title: Biomechanical drivers of the evolution of butterflies and moths with a coilable
    proboscis
  year: 2024
  resolved: true
- doi: null
  arxiv: '1311.1555'
  title: Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by
    its conformation optimizing
  year: 2013
  resolved: true
tags:
- reach
- capture
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Brick proposal: a narrow-gap liquid-recovery tip - a slot that wedges into
  a joint and pulls the wet film up in slugs through a printed manifold into a vacuum
  line, for drying crevices after wiping. Overlap: none in the library (no fluid-intake
  brick yet; closest functional neighbours are pad_pocket as a tip body and media
  handling). Doubts: abstract only, full text not retrieved, so no bore, spacing or
  pressure values are quotable and bio_scale_mm repeats the card 1 estimate; confidence
  low because the paper is evolutionary and fluid-mechanical, with no robotic or printed
  realisation. A FDM-printed bore will not reproduce microscale bubble trains, only
  the same operating idea at mm scale.'
provenance:
  query: butterfly proboscis coiling uncoiling
  seed: s133
  source: s2
  worker: s133
  batch: 1
---

# Bubble-train film intake at tip

Organism: Lepidoptera (butterflies and moths with a coilable proboscis).

Structure. A narrow sealed twin-wall tube with a small terminal opening, run from a pump in the head, whose tip is pressed against the wet surface while the coiled organ delivers it into the gap.

Function. Besides drawing a continuous column out of a pool, it can take up thin liquid films as trains of bubbles, which widens the wet surfaces a coilable proboscis can drink from - films on crevice walls included.

Mechanism. Pulling one continuous column through a very narrow bore fights viscous drag at the meniscus; drawing the liquid instead as discrete slugs separated by air breaks that drag, so a film can be removed at lower driving pressure. The coil-and-uncoil reach is what places the tip inside the crevice where the film sits. Imaging plus fluid-mechanical modelling of the intake support bubble-train uptake as the ancestral mode of lepidopteran drinking.

Scale: organism 10 to 50 mm; proposed brick 8 to 40 mm.

References:
- Biomechanical drivers of the evolution of butterflies and moths with a coilable proboscis (2024), doi:10.1098/rspb.2024.0903
- Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by its conformation optimizing (2013), arXiv:1311.1555

Notes. Brick proposal: a narrow-gap liquid-recovery tip - a slot that wedges into a joint and pulls the wet film up in slugs through a printed manifold into a vacuum line, for drying crevices after wiping. Overlap: none in the library (no fluid-intake brick yet; closest functional neighbours are pad_pocket as a tip body and media handling). Doubts: abstract only, full text not retrieved, so no bore, spacing or pressure values are quotable and bio_scale_mm repeats the card 1 estimate; confidence low because the paper is evolutionary and fluid-mechanical, with no robotic or printed realisation. A FDM-printed bore will not reproduce microscale bubble trains, only the same operating idea at mm scale.
