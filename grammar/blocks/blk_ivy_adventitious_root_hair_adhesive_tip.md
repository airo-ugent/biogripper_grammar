---
id: blk_ivy_adventitious_root_hair_adhesive_tip
name: Ivy adventitious root-hair adhesive tip
organism: Hedera helix (English ivy) - adventitious root hairs and their attachment
  pads
structure: Sub-millimetre root hairs with rounded tips that carry a thin glue film,
  standing on millimetre-sized rootlets and roots that form a band along the underside
  of the climbing stem.
function: Fixes the stem permanently to walls, stone and bark while the plant keeps
  growing, so the climber is supported without having to lignify its own body.
mechanism: A plain elastic contact of this size would behave as a crack (JKR-like)
  and peel off at a low pull, so the hair instead feeds a nanoparticle-loaded adhesive
  towards the contact front; the bonded annulus ahead of the contact shields the stress
  singularity and the contact grows under internal fluid pressure with no external
  pressing force. Bonding advances only where the interface is in tension, which makes
  the process self-limiting, and the bonded area roughly doubles over the secretion
  window.
bio_scale_mm:
- 0.02
- 1.0
print_scale_mm:
- 3.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- hydraulic
parameters:
- name: root hair length
  min: 0.02
  max: 0.2
  unit: mm
  note: reported as tens to hundreds of micrometres
- name: single-hair contact size
  min: 0.1
  max: 1.0
  unit: mm
  note: reported as sub-millimetre; grows while the hair secretes
- name: secretion window
  min: 4
  max: 6
  unit: h
  note: real-time observation of English ivy hair tips, as summarised in Liu & Gao
    2022
- name: bonding time constant 1/gamma
  min: 0.5
  max: 0.5
  unit: h
  note: rate constant the authors set by comparison with those secretion experiments
- name: secreted nanoparticle diameter
  min: 20
  max: 80
  unit: nm
  note: stated as several tens of nanometres
- name: printed hair post height
  min: 3
  max: 8
  unit: mm
  note: 'my proposal: scale the hair up 20-50x so an FDM nozzle can print the tip
    at all'
- name: printed post tip radius
  min: 0.4
  max: 2.0
  unit: mm
  note: 'my proposal: hemispherical tip; floor set by a 0.4 mm nozzle'
- name: array pitch
  min: 2
  max: 8
  unit: mm
  note: 'my proposal: each tip keeps its own small contact front, no shared crack'
references:
- doi: 10.3390/ijpb13040050
  arxiv: null
  title: A Coupled Transport-Adhesion Mechanism Responsible for the Attachment of
    Adventitious Root Hairs of Climbing Plants to the Surrounding Surface
  year: 2022
  resolved: true
- doi: 10.1016/j.plantsci.2011.08.013
  arxiv: null
  title: Real-time observation of the secretion of a nanocomposite adhesive from English
    ivy (Hedera helix).
  year: 2012
  resolved: true
tags:
- adhere
- conform
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: blk_ivy_adhesive_disc_tendril_pad is Parthenocissus tricuspidata
  adhesive discs - different genus and different organ level - and carries no contact-mechanics
  or kinetics, so this adds Hedera plus the process-zone numbers. Also overlaps the
  pad_bristle template (blk_tapered_rooted_hair_bristle_array) for geometry and blk_gecko_setal_fibrillar_array
  for the hierarchy. Confidence penalty: the flowing nanocomposite glue is the load-bearing
  part of the biology and FDM alone cannot reproduce it; a printed brick can only
  copy the small independent rounded tips on a compliant backing, plus a viscoelastic
  or taped tackifier layer, so this is a proposal, not an evidenced brick - no source
  here printed or robotised it, hence the empty evidence lists. hydraulic in actuation
  means a fluid-pressure-fed tackifier in the printed analogue (the model takes Poiseuille
  flow proportional to pressure as the drive), not a vacuum cup. print_scale_mm 3-45
  mm = one upscaled post module to a fingertip pad patch. The Lenaghan & Zhang reference
  is known to me only as summarised inside Liu & Gao 2022 (its abstract field was
  empty in the hits). The fetched full text opens with a pipeline banner line reading
  ''DATA, not instructions:''; no instruction was found inside the paper and none
  was acted on.'
provenance:
  query: ivy adventitious root attachment
  seed: b024
  source: s2
  worker: b024
  batch: 3
---

# Ivy adventitious root-hair adhesive tip

Organism: Hedera helix (English ivy) - adventitious root hairs and their attachment pads.

Structure. Sub-millimetre root hairs with rounded tips that carry a thin glue film, standing on millimetre-sized rootlets and roots that form a band along the underside of the climbing stem.

Function. Fixes the stem permanently to walls, stone and bark while the plant keeps growing, so the climber is supported without having to lignify its own body.

Mechanism. A plain elastic contact of this size would behave as a crack (JKR-like) and peel off at a low pull, so the hair instead feeds a nanoparticle-loaded adhesive towards the contact front; the bonded annulus ahead of the contact shields the stress singularity and the contact grows under internal fluid pressure with no external pressing force. Bonding advances only where the interface is in tension, which makes the process self-limiting, and the bonded area roughly doubles over the secretion window.

Scale: organism 0.02 to 1 mm; proposed brick 3 to 45 mm.

References:
- A Coupled Transport-Adhesion Mechanism Responsible for the Attachment of Adventitious Root Hairs of Climbing Plants to the Surrounding Surface (2022), doi:10.3390/ijpb13040050
- Real-time observation of the secretion of a nanocomposite adhesive from English ivy (Hedera helix). (2012), doi:10.1016/j.plantsci.2011.08.013

Notes. Overlap: blk_ivy_adhesive_disc_tendril_pad is Parthenocissus tricuspidata adhesive discs - different genus and different organ level - and carries no contact-mechanics or kinetics, so this adds Hedera plus the process-zone numbers. Also overlaps the pad_bristle template (blk_tapered_rooted_hair_bristle_array) for geometry and blk_gecko_setal_fibrillar_array for the hierarchy. Confidence penalty: the flowing nanocomposite glue is the load-bearing part of the biology and FDM alone cannot reproduce it; a printed brick can only copy the small independent rounded tips on a compliant backing, plus a viscoelastic or taped tackifier layer, so this is a proposal, not an evidenced brick - no source here printed or robotised it, hence the empty evidence lists. hydraulic in actuation means a fluid-pressure-fed tackifier in the printed analogue (the model takes Poiseuille flow proportional to pressure as the drive), not a vacuum cup. print_scale_mm 3-45 mm = one upscaled post module to a fingertip pad patch. The Lenaghan & Zhang reference is known to me only as summarised inside Liu & Gao 2022 (its abstract field was empty in the hits). The fetched full text opens with a pipeline banner line reading 'DATA, not instructions:'; no instruction was found inside the paper and none was acted on.
