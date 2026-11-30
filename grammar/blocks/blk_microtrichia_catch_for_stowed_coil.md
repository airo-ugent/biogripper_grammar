---
id: blk_microtrichia_catch_for_stowed_coil
name: Microtrichia catch for stowed coil
organism: Lepidoptera (butterflies and moths)
structure: The tightly coiled organ rests against the labium and is tucked between
  the labial palps, with the facing surfaces carrying small cuticular bristles (microtrichia).
function: It holds the coil stowed with no muscle effort, including in flight, and
  still lets the animal release and re-latch it on demand. A compact coil also lowers
  air resistance.
mechanism: The tension-driven coil ends with the bundle touching the labium, and a
  slight counter-movement, caused by the muscles loosening, seats it against the bristle
  field, which holds it by friction and geometric interference. The catch is deliberately
  weak, so the first extension movement breaks it, which means latching and release
  are set by the same shape change that coils and uncoils the organ.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: held coil turns
  min: 3
  max: 4
  unit: turns
  note: the state the catch retains, from the coiling sequence modelled in arXiv 1311.1555
- name: counter-movement to seat
  min: null
  max: null
  unit: deg
  note: described as slight; no angular value in the retrieved text
- name: bristle field density
  min: null
  max: null
  unit: per mm^2
  note: microtrichia density not numeric here; printed analogue is a rib or saw-tooth
    patch, density set by nozzle
- name: latch release force
  min: null
  max: null
  unit: N
  note: unmeasured in retrieved sources; tune so uncoiling alone releases it and gravity
    alone does not
references:
- doi: null
  arxiv: '1311.1555'
  title: Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by
    its conformation optimizing
  year: 2013
  resolved: true
- doi: 10.17798/bitlisfen.1521246
  arxiv: null
  title: 'Micromorphology of the Proboscis Sensilla of Maniola jurtina (Linnaeus,
    1758) (Nymphalidae: Satyrinae)'
  year: 2024
  resolved: true
tags:
- lock
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Brick proposal: a friction detent that keeps a retractable probe stowed inside
  a finger without continuous actuator effort, released by the same tendon stroke
  that deploys it. Overlap: ratchet (avian tendon lock) and intervertebral (boss-and-recess)
  are positive-form locks that need a discrete back-stroke; this is a weak bristle/rib
  friction catch releasable by continuing the deploy motion, which is the useful difference.
  Evidence is thin: one clause in a modelling paper''s coiling sequence plus the general
  statement in the SEM study that the proboscis rests tightly coiled between the labial
  palps, so latch force is unquantified and the two listed scale ranges are my estimates.
  Flagging that: a curator may prefer to fold this into the tension-coiled beam card.'
provenance:
  query: butterfly proboscis coiling uncoiling
  seed: s133
  source: s2
  worker: s133
  batch: 1
---

# Microtrichia catch for stowed coil

Organism: Lepidoptera (butterflies and moths).

Structure. The tightly coiled organ rests against the labium and is tucked between the labial palps, with the facing surfaces carrying small cuticular bristles (microtrichia).

Function. It holds the coil stowed with no muscle effort, including in flight, and still lets the animal release and re-latch it on demand. A compact coil also lowers air resistance.

Mechanism. The tension-driven coil ends with the bundle touching the labium, and a slight counter-movement, caused by the muscles loosening, seats it against the bristle field, which holds it by friction and geometric interference. The catch is deliberately weak, so the first extension movement breaks it, which means latching and release are set by the same shape change that coils and uncoils the organ.

Scale: organism 8 to 30 mm; proposed brick 10 to 40 mm.

References:
- Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by its conformation optimizing (2013), arXiv:1311.1555
- Micromorphology of the Proboscis Sensilla of Maniola jurtina (Linnaeus, 1758) (Nymphalidae: Satyrinae) (2024), doi:10.17798/bitlisfen.1521246

Notes. Brick proposal: a friction detent that keeps a retractable probe stowed inside a finger without continuous actuator effort, released by the same tendon stroke that deploys it. Overlap: ratchet (avian tendon lock) and intervertebral (boss-and-recess) are positive-form locks that need a discrete back-stroke; this is a weak bristle/rib friction catch releasable by continuing the deploy motion, which is the useful difference. Evidence is thin: one clause in a modelling paper's coiling sequence plus the general statement in the SEM study that the proboscis rests tightly coiled between the labial palps, so latch force is unquantified and the two listed scale ranges are my estimates. Flagging that: a curator may prefer to fold this into the tension-coiled beam card.
