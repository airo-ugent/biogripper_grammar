---
id: blk_nail_backed_slanted_peeling_lip
name: Nail-backed slanted peeling lip
organism: Primates (nail-backed fingertip pinch), including Homo sapiens
structure: 'A primate finger ends in a soft pulp pad whose rim stops short of a rigid
  keratinous nail plate behind it, so the tip is a stiff-backed wedge with a thin
  compliant lip. Proesmans and wyffels rebuild the same layer order in a tactile finger:
  a 3D-printed backing plate carrying the electronics, a cast translucent silicone
  skin, and a taut low-friction TPU outer sheet over a slanted tip.'
function: The nail gives a hard reaction surface so a primate can press a thin flexible
  sheet and peel it up instead of pushing it away. In the printed finger the thin
  slanted tip lets the jaw slide underneath laid-down cloth so a single layer can
  be grasped and traced.
mechanism: Stiffness contrast between the hard backing and the soft lip concentrates
  the closing force at the thin leading edge, so the wedge slips under the sheet rather
  than deflecting it. Behind the wedge the compliant skin conforms and the outer TPU
  sheet keeps friction low enough that cloth slides over the pad while the grasped
  edge stays in place. The opposed emitter/receiver gap in the same pad then reports
  whether anything thin is between the jaws, so the wedge is simultaneously a peeling
  tool and an edge detector.
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 40.0
- 60.0
fdm_evidence:
- Tactile fingertip backing plate that carries the slanted tip, PETG filament on a
  Prusa MK3 i3, Proesmans & wyffels 2023
- Compliant version of the same fingertip backing, Flexfill TPU 98A filament with
  a flexible PCB, Proesmans & wyffels 2023
other_print_evidence:
- Translucent silicone skin cast over the printed backing plus PCB stack (Silicone
  Addition Colorless 5, 24 h room-temperature cure), Proesmans & wyffels 2023
- Bemis 3914 TPU outer sheet heat-formed over the cured fingertip with a hot-air gun,
  carrying a laser-printed black hole collimator pattern on its inside face, Proesmans
  & wyffels 2023
actuation:
- passive
- host_jaw
parameters:
- name: fingertip envelope width
  min: 40
  max: 58
  unit: mm
  note: Table I lists 58.0 x 54.0 for the built fingertip on a Robotiq 2F-85; the
    units were dropped by text extraction and are read as mm
- name: sensorised area width
  min: 30
  max: 43
  unit: mm
  note: 'source: ~38 mm sensorised area on a 42.8 mm PCB'
- name: leading-edge thickness
  min: 1
  max: 3
  unit: mm
  note: design range; the source states a thin slanted tip but the numeric thickness
    is lost in text extraction
- name: tip slant angle
  min: 20
  max: 45
  unit: deg
  note: design range; the wedge angle that lets the lip slide under cloth lying on
    a surface
- name: outer TPU sheet thickness
  min: 0.2
  max: 1.2
  unit: mm
  note: keep it thin so the lip stays sharp and the wipe skin stays low-friction
- name: backing hardness
  min: 95
  max: 98
  unit: Shore A
  note: Flexfill TPU 98A for the compliant printed backing; PETG for the rigid one
- name: opposed sensing cells
  min: 16
  max: 32
  unit: cells
  note: 32 IR LEDs and 32 photodiodes in a hexagonal grid, one emitter straight across
    from one receiver
- name: skin life before degradation
  min: 100
  max: 100
  unit: grasp cycles
  note: silicone above the emitters broke down after ~100 cycles while the TPU outer
    sheet stayed durable
references:
- doi: null
  arxiv: '2306.05902'
  title: Augmenting Off-the-Shelf Grippers with Tactile Sensing
  year: 2023
  resolved: true
- doi: null
  arxiv: '2212.05108'
  title: Visuotactile Affordances for Cloth Manipulation with Local Control
  year: 2022
  resolved: true
tags:
- grasp
- wipe
- conform
- capture
- clean
confidence: 0.8
status: promoted
restricted: false
notes: 'Overlap: shape/skin stack of an existing tip, so it competes with pad_plain
  and is a natural insert for pad_pocket. The nail/pinch route is also targeted by
  this batch''s seeds s185 (crossref, pinch grasp thin flat object fingernail) and
  s187 (fingernail inspired gripper), so the curator should merge if those land; what
  this card adds is FDM evidence (PETG and TPU 98A printed backing, Prusa MK3) plus
  the low-friction TPU wipe skin and the ~100-cycle skin-life number. Bio scale is
  general primate anatomy, not reported in these hits; print scale is the source''s
  own fingertip. No embedded instructions found in the fetched texts.'
provenance:
  query: cloth edge tactile
  seed: s184
  source: arxiv
  worker: s184
  batch: 1
---

# Nail-backed slanted peeling lip

Organism: Primates (nail-backed fingertip pinch), including Homo sapiens.

Structure. A primate finger ends in a soft pulp pad whose rim stops short of a rigid keratinous nail plate behind it, so the tip is a stiff-backed wedge with a thin compliant lip. Proesmans and wyffels rebuild the same layer order in a tactile finger: a 3D-printed backing plate carrying the electronics, a cast translucent silicone skin, and a taut low-friction TPU outer sheet over a slanted tip.

Function. The nail gives a hard reaction surface so a primate can press a thin flexible sheet and peel it up instead of pushing it away. In the printed finger the thin slanted tip lets the jaw slide underneath laid-down cloth so a single layer can be grasped and traced.

Mechanism. Stiffness contrast between the hard backing and the soft lip concentrates the closing force at the thin leading edge, so the wedge slips under the sheet rather than deflecting it. Behind the wedge the compliant skin conforms and the outer TPU sheet keeps friction low enough that cloth slides over the pad while the grasped edge stays in place. The opposed emitter/receiver gap in the same pad then reports whether anything thin is between the jaws, so the wedge is simultaneously a peeling tool and an edge detector.

Scale: organism 12 to 22 mm; proposed brick 40 to 60 mm.

FDM evidence:
- Tactile fingertip backing plate that carries the slanted tip, PETG filament on a Prusa MK3 i3, Proesmans & wyffels 2023
- Compliant version of the same fingertip backing, Flexfill TPU 98A filament with a flexible PCB, Proesmans & wyffels 2023

Other print evidence (not FDM):
- Translucent silicone skin cast over the printed backing plus PCB stack (Silicone Addition Colorless 5, 24 h room-temperature cure), Proesmans & wyffels 2023
- Bemis 3914 TPU outer sheet heat-formed over the cured fingertip with a hot-air gun, carrying a laser-printed black hole collimator pattern on its inside face, Proesmans & wyffels 2023

References:
- Augmenting Off-the-Shelf Grippers with Tactile Sensing (2023), arXiv:2306.05902
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108

Notes. Overlap: shape/skin stack of an existing tip, so it competes with pad_plain and is a natural insert for pad_pocket. The nail/pinch route is also targeted by this batch's seeds s185 (crossref, pinch grasp thin flat object fingernail) and s187 (fingernail inspired gripper), so the curator should merge if those land; what this card adds is FDM evidence (PETG and TPU 98A printed backing, Prusa MK3) plus the low-friction TPU wipe skin and the ~100-cycle skin-life number. Bio scale is general primate anatomy, not reported in these hits; print scale is the source's own fingertip. No embedded instructions found in the fetched texts.
