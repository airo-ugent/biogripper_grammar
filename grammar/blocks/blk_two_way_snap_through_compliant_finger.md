---
id: blk_two_way_snap_through_compliant_finger
name: Two-way snap-through compliant finger pair
organism: none, compliant bistable end effector (press-to-close / press-to-release
  gripper)
structure: Two gripping tips joined through compliant 3D-printed springs laid out
  as a pre-buckled bistable linkage, giving two snap-through equilibria instead of
  a hinge plus a separate return spring. The tips point so they can be driven against
  a work surface.
function: The arm presses the open gripper into the object; past the snap load the
  linkages fold and enclose it, and the grasp holds with no continuing force. Pushing
  the closed tips against the ground snaps the same linkage open, so grasp and release
  are one primitive action.
mechanism: Deflecting toward the unstable configuration stores energy in the printed
  springs, and crossing a critical load releases it as a jump to the second stable
  state. Spring stiffness is tuned so close and open snaps trigger at deliberately
  different forces, both verified in quasi-static compression on an MTS machine. The
  manipulator only has to arrive and exceed the threshold - the correct behaviour
  is a property of the mechanism, not of the control.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Springs and linkage body of the prototype described only as '3D printed' / 'fabricated',
  process and material unstated, Weakly et al. 2021
actuation:
- host_jaw
- passive
- other
parameters:
- name: snap_close_force_N
  unit: N
  note: set by printed spring stiffness; abstract gives no value
- name: snap_open_force_N
  unit: N
  note: held above the close force so handling never releases the part
- name: spring_stiffness_N_per_mm
  unit: N/mm
  note: the authors' stiffness-tuning lever; the one worth copying to a PETG/PLA strip
- name: finger_span_mm
  min: 40
  max: 120
  unit: mm
  note: my proposal for an end-effector brick; no dimension in the abstract
- name: strip_wall_mm
  min: 1.5
  max: 4
  unit: mm
  note: my proposal for a monolithic printed snap strip, to be measured not assumed
references:
- doi: 10.1109/robosoft51838.2021.9479209
  arxiv: null
  title: 'Push-On Push-Off: A Compliant Bistable Gripper with Mechanical Sensing and
    Actuation'
  year: 2021
  resolved: true
tags:
- grasp
- lock
- capture
- wrap
confidence: 0.65
status: parked
restricted: false
notes: 'Not one of the four excluded snaps (PVC jaw clamp, spherical rim, anemone
  pin dome, helical origami coil): here the strip snaps in BOTH directions, so release
  stays passive and needs no tendon, motor or latch - the most useful transferable
  pattern for a printed snap ribbon, with both thresholds set by wall thickness. This
  hit has no text_file, so only the abstract was read and no snap force (N), snap
  time (ms) or energy barrier could be recorded; the MTS compression curves in the
  full paper are exactly where those numbers are and should be fetched. Because the
  source says only ''3D printed'' and never FDM or filament, fdm_evidence is empty
  under the batch rule, so FDM credibility for this card rests on a print test I have
  not seen.'
provenance:
  query: tendon-driven snap-through gripper
  seed: s017
  source: openalex
  worker: s017
  batch: 4
---

# Two-way snap-through compliant finger pair

Organism: none, compliant bistable end effector (press-to-close / press-to-release gripper).

Structure. Two gripping tips joined through compliant 3D-printed springs laid out as a pre-buckled bistable linkage, giving two snap-through equilibria instead of a hinge plus a separate return spring. The tips point so they can be driven against a work surface.

Function. The arm presses the open gripper into the object; past the snap load the linkages fold and enclose it, and the grasp holds with no continuing force. Pushing the closed tips against the ground snaps the same linkage open, so grasp and release are one primitive action.

Mechanism. Deflecting toward the unstable configuration stores energy in the printed springs, and crossing a critical load releases it as a jump to the second stable state. Spring stiffness is tuned so close and open snaps trigger at deliberately different forces, both verified in quasi-static compression on an MTS machine. The manipulator only has to arrive and exceed the threshold - the correct behaviour is a property of the mechanism, not of the control.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Springs and linkage body of the prototype described only as '3D printed' / 'fabricated', process and material unstated, Weakly et al. 2021

References:
- Push-On Push-Off: A Compliant Bistable Gripper with Mechanical Sensing and Actuation (2021), doi:10.1109/robosoft51838.2021.9479209

Notes. Not one of the four excluded snaps (PVC jaw clamp, spherical rim, anemone pin dome, helical origami coil): here the strip snaps in BOTH directions, so release stays passive and needs no tendon, motor or latch - the most useful transferable pattern for a printed snap ribbon, with both thresholds set by wall thickness. This hit has no text_file, so only the abstract was read and no snap force (N), snap time (ms) or energy barrier could be recorded; the MTS compression curves in the full paper are exactly where those numbers are and should be fetched. Because the source says only '3D printed' and never FDM or filament, fdm_evidence is empty under the batch rule, so FDM credibility for this card rests on a print test I have not seen.
