---
id: blk_ivy_adhesive_disc_tendril_pad
name: Ivy adhesive disc tendril pad
organism: Parthenocissus tricuspidata (Japanese creeper, Boston ivy)
structure: A single flat disc at the tip of a climbing tendril, measured at about
  1.22 mm2 of attached area and about 0.5 mg of mass, borne on a short stalk after
  the tendril behind it has coiled; branched tendrils carry several such pads.
function: It glues the tendril tip to walls, bark and other flat or rough supports
  so the coiled spring behind it can hang the whole shoot from one point. A single
  mature disc carries the combined weight of stem, leaf, branchlet and tendril at
  about 260 times its own weight during growth, and survives a maximum pull about
  2.8 million times its own weight.
mechanism: Adhesion comes from a very large, thin, conformable contact area per unit
  mass plus cellular adhesive secretion and fine edge microstructures reported at
  single-disc level. Pull-off tests on a relative show the pad-substrate interface
  never failed while the tendril axis did, so the plant deliberately oversizes the
  pads to cope with unpredictable substrates; senescent tendrils still carried 24%,
  64% and 100% of the fresh force on epoxy, plywood and beech bark respectively, i.e.
  grip quality is strongly substrate-dependent.
bio_scale_mm:
- 1.0
- 1.5
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: disc_contact_area
  min: 1.22
  max: 30
  unit: mm2
  note: Measured mean for a single mature disc (Deng 2008); upper bound is the printable
    scale.
- name: disc_diameter
  min: 1.0
  max: 6.0
  unit: mm
  note: Derived by me from the measured 1.22 mm2 contact area (about 1.25 mm); printed
    discs taken 1-6 mm so the feature survives normal FDM detail.
- name: disc_thickness
  min: 0.4
  max: 1.5
  unit: mm
  note: Not reported; proposed compliant-skin thickness for a TPU pad.
- name: pull_off_force
  min: 0.5
  max: 14
  unit: N
  note: About 13.7 N measured for a single ivy disc (Deng 2008); force at failure
    up to 2 N for the whole Passiflora attachment system (Klimm 2021).
- name: load_to_own_weight
  min: 260
  max: 2800000
  unit: ratio
  note: Growth-load and maximum-pull factors reported by Deng 2008; a specificity-of-grip
    figure, not a print parameter.
- name: pads_per_tendril
  min: 2
  max: 20
  unit: count
  note: Branched tendrils carry multiple pads (Klimm 2021); the ivy count is not stated
    in the abstract.
- name: pad_to_axis_oversizing
  min: null
  max: null
  unit: ratio
  note: Klimm 2021 show the axis, never the pad interface, is the weak point, i.e.
    pads are slightly oversized; no ratio given.
- name: residual_grip_by_substrate
  min: 24
  max: 100
  unit: '%'
  note: Share of fresh grip retained by dried tendrils on epoxy / plywood / beech
    bark (Klimm 2021) - a warning that pad performance is substrate-bound.
references:
- doi: 10.1038/npre.2008.1513.2
  arxiv: null
  title: Tendril, adhesive disc and super adhesive effect of climbing plant
  year: 2008
  resolved: true
- doi: 10.1038/npre.2008.1513.1
  arxiv: null
  title: Tendril, adhesive disc and super adhesive effect of climbing plant
  year: 2008
  resolved: true
- doi: 10.1093/jxb/erab456
  arxiv: null
  title: Biomechanics of tendrils and adhesive pads of the climbing passion flower
    Passiflora discophora
  year: 2021
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'Low confidence and flagged honestly: the disc''s real grip is a secreted adhesive
  plus sub-cellular edge structures, so an FDM pad reproduces only the shape, the
  area-to-mass discipline and the oversizing logic, not the 13.7 N. The two Deng references
  are the same work posted twice as separate Nature Precedings DOIs (identical abstracts),
  so it is non-peer-reviewed preprint evidence and single-source for the disc numbers;
  I did not read either full text. print_scale_mm: 10-30 mm pad cluster footprint
  on a fingertip, because a 1.25 mm disc printed in one layer carries almost nothing,
  whereas an array of 1.5-6 mm discs on a soft skin is printable and is the useful
  abstraction. Overlap: pad_plain and pad_bristle tips (pad_bristle still has no source
  card) and the adhesion-without-vacuum class seeds s055 (tree-frog toe pads), s059
  (insect arolium), s127 (mushroom microstructures) - the curator should merge or
  cross-reference rather than promote a duplicate pad family. Mechanism class of this
  seed is grasp and wrap, so this card is really the tendril''s tip organ; filed here
  because it arrived in this seed and because it is what makes a wrap anchor hold.'
provenance:
  query: plant tendril coiling mechanics
  seed: s008
  source: openalex
  worker: s008
  batch: 1
---

# Ivy adhesive disc tendril pad

Organism: Parthenocissus tricuspidata (Japanese creeper, Boston ivy).

Structure. A single flat disc at the tip of a climbing tendril, measured at about 1.22 mm2 of attached area and about 0.5 mg of mass, borne on a short stalk after the tendril behind it has coiled; branched tendrils carry several such pads.

Function. It glues the tendril tip to walls, bark and other flat or rough supports so the coiled spring behind it can hang the whole shoot from one point. A single mature disc carries the combined weight of stem, leaf, branchlet and tendril at about 260 times its own weight during growth, and survives a maximum pull about 2.8 million times its own weight.

Mechanism. Adhesion comes from a very large, thin, conformable contact area per unit mass plus cellular adhesive secretion and fine edge microstructures reported at single-disc level. Pull-off tests on a relative show the pad-substrate interface never failed while the tendril axis did, so the plant deliberately oversizes the pads to cope with unpredictable substrates; senescent tendrils still carried 24%, 64% and 100% of the fresh force on epoxy, plywood and beech bark respectively, i.e. grip quality is strongly substrate-dependent.

Scale: organism 1 to 1.5 mm; proposed brick 10 to 30 mm.

References:
- Tendril, adhesive disc and super adhesive effect of climbing plant (2008), doi:10.1038/npre.2008.1513.2
- Tendril, adhesive disc and super adhesive effect of climbing plant (2008), doi:10.1038/npre.2008.1513.1
- Biomechanics of tendrils and adhesive pads of the climbing passion flower Passiflora discophora (2021), doi:10.1093/jxb/erab456

Notes. Low confidence and flagged honestly: the disc's real grip is a secreted adhesive plus sub-cellular edge structures, so an FDM pad reproduces only the shape, the area-to-mass discipline and the oversizing logic, not the 13.7 N. The two Deng references are the same work posted twice as separate Nature Precedings DOIs (identical abstracts), so it is non-peer-reviewed preprint evidence and single-source for the disc numbers; I did not read either full text. print_scale_mm: 10-30 mm pad cluster footprint on a fingertip, because a 1.25 mm disc printed in one layer carries almost nothing, whereas an array of 1.5-6 mm discs on a soft skin is printable and is the useful abstraction. Overlap: pad_plain and pad_bristle tips (pad_bristle still has no source card) and the adhesion-without-vacuum class seeds s055 (tree-frog toe pads), s059 (insect arolium), s127 (mushroom microstructures) - the curator should merge or cross-reference rather than promote a duplicate pad family. Mechanism class of this seed is grasp and wrap, so this card is really the tendril's tip organ; filed here because it arrived in this seed and because it is what makes a wrap anchor hold.
