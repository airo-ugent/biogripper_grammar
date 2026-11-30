---
id: blk_antagonistic_flexor_extensor_tendon
name: Antagonistic flexor-extensor tendon finger
organism: 'Homo sapiens (human finger: volar flexor and dorsal extensor tendon pairs)'
structure: 'One digit carries two separate tendon lines instead of one: a flexor line
  running along the palm side and terminating on the distal phalanx, and an extensor
  line along the back terminating on an intermediate joint or phalanx. In the Tactile
  SoftHand-A both lines are printed cords, one per motor, with a small connecting
  rod inside each joint holding the gear pair in mesh.'
function: The digit is opened and closed under power, so it does not have to wait
  on an elastic element to reset, and the two joints can be held at different postures.
  That lets the same finger switch between an enclosing power grasp and a fingertip
  grasp without changing hardware.
mechanism: Pulling the flexor line flexes the joints in synergy while the extensor
  line is paid out; pulling the extensor line extends the joints against the flexor.
  Because the antagonist is a motor and not a spring, one joint can be held while
  the other moves, and no restoring torque opposes closure, so more actuator force
  reaches the object and the finger reacts faster to contact and slip.
bio_scale_mm:
- 95.0
- 115.0
print_scale_mm:
- 90.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Fully 3D-printed five-finger hand and printed D-type antagonistic finger, 115 mm
  long, with tactile fingertip printed into the phalange (printing process and filament
  not stated in the fetched text), Li 2024 (arXiv 2406.12731)
actuation:
- tendon
- servo
parameters:
- name: finger length
  min: 90
  max: 120
  unit: mm
  note: 115 mm printed finger in arXiv 2406.12731; 98.5 mm 3rd finger in arXiv 2509.12969
- name: finger width
  min: 18
  max: 24
  unit: mm
  note: 20 mm in arXiv 2406.12731
- name: finger depth (sagittal)
  min: 20
  max: 26
  unit: mm
  note: 23 mm in arXiv 2406.12731
- name: tendon lines per finger
  min: 2
  max: 2
  unit: count
  note: agonist plus antagonist; antagonism is what the brick adds
- name: antagonist termination joint
  min: null
  max: null
  unit: joint
  note: DIP-type vs PIP-type termination decides which joint can be actively held;
    the paper treats this as the main design knob of the finger
- name: hand-level actuators
  min: 2
  max: 2
  unit: count
  note: one to open, one to close the whole hand
- name: fingertip grasp force
  min: 25
  max: 32
  unit: N
  note: 31.8 N hand-level for the KIT soft hand (arXiv 2006.03537), which uses passive
    return; useful as the load target for a printed antagonistic finger
- name: mechanical durability
  min: 15000
  max: 15000
  unit: closing cycles
  note: arXiv 2006.03537 finger durability test; a printed TPU/PETG tendon guide must
    survive this order of cycles
references:
- doi: null
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-Printed, Tactile, Highly-underactuated, Anthropomorphic
    Robot Hand with an Antagonistic Tendon Mechanism'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2006.03537'
  title: A Soft Humanoid Hand with In-Finger Visual Perception
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: adds an ACTIVE version of return_strip (extensor-ligament antagonist,
  currently no source card) and a second route through the same phalanx, so it competes
  with return_strip rather than duplicating it; the co-contraction stiffness angle
  belongs to the stiffness-switching class (seed s035). No FDM claim is made on purpose:
  the fetched text says ''entirely 3D-printed'' and ''multi-material, multi-hardness''
  with clear support mixed in to soften parts, which reads like filament printing,
  but it never names FDM/TPU/PETG, so it sits in other_print_evidence. bio_scale_mm
  is the anthropomorphic finger length reported by the robot paper (115 mm), not an
  anatomy measurement. The arXiv id 2406.12731v2 (Sep 2025) is the text read; year
  2024 follows the hits record. No embedded instructions in the fetched text.'
provenance:
  query: underactuated tendon finger
  seed: s006
  source: arxiv
  worker: s006
  batch: 1
---

# Antagonistic flexor-extensor tendon finger

Organism: Homo sapiens (human finger: volar flexor and dorsal extensor tendon pairs).

Structure. One digit carries two separate tendon lines instead of one: a flexor line running along the palm side and terminating on the distal phalanx, and an extensor line along the back terminating on an intermediate joint or phalanx. In the Tactile SoftHand-A both lines are printed cords, one per motor, with a small connecting rod inside each joint holding the gear pair in mesh.

Function. The digit is opened and closed under power, so it does not have to wait on an elastic element to reset, and the two joints can be held at different postures. That lets the same finger switch between an enclosing power grasp and a fingertip grasp without changing hardware.

Mechanism. Pulling the flexor line flexes the joints in synergy while the extensor line is paid out; pulling the extensor line extends the joints against the flexor. Because the antagonist is a motor and not a spring, one joint can be held while the other moves, and no restoring torque opposes closure, so more actuator force reaches the object and the finger reacts faster to contact and slip.

Scale: organism 95 to 115 mm; proposed brick 90 to 120 mm.

Other print evidence (not FDM):
- Fully 3D-printed five-finger hand and printed D-type antagonistic finger, 115 mm long, with tactile fingertip printed into the phalange (printing process and filament not stated in the fetched text), Li 2024 (arXiv 2406.12731)

References:
- Tactile SoftHand-A: 3D-Printed, Tactile, Highly-underactuated, Anthropomorphic Robot Hand with an Antagonistic Tendon Mechanism (2024), arXiv:2406.12731
- A Soft Humanoid Hand with In-Finger Visual Perception (2020), arXiv:2006.03537

Notes. Overlap: adds an ACTIVE version of return_strip (extensor-ligament antagonist, currently no source card) and a second route through the same phalanx, so it competes with return_strip rather than duplicating it; the co-contraction stiffness angle belongs to the stiffness-switching class (seed s035). No FDM claim is made on purpose: the fetched text says 'entirely 3D-printed' and 'multi-material, multi-hardness' with clear support mixed in to soften parts, which reads like filament printing, but it never names FDM/TPU/PETG, so it sits in other_print_evidence. bio_scale_mm is the anthropomorphic finger length reported by the robot paper (115 mm), not an anatomy measurement. The arXiv id 2406.12731v2 (Sep 2025) is the text read; year 2024 follows the hits record. No embedded instructions in the fetched text.
