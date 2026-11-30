---
id: blk_rod_pulled_monolithic_compliant_grasper
name: Rod-pulled monolithic compliant grasper jaws
organism: 'none, end-effector of a compliant laparoscopic grasper (TiBCLaG): two spring-open
  PLA jaws in a six-beam layout'
structure: A planar monolithic pair of jaws with no rigid links, hinges, pins or springs,
  opened by a central rod in tension and closed by the elastic recovery of surrounding
  leaf beams. The authors iterated the beam layout from five beams to six after nonlinear
  FEM, and the final part prints in one piece together with the trigger handle.
function: 'Adaptive grasping: the jaws deform elastically under the rod pull so the
  contact closes around whatever is between them, and because the handle upstream
  is latched the gripping force is held without continuous user input, which the authors
  use to prevent tissue slipping out of the grasp.'
mechanism: Jaw motion is pure beam bending in the printed plane, so opening work is
  stored as strain energy in the same leaf beams that push the jaws shut again. Adding
  the sixth beam splits that bending between more parallel elements, which the FEM
  shows lowers peak stress sharply for a given jaw displacement; the rod only pulls,
  never pushes, so buckling of the transmission is designed out. Grasping force is
  therefore set by beam stiffness and by the latch position, not by a servo holding
  a load.
bio_scale_mm:
- 100.0
- 200.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence:
- Monolithic compliant grasper including the jaws and the bistable trigger, PLA, fused
  deposition modeling on a Bambu Lab P1S (220 C nozzle, 55 C bed, 0.2 mm layers, 15%
  infill), model scaled by half, Nellikkunnel & Kumar 2026
other_print_evidence: []
actuation:
- other
- passive
- servo
parameters:
- name: jaw_beam_count
  min: 5
  max: 6
  unit: count
  note: 'FEM comparison: five-beam stresses ''much higher'' than six-beam; six chosen
    as the compromise between displacement and stress'
- name: part_planarity
  min: 1
  max: 1
  unit: boolean->planar
  note: the mechanism is kept planar on purpose so no support is needed under thin
    features; earlier prototypes needed out-of-plane hooks to work at all
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: sets the minimum printable flexure wall; a 1.2 mm wall is 6 layers
- name: infill_pct
  min: 15
  max: 15
  unit: '%'
  note: as printed; sparse infill keeps the beams compliant
- name: device_envelope_mm
  min: 100
  max: 200
  unit: mm
  note: full design sized to fit a 200 mm build envelope; the reported print is that
    model halved, i.e. about 100 mm
- name: rod_load_direction
  min: 0
  max: 1
  unit: pull-only
  note: jaw opening by pulling the rod in tension rather than pushing it, which is
    why the beams never go into compression instability
references:
- doi: 10.1115/1.4072356
  arxiv: '2603.18559'
  title: 'TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant
    laparoscopic grasper'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.6
status: parked
restricted: false
notes: 'Weakest evidence of the four cards: the fetched text cuts off at the end of
  Sec. 2, so the Section 3 jaw-opening measurements (the paper''s ''direct experimental
  test with different weights'') and the actual jaw dimensions were never visible
  to me; the parameters above are only what Sec. 2 states. No jaw force, opening angle
  or stroke in mm is reported in the part I read, so nothing of that kind is invented
  here. print_scale_mm 30-70 mm is my proposal for a fingertip jaw pair, set between
  the half-scale printed part (the 200 mm model halved to about 100 mm overall, of
  which the jaws are a minority) and the flexure-jaw sizes already used in the library;
  it is NOT taken from a source dimension. Overlap: the geometry is the same monolithic
  device as the notch-latched beam-pack card but a different brick question (finger/jaw
  elasticity and layout versus handle energy storage and latching), so keep it with
  that card or drop it. Against existing bricks this is a pull-to-open, elastic-close,
  latch-held jaw, i.e. it overlaps flexure (printed TPU monolithic flexure finger
  joint, monolithic three-joint TPU finger) on the hinge side and tip_bistable (thumb-index
  snap pinch for limp sheets) on the hold-without-input side; it adds an FDM PLA reference
  plus the five-beam versus six-beam stress result, which is the only quantitative
  layout rule in either hit. Doubt: PLA at 15% infill grips at tissue forces, not
  at scrubbing forces, so a wiping brick would need PETG and thicker walls, which
  pushes the flexures out of the printable layer-count range.'
provenance:
  query: bistable beam gripper
  seed: s004
  source: arxiv
  worker: s004
  batch: 4
---

# Rod-pulled monolithic compliant grasper jaws

Organism: none, end-effector of a compliant laparoscopic grasper (TiBCLaG): two spring-open PLA jaws in a six-beam layout.

Structure. A planar monolithic pair of jaws with no rigid links, hinges, pins or springs, opened by a central rod in tension and closed by the elastic recovery of surrounding leaf beams. The authors iterated the beam layout from five beams to six after nonlinear FEM, and the final part prints in one piece together with the trigger handle.

Function. Adaptive grasping: the jaws deform elastically under the rod pull so the contact closes around whatever is between them, and because the handle upstream is latched the gripping force is held without continuous user input, which the authors use to prevent tissue slipping out of the grasp.

Mechanism. Jaw motion is pure beam bending in the printed plane, so opening work is stored as strain energy in the same leaf beams that push the jaws shut again. Adding the sixth beam splits that bending between more parallel elements, which the FEM shows lowers peak stress sharply for a given jaw displacement; the rod only pulls, never pushes, so buckling of the transmission is designed out. Grasping force is therefore set by beam stiffness and by the latch position, not by a servo holding a load.

Scale: organism 100 to 200 mm; proposed brick 30 to 70 mm.

FDM evidence:
- Monolithic compliant grasper including the jaws and the bistable trigger, PLA, fused deposition modeling on a Bambu Lab P1S (220 C nozzle, 55 C bed, 0.2 mm layers, 15% infill), model scaled by half, Nellikkunnel & Kumar 2026

References:
- TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant laparoscopic grasper (2026), doi:10.1115/1.4072356

Notes. Weakest evidence of the four cards: the fetched text cuts off at the end of Sec. 2, so the Section 3 jaw-opening measurements (the paper's 'direct experimental test with different weights') and the actual jaw dimensions were never visible to me; the parameters above are only what Sec. 2 states. No jaw force, opening angle or stroke in mm is reported in the part I read, so nothing of that kind is invented here. print_scale_mm 30-70 mm is my proposal for a fingertip jaw pair, set between the half-scale printed part (the 200 mm model halved to about 100 mm overall, of which the jaws are a minority) and the flexure-jaw sizes already used in the library; it is NOT taken from a source dimension. Overlap: the geometry is the same monolithic device as the notch-latched beam-pack card but a different brick question (finger/jaw elasticity and layout versus handle energy storage and latching), so keep it with that card or drop it. Against existing bricks this is a pull-to-open, elastic-close, latch-held jaw, i.e. it overlaps flexure (printed TPU monolithic flexure finger joint, monolithic three-joint TPU finger) on the hinge side and tip_bistable (thumb-index snap pinch for limp sheets) on the hold-without-input side; it adds an FDM PLA reference plus the five-beam versus six-beam stress result, which is the only quantitative layout rule in either hit. Doubt: PLA at 15% infill grips at tissue forces, not at scrubbing forces, so a wiping brick would need PETG and thicker walls, which pushes the flexures out of the printable layer-count range.
