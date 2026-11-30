---
id: blk_shed_and_renew_sucker_lining
name: Shed and renew sucker lining
organism: Octopus vulgaris (common octopus), chitinous sucker lining over the infundibulum
structure: The exposed infundibulum face is covered by a chitinous cuticle bearing
  radial grooves and ridges, the ridges built up from micrometre elementary units
  called denticles that carry an open pore system. This outer layer of the infundibulum
  is periodically shed as a sheet and continuously renewed.
function: It gives the sucker a tough, patterned, wettable and chemotactile contact
  surface that the animal can discard and regrow when it is worn or fouled, keeping
  the sealing face clean without losing the arm.
mechanism: 'A thin patterned sheet lies over a soft muscular body and is released
  at a shedding plane in the outer infundibulum, so renewal costs the animal only
  the surface layer while the groove-ridge topography and the pore system that exposes
  chemoreceptors to the substrate are rebuilt. Functionally it is a sacrificial interface:
  the load-bearing compliance lives in the body beneath, and the wear, fouling and
  sensing all happen in the replaceable skin.'
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lining diameter
  min: 2
  max: 40
  unit: mm
  note: infundibulum face of distal to proximal suckers (Tramacere 2014)
- name: denticle elementary unit
  min: 0.001
  max: 0.01
  unit: mm
  note: source says ridges are mammelliforme structures of micrometre denticles (Tramacere
    2013); the span is my reading of 'micrometer'
- name: printable ridge and groove pitch
  min: 0.2
  max: 1.0
  unit: mm
  note: proposed stand-in for the surface pattern
- name: replaceable skin thickness
  min: 0.6
  max: 2.0
  unit: mm
  note: 'proposed: printed sheet that peels or clips off the pad'
- name: denticle pore diameter
  min: null
  max: null
  unit: mm
  note: pore system described in cryo-SEM (Minnocci 2015), not measured
- name: shedding interval
  min: null
  max: null
  unit: days
  note: '''periodically shed and continuously renewed'', no number given'
references:
- doi: 10.1002/jemt.22596
  arxiv: null
  title: Cryo-scanning electron microscopy investigation of the Octopus Vulgaris arm
    structures for the design of an octopus-like arm artefact
  year: 2015
  resolved: true
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
tags:
- clean
- conform
- adhere
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap with blk_replaceable_nail_lip_for_thin_card_scoop and the pad_plain
  family''s blk_printed_foam_tpu_pad_with_taped_friction and blk_infill_graded_tpu_friction_face,
  which already cover interchangeable contact faces; the value of this card is the
  mollusc precedent for a whole-face sacrificial skin renewed by shedding rather than
  by unclipping a tool, and the patterned ridge-and-groove face that comes with it.
  Brick form: a thin printed TPU contact sheet with the radial groove-and-ridge pattern,
  clipped or bonded over a pad, discarded when contaminated during cleaning duty.
  This is the weakest mechanism-transfer card in the set: the biological process is
  cell turnover and the printed version only borrows the replaceability, so the confidence
  is for the skin, not the shedding. No print evidence at all for this one.'
provenance:
  query: octopus sucker infundibulum structure
  seed: b033
  source: openalex
  worker: b033
  batch: 3
---

# Shed and renew sucker lining

Organism: Octopus vulgaris (common octopus), chitinous sucker lining over the infundibulum.

Structure. The exposed infundibulum face is covered by a chitinous cuticle bearing radial grooves and ridges, the ridges built up from micrometre elementary units called denticles that carry an open pore system. This outer layer of the infundibulum is periodically shed as a sheet and continuously renewed.

Function. It gives the sucker a tough, patterned, wettable and chemotactile contact surface that the animal can discard and regrow when it is worn or fouled, keeping the sealing face clean without losing the arm.

Mechanism. A thin patterned sheet lies over a soft muscular body and is released at a shedding plane in the outer infundibulum, so renewal costs the animal only the surface layer while the groove-ridge topography and the pore system that exposes chemoreceptors to the substrate are rebuilt. Functionally it is a sacrificial interface: the load-bearing compliance lives in the body beneath, and the wear, fouling and sensing all happen in the replaceable skin.

Scale: organism 2 to 40 mm; proposed brick 20 to 45 mm.

References:
- Cryo-scanning electron microscopy investigation of the Octopus Vulgaris arm structures for the design of an octopus-like arm artefact (2015), doi:10.1002/jemt.22596
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074

Notes. Overlap with blk_replaceable_nail_lip_for_thin_card_scoop and the pad_plain family's blk_printed_foam_tpu_pad_with_taped_friction and blk_infill_graded_tpu_friction_face, which already cover interchangeable contact faces; the value of this card is the mollusc precedent for a whole-face sacrificial skin renewed by shedding rather than by unclipping a tool, and the patterned ridge-and-groove face that comes with it. Brick form: a thin printed TPU contact sheet with the radial groove-and-ridge pattern, clipped or bonded over a pad, discarded when contaminated during cleaning duty. This is the weakest mechanism-transfer card in the set: the biological process is cell turnover and the printed version only borrows the replaceability, so the confidence is for the skin, not the shedding. No print evidence at all for this one.
