---
id: blk_short_crossing_caudal_tendon_belts
name: Short-crossing caudal tendon belts
organism: Cebus apella, Alouatta, Lagothrix, Ateles (incl. Ateles geoffroyi stimulation
  study)
structure: Paired muscle belts running along the upper/lateral and lower sides of
  the tail, whose long tendons cross only a small number of vertebrae before inserting,
  plus small muscles that span directly between the transverse flanges of adjacent
  vertebrae, and a bulkier medial abductor in spider monkeys. Muscle mass stays comparatively
  uniform along the tail's length.
function: They curl the tip into a hook, deviate and rotate it sideways, and hold
  a loaded coil steady while the animal feeds or hangs. Segment-by-segment stimulation
  of the flange-spanning muscle was used to test what each segment acts on.
mechanism: Inserting each tendon a few joints away from its belly gives a chain of
  short, independently steerable bend clusters, so the tip can hook while mid-tail
  stays straight and still carries load. A flexor belt on the inner side closes the
  wrap and an antagonistic lateral/medial set abducts and rotates it; co-contracting
  the antagonists preloads every joint and raises bending stiffness without any lock.
  Spreading actuator mass evenly along the chain instead of stacking it at the base
  avoids a single high-torque section and keeps holding effort low along the whole
  wrap.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: joints_per_tendon
  min: 2
  max: 5
  unit: null
  note: '''long tendons cross a small number of vertebrae''; the source gives no count'
- name: tendon_count
  min: 2
  max: 5
  unit: null
  note: flexor, extensor caudae lateralis, intertransversarii, abductor caudae medialis
- name: anchor_pitch_mm
  min: 8
  max: 40
  unit: mm
  note: spacing of insertions along the chain; proposed
- name: route_angular_spacing_deg
  min: 60
  max: 120
  unit: deg
  note: belt positions around the chain axis; proposed for 3 or 4 routes
- name: tendon_diameter_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; Dyneema or fishing line
- name: sheath_channel_mm
  min: 1.2
  max: 3.2
  unit: mm
  note: proposed; printed channel, PTFE-lined at the tight end
- name: distal_proximal_actuator_ratio
  min: 0.7
  max: 1.2
  unit: null
  note: proxy for the 'more uniform muscle mass along the tail'; qualitative in source
- name: chain_length_mm
  min: 40
  max: 140
  unit: mm
  note: proposed finger-length chain for one tendon set
references:
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in new world monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Fills a registry gap: brick route (''intersegmental muscle bands'', tendon
  family) has no source card, and this is the same idea in a vertebrate tail, so the
  curator may want it as route''s citation rather than a new brick. Second reference
  for return_strip (antagonistic extensors) and a candidate for dxl_joint''s tendon
  side. Distinct from log_spiral (SpiRobs, helical tendons on a continuous body):
  here the design rule is the short tendon crossing span plus segmental antagonists,
  not a spiral. The abstracts report the stimulation method but not its outcome, so
  ''segment-by-segment control'' is a reading of the study design, not a measured
  result, and the names of the muscles are all that is quoted from the source. No
  printing evidence; mechanical argument is that a 3-4 route chain with printed eyelets
  at 8-40 mm pitch in PETG with TPU hinge webs is an ordinary tendon-driven finger
  and prints directly.'
provenance:
  query: chameleon tail prehensile coiling
  seed: s005
  source: crossref
  worker: s005
  batch: 1
---

# Short-crossing caudal tendon belts

Organism: Cebus apella, Alouatta, Lagothrix, Ateles (incl. Ateles geoffroyi stimulation study).

Structure. Paired muscle belts running along the upper/lateral and lower sides of the tail, whose long tendons cross only a small number of vertebrae before inserting, plus small muscles that span directly between the transverse flanges of adjacent vertebrae, and a bulkier medial abductor in spider monkeys. Muscle mass stays comparatively uniform along the tail's length.

Function. They curl the tip into a hook, deviate and rotate it sideways, and hold a loaded coil steady while the animal feeds or hangs. Segment-by-segment stimulation of the flange-spanning muscle was used to test what each segment acts on.

Mechanism. Inserting each tendon a few joints away from its belly gives a chain of short, independently steerable bend clusters, so the tip can hook while mid-tail stays straight and still carries load. A flexor belt on the inner side closes the wrap and an antagonistic lateral/medial set abducts and rotates it; co-contracting the antagonists preloads every joint and raises bending stiffness without any lock. Spreading actuator mass evenly along the chain instead of stacking it at the base avoids a single high-torque section and keeps holding effort low along the whole wrap.

Scale: organism 10 to 60 mm; proposed brick 40 to 140 mm.

References:
- Comparative and functional myology of the prehensile tail in new world monkeys (1995), doi:10.1002/jmor.1052240308

Notes. Fills a registry gap: brick route ('intersegmental muscle bands', tendon family) has no source card, and this is the same idea in a vertebrate tail, so the curator may want it as route's citation rather than a new brick. Second reference for return_strip (antagonistic extensors) and a candidate for dxl_joint's tendon side. Distinct from log_spiral (SpiRobs, helical tendons on a continuous body): here the design rule is the short tendon crossing span plus segmental antagonists, not a spiral. The abstracts report the stimulation method but not its outcome, so 'segment-by-segment control' is a reading of the study design, not a measured result, and the names of the muscles are all that is quoted from the source. No printing evidence; mechanical argument is that a 3-4 route chain with printed eyelets at 8-40 mm pitch in PETG with TPU hinge webs is an ordinary tendon-driven finger and prints directly.
