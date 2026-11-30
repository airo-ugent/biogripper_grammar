---
id: blk_conductive_gel_tactile_pocket_in_tpu
name: Conductive-gel tactile pocket in TPU finger
organism: None (printed force-sensing fingertip; tactile-pad analog)
structure: A low-cost two-flexible-finger gripper printed in 3D, whose TPU 95A (Shore)
  fingers embed conductive-gel contact sensors and strain gauges, driven by a single
  DC motor.
function: Senses contact force at the compliant fingertip so fragile objects such
  as Christmas ornaments and eggs can be grasped without damage.
mechanism: Finger deflection loads the gel element and gauges, giving force feedback
  into a position-force controller that runs two stages - approach, then controlled
  force application with adaptive parameters - so loading stops before the object
  is damaged.
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Two-finger gripper with TPU 95A (Shore hardness) flexible fingers, 'fabricated using
  3D-printed materials' (process family not stated in the abstract), García-Delgado
  2025
actuation:
- passive
- servo
parameters:
- name: finger durometer
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A fingers
- name: sensing element
  min: null
  max: null
  unit: null
  note: conductive-gel contact sensor plus strain gauges embedded in the finger
- name: control staging
  min: 2
  max: 2
  unit: stages
  note: approach, then adaptive force application; force thresholds not reported in
    the abstract
references:
- doi: 10.1109/robosoft63089.2025.11020821
  arxiv: null
  title: Conductive Gel-Based Contact Sensor Embedded in a Low-Cost 3D-Printed Two-Flexible-Finger
    Gripper for Grasping Fragile Objects
  year: 2025
  resolved: true
tags:
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same sensing-pocket territory as brick pad_pocket (Hall taxel pocket),
  blk_bump_and_uvula_printed_force_pocket and blk_monolithic_lattice_envelope_with_sensing;
  what it adds is a printed TPU 95A finger with a gel-pad force pocket closed-looped
  on a DC drive - an alternative element for the pocket family. Abstract only (no
  OA full text in the hits file); sizes not reported, [50, 90] mm is an estimate for
  a fragile-object finger. TPU 95A is a filament grade, but since the abstract never
  says FDM/filament the evidence is parked in other_print_evidence.'
provenance:
  query: TPU 95A printed compliant gripper finger
  seed: t025
  source: s2
  worker: t025
  batch: 2
---

# Conductive-gel tactile pocket in TPU finger

Organism: None (printed force-sensing fingertip; tactile-pad analog).

Structure. A low-cost two-flexible-finger gripper printed in 3D, whose TPU 95A (Shore) fingers embed conductive-gel contact sensors and strain gauges, driven by a single DC motor.

Function. Senses contact force at the compliant fingertip so fragile objects such as Christmas ornaments and eggs can be grasped without damage.

Mechanism. Finger deflection loads the gel element and gauges, giving force feedback into a position-force controller that runs two stages - approach, then controlled force application with adaptive parameters - so loading stops before the object is damaged.

Scale: organism 50 to 90 mm; proposed brick 50 to 90 mm.

Other print evidence (not FDM):
- Two-finger gripper with TPU 95A (Shore hardness) flexible fingers, 'fabricated using 3D-printed materials' (process family not stated in the abstract), García-Delgado 2025

References:
- Conductive Gel-Based Contact Sensor Embedded in a Low-Cost 3D-Printed Two-Flexible-Finger Gripper for Grasping Fragile Objects (2025), doi:10.1109/robosoft63089.2025.11020821

Notes. Overlap: same sensing-pocket territory as brick pad_pocket (Hall taxel pocket), blk_bump_and_uvula_printed_force_pocket and blk_monolithic_lattice_envelope_with_sensing; what it adds is a printed TPU 95A finger with a gel-pad force pocket closed-looped on a DC drive - an alternative element for the pocket family. Abstract only (no OA full text in the hits file); sizes not reported, [50, 90] mm is an estimate for a fragile-object finger. TPU 95A is a filament grade, but since the abstract never says FDM/filament the evidence is parked in other_print_evidence.
