---
id: blk_chiton_radula_conveyor_belt_tooth_rows
name: Chiton radula conveyor-belt tooth rows
organism: Acanthopleura hirtosa (Australian chiton, Polyplacophora)
structure: A tongue-like ribbon mounted at a ventrally facing mouth that carries transverse
  rows of curved teeth, 87 rows deep in one radula. Each row is a comb of individual
  curved cusps, and a whole tooth occupies only a few tens of micrometres against
  the 20 and 40 um scale bars used for the tooth images.
function: It rasps algal film off rock, which is why the animal makes the hardest
  known biomineralised material in these teeth. Worn teeth are lost at the working
  edge while rows behind them keep maturing, so the rasp renews itself without regrowing
  an organ.
mechanism: Every row progresses through discrete stages from unmineralised to fully
  mineralised, so one organ holds the whole development series at once in the order
  the stages get used; the source describes this as conveyor-belt-like. The hard mature
  rows at the front do the cutting while the still-soft rows behind them act as backing,
  giving one part that is stiff where it works and compliant where it is anchored.
  Because the teeth are curved and the rows transverse, the ribbon behaves as a raked
  comb that lifts material off the groove as it advances.
bio_scale_mm:
- 0.1
- 1.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: tooth rows per ribbon
  min: 3
  max: 87
  unit: rows
  note: 87 rows in one A. hirtosa radula (source); a printed cartridge only needs
    enough rows for one job
- name: row pitch along ribbon
  min: 2
  max: 6
  unit: mm
  note: no source value; proposed so each row prints as 2-3 perimeters
- name: teeth abreast per row
  min: 3
  max: 20
  unit: count
  note: source says rows of curved teeth but does not count them
- name: printed tooth height
  min: 1.5
  max: 5
  unit: mm
  note: biological tooth is of order 0.1 mm; printed about 30x so the hook is resolvable
- name: tooth rake angle
  min: 30
  max: 90
  unit: deg
  note: source only says the teeth are curved; angle is my proposal
- name: soft backing zone length
  min: 5
  max: 20
  unit: mm
  note: unmineralised proportion behind the working edge; print as thinner walls or
    lower infill
- name: ribbon working width
  min: 10
  max: 40
  unit: mm
  note: sized to sit on an existing fingertip pad
- name: wall thickness
  min: 1.2
  max: 3.0
  unit: mm
  note: 0.4 mm nozzle, 3-4 perimeters
references:
- doi: null
  arxiv: '1902.09637'
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
tags:
- scrape
- brush
- clean
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: a second candidate source for pad_bristle (insect grooming setae
  and combs, family tip, currently a template with no source card) - this is a comb
  array too, but on a renewing ribbon rather than fixed setae. Conceptual overlap
  with pad_scales (snake ventral scales) in that backward-raked curved teeth give
  direction-dependent friction; the raking/return-stroke reading is my inference from
  ''curved teeth'', not measured. SIBLING SEEDS: s067, s068 and s074 cover radula/limpet/snail
  rasping from other sources and should carry the real morphometry. SCALES: bio_scale_mm
  is not stated by the source - it reports only figure scale bars (2, 10, 20, 40 um)
  and 87 rows, so the row width is read off the images; ribbon length is never given.
  print_scale_mm is my proposal (no printed version exists anywhere in the seed),
  chosen as a tongue-shaped tip insert that bolts onto the current pad family with
  rows at 2-6 mm pitch. ACTUATION: the sources say nothing about robotics; passive
  drag by the wiping stroke plus host_jaw pressing are the primary routes, and one
  servo is only needed if the ribbon is indexed to a fresh row. PRINTABILITY ARGUMENT
  (criterion 1): a comb of 1.5-5 mm hooked teeth at 2-6 mm pitch prints in TPU 95A
  or PETG with 3-4 perimeters and no supports on the rake face; the advance track
  is a plain prismatic slide or a peel-off insert on dovetails. DOUBT: the source
  never tests wear or force, so ''renews itself'' is described, not demonstrated.'
provenance:
  query: radula
  seed: s069
  source: arxiv
  worker: s069
  batch: 1
---

# Chiton radula conveyor-belt tooth rows

Organism: Acanthopleura hirtosa (Australian chiton, Polyplacophora).

Structure. A tongue-like ribbon mounted at a ventrally facing mouth that carries transverse rows of curved teeth, 87 rows deep in one radula. Each row is a comb of individual curved cusps, and a whole tooth occupies only a few tens of micrometres against the 20 and 40 um scale bars used for the tooth images.

Function. It rasps algal film off rock, which is why the animal makes the hardest known biomineralised material in these teeth. Worn teeth are lost at the working edge while rows behind them keep maturing, so the rasp renews itself without regrowing an organ.

Mechanism. Every row progresses through discrete stages from unmineralised to fully mineralised, so one organ holds the whole development series at once in the order the stages get used; the source describes this as conveyor-belt-like. The hard mature rows at the front do the cutting while the still-soft rows behind them act as backing, giving one part that is stiff where it works and compliant where it is anchored. Because the teeth are curved and the rows transverse, the ribbon behaves as a raked comb that lifts material off the groove as it advances.

Scale: organism 0.1 to 1 mm; proposed brick 20 to 60 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), arXiv:1902.09637

Notes. OVERLAP: a second candidate source for pad_bristle (insect grooming setae and combs, family tip, currently a template with no source card) - this is a comb array too, but on a renewing ribbon rather than fixed setae. Conceptual overlap with pad_scales (snake ventral scales) in that backward-raked curved teeth give direction-dependent friction; the raking/return-stroke reading is my inference from 'curved teeth', not measured. SIBLING SEEDS: s067, s068 and s074 cover radula/limpet/snail rasping from other sources and should carry the real morphometry. SCALES: bio_scale_mm is not stated by the source - it reports only figure scale bars (2, 10, 20, 40 um) and 87 rows, so the row width is read off the images; ribbon length is never given. print_scale_mm is my proposal (no printed version exists anywhere in the seed), chosen as a tongue-shaped tip insert that bolts onto the current pad family with rows at 2-6 mm pitch. ACTUATION: the sources say nothing about robotics; passive drag by the wiping stroke plus host_jaw pressing are the primary routes, and one servo is only needed if the ribbon is indexed to a fresh row. PRINTABILITY ARGUMENT (criterion 1): a comb of 1.5-5 mm hooked teeth at 2-6 mm pitch prints in TPU 95A or PETG with 3-4 perimeters and no supports on the rake face; the advance track is a plain prismatic slide or a peel-off insert on dovetails. DOUBT: the source never tests wear or force, so 'renews itself' is described, not demonstrated.
