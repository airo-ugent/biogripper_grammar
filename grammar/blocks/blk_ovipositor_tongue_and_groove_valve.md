---
id: blk_ovipositor_tongue_and_groove_valve
name: Ovipositor tongue-and-groove valve interlock
organism: Parasitic wasps (Hymenoptera)
structure: 'A longitudinal keel-and-slot joint between the ovipositor halves: the
  dorsal valve and the two ventral valves meet on matching ridges and grooves along
  their length, closing a slender tube around the egg channel.'
function: It holds three independently driven members as one needle while still letting
  them slide past each other, so the wasp can push and steer a very thin organ into
  a host without the parts separating or the tube buckling.
mechanism: 'Purely geometric constraint: the interlocking profile blocks radial separation
  and resists bending, while its mating flanks act as low-friction slideways for axial
  motion. That combination, assemblable and slidable but not separable, is what lets
  small internal strokes drive the organ instead of a large pushing force at the proximal
  end.'
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 6.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: interlocking members
  min: 2
  max: 3
  unit: count
  note: one dorsal plus two ventral valves in the wasp
- name: joint profile
  min: null
  max: null
  unit: null
  note: tongue-and-groove, named by all sources; no profile dimension appears in any
    of them
- name: engaged overlap length
  min: 10
  max: 80
  unit: mm
  note: print-side proposal; longer engagement raises axial stiffness and sliding
    friction
- name: sliding-fit clearance
  min: 0.15
  max: 0.5
  unit: mm
  note: not from the sources; FDM allowance for a printed sliding pair, tight end
    for PETG or PLA, loose end for TPU
- name: member wall thickness
  min: 1.6
  max: 4
  unit: mm
  note: print-side proposal, at least two perimeter walls so the keel does not shear
    under axial load
- name: distal lead-in taper length
  min: 5
  max: 25
  unit: mm
  note: the organ tapers to a very thin point but no angle or length is reported
references:
- doi: null
  arxiv: '2311.00232'
  title: Mechanically-Inflatable Bio-Inspired Locomotion for Robotic Pipeline Inspection
  year: 2023
  resolved: true
- doi: null
  arxiv: '2602.15309'
  title: 'OSCAR: An Ovipositor-Inspired Self-Propelling Capsule Robot for Colonoscopy'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2602.15608'
  title: 'Grip as Needed, Glide on Demand: Ultrasonic Lubrication for Robotic Locomotion'
  year: 2026
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_brittle_star_lock (intervertebral boss-and-recess) as a form-closed
  interlock but differs in the one degree of freedom it keeps: that brick locks a
  joint against separation and rotation, this profile locks radially yet slides freely
  axially, so it reads as its own brick rather than a merge; it relates to blk_bird_tendon_lock
  (ratchet) only in holding without power. No printed evidence at all: none of these
  sources built the tongue-and-groove itself, the Delft prototypes substituted a rigid
  tube spine carrying separate sliders on top, and not one profile dimension appears
  in the four texts, so every geometry here is my print-side proposal. That is the
  card''s weakness; the mechanical argument (form-closed radial lock plus axial slideway)
  is supported by three texts but the numbers are unverified. If merged with card
  1 the same profile becomes the slideway spine of the gait brick, and printed TPU-on-TPU
  slideways will need generous clearance or a low-friction insert.'
provenance:
  query: ovipositor
  seed: s132
  source: arxiv
  worker: s132
  batch: 1
---

# Ovipositor tongue-and-groove valve interlock

Organism: Parasitic wasps (Hymenoptera).

Structure. A longitudinal keel-and-slot joint between the ovipositor halves: the dorsal valve and the two ventral valves meet on matching ridges and grooves along their length, closing a slender tube around the egg channel.

Function. It holds three independently driven members as one needle while still letting them slide past each other, so the wasp can push and steer a very thin organ into a host without the parts separating or the tube buckling.

Mechanism. Purely geometric constraint: the interlocking profile blocks radial separation and resists bending, while its mating flanks act as low-friction slideways for axial motion. That combination, assemblable and slidable but not separable, is what lets small internal strokes drive the organ instead of a large pushing force at the proximal end.

Scale: organism 1 to 30 mm; proposed brick 6 to 120 mm.

References:
- Mechanically-Inflatable Bio-Inspired Locomotion for Robotic Pipeline Inspection (2023), arXiv:2311.00232
- OSCAR: An Ovipositor-Inspired Self-Propelling Capsule Robot for Colonoscopy (2026), arXiv:2602.15309
- Grip as Needed, Glide on Demand: Ultrasonic Lubrication for Robotic Locomotion (2026), arXiv:2602.15608

Notes. Overlaps blk_brittle_star_lock (intervertebral boss-and-recess) as a form-closed interlock but differs in the one degree of freedom it keeps: that brick locks a joint against separation and rotation, this profile locks radially yet slides freely axially, so it reads as its own brick rather than a merge; it relates to blk_bird_tendon_lock (ratchet) only in holding without power. No printed evidence at all: none of these sources built the tongue-and-groove itself, the Delft prototypes substituted a rigid tube spine carrying separate sliders on top, and not one profile dimension appears in the four texts, so every geometry here is my print-side proposal. That is the card's weakness; the mechanical argument (form-closed radial lock plus axial slideway) is supported by three texts but the numbers are unverified. If merged with card 1 the same profile becomes the slideway spine of the gait brick, and printed TPU-on-TPU slideways will need generous clearance or a low-friction insert.
