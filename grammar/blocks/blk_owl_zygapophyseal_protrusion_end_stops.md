---
id: blk_owl_zygapophyseal_protrusion_end_stops
name: Owl zygapophyseal protrusion end-stops
organism: Tyto furcata pratincola (American barn owl)
structure: Across the 14 cervical vertebrae the dorsal articular processes project
  by a measured protrusion distance, the centres of adjacent joints are spaced further
  apart in the middle of the neck than at its ends, and the vertebral canal is wide
  cranially and caudally but narrow in that same mid region where protrusion and joint
  spacing are largest.
function: The protruding paired processes act as hard tissue end-stops that cap how
  far each joint can flex, extend and axially rotate before the saddle surfaces lever
  apart, which is what lets an owl rotate its head far without dislocating the neck
  or kinking what runs through the canal.
mechanism: 'Excursion is cut off by cam contact between the protrusion of one vertebra
  and the receiving face of the next, so the stop angle is a function of protrusion
  height and of the standoff between the two joint centres: taller protrusion and
  larger spacing reduce free range per joint and add stability. Making the central
  bore smallest where the stops are largest keeps the conduit clear at the pose of
  maximum rotation. Printed as a pair of integral bumps on a hinge knuckle, it converts
  an over-travel problem into geometry with no extra part.'
bio_scale_mm:
- 6.0
- 20.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: protrusion height of the articular process
  min: 0.8
  max: 3.5
  unit: mm
  note: Krings 2014 quantifies zygapophyseal protrusion as an osteological variable,
    largest in the mid neck; absolute mm are in figures, so this is a printed proposal
    scaled to a 20 mm knuckle
- name: distance between adjacent joint centres
  min: 5
  max: 25
  unit: mm
  note: largest in the middle region and smaller at both ends (Krings 2014); bounds
    are printed proposals
- name: central conduit bore diameter
  min: 3
  max: 10
  unit: mm
  note: the canal is wide cranially and caudally, narrow in the middle (Krings 2014);
    in a brick this is the tendon or cable hole through the hinge
- name: bore to centrum width ratio
  min: 0.2
  max: 0.6
  unit: ratio
  note: 'zoning proposal: bore shrinks where the stops grow, mirroring the owl series'
- name: articular surface pitching angle
  min: -30
  max: 0
  unit: deg
  note: Krings 2014 reports pitching angles more negative in cranial and caudal regions
    than mid neck; magnitudes and sign convention are not given
- name: stop cam face angle
  min: 20
  max: 60
  unit: deg
  note: printed proposal; sets how abruptly over-travel is arrested
references:
- doi: 10.1371/journal.pone.0091653
  arxiv: null
  title: 'The Cervical Spine of the American Barn Owl (Tyto furcata pratincola): I.
    Anatomy of the Vertebrae and Regionalization in Their S-Shaped Arrangement'
  year: 2014
  resolved: true
tags:
- lock
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract-only card: no text_file was provided for this hit, so all content
  comes from the Krings 2014 abstract and no absolute dimensions are available (bio_scale_mm
  and every mm bound are my estimates, disclosed above). Overlaps existing brick ''intervertebral''
  (brittle-star half-round boss-and-recess lock) in function - a positive mechanical
  end-stop - but differs in that the stop is a dorsally projecting paired cam graded
  along the chain, and it co-locates a cable bore; that zoning is the new content.
  The wide-rotation claim for owls is the authors'' framing, not a measured angle
  from this seed. Print scale chosen as a hinge knuckle that stacks two or three joints
  inside a 35 mm wrist envelope; no source printed it.'
provenance:
  query: bird neck vertebrae stabilization head
  seed: s160
  source: openalex
  worker: s160
  batch: 1
---

# Owl zygapophyseal protrusion end-stops

Organism: Tyto furcata pratincola (American barn owl).

Structure. Across the 14 cervical vertebrae the dorsal articular processes project by a measured protrusion distance, the centres of adjacent joints are spaced further apart in the middle of the neck than at its ends, and the vertebral canal is wide cranially and caudally but narrow in that same mid region where protrusion and joint spacing are largest.

Function. The protruding paired processes act as hard tissue end-stops that cap how far each joint can flex, extend and axially rotate before the saddle surfaces lever apart, which is what lets an owl rotate its head far without dislocating the neck or kinking what runs through the canal.

Mechanism. Excursion is cut off by cam contact between the protrusion of one vertebra and the receiving face of the next, so the stop angle is a function of protrusion height and of the standoff between the two joint centres: taller protrusion and larger spacing reduce free range per joint and add stability. Making the central bore smallest where the stops are largest keeps the conduit clear at the pose of maximum rotation. Printed as a pair of integral bumps on a hinge knuckle, it converts an over-travel problem into geometry with no extra part.

Scale: organism 6 to 20 mm; proposed brick 15 to 35 mm.

References:
- The Cervical Spine of the American Barn Owl (Tyto furcata pratincola): I. Anatomy of the Vertebrae and Regionalization in Their S-Shaped Arrangement (2014), doi:10.1371/journal.pone.0091653

Notes. Abstract-only card: no text_file was provided for this hit, so all content comes from the Krings 2014 abstract and no absolute dimensions are available (bio_scale_mm and every mm bound are my estimates, disclosed above). Overlaps existing brick 'intervertebral' (brittle-star half-round boss-and-recess lock) in function - a positive mechanical end-stop - but differs in that the stop is a dorsally projecting paired cam graded along the chain, and it co-locates a cable bore; that zoning is the new content. The wide-rotation claim for owls is the authors' framing, not a measured angle from this seed. Print scale chosen as a hinge knuckle that stacks two or three joints inside a 35 mm wrist envelope; no source printed it.
