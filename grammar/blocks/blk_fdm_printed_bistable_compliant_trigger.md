---
id: blk_fdm_printed_bistable_compliant_trigger
name: FDM-printed bistable compliant trigger grasper
organism: none (monolithic compliant laparoscopic grasper; Two-Element Beam Constraint
  Model abstraction, no organism named in the source)
structure: 'A single printed body with three integrated parts: an I-beam-like compliant
  trigger that stores elastic energy, a compliant adaptive jaw pair, and a control
  push-rod coupling the two. No rigid links, pins or joints, so the whole device is
  one printed part.'
function: It opens and closes the jaws and then holds a stable grasp with no continuous
  user input, replacing the multi-link rigid mechanisms of industrial laparoscopic
  graspers.
mechanism: 'The trigger is synthesised with a Two-Element Beam Constraint Model so
  the deformation and stiffness of its I-beam-like elements store elastic energy while
  snap-through instability is deliberately suppressed in the trigger itself. Bistability
  sits at the device level: past the detent the jaw state is held without further
  input. The jaws grasp adaptively by elastic deformation only, and their opening/closing
  performance was verified by nonlinear FE analysis and experiment.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- monolithic fully compliant bistable laparoscopic grasper (trigger, push-rod and
  jaws), fused deposition 3D printing, filament and material not stated, Nellikkunnel
  & Kumar 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: trigger element web thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; no dimension in the abstract. Set so the I-beam-like element stores
    energy without snapping (the source's design goal)
- name: trigger beam length
  min: 20
  max: 60
  unit: mm
  note: proposed; scales the trigger stroke and the stored-energy capacity
- name: detent travel (bistable stroke)
  min: 2
  max: 10
  unit: mm
  note: proposed; the out-of-plane travel between the two held states
- name: jaw opening stroke
  min: 5
  max: 25
  unit: mm
  note: proposed; the source compares jaw opening and closing but gives no gape in
    the abstract
- name: push-rod length
  min: 60
  max: 200
  unit: mm
  note: proposed; the coupling shaft, which is what makes the geometry reach into
    a port or a gap
- name: printed wall count
  min: 1
  max: 4
  unit: perimeters
  note: 'proposed print setting: in a compliant print the perimeters carry the bending
    load, infill softens the element'
references:
- doi: 10.1115/1.4072356
  arxiv: '2603.18559'
  title: 'TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant
    laparoscopic grasper'
  year: 2026
  resolved: true
tags:
- grasp
- lock
- conform
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'Only hit in this seed that prints the bistable body itself by FDM, which is
  what gap 5 of the brief asks for (bistable strips with a printed build). The interesting
  transfer is the inverse of the usual snap-through brick: a compliant element tuned
  to store energy WITHOUT snapping (the trigger), paired with a second compliant element
  that does the adaptive closing. Closest existing bricks are blk_engage_disengage_bistable_arch_lock
  and blk_impact_latched_bistable_arch_gripper, so this is a merge/variant candidate,
  not a new family; it adds the printed-monolith evidence and the 2EBCM design route.
  Actuation is hand/push-rod in the source, which maps onto host_jaw or a tendon pull
  in a gripper brick, so it survives promotion criterion 2 (no pneumatics). print_scale_mm:
  30 mm is a trigger-and-jaw element for one finger, 90 mm is the trigger plus push-rod
  plus jaw as a wrist-mounted reach-in unit; nothing in the source gives the part
  size, so the range is proposed against a cobot finger. bio_scale_mm is [0,0] on
  purpose: no organism and no dimension appears in the abstract. Doubt: the filament
  is unnamed (the JMR paper says only fused deposition), so PETG or PLA is likely
  and TPU 95A would be too soft for a latching trigger; a coupon test should confirm
  the detent holds in PETG.'
provenance:
  query: snap-through gripper
  seed: t005
  source: arxiv
  worker: t005
  batch: 2
---

# FDM-printed bistable compliant trigger grasper

Organism: none (monolithic compliant laparoscopic grasper; Two-Element Beam Constraint Model abstraction, no organism named in the source).

Structure. A single printed body with three integrated parts: an I-beam-like compliant trigger that stores elastic energy, a compliant adaptive jaw pair, and a control push-rod coupling the two. No rigid links, pins or joints, so the whole device is one printed part.

Function. It opens and closes the jaws and then holds a stable grasp with no continuous user input, replacing the multi-link rigid mechanisms of industrial laparoscopic graspers.

Mechanism. The trigger is synthesised with a Two-Element Beam Constraint Model so the deformation and stiffness of its I-beam-like elements store elastic energy while snap-through instability is deliberately suppressed in the trigger itself. Bistability sits at the device level: past the detent the jaw state is held without further input. The jaws grasp adaptively by elastic deformation only, and their opening/closing performance was verified by nonlinear FE analysis and experiment.

Scale: organism 0 to 0 mm; proposed brick 30 to 90 mm.

FDM evidence:
- monolithic fully compliant bistable laparoscopic grasper (trigger, push-rod and jaws), fused deposition 3D printing, filament and material not stated, Nellikkunnel & Kumar 2026

References:
- TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant laparoscopic grasper (2026), doi:10.1115/1.4072356

Notes. Only hit in this seed that prints the bistable body itself by FDM, which is what gap 5 of the brief asks for (bistable strips with a printed build). The interesting transfer is the inverse of the usual snap-through brick: a compliant element tuned to store energy WITHOUT snapping (the trigger), paired with a second compliant element that does the adaptive closing. Closest existing bricks are blk_engage_disengage_bistable_arch_lock and blk_impact_latched_bistable_arch_gripper, so this is a merge/variant candidate, not a new family; it adds the printed-monolith evidence and the 2EBCM design route. Actuation is hand/push-rod in the source, which maps onto host_jaw or a tendon pull in a gripper brick, so it survives promotion criterion 2 (no pneumatics). print_scale_mm: 30 mm is a trigger-and-jaw element for one finger, 90 mm is the trigger plus push-rod plus jaw as a wrist-mounted reach-in unit; nothing in the source gives the part size, so the range is proposed against a cobot finger. bio_scale_mm is [0,0] on purpose: no organism and no dimension appears in the abstract. Doubt: the filament is unnamed (the JMR paper says only fused deposition), so PETG or PLA is likely and TPU 95A would be too soft for a latching trigger; a coupon test should confirm the detent holds in PETG.
