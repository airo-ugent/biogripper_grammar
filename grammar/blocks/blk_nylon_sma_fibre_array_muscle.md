---
id: blk_nylon_sma_fibre_array_muscle
name: Nylon-SMA fibre array muscle
organism: No organism cited; abstracts vertebrate skeletal-muscle fascicle arrays
  (nylon plies for strain, shape-memory-alloy fibres for load)
structure: A muscle-like bundle of parallel fibres laid up in plies, built as a composite
  of nylon fibres and shape-memory-alloy fibres so that one element contains both
  a high-stroke and a high-load constituent, driving a soft finger.
function: Acts as an artificial muscle for a soft finger that needs large deformation
  and high load at once, in a small cross-section and a compact package, and gives
  the finger variable stiffness while it pulls.
mechanism: 'Single fibres do not have both large strain and high load capacity, so
  the two fibre types are combined in one array: the nylon plies take up the deformation
  and the SMA fibres, contracted by resistive heating, carry the load. The required
  driving force was set backwards from the grasping force the soft finger had to produce,
  and the number of plies was then fixed by experiment rather than by a model.'
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- tendon
parameters:
- name: ply number
  min: null
  max: null
  unit: count
  note: the paper's design variable, set by experiment; value not in the abstract
- name: required driving force
  min: null
  max: null
  unit: N
  note: derived from the soft finger's grasping-force requirement; number not reported
- name: fibre diameter
  min: null
  max: null
  unit: mm
  note: not reported; sets stroke-to-load trade for a printed bundle guide
- name: SMA fill fraction
  min: null
  max: null
  unit: '%'
  note: not reported; the stiffness-versus-strain knob of the composite fibre
- name: muscle bundle length
  min: 60
  max: 150
  unit: mm
  note: 'ours, not the source''s: a finger-length actuator for a cobot gripper'
references:
- doi: 10.1080/01691864.2020.1738272
  arxiv: null
  title: Design of fibre array muscle for soft finger with variable stiffness based
    on nylon and shape memory alloy
  year: 2020
  resolved: true
tags:
- stiffen
- grasp
confidence: 0.3
status: verified
restricted: false
notes: 'OVERLAP: none of the existing bricks is an SMA or fibre-muscle actuator; it
  complements route and spool rather than duplicating them, and it is the only route
  in this seed to a stiffness switch without a vacuum line or a jamming cavity. Kept
  as a low-confidence card because it is fibre-based stiffness switching, which is
  the seed''s own phrase space, and because ''sma'' is otherwise unrepresented in
  the library. DOUBTS: abstract only, no open-access text in this batch; there is
  no reported geometry, no ply count, no force, no stiffness ratio and no prototype
  dimension, and nothing here states that anything was 3D printed at all, so both
  evidence lists are empty. The printable part is only the bundle guide and the finger
  it drives; the functional element is commercial nylon and SMA wire. Every parameter
  except the last is null, which means the curator should treat this as a lead to
  pull, not as a brick to draw. INSTRUCTIONS IN TEXT: none.'
provenance:
  query: fibre jamming variable stiffness finger
  seed: s034
  source: s2
  worker: s034
  batch: 1
---

# Nylon-SMA fibre array muscle

Organism: No organism cited; abstracts vertebrate skeletal-muscle fascicle arrays (nylon plies for strain, shape-memory-alloy fibres for load).

Structure. A muscle-like bundle of parallel fibres laid up in plies, built as a composite of nylon fibres and shape-memory-alloy fibres so that one element contains both a high-stroke and a high-load constituent, driving a soft finger.

Function. Acts as an artificial muscle for a soft finger that needs large deformation and high load at once, in a small cross-section and a compact package, and gives the finger variable stiffness while it pulls.

Mechanism. Single fibres do not have both large strain and high load capacity, so the two fibre types are combined in one array: the nylon plies take up the deformation and the SMA fibres, contracted by resistive heating, carry the load. The required driving force was set backwards from the grasping force the soft finger had to produce, and the number of plies was then fixed by experiment rather than by a model.

Scale: organism 10 to 80 mm; proposed brick 60 to 150 mm.

References:
- Design of fibre array muscle for soft finger with variable stiffness based on nylon and shape memory alloy (2020), doi:10.1080/01691864.2020.1738272

Notes. OVERLAP: none of the existing bricks is an SMA or fibre-muscle actuator; it complements route and spool rather than duplicating them, and it is the only route in this seed to a stiffness switch without a vacuum line or a jamming cavity. Kept as a low-confidence card because it is fibre-based stiffness switching, which is the seed's own phrase space, and because 'sma' is otherwise unrepresented in the library. DOUBTS: abstract only, no open-access text in this batch; there is no reported geometry, no ply count, no force, no stiffness ratio and no prototype dimension, and nothing here states that anything was 3D printed at all, so both evidence lists are empty. The printable part is only the bundle guide and the finger it drives; the functional element is commercial nylon and SMA wire. Every parameter except the last is null, which means the curator should treat this as a lead to pull, not as a brick to draw. INSTRUCTIONS IN TEXT: none.
