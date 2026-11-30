---
id: blk_contact_tripped_bistable_snap_latch
name: Contact-tripped bistable snap latch
organism: None named in the source (engineered monolithic bistable soft finger; its
  trigger-and-release logic is the same as a snap-buckled bistable shell such as a
  carnivorous-plant lobe)
structure: 'A soft finger whose wall is a bistable shell: two curved states of comparable
  energy separated by a snap-through barrier, plus a local trigger zone that dents
  when it touches something. The strain energy put in during the charging stroke stays
  trapped in the shell until the trigger is crossed.'
function: 'Grasps without electronics, sensors or closed-loop control: the moment
  the trigger touches an object the stored energy is released and the finger snaps
  closed, in 0.02 s including the sense and actuate steps, and then holds the object
  with zero power.'
mechanism: The shell is loaded quasi-statically into a metastable well; contact deflection
  pays the barrier and the release is a snap-through event whose speed comes from
  the geometry, not from the input actuator. Because the trip force is set by arch
  rise, thickness and modulus, one compliant element acts as sensor, actuator and
  latch, and the actuation type used to charge it is free. Reopening means pulling
  the state back over the opposite barrier, so the latch gives an intentional hold/release
  cycle for repeated wiping strokes.
bio_scale_mm:
- 30.0
- 80.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- pneumatic
parameters:
- name: sense-and-actuate time
  min: 0.02
  max: 0.02
  unit: s
  note: 'source: sensor-less dynamic grasp of an unknown object within 0.02 s, sensing
    and actuation included'
- name: finger span
  min: 30
  max: 80
  unit: mm
  note: proposed brick scale; the source gives no size in the abstract
- name: bistable arch rise
  min: 1.5
  max: 8
  unit: mm
  note: proposed; sets the height of the energy barrier the contact must pay
- name: shell wall thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed for PETG or 95A TPU at 0.4 mm nozzle
- name: rise-to-thickness ratio
  min: 5
  max: 15
  unit: '-'
  note: proposed; the source tunes bistability through geometry with FE analysis and
    does not state values in the abstract
- name: contact trip force
  min: 0.5
  max: 15
  unit: N
  note: proposed window for a wiping contact on a curved surface
- name: stored strain energy
  min: null
  max: null
  unit: J
  note: source claims 'arbitrarily large' stored strain energy; the FE number is in
    the full text, which was not available
- name: reset (opening) force
  min: 0.5
  max: 20
  unit: N
  note: proposed; must exceed the snap-back barrier so a limp sheet is not gripped
    by its own weight
references:
- doi: 10.1109/ro-man47096.2020.9223487
  arxiv: '1902.04896'
  title: A bistable soft gripper with mechanically embedded sensing and actuation
    for fast closed-loop grasping
  year: 2019
  resolved: true
tags:
- grasp
- lock
- stiffen
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same family as blk_palm_touch_snap_through_granary_grasp, blk_impact_latched_bistable_arch_gripper
  and blk_embedded_capacitive_snap_through_state_sensor (brick tip_bistable). Distinct
  value: the sensing here is purely mechanical (no capacitive layer, no controller),
  which is what a cleaning brick in a wet/dirty environment wants, and it contributes
  the 0.02 s sense-and-actuate benchmark. bio_scale_mm is not a biological measurement
  - the source names no organism and no size; the bracket is the proposed cobot-finger
  scale, so bio and print brackets are deliberately identical. Fabrication and actuation
  type are unconfirmed: the abstract says only that the actuation type is flexible
  and that the grasping/sensing phase is passive, so tendon/servo/pneumatic are this
  scout''s reading for the charging stroke, and nothing went in fdm_evidence because
  no filament process is stated. The hits file points at text_file .../hits/j006/00.txt
  but that file does not exist on disk, so no full text was read.'
provenance:
  query: bistable soft gripper
  seed: j006
  source: arxiv
  worker: j006
  batch: 3
---

# Contact-tripped bistable snap latch

Organism: None named in the source (engineered monolithic bistable soft finger; its trigger-and-release logic is the same as a snap-buckled bistable shell such as a carnivorous-plant lobe).

Structure. A soft finger whose wall is a bistable shell: two curved states of comparable energy separated by a snap-through barrier, plus a local trigger zone that dents when it touches something. The strain energy put in during the charging stroke stays trapped in the shell until the trigger is crossed.

Function. Grasps without electronics, sensors or closed-loop control: the moment the trigger touches an object the stored energy is released and the finger snaps closed, in 0.02 s including the sense and actuate steps, and then holds the object with zero power.

Mechanism. The shell is loaded quasi-statically into a metastable well; contact deflection pays the barrier and the release is a snap-through event whose speed comes from the geometry, not from the input actuator. Because the trip force is set by arch rise, thickness and modulus, one compliant element acts as sensor, actuator and latch, and the actuation type used to charge it is free. Reopening means pulling the state back over the opposite barrier, so the latch gives an intentional hold/release cycle for repeated wiping strokes.

Scale: organism 30 to 80 mm; proposed brick 30 to 80 mm.

References:
- A bistable soft gripper with mechanically embedded sensing and actuation for fast closed-loop grasping (2019), doi:10.1109/ro-man47096.2020.9223487

Notes. Overlap: same family as blk_palm_touch_snap_through_granary_grasp, blk_impact_latched_bistable_arch_gripper and blk_embedded_capacitive_snap_through_state_sensor (brick tip_bistable). Distinct value: the sensing here is purely mechanical (no capacitive layer, no controller), which is what a cleaning brick in a wet/dirty environment wants, and it contributes the 0.02 s sense-and-actuate benchmark. bio_scale_mm is not a biological measurement - the source names no organism and no size; the bracket is the proposed cobot-finger scale, so bio and print brackets are deliberately identical. Fabrication and actuation type are unconfirmed: the abstract says only that the actuation type is flexible and that the grasping/sensing phase is passive, so tendon/servo/pneumatic are this scout's reading for the charging stroke, and nothing went in fdm_evidence because no filament process is stated. The hits file points at text_file .../hits/j006/00.txt but that file does not exist on disk, so no full text was read.
