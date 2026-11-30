---
id: blk_applicator_plus_squeegee_compliant_head
name: Applicator plus squeegee compliant head
organism: none (window-cleaning robot end effector; combined applicator and squeegee
  head)
structure: One cleaning head that carries both a wetted applicator and a squeegee
  blade, built into a compliant datuming head, on a dedicated XYZR robot fed by a
  roof-mounted gantry carrier and driven from a PC with a motion-control card.
function: Performs the two-stage window wipe - apply cleaning fluid with the applicator,
  remove it with the blade - without spilling fluid onto the facade or onto panes
  already cleaned, and locates the pane before wiping so no tool change is needed
  between datuming and wiping.
mechanism: The head's compliance lets the tool float onto glass whose position is
  only known roughly, so a constant normal load is held by the mechanical compliance
  plus force feedback while the robot tracks the pane; the applicator stage leaves
  a fluid film and the blade stage gathers it along a line, repeated as adjacent passes.
  Simulation, not experiment, established that the load, sensing and compliance budget
  is feasible for one head.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: cleaning_stages_in_one_head
  min: 2
  max: 2
  unit: count
  note: applicator then squeegee, no tool change; the head also doubles as the datuming
    probe
- name: robot_axes
  min: 4
  max: 4
  unit: axes
  note: XYZR
- name: head_compliance
  min: null
  max: null
  unit: null
  note: compliant head is the load-bearing idea; no stiffness, deflection or travel
    reported
- name: normal_force_setpoint
  min: null
  max: null
  unit: N
  note: NOT MEASURED - force and compliance control listed as a requirement, values
    only in simulation
- name: tool_face_width_mm
  min: null
  max: null
  unit: mm
  note: not reported
- name: tool_swap_time_saved
  min: null
  max: null
  unit: s
  note: not reported; the stated advantage is eliminating tool changes between datuming
    and wiping
references:
- doi: 10.1109/acc.1994.751894
  arxiv: null
  title: Robot control system for window cleaning
  year: 2005
  resolved: true
tags:
- wipe
- clean
- conform
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract only - no full text available for this hit, and the studies are simulations,
  so no measurement exists to quote; every parameter I could not source is null and
  bio_scale_mm is [0, 0] rather than an invented size. Year 2005 is what OpenAlex
  returns for this IEEE record; the DOI string carries 1994 and an Elsevier book chapter
  of the same title and authors (doi 10.1016/b978-0-444-82044-0.50085-0, 1994, empty
  abstract) is the same work, so this is a 1994 conference paper. No print evidence
  of any kind. The brick lesson is that a soft element can replace active force control:
  a TPU blade or pad deflects into a datum, so one printed tip does both the wetting
  and the squeegeeing on a curved or concave panel - which is the point where a rigid
  blade loses contact. Overlap: pad_plain (TPU face over a rigid jaw) and pad_bristle
  for the applicator side, and the blade side restates the wiping lip of this seed''s
  rocket-blade card; no snap mechanism, so nothing duplicates tip_bistable. print_scale_mm
  60-140 mm: sized to cover a fingertip plus the jaw behind it, so a flip or dual-face
  head could carry both elements; no scale in the source to copy.'
provenance:
  query: squeegee blade wiping
  seed: rp010a
  source: openalex
  worker: rp010a
  batch: 4
---

# Applicator plus squeegee compliant head

Organism: none (window-cleaning robot end effector; combined applicator and squeegee head).

Structure. One cleaning head that carries both a wetted applicator and a squeegee blade, built into a compliant datuming head, on a dedicated XYZR robot fed by a roof-mounted gantry carrier and driven from a PC with a motion-control card.

Function. Performs the two-stage window wipe - apply cleaning fluid with the applicator, remove it with the blade - without spilling fluid onto the facade or onto panes already cleaned, and locates the pane before wiping so no tool change is needed between datuming and wiping.

Mechanism. The head's compliance lets the tool float onto glass whose position is only known roughly, so a constant normal load is held by the mechanical compliance plus force feedback while the robot tracks the pane; the applicator stage leaves a fluid film and the blade stage gathers it along a line, repeated as adjacent passes. Simulation, not experiment, established that the load, sensing and compliance budget is feasible for one head.

Scale: organism 0 to 0 mm; proposed brick 60 to 140 mm.

References:
- Robot control system for window cleaning (2005), doi:10.1109/acc.1994.751894

Notes. Abstract only - no full text available for this hit, and the studies are simulations, so no measurement exists to quote; every parameter I could not source is null and bio_scale_mm is [0, 0] rather than an invented size. Year 2005 is what OpenAlex returns for this IEEE record; the DOI string carries 1994 and an Elsevier book chapter of the same title and authors (doi 10.1016/b978-0-444-82044-0.50085-0, 1994, empty abstract) is the same work, so this is a 1994 conference paper. No print evidence of any kind. The brick lesson is that a soft element can replace active force control: a TPU blade or pad deflects into a datum, so one printed tip does both the wetting and the squeegeeing on a curved or concave panel - which is the point where a rigid blade loses contact. Overlap: pad_plain (TPU face over a rigid jaw) and pad_bristle for the applicator side, and the blade side restates the wiping lip of this seed's rocket-blade card; no snap mechanism, so nothing duplicates tip_bistable. print_scale_mm 60-140 mm: sized to cover a fingertip plus the jaw behind it, so a flip or dual-face head could carry both elements; no scale in the source to copy.
