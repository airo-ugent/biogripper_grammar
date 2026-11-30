---
id: blk_sensor_sandwich_pocket_in_printed
name: Sensor sandwich pocket in printed fingertip
organism: none (purely engineered force-sensing gripper tip)
structure: A force-sensing resistor built into the gripper's fingertip, in series
  with the contact surface, so the element sits between the printed pad face and the
  backing it is bolted or glued to. The paper's own words for the pad face are only
  'incorporated into the gripper'; the pocket depth and pad thickness are not published.
function: Reads the normal load at the contact patch during grasping and feeds it
  back so the controller can hold fragile and rigid objects without damaging them,
  giving adaptive grip force on an otherwise open-loop servo gripper.
mechanism: The applied load changes the resistance of the sensor film; the microcontroller
  converts that to a force reading that the grip controller uses as its setpoint limit,
  so the servo stops loading the object once the target force is reached instead of
  running to stall.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: measurable fingertip force
  min: 0
  max: 4.5
  unit: N
  note: upper force the source's FSR loop detected
- name: control latency, wired joystick mode
  min: 0
  max: 20
  unit: ms
  note: upper bound; sets how fast the force loop can back off
- name: control latency, wireless mode
  min: 100
  max: 150
  unit: ms
  note: upper bound, same source
- name: pad face thickness
  min: null
  max: null
  unit: mm
  note: not reported - the gap this card leaves for the curator
references:
- doi: 10.30574/wjaets.2025.17.2.1440
  arxiv: null
  title: Design and implementation of a low-cost hybrid control architecture for a
    4-DOF robotic arm
  year: 2025
  resolved: true
tags:
- grasp
- conform
- clean
confidence: 0.6
status: parked
restricted: false
notes: 'Abstract only - no full text was supplied for this hit, so no print evidence
  and no pad geometry; criterion 1 of the brief is met only by the mechanical argument
  that a 15-40 mm PLA/TPU pad with a recessed pocket prints easily. Overlap: this
  is the resistive sibling of the existing tip brick pad_pocket (Hall taxel pocket
  with Halberd header) and an alternative to the tendon-current read of blk_golgi_tendon_organ_current_based_force;
  it adds a force range (0-4.5 N) that bracketed pads in the library mostly lack.
  The 4.5 N ceiling is the source''s own detection limit, close to the 10 N fingertip
  target in Ridwan & Solomon 2026, so a single FSR pad is marginal for a 1 kg carry
  task. bio_scale_mm [0,0] is a placeholder because there is no organism - it is not
  a measured biological size; print_scale_mm is my proposal for a fingertip pad that
  seats an FSR.'
provenance:
  query: Feetech STS3215 servo low-cost gripper arm
  seed: v025
  source: s2
  worker: v025
  batch: 2
---

# Sensor sandwich pocket in printed fingertip

Organism: none (purely engineered force-sensing gripper tip).

Structure. A force-sensing resistor built into the gripper's fingertip, in series with the contact surface, so the element sits between the printed pad face and the backing it is bolted or glued to. The paper's own words for the pad face are only 'incorporated into the gripper'; the pocket depth and pad thickness are not published.

Function. Reads the normal load at the contact patch during grasping and feeds it back so the controller can hold fragile and rigid objects without damaging them, giving adaptive grip force on an otherwise open-loop servo gripper.

Mechanism. The applied load changes the resistance of the sensor film; the microcontroller converts that to a force reading that the grip controller uses as its setpoint limit, so the servo stops loading the object once the target force is reached instead of running to stall.

Scale: organism 0 to 0 mm; proposed brick 15 to 40 mm.

References:
- Design and implementation of a low-cost hybrid control architecture for a 4-DOF robotic arm (2025), doi:10.30574/wjaets.2025.17.2.1440

Notes. Abstract only - no full text was supplied for this hit, so no print evidence and no pad geometry; criterion 1 of the brief is met only by the mechanical argument that a 15-40 mm PLA/TPU pad with a recessed pocket prints easily. Overlap: this is the resistive sibling of the existing tip brick pad_pocket (Hall taxel pocket with Halberd header) and an alternative to the tendon-current read of blk_golgi_tendon_organ_current_based_force; it adds a force range (0-4.5 N) that bracketed pads in the library mostly lack. The 4.5 N ceiling is the source's own detection limit, close to the 10 N fingertip target in Ridwan & Solomon 2026, so a single FSR pad is marginal for a 1 kg carry task. bio_scale_mm [0,0] is a placeholder because there is no organism - it is not a measured biological size; print_scale_mm is my proposal for a fingertip pad that seats an FSR.
