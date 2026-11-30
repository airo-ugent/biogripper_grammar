---
id: blk_clutch_spool_soft_synergy_drive
name: Clutch-spool soft synergy drive
organism: Homo sapiens (human grasp synergy, abstracted)
structure: A palm- or base-mounted drive unit in which one motor shares its torque
  across four finger tendons through a common axle carrying four tendon spools, each
  spool engaged through a spring-toothed slip (clutch) gear rather than rigid gearing.
function: 'Implements a ''soft synergy'': one command produces a synchronized naturalistic
  whole-hand closure while each finger can independently stall and re-route its motion
  on contact, matching internal grasp force to object shape the way synergistic multi-digit
  force sharing does in the human hand.'
mechanism: The common axle turns every spool together until one tendon's resistance
  pushes its slip clutch past the release torque (5 Ncm), at which point that clutch
  disengages and the motor's torque redistributes to the remaining fingers. Blocked
  fingers stop and hold while free fingers keep closing, so a single antagonistic
  pair per finger plus one clutch group per motor gives adaptive grasp without mechanical
  reconfiguration.
bio_scale_mm:
- 30.0
- 145.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: clutch release torque
  min: 5
  max: 5
  unit: Ncm
  note: torque limit at which a spool slips
- name: available motor torque
  min: 40
  max: 40
  unit: Ncm
  note: per actuator feeding the synergy group
- name: spools per motor
  min: 4
  max: 4
  unit: count
  note: one tendon output per finger per group
- name: tendons per finger
  min: 2
  max: 2
  unit: count
  note: agonist and antagonist, each behind its own clutch
- name: slip-to-drive torque ratio
  min: 0.125
  max: 0.125
  unit: ratio
  note: 5/40 Ncm; sets how early a finger yields
- name: whole-hand closure time
  min: 0.46
  max: 0.98
  unit: s
  note: 3D-printed vs LEGO builds; performance, not geometric
references:
- doi: null
  arxiv: '2510.15638'
  title: 'Educational SoftHand-A: Building an Anthropomorphic Hand with Soft Synergies
    using LEGO MINDSTORMS'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: attaches to existing ''spool'' (actuator family) and the tendon bricks
  of the library; the torque-limiting slip element itself is new to the library and
  functionally adjoins ''ratchet'' because it is a torque-thresholded engagement device,
  but it is a slipping clutch, not a one-way lock. bio_scale_mm is a proxy again:
  the source gives only the anthropomorphic finger dimensions (30-145 mm) served by
  the drive, no human-hand size; print_scale 40-90 mm chosen as a palm-width spool
  cluster for a cobot gripper. The synergy in the 3D-printed predecessor was springs,
  and the clutch-gear synergy exists only as a LEGO build (plastic clutch gears),
  so this card has no print evidence at all; a printed PLA pawl-tooth slip spool is
  plausible but untested, hence confidence 0.6. No embedded instructions seen.'
provenance:
  query: tendon clutch finger
  seed: s027
  source: arxiv
  worker: s027
  batch: 1
---

# Clutch-spool soft synergy drive

Organism: Homo sapiens (human grasp synergy, abstracted).

Structure. A palm- or base-mounted drive unit in which one motor shares its torque across four finger tendons through a common axle carrying four tendon spools, each spool engaged through a spring-toothed slip (clutch) gear rather than rigid gearing.

Function. Implements a 'soft synergy': one command produces a synchronized naturalistic whole-hand closure while each finger can independently stall and re-route its motion on contact, matching internal grasp force to object shape the way synergistic multi-digit force sharing does in the human hand.

Mechanism. The common axle turns every spool together until one tendon's resistance pushes its slip clutch past the release torque (5 Ncm), at which point that clutch disengages and the motor's torque redistributes to the remaining fingers. Blocked fingers stop and hold while free fingers keep closing, so a single antagonistic pair per finger plus one clutch group per motor gives adaptive grasp without mechanical reconfiguration.

Scale: organism 30 to 145 mm; proposed brick 40 to 90 mm.

References:
- Educational SoftHand-A: Building an Anthropomorphic Hand with Soft Synergies using LEGO MINDSTORMS (2025), arXiv:2510.15638

Notes. Overlap: attaches to existing 'spool' (actuator family) and the tendon bricks of the library; the torque-limiting slip element itself is new to the library and functionally adjoins 'ratchet' because it is a torque-thresholded engagement device, but it is a slipping clutch, not a one-way lock. bio_scale_mm is a proxy again: the source gives only the anthropomorphic finger dimensions (30-145 mm) served by the drive, no human-hand size; print_scale 40-90 mm chosen as a palm-width spool cluster for a cobot gripper. The synergy in the 3D-printed predecessor was springs, and the clutch-gear synergy exists only as a LEGO build (plastic clutch gears), so this card has no print evidence at all; a printed PLA pawl-tooth slip spool is plausible but untested, hence confidence 0.6. No embedded instructions seen.
