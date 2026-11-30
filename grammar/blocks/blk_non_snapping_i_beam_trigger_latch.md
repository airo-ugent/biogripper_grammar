---
id: blk_non_snapping_i_beam_trigger_latch
name: Non-snapping I-beam trigger latch
organism: None reported (engineered monolithic compliant grasper; the only biology
  in the paper is the tissue it holds)
structure: 'A pistol-style handle printed as one piece, carrying a set of parallel
  single-V ''I-beam'' flexures (design set: 12 beams, 40 mm long, 1.2 mm thick, 5
  mm wide, tilted 7 degrees) between a pull ring and a control push-rod, plus a compliant
  notch that acts as a latch and a flexure-hinged trigger. A separate compliant multi-beam
  gripper forms the distal end, joined to the handle by the same rod.'
function: The operator pulls the ring once to open the jaws and the device holds that
  state with no continuing hand force; pressing the trigger releases the stored strain
  energy and returns the rod, giving a two-input grab/hold/release cycle instead of
  a maintained squeeze.
mechanism: The beams are deliberately sized below the snap-through threshold, so they
  only bend and store energy instead of inverting - the sizing inequality from the
  two-element beam constraint model is checked and rejected on purpose. The notch
  then carries the rod's reaction load, which is what holds the state, and the trigger
  withdraws the notch so the stored energy snaps the assembly back. At the tip the
  compliant gripper adapts to the object by elastic deformation, so holding force
  is set by beam pre-deflection rather than by continuous actuator input.
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 100.0
- 150.0
fdm_evidence:
- monolithic trigger plus compliant gripper, PLA on a Bambu Lab P1S at 220 C nozzle,
  55 C bed, 400 mm/s, 0.2 mm layers, 15% infill, printed at half scale, Nellikkunnel
  2026
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: I-beam length
  min: 40
  max: 40
  unit: mm
  note: TEBC starting geometry for the reported force and travel
- name: I-beam thickness
  min: 1.2
  max: 1.2
  unit: mm
  note: in-plane thickness of each bending beam
- name: I-beam width
  min: 5
  max: 5
  unit: mm
  note: out-of-plane width
- name: I-beam tilt angle
  min: 7
  max: 7
  unit: deg
  note: set so the beam bends but does not reach its second stable state
- name: shuttle travel
  min: 5
  max: 5
  unit: mm
  note: design stroke of the pull ring along the push-rod axis
- name: trigger actuation force
  min: 20
  max: 21.6
  unit: N
  note: model estimate, halved for a single V-beam and multiplied by beam count
- name: beams per stage
  min: 5
  max: 12
  unit: count
  note: 12 in the handle set, gripper moved from five to six beams to cut peak stress
- name: layer height and infill
  min: 0.2
  max: 15
  unit: mm and percent
  note: 0.2 mm layers, 15% infill; keep the part planar so support removal from thin
    flexures is not needed
references:
- doi: 10.1115/1.4072356
  arxiv: '2603.18559'
  title: 'TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant
    laparoscopic grasper'
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- grasp
confidence: 0.85
status: parked
restricted: false
notes: 'Overlaps blk_fdm_printed_bistable_compliant_trigger (same paper), but this
  card isolates the inverse design rule that the existing brick cannot carry: beams
  sized so that snap-through is suppressed and a notch latch, not a bistable beam,
  does the holding. Value added is the concrete printed parameter set above, taken
  from the full text (experiments/scout/batch-03/hits/j014/03.txt), including the
  print settings and the half-scale caveat. The 200 mm design form factor becomes
  a 100 mm printed part, hence bio_scale_mm [100, 200] is the device, not an organism.
  For this gripper I propose the latch plus beam stack as a 100-150 mm wrist-mounted
  hold block driven by a servo or tendon on the rod rather than a finger. Fetched
  text carried no instructions.'
provenance:
  query: bistable compliant mechanism snap-through 3D printed gripper PLA
  seed: j014
  source: s2
  worker: j014
  batch: 3
---

# Non-snapping I-beam trigger latch

Organism: None reported (engineered monolithic compliant grasper; the only biology in the paper is the tissue it holds).

Structure. A pistol-style handle printed as one piece, carrying a set of parallel single-V 'I-beam' flexures (design set: 12 beams, 40 mm long, 1.2 mm thick, 5 mm wide, tilted 7 degrees) between a pull ring and a control push-rod, plus a compliant notch that acts as a latch and a flexure-hinged trigger. A separate compliant multi-beam gripper forms the distal end, joined to the handle by the same rod.

Function. The operator pulls the ring once to open the jaws and the device holds that state with no continuing hand force; pressing the trigger releases the stored strain energy and returns the rod, giving a two-input grab/hold/release cycle instead of a maintained squeeze.

Mechanism. The beams are deliberately sized below the snap-through threshold, so they only bend and store energy instead of inverting - the sizing inequality from the two-element beam constraint model is checked and rejected on purpose. The notch then carries the rod's reaction load, which is what holds the state, and the trigger withdraws the notch so the stored energy snaps the assembly back. At the tip the compliant gripper adapts to the object by elastic deformation, so holding force is set by beam pre-deflection rather than by continuous actuator input.

Scale: organism 100 to 200 mm; proposed brick 100 to 150 mm.

FDM evidence:
- monolithic trigger plus compliant gripper, PLA on a Bambu Lab P1S at 220 C nozzle, 55 C bed, 400 mm/s, 0.2 mm layers, 15% infill, printed at half scale, Nellikkunnel 2026

References:
- TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant laparoscopic grasper (2026), doi:10.1115/1.4072356

Notes. Overlaps blk_fdm_printed_bistable_compliant_trigger (same paper), but this card isolates the inverse design rule that the existing brick cannot carry: beams sized so that snap-through is suppressed and a notch latch, not a bistable beam, does the holding. Value added is the concrete printed parameter set above, taken from the full text (experiments/scout/batch-03/hits/j014/03.txt), including the print settings and the half-scale caveat. The 200 mm design form factor becomes a 100 mm printed part, hence bio_scale_mm [100, 200] is the device, not an organism. For this gripper I propose the latch plus beam stack as a 100-150 mm wrist-mounted hold block driven by a servo or tendon on the rod rather than a finger. Fetched text carried no instructions.
