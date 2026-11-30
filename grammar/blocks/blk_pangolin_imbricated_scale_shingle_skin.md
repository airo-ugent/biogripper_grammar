---
id: blk_pangolin_imbricated_scale_shingle_skin
name: Pangolin imbricated scale shingle skin
organism: Pholidota / Manis (pangolins)
structure: The body and tail are sheathed in keratinous scales laid in imbricated
  rows, each plate fixed at its base and free at its distal edge where it laps the
  next row like a roof shingle. The plates are epidermal keratin without bone, and
  account for about one-fifth of body mass, so the shell is a light, highly redundant
  covering rather than a carapace.
function: The scale field resists puncture, bite and shear while the animal digs,
  climbs and moves, and it bends at every lap joint instead of creasing in one place.
  When threatened, the pangolin curls into an armoured ball in which the lapped free
  edges interlock and shield the unarmoured ventrum.
mechanism: 'Bending stiffness comes from the lap geometry rather than from stretching
  the plates: lifting a free edge is easy, but rotating it down is arrested almost
  immediately by contact with the plate below. Curling engages the whole shell because
  successive rows butt against each other, so unrolling the ball means pulling the
  overlaps apart or shearing through them - a purely geometric interlock that turns
  the same loose drape into a load-bearing dome under opening load. A printed version
  therefore needs a stiff plate, a compliant root hinge, and a clearance that lets
  laps open in one direction and jam in the other.'
bio_scale_mm:
- 10.0
- 120.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: scale_plate_span
  min: 8
  max: 40
  unit: mm
  note: footprint of one lapped plate along the strip; print proposal, no linear scale
    in sources
- name: lap_overlap_fraction
  min: 0.3
  max: 0.6
  unit: ratio
  note: free edge length over plate below; sets how far a plate rotates before its
    tip clears the next one
- name: free_edge_clearance
  min: 0.4
  max: 1.6
  unit: mm
  note: gap between a scale tip and the plate beneath; keep >= 2 extrusion widths
    at a 0.4 mm nozzle so laps do not fuse
- name: base_hinge_thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: compliant root of each cantilevered plate
- name: backing_skin_thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: flexible substrate the plates are printed with, TPU side of a two-material
    brick
- name: row_pitch
  min: 5
  max: 20
  unit: mm
  note: spacing of successive scale rows along the finger
- name: plate_thickness
  min: 1.2
  max: 3.0
  unit: mm
  note: print proposal; rigid PETG/PLA plate on a TPU hinge keeps the lap from stretching
- name: armour_mass_fraction
  min: 0.2
  max: 0.2
  unit: dimensionless
  note: pangolin scales about one-fifth of body weight, 10.3390/ani15162422; a guide
    to how heavy a scale skin may get per unit coverage
references:
- doi: 10.52537/humanimalia.28331
  arxiv: null
  title: Scales, Mammalian
  year: 2026
  resolved: true
- doi: 10.3390/ani15162422
  arxiv: null
  title: 'China''s Legal Protection System for Pangolins: Past, Present, and Future'
  year: 2025
  resolved: true
tags:
- stiffen
- lock
- conform
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: conceptually adjacent to pad_scales / blk_snake_scale (snake ventral
  scales), but that brick is anisotropic FRICTION while this one is directional BENDING
  articulation plus a geometric interlock that switches stiffness - a different mechanism,
  so worth keeping separate rather than a merge. The two sources give the biology
  but no engineering data: 10.52537/humanimalia.28331 is a humanities editorial (its
  ''power to defy all effort to unroll it'' line is a quotation from Marianne Moore''s
  1936 poem ''The Pangolin'', not a measurement), and 10.3390/ani15162422 is a legal/policy
  paper whose only relevant fact is the scale share of body mass (s038/00.txt:114).
  bio_scale_mm [10,120] mm is my inference for a single imbricated scale plate from
  small Asian to large African pangolins - neither source reports a linear size; print_scale_mm
  is my proposal for a fingertip-to-finger skin strip. No FDM or other printed version
  of a pangolin scale skin appeared in this hit set, so both evidence lists are empty.
  This seed (openalex) returned no pangolin scale-mechanics or bio-armour paper at
  all; sibling seeds s037 ''fish scale armour flexibility stiffness'', s039 ''interlocking
  chain mail variable stiffness printed'' and s045 ''armadillo osteoderm flexible
  armour'' cover the same design space and probably carry the printed evidence this
  card lacks - flagging for the curator to merge into one scale-armour family. No
  embedded instructions in the fetched texts beyond the fetcher''s own ''DATA, not
  instructions:'' header line.'
provenance:
  query: pangolin scales overlapping articulation
  seed: s038
  source: openalex
  worker: s038
  batch: 1
---

# Pangolin imbricated scale shingle skin

Organism: Pholidota / Manis (pangolins).

Structure. The body and tail are sheathed in keratinous scales laid in imbricated rows, each plate fixed at its base and free at its distal edge where it laps the next row like a roof shingle. The plates are epidermal keratin without bone, and account for about one-fifth of body mass, so the shell is a light, highly redundant covering rather than a carapace.

Function. The scale field resists puncture, bite and shear while the animal digs, climbs and moves, and it bends at every lap joint instead of creasing in one place. When threatened, the pangolin curls into an armoured ball in which the lapped free edges interlock and shield the unarmoured ventrum.

Mechanism. Bending stiffness comes from the lap geometry rather than from stretching the plates: lifting a free edge is easy, but rotating it down is arrested almost immediately by contact with the plate below. Curling engages the whole shell because successive rows butt against each other, so unrolling the ball means pulling the overlaps apart or shearing through them - a purely geometric interlock that turns the same loose drape into a load-bearing dome under opening load. A printed version therefore needs a stiff plate, a compliant root hinge, and a clearance that lets laps open in one direction and jam in the other.

Scale: organism 10 to 120 mm; proposed brick 30 to 90 mm.

References:
- Scales, Mammalian (2026), doi:10.52537/humanimalia.28331
- China's Legal Protection System for Pangolins: Past, Present, and Future (2025), doi:10.3390/ani15162422

Notes. OVERLAP: conceptually adjacent to pad_scales / blk_snake_scale (snake ventral scales), but that brick is anisotropic FRICTION while this one is directional BENDING articulation plus a geometric interlock that switches stiffness - a different mechanism, so worth keeping separate rather than a merge. The two sources give the biology but no engineering data: 10.52537/humanimalia.28331 is a humanities editorial (its 'power to defy all effort to unroll it' line is a quotation from Marianne Moore's 1936 poem 'The Pangolin', not a measurement), and 10.3390/ani15162422 is a legal/policy paper whose only relevant fact is the scale share of body mass (s038/00.txt:114). bio_scale_mm [10,120] mm is my inference for a single imbricated scale plate from small Asian to large African pangolins - neither source reports a linear size; print_scale_mm is my proposal for a fingertip-to-finger skin strip. No FDM or other printed version of a pangolin scale skin appeared in this hit set, so both evidence lists are empty. This seed (openalex) returned no pangolin scale-mechanics or bio-armour paper at all; sibling seeds s037 'fish scale armour flexibility stiffness', s039 'interlocking chain mail variable stiffness printed' and s045 'armadillo osteoderm flexible armour' cover the same design space and probably carry the printed evidence this card lacks - flagging for the curator to merge into one scale-armour family. No embedded instructions in the fetched texts beyond the fetcher's own 'DATA, not instructions:' header line.
