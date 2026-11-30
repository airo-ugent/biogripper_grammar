---
id: blk_magnetic_dock_with_electrical_continuity
name: Magnetic dock with electrical continuity
organism: None reported (magnetic tool-change coupler in a fully 3D-printed humanoid
  wrist)
structure: A two-half wrist coupler, one screwed to the forearm and one to the end-effector,
  that mates by magnets only - no latch, keyed boss or screw - with the contacts bridging
  the gap so current reaches the gripper's own servos from the arm.
function: 'Lets one light arm swap a brush tip, a scraper tip or a pinch gripper in
  seconds, without opening the wrist or reconnecting a cable each time. It is how
  a weight-limited printed arm gets task variety: the many actuators stay in the cheap
  disposable tip, not in every joint.'
mechanism: Magnet pull does both the alignment and the retention, so the joint is
  free to rotate and still held while power flows through the mating contacts. The
  trade is that all gripping torque crosses the magnetic interface, so the tip mass
  and the contact count set the pull force needed.
bio_scale_mm:
- 45.0
- 90.0
print_scale_mm:
- 45.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Host humanoid (92 cm tall, 4.5 kg, 27 DoF) described as completely 3D printed and
  built on the Poppy platform; the coupler print itself is not described, Michels
  2024
actuation:
- passive
- servo
parameters:
- name: retention method
  min: null
  max: null
  unit: null
  note: purely magnetic connection, no mechanical fastener mentioned
- name: electrical continuity across the joint
  min: 1
  max: 1
  unit: null
  note: 'binary: forearm supply reaches all included gripper actuators'
- name: host robot height
  min: 920
  max: 920
  unit: mm
  note: toddler-scale humanoid, the reason high-DoF grippers were ruled out
- name: host robot mass
  min: 4500
  max: 4500
  unit: g
  note: null
- name: host robot DoF
  min: 27
  max: 27
  unit: null
  note: null
- name: coupler diameter
  min: 45
  max: 70
  unit: mm
  note: my estimate from the host scale; not reported in the abstract
references:
- doi: 10.1115/imece2024-144285
  arxiv: null
  title: Development of an Open-Source Magnetic Modular System for End-Effectors in
    3D Printed Humanoid Robots
  year: 2024
  resolved: true
tags:
- grasp
- clean
- reach
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: complements the mount family (iso50, dg2f_tip, rm49) and the wrist
  bricks; nothing in the library covers a detachable joint that also carries power,
  which is what makes a swappable cleaning tip practical. Only the IMECE abstract
  is available (no open-access text), so the coupler''s own envelope and magnet grade
  are estimates derived from the reported host scale and flagged as such; the source
  reports no print of the coupler parts, hence no fdm_evidence entry. Print scale
  set to a 45-70 mm disc so it can sit between an ISO50-class flange and a printed
  palm.'
provenance:
  query: open-source robot hand Dynamixel XC330 3D printed
  seed: v019
  source: s2
  worker: v019
  batch: 2
---

# Magnetic dock with electrical continuity

Organism: None reported (magnetic tool-change coupler in a fully 3D-printed humanoid wrist).

Structure. A two-half wrist coupler, one screwed to the forearm and one to the end-effector, that mates by magnets only - no latch, keyed boss or screw - with the contacts bridging the gap so current reaches the gripper's own servos from the arm.

Function. Lets one light arm swap a brush tip, a scraper tip or a pinch gripper in seconds, without opening the wrist or reconnecting a cable each time. It is how a weight-limited printed arm gets task variety: the many actuators stay in the cheap disposable tip, not in every joint.

Mechanism. Magnet pull does both the alignment and the retention, so the joint is free to rotate and still held while power flows through the mating contacts. The trade is that all gripping torque crosses the magnetic interface, so the tip mass and the contact count set the pull force needed.

Scale: organism 45 to 90 mm; proposed brick 45 to 70 mm.

Other print evidence (not FDM):
- Host humanoid (92 cm tall, 4.5 kg, 27 DoF) described as completely 3D printed and built on the Poppy platform; the coupler print itself is not described, Michels 2024

References:
- Development of an Open-Source Magnetic Modular System for End-Effectors in 3D Printed Humanoid Robots (2024), doi:10.1115/imece2024-144285

Notes. Overlap: complements the mount family (iso50, dg2f_tip, rm49) and the wrist bricks; nothing in the library covers a detachable joint that also carries power, which is what makes a swappable cleaning tip practical. Only the IMECE abstract is available (no open-access text), so the coupler's own envelope and magnet grade are estimates derived from the reported host scale and flagged as such; the source reports no print of the coupler parts, hence no fdm_evidence entry. Print scale set to a 45-70 mm disc so it can sit between an ISO50-class flange and a printed palm.
