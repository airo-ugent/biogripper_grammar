---
id: blk_reciprocating_rubber_tape_chip_wiper
name: Reciprocating rubber-tape chip wiper
organism: none (machine-tool chip-cleaning carriage; stretched rubber wiper tape riding
  above the rack)
structure: A chip-pushing plate travels in a straight reciprocation, driven through
  crank, rocker 1 and rocker 2 so both its stroke and the rockers' swing amplitude
  are adjustable; above the rack a rubber tape is fitted where the scattered chips
  land. The plate faces the open bench surfaces, the tape lies across the narrow rack
  that the plate bridges.
function: 'Clears chips off the workbench and out of the rack, and can be bolted at
  several places along the machine where chips collect, with the throw set to the
  amount of debris. For a gripper this is a two-stage corner tip: a stiff squeegee
  face for the bulk deposit in front of a soft strip that drags along the seam, groove
  or inside corner the face spans.'
mechanism: The stiff plate works by direct displacement, pushing material off a flat;
  the elastomer tape works by pressed contact, conforming into the groove so it wipes
  where a rigid edge cannot reach. Reversing the carriage reverses the wipe, and the
  adjustable stroke and swing amplitude set how far and how fast the lip is dragged.
  A compliant strip also keeps wiping when the surface height varies, which a fixed
  blade cannot.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: stroke_mm
  min: 5
  max: 60
  unit: mm
  note: Source states the pushing-plate stroke is adjustable but gives no value; range
    is proposed for a printed carriage lip.
- name: swing_amplitude_deg
  min: 10
  max: 45
  unit: deg
  note: Source states the rocker swing amplitude is adjustable, no value; proposed
    range.
- name: lip_width_mm
  min: 5
  max: 30
  unit: mm
  note: Proposed width of the wiping strip that spans the groove or corner.
- name: lip_t_mm
  min: 1
  max: 4
  unit: mm
  note: Proposed TPU strip thickness; sets conformability and wear life together.
- name: unsupported_span_mm
  min: 10
  max: 60
  unit: mm
  note: Proposed distance between the strip's anchors; sag under preload is what lets
    it enter a corner.
- name: deflection_mm
  min: 0.5
  max: 3
  unit: mm
  note: Proposed pressed-contact deflection during the stroke.
references:
- doi: 10.25236/icmbmm.2018.79
  arxiv: null
  title: Design of a Chip Cleaning Mechanism for Machine Tool
  year: 2018
  resolved: true
tags:
- wipe
- scrape
- clean
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: pad_bristle only loosely - this is a continuous wiper lip rather
  than a bristle array, so it belongs with the scraper/squeegee family of the batch,
  not with pad_bristle''s 0.6-1.2 mm bristles; it also shares pad_tread''s idea of
  a soft TPU face doing the contact work. Source is a conference write-up of a China
  national patent (application 2016-04-06, granted 2017-12-26), read at abstract length
  only: it names a rubber tape and a straight reciprocating plate but reports no dimensions,
  no wipe force and no cleaning fraction. bio_scale_mm is therefore my proposed device
  feature size and print_scale_mm my proposed brick size. FDM EVIDENCE ABSENT: the
  rubber tape is an elastomer belt part with no stated process, so nothing goes in
  either evidence list, and this seed''s class requirement (FDM evidence) is not met
  - flagged rather than inferred.'
provenance:
  query: corner cleaning tool
  seed: rp013a
  source: openalex
  worker: rp013a
  batch: 4
---

# Reciprocating rubber-tape chip wiper

Organism: none (machine-tool chip-cleaning carriage; stretched rubber wiper tape riding above the rack).

Structure. A chip-pushing plate travels in a straight reciprocation, driven through crank, rocker 1 and rocker 2 so both its stroke and the rockers' swing amplitude are adjustable; above the rack a rubber tape is fitted where the scattered chips land. The plate faces the open bench surfaces, the tape lies across the narrow rack that the plate bridges.

Function. Clears chips off the workbench and out of the rack, and can be bolted at several places along the machine where chips collect, with the throw set to the amount of debris. For a gripper this is a two-stage corner tip: a stiff squeegee face for the bulk deposit in front of a soft strip that drags along the seam, groove or inside corner the face spans.

Mechanism. The stiff plate works by direct displacement, pushing material off a flat; the elastomer tape works by pressed contact, conforming into the groove so it wipes where a rigid edge cannot reach. Reversing the carriage reverses the wipe, and the adjustable stroke and swing amplitude set how far and how fast the lip is dragged. A compliant strip also keeps wiping when the surface height varies, which a fixed blade cannot.

Scale: organism 20 to 80 mm; proposed brick 12 to 40 mm.

References:
- Design of a Chip Cleaning Mechanism for Machine Tool (2018), doi:10.25236/icmbmm.2018.79

Notes. OVERLAP: pad_bristle only loosely - this is a continuous wiper lip rather than a bristle array, so it belongs with the scraper/squeegee family of the batch, not with pad_bristle's 0.6-1.2 mm bristles; it also shares pad_tread's idea of a soft TPU face doing the contact work. Source is a conference write-up of a China national patent (application 2016-04-06, granted 2017-12-26), read at abstract length only: it names a rubber tape and a straight reciprocating plate but reports no dimensions, no wipe force and no cleaning fraction. bio_scale_mm is therefore my proposed device feature size and print_scale_mm my proposed brick size. FDM EVIDENCE ABSENT: the rubber tape is an elastomer belt part with no stated process, so nothing goes in either evidence list, and this seed's class requirement (FDM evidence) is not met - flagged rather than inferred.
