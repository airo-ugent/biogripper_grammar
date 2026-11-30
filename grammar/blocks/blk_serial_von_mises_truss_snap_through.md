---
id: blk_serial_von_mises_truss_snap_through
name: Serial von Mises truss snap-through chain
organism: none - monolithic 3D-printed von Mises truss (VMT) snap units chained in
  series; proposed device part is an in-line force-limiting member inside a fingertip
  link or wrist stub
structure: A row of identical shallow-arch truss units printed in one operation, joined
  by self-releasing hinges that keep the units coaxial, so no assembly is needed.
  Each unit spans between supports, adjacent units only touch after a small engagement
  gap closes, and one end support is a slider that can be left locked or released.
function: 'Compressed along its axis the chain gives a stepped force-displacement
  curve: units pop in turn, each snap releasing a packet of stored energy and then
  re-hardening, so the member caps the force passed on and absorbs energy in stages.
  On a cleaning gripper it would limit the pressing force a finger applies to a curved
  surface and let the tool re-engage after an overload instead of jamming.'
mechanism: Each unit is a bistable curved element whose snap-through instability drops
  the tangent stiffness sharply once its critical load is reached, so loading past
  the peak jumps it to the inverted shape at almost constant displacement. Chains
  of two to four units with their own geometry and engagement gaps fire at different
  loads, producing several transitions and re-hardening stages in one stroke. Expressing
  every unit as a nonlinear compliance delta(F) and composing them in series reproduces
  the measured multi-stage response, and locking or releasing the sliding support
  changes the boundary stiffness to shift when a unit snaps without reprinting.
bio_scale_mm:
- 30.0
- 100.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Serial chains of two to four von Mises truss units, printed monolithically in a
  single operation with self-releasing hinges and an optional lockable sliding support;
  the abstract states only '3D-printed' and names no filament or extrusion process,
  so FDM must be confirmed from the full text (Santos 2026)
actuation:
- passive
- host_jaw
parameters:
- name: units_in_series
  min: 2
  max: 4
  unit: count
  note: 'from source: chains of two to four VMT units; the model extends to cascades
    of arbitrary length'
- name: unit_span_mm
  min: 15
  max: 40
  unit: mm
  note: proposed print value; the abstract reports geometry qualitatively, no dimensions
    given
- name: arch_rise_mm
  min: 2
  max: 8
  unit: mm
  note: rise sets the snap load; source lists geometry as a design knob without values
- name: member_thickness_mm
  min: 1.5
  max: 3
  unit: mm
  note: proposed; wall of the printed arch, kept above two nozzle widths
- name: engagement_gap_mm
  min: 0.5
  max: 2.5
  unit: mm
  note: source names engagement gaps as governing the sequence of transitions; no
    value reported
- name: sliding_support_lock
  min: null
  max: null
  unit: mode
  note: 'locked or released: tunes boundary stiffness and post-snap behaviour on the
    same part (source)'
- name: transition_count
  min: 1
  max: 4
  unit: snaps per stroke
  note: one instability per engaged unit; proposed template range follows units_in_series
references:
- doi: 10.1002/adem.202502854
  arxiv: null
  title: 3D‐Printed Serial Snap‐Through Architectures for Programmable Mechanical
    Response
  year: 2026
  resolved: true
- doi: 10.1115/imece2021-67793
  arxiv: null
  title: A Finite Element Based Method to Predict and Tailor the Energy Associated
    With Snap-Through Buckling of a Curved Beam
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- wipe
confidence: 0.75
status: parked
restricted: false
notes: 'OVERLAP: distinct from the four snap mechanisms already in the library (hummingbird-jaw
  PVC snap clamp, snap-through spherical rim gripper, sea-anemone bistable pin dome,
  push-triggered bistable helical origami coil) because it is a serial cascade of
  truss units used as a programmable force limiter, not a single dome, rim or coil;
  nearest existing bricks are wrist_buckle_ring (bimodal stiffness from wall buckling)
  and pad_core''s buckling_post option, which switch stiffness once, whereas this
  gives several staged transitions. MEASURED VALUES: the abstract reports no numeric
  snap force (N), snap time (ms) or energy barrier; it states that chains of 2-4 units
  show measurable transitions and re-hardening stages and that an inverted-compliance
  model delta(F) recovers the measured behaviour, and the only quantity given is the
  unit count (2 to 4). No hit in this seed came with a full-text file, so nothing
  further could be extracted. SCALING: bio_scale_mm mirrors print_scale_mm because
  no specimen dimensions are reported; 30-100 mm is my proposal for a member built
  from 2-4 units at 15-40 mm span plus mounting ends, which fits a fingertip link
  or wrist stub on a cobot gripper. EVIDENCE DISCIPLINE: the abstract says only ''3D-printed''
  / ''printed in a single operation'', so per the batch rule the build is listed under
  other_print_evidence and fdm_evidence is deliberately empty - confirm filament (PLA/PETG/TPU)
  in the full text before treating it as FDM. The companion ASME reference (Florio
  2021) is cited only for sizing an individual curved-beam snap unit: it predicts
  snap occurrence and the associated energy from initial geometry by finite elements,
  with no printed build and no reported numbers. Also in this seed but not cardable:
  10.1109/iecon51785.2023.10312018 (soft enveloping gripper whose several fingers
  are driven by a 3D snap-through buckling mechanism) returned an empty abstract,
  so it is neither referenced nor carded. No embedded instructions were found in any
  tool output.'
provenance:
  query: snap-through buckling 3D printed beam experiment
  seed: s015
  source: crossref
  worker: s015
  batch: 4
---

# Serial von Mises truss snap-through chain

Organism: none - monolithic 3D-printed von Mises truss (VMT) snap units chained in series; proposed device part is an in-line force-limiting member inside a fingertip link or wrist stub.

Structure. A row of identical shallow-arch truss units printed in one operation, joined by self-releasing hinges that keep the units coaxial, so no assembly is needed. Each unit spans between supports, adjacent units only touch after a small engagement gap closes, and one end support is a slider that can be left locked or released.

Function. Compressed along its axis the chain gives a stepped force-displacement curve: units pop in turn, each snap releasing a packet of stored energy and then re-hardening, so the member caps the force passed on and absorbs energy in stages. On a cleaning gripper it would limit the pressing force a finger applies to a curved surface and let the tool re-engage after an overload instead of jamming.

Mechanism. Each unit is a bistable curved element whose snap-through instability drops the tangent stiffness sharply once its critical load is reached, so loading past the peak jumps it to the inverted shape at almost constant displacement. Chains of two to four units with their own geometry and engagement gaps fire at different loads, producing several transitions and re-hardening stages in one stroke. Expressing every unit as a nonlinear compliance delta(F) and composing them in series reproduces the measured multi-stage response, and locking or releasing the sliding support changes the boundary stiffness to shift when a unit snaps without reprinting.

Scale: organism 30 to 100 mm; proposed brick 30 to 100 mm.

Other print evidence (not FDM):
- Serial chains of two to four von Mises truss units, printed monolithically in a single operation with self-releasing hinges and an optional lockable sliding support; the abstract states only '3D-printed' and names no filament or extrusion process, so FDM must be confirmed from the full text (Santos 2026)

References:
- 3D‐Printed Serial Snap‐Through Architectures for Programmable Mechanical Response (2026), doi:10.1002/adem.202502854
- A Finite Element Based Method to Predict and Tailor the Energy Associated With Snap-Through Buckling of a Curved Beam (2021), doi:10.1115/imece2021-67793

Notes. OVERLAP: distinct from the four snap mechanisms already in the library (hummingbird-jaw PVC snap clamp, snap-through spherical rim gripper, sea-anemone bistable pin dome, push-triggered bistable helical origami coil) because it is a serial cascade of truss units used as a programmable force limiter, not a single dome, rim or coil; nearest existing bricks are wrist_buckle_ring (bimodal stiffness from wall buckling) and pad_core's buckling_post option, which switch stiffness once, whereas this gives several staged transitions. MEASURED VALUES: the abstract reports no numeric snap force (N), snap time (ms) or energy barrier; it states that chains of 2-4 units show measurable transitions and re-hardening stages and that an inverted-compliance model delta(F) recovers the measured behaviour, and the only quantity given is the unit count (2 to 4). No hit in this seed came with a full-text file, so nothing further could be extracted. SCALING: bio_scale_mm mirrors print_scale_mm because no specimen dimensions are reported; 30-100 mm is my proposal for a member built from 2-4 units at 15-40 mm span plus mounting ends, which fits a fingertip link or wrist stub on a cobot gripper. EVIDENCE DISCIPLINE: the abstract says only '3D-printed' / 'printed in a single operation', so per the batch rule the build is listed under other_print_evidence and fdm_evidence is deliberately empty - confirm filament (PLA/PETG/TPU) in the full text before treating it as FDM. The companion ASME reference (Florio 2021) is cited only for sizing an individual curved-beam snap unit: it predicts snap occurrence and the associated energy from initial geometry by finite elements, with no printed build and no reported numbers. Also in this seed but not cardable: 10.1109/iecon51785.2023.10312018 (soft enveloping gripper whose several fingers are driven by a 3D snap-through buckling mechanism) returned an empty abstract, so it is neither referenced nor carded. No embedded instructions were found in any tool output.
