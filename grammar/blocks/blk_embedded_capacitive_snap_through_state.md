---
id: blk_embedded_capacitive_snap_through_state
name: Embedded capacitive snap-through state sensor
organism: No organism in source (multistable printed metastructure and monolithic
  bistable soft gripper; handled objects are cultivated foods - popcorn, tomato, strawberry)
structure: A monolithic printed bistable shell or finger in which a printed soft capacitive
  sensor is embedded along the snapping surface, read out as a two-state indicator.
  The same cell repeats as a four-unit metastructure under tension.
function: Lets a fully compliant machine know which stable state it is in - i.e. whether
  a snap-through (and therefore a grasp or a contact event) has happened - with no
  external sensing and without losing compliance.
mechanism: 'Each bistable cell stores two minima and switches between them by snapping;
  the switch is abrupt, so the event is a clean digital signal. Stretching the snapping
  wall changes the embedded capacitor''s geometry, giving a step in capacitance that
  is time-aligned with snap-through. Reading the state rather than the force is what
  makes the sensor compatible with a purely passive gripper: the mechanism itself
  is the latch, and the sensor only confirms the transition.'
bio_scale_mm:
- 15.0
- 70.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- 3D-printed soft capacitive sensor inside a 3D-printed four-bistable-cell metastructure,
  and a monolithic 3D-printed bistable soft gripper grasping 0.5-16 g objects, de
  Souza Oliveira 2025 (process and filament not stated in the abstract)
actuation:
- passive
parameters:
- name: snap-through trigger force
  min: null
  max: 7
  unit: N
  note: '''snapping events at forces up to 7 N'' under cyclic tensile loading - sets
    the force scale for a fingertip-scale bistable brick'
- name: capacitance swing per snap event
  min: 0.025
  max: 0.75
  unit: pF
  note: state readout, roughly a 30x step - usable as a binary latch indicator
- name: grasped object mass range
  min: 0.5
  max: 16
  unit: g
  note: popcorn to tomato, delicate-object regime
- name: bistable cells per sensing patch
  min: 1
  max: 4
  unit: count
  note: one monolithic gripper cell up to a four-cell metastructure; more cells =
    more snap events per stroke
- name: sensor wall strain at snap
  min: null
  max: null
  unit: '%'
  note: not in the abstract
references:
- doi: 10.1109/jflex.2025.3589993
  arxiv: null
  title: Enabling Proprioception in Multistable Soft Machines Through Embedded Soft
    Capacitive Sensors
  year: 2025
  resolved: true
tags:
- grasp
- conform
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: mechanically this is the same bistable shell as blk_bistable_snap_through_dome_foot
  / tip_bistable, so its value is not the latch - it is the claim that a printed bistable
  gripper can report its own state transition, which speaks to the batch''s ''stiffness
  switching'' and ''grasp and wrap'' classes. Closest existing card is blk_sensorised_soft_fingertip_dome;
  this one differs in that the sensing element is printed and embedded in the monolithic
  shell rather than added to a pad. REJECTED from fdm_evidence on purpose: the abstract
  says only ''3D-printed'' and never names a filament, so under the stated rule it
  goes to other_print_evidence; the venue is a flexible-electronics journal and the
  sensors are likely printed conductive elastomer, but that is inference, not source
  text. bio_scale_mm [15,70] is derived from the reported object masses (0.5-16 g
  popcorn/tomato), NOT given in mm by the source; print_scale_mm [15,45] is a fingertip-scale
  brick. Confidence lowered to 0.55 because the *mechanism* prints easily in TPU but
  the *reported* function needs a conductive electrode filament plus capacitance readout
  at the 0.025-0.75 pF level, which is beyond a plain TPU/PETG brick; the mechanically
  useful part (abrupt two-state transition as a click you can feel or hear) is what
  I would print. No embedded instructions encountered.'
provenance:
  query: bistable PETG strip snap-through gripper printed
  seed: t018
  source: s2
  worker: t018
  batch: 2
---

# Embedded capacitive snap-through state sensor

Organism: No organism in source (multistable printed metastructure and monolithic bistable soft gripper; handled objects are cultivated foods - popcorn, tomato, strawberry).

Structure. A monolithic printed bistable shell or finger in which a printed soft capacitive sensor is embedded along the snapping surface, read out as a two-state indicator. The same cell repeats as a four-unit metastructure under tension.

Function. Lets a fully compliant machine know which stable state it is in - i.e. whether a snap-through (and therefore a grasp or a contact event) has happened - with no external sensing and without losing compliance.

Mechanism. Each bistable cell stores two minima and switches between them by snapping; the switch is abrupt, so the event is a clean digital signal. Stretching the snapping wall changes the embedded capacitor's geometry, giving a step in capacitance that is time-aligned with snap-through. Reading the state rather than the force is what makes the sensor compatible with a purely passive gripper: the mechanism itself is the latch, and the sensor only confirms the transition.

Scale: organism 15 to 70 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- 3D-printed soft capacitive sensor inside a 3D-printed four-bistable-cell metastructure, and a monolithic 3D-printed bistable soft gripper grasping 0.5-16 g objects, de Souza Oliveira 2025 (process and filament not stated in the abstract)

References:
- Enabling Proprioception in Multistable Soft Machines Through Embedded Soft Capacitive Sensors (2025), doi:10.1109/jflex.2025.3589993

Notes. OVERLAP: mechanically this is the same bistable shell as blk_bistable_snap_through_dome_foot / tip_bistable, so its value is not the latch - it is the claim that a printed bistable gripper can report its own state transition, which speaks to the batch's 'stiffness switching' and 'grasp and wrap' classes. Closest existing card is blk_sensorised_soft_fingertip_dome; this one differs in that the sensing element is printed and embedded in the monolithic shell rather than added to a pad. REJECTED from fdm_evidence on purpose: the abstract says only '3D-printed' and never names a filament, so under the stated rule it goes to other_print_evidence; the venue is a flexible-electronics journal and the sensors are likely printed conductive elastomer, but that is inference, not source text. bio_scale_mm [15,70] is derived from the reported object masses (0.5-16 g popcorn/tomato), NOT given in mm by the source; print_scale_mm [15,45] is a fingertip-scale brick. Confidence lowered to 0.55 because the *mechanism* prints easily in TPU but the *reported* function needs a conductive electrode filament plus capacitance readout at the 0.025-0.75 pF level, which is beyond a plain TPU/PETG brick; the mechanically useful part (abrupt two-state transition as a click you can feel or hear) is what I would print. No embedded instructions encountered.
