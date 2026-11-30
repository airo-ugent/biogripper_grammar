---
id: blk_ratcheting_tendon_tensioning_spool
name: Ratcheting tendon tensioning spool
organism: none (robotic tendon winch; functional analog of an avian flexor tendon
  lock)
structure: 'A two-part spool clamped on each motor shaft: a lower drum where the braided
  nylon tendon is anchored and tied, and an upper ratchet ring with a pawl, retained
  by a screw that the user never has to remove.'
function: Takes up the slack that a tendon-driven finger accumulates after thousands
  of cycles, holding the new tension in seconds without unscrewing the spool or untying
  the tendon, so the hand stays calibrated between long training runs.
mechanism: The ratchet turns freely in the winding direction and locks in the other,
  so the operator can add tension but the drum cannot back off under tendon load -
  a one-way mechanical lock rather than a friction clamp. Because the tendon is tensioned
  at the drum, the motor-to-joint mapping learned at calibration still holds after
  re-tensioning. Loosening is done deliberately (release the retention), which also
  lets the joints pop open for part swaps.
bio_scale_mm:
- 25.0
- 90.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- ORCA ratchet spool system mounted on the motors, part of a hand whose structural
  parts are 3D-printed PLA (spool material and process not itemised in the open text),
  Christoph et al. 2025
actuation:
- tendon
- servo
- other
parameters:
- name: tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: braided nylon fishing line anchored on the drum (ORCA)
- name: ratchet pawl engagement
  min: null
  max: null
  unit: deg
  note: tooth count and pawl angle not published; design for one-way rotation with
    the smallest usable tooth pitch in the printing material
- name: spool drum diameter
  min: null
  max: null
  unit: mm
  note: not reported; sets the moment arm and the tendon travel per turn, which ORCA's
    self-calibration absorbs as a linear motor-to-joint ratio
- name: tensioning cycles supported
  min: 10000
  max: 10000
  unit: count
  note: 'ORCA durability figure: more than 10,000 continuous operation cycles, about
    20 h, without hardware failure'
- name: retention screw thread
  min: null
  max: null
  unit: mm
  note: off-the-shelf fastener in the source; a printed thread is viable up to the
    brick's size but is the wear point
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.68
status: verified
restricted: false
notes: 'Overlap: this is the first source card candidate for the empty spool brick
  (family actuator, no sources), and it shares its one-way principle with ratchet/blk_bird_tendon_lock
  - the bird lock catches in the digit under flexor tension, this catches at the motor
  and is adjustable. Promote as a variant/merge decision for the curator rather than
  a new family. ''other'' in actuation means manual winding of the spool by the operator.
  Caveats: geometry is unpublished (no tooth count, drum size or thread) and the fetched
  text does not itemise the spool''s own print process, so fdm_evidence is empty by
  the no-inference rule. bio_scale_mm is the human digit span the tendon sheath this
  tensions would occupy (my estimate; no source gives mm), print_scale_mm is a printable
  winch head sized to a Dynamixel-class output shaft (XL330/XC330/XM430, hardware/servos.yaml).'
provenance:
  query: open-source robot hand
  seed: s161
  source: arxiv
  worker: s161
  batch: 1
---

# Ratcheting tendon tensioning spool

Organism: none (robotic tendon winch; functional analog of an avian flexor tendon lock).

Structure. A two-part spool clamped on each motor shaft: a lower drum where the braided nylon tendon is anchored and tied, and an upper ratchet ring with a pawl, retained by a screw that the user never has to remove.

Function. Takes up the slack that a tendon-driven finger accumulates after thousands of cycles, holding the new tension in seconds without unscrewing the spool or untying the tendon, so the hand stays calibrated between long training runs.

Mechanism. The ratchet turns freely in the winding direction and locks in the other, so the operator can add tension but the drum cannot back off under tendon load - a one-way mechanical lock rather than a friction clamp. Because the tendon is tensioned at the drum, the motor-to-joint mapping learned at calibration still holds after re-tensioning. Loosening is done deliberately (release the retention), which also lets the joints pop open for part swaps.

Scale: organism 25 to 90 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- ORCA ratchet spool system mounted on the motors, part of a hand whose structural parts are 3D-printed PLA (spool material and process not itemised in the open text), Christoph et al. 2025

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259

Notes. Overlap: this is the first source card candidate for the empty spool brick (family actuator, no sources), and it shares its one-way principle with ratchet/blk_bird_tendon_lock - the bird lock catches in the digit under flexor tension, this catches at the motor and is adjustable. Promote as a variant/merge decision for the curator rather than a new family. 'other' in actuation means manual winding of the spool by the operator. Caveats: geometry is unpublished (no tooth count, drum size or thread) and the fetched text does not itemise the spool's own print process, so fdm_evidence is empty by the no-inference rule. bio_scale_mm is the human digit span the tendon sheath this tensions would occupy (my estimate; no source gives mm), print_scale_mm is a printable winch head sized to a Dynamixel-class output shaft (XL330/XC330/XM430, hardware/servos.yaml).
