---
id: blk_hair_clip_prestressed_bistable_strip
name: Hair-clip prestressed bistable strip
organism: none (engineered in-plane prestressed bistable strip, after a hair clip)
structure: A thin strip bent and held in plane by its frame so it is prestressed,
  like a snap hair clip; built from PETG plastic, carbon-fibre-reinforced plastic
  or steel, driven by a servo.
function: 'Engineered: a stiff, fast bistable element that a servo flips between two
  curved states to drive undulatory swimming in a fish robot.'
mechanism: Prestress gives the strip two stable curvatures; a servo pushes it past
  the unstable middle and it snaps to the other side. The source derives the theory
  and gives the effect of dimensions, material and servo specification on the achievable
  flip frequency.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: strip_material
  min: null
  max: null
  unit: null
  note: PETG, CFRP or steel compared in the source
- name: strip_length_mm
  min: 40
  max: 120
  unit: mm
  note: my proposal
- name: strip_thickness_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: my proposal for a PETG strip
- name: prestress_curvature
  min: null
  max: null
  unit: 1/mm
  note: set by the frame; values not in the abstract
- name: flip_frequency_hz
  min: null
  max: null
  unit: Hz
  note: design target in the source
references:
- doi: 10.48550/arxiv.2311.03212
  arxiv: '2311.03212'
  title: Designing a Hair-Clip Inspired Bistable Mechanism for Soft Fish Robots
  year: 2023
  resolved: true
tags:
- lock
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Opus escalation card for seed s007 (worker output failed the schema twice:
  references written as flat doi/title/year keys), abstract only. The nearest hit
  to a PETG snap ribbon driven by a servo; the abstract says PETG plastic, not printed
  PETG, so no print evidence. A printed PETG strip in a printed frame is the coupon
  to make; the snap force is not in the abstract. Overlaps the Xiong 2023 ribbon-snap
  cards and tip_bistable. No embedded instructions found.'
provenance:
  query: PETG printed bistable mechanism
  seed: s007
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Hair-clip prestressed bistable strip

Organism: none (engineered in-plane prestressed bistable strip, after a hair clip).

Structure. A thin strip bent and held in plane by its frame so it is prestressed, like a snap hair clip; built from PETG plastic, carbon-fibre-reinforced plastic or steel, driven by a servo.

Function. Engineered: a stiff, fast bistable element that a servo flips between two curved states to drive undulatory swimming in a fish robot.

Mechanism. Prestress gives the strip two stable curvatures; a servo pushes it past the unstable middle and it snaps to the other side. The source derives the theory and gives the effect of dimensions, material and servo specification on the achievable flip frequency.

Scale: organism 50 to 150 mm; proposed brick 40 to 120 mm.

References:
- Designing a Hair-Clip Inspired Bistable Mechanism for Soft Fish Robots (2023), doi:10.48550/arxiv.2311.03212

Notes. Opus escalation card for seed s007 (worker output failed the schema twice: references written as flat doi/title/year keys), abstract only. The nearest hit to a PETG snap ribbon driven by a servo; the abstract says PETG plastic, not printed PETG, so no print evidence. A printed PETG strip in a printed frame is the coupon to make; the snap force is not in the abstract. Overlaps the Xiong 2023 ribbon-snap cards and tip_bistable. No embedded instructions found.
