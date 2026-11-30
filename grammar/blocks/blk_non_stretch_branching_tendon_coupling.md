---
id: blk_non_stretch_branching_tendon_coupling
name: Non-stretch branching tendon coupling
organism: Homo sapiens (human finger extensor mechanism, with lumbrical lying between
  the branches)
structure: Inextensible branching tendons tie the finger joints into one network,
  with the lumbrical muscle sitting between the branches. The robotic finger reproduces
  this by rearranging the tendon layout and adding a mechanism whose effective moment
  arm changes with joint angle, like the anatomical one.
function: One tendon command produces coordinated multi-joint motion, so the finger
  closes onto a shape without per-joint control, and independent joint control can
  be recovered when the task needs it. It also removes the awkward lumbrical-between-tendons
  routing problem in a buildable way.
mechanism: 'Branching inextensible tendons act as a holonomic constraint; a virtual
  tendon Jacobian maps imposed tendon excursions onto joint motion, so the mechanism''s
  degrees of freedom are virtually reduced and a known pose predicts the excursions.
  That constraint state is not permanent: external force can lose it, and it can be
  restored by hand by adjusting tendon forces, which makes tension, not geometry,
  the thing that selects which virtual DOF are live. Because the anatomical moment
  arms vary nonlinearly with joint angle, the printed routing surface must be cammed
  rather than a circular pulley.'
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: joints coupled by one line
  min: 2
  max: 3
  unit: count
  note: DIP, PIP and MCP in the 4-DOF finger model
- name: finger DOF
  min: 3
  max: 4
  unit: '-'
  note: DIP and PIP hinges plus a 2-DOF saddle MCP (Hu 2014)
- name: moment arm travel over flexion
  min: 3
  max: 10
  unit: mm
  note: anatomical arms change nonlinearly with joint angle; cam design target
- name: pretension window for coupling
  min: 1
  max: 10
  unit: N
  note: design target; sources state coupling is set by adjusting tendon forces
- name: slack that releases the coupling
  min: 0.3
  max: 2
  unit: mm
  note: external force can drop the reduced-DOF state
- name: working line load
  min: 19
  max: 29
  unit: N
  note: measured finger extensor tension range (Ketchum, in Griffin 2012)
- name: tendon branches per side
  min: 2
  max: 5
  unit: count
  note: network topology, design value
references:
- doi: 10.1177/0278364913518357
  arxiv: null
  title: Development of a tendon-driven robotic finger for an anthropomorphic robotic
    hand
  year: 2014
  resolved: true
- doi: 10.1088/1748-3190/abc6b5
  arxiv: null
  title: A four-tendon robotic finger with tendon transmission inspired by the human
    extensor mechanism
  year: 2020
  resolved: true
- doi: 10.1371/journal.pone.0094533
  arxiv: null
  title: Biomechanical Analysis of the Human Finger Extensor Mechanism during Isometric
    Pressing
  year: 2014
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps route and spool (pretension control needs a tunable spool brick,
  which the library has) and sits next to ratchet and jamming_string: this is selectable
  kinematic coupling, not passive locking or tunable stiffness, which is the new capability.
  Shirafuji and co-workers built a prototype to confirm the motion but the abstract
  does not say how it was fabricated, so no print evidence is claimed. bio_scale_mm
  is the whole finger tendon network (adult finger about 70-100 mm); print_scale is
  a full printed finger with cammed routing on the proximal segment. Confidence is
  lower than the joint bricks because the switching behaviour depends on tension control,
  not just on geometry.'
provenance:
  query: human finger extensor mechanism tendon
  seed: s173
  source: openalex
  worker: s173
  batch: 1
---

# Non-stretch branching tendon coupling

Organism: Homo sapiens (human finger extensor mechanism, with lumbrical lying between the branches).

Structure. Inextensible branching tendons tie the finger joints into one network, with the lumbrical muscle sitting between the branches. The robotic finger reproduces this by rearranging the tendon layout and adding a mechanism whose effective moment arm changes with joint angle, like the anatomical one.

Function. One tendon command produces coordinated multi-joint motion, so the finger closes onto a shape without per-joint control, and independent joint control can be recovered when the task needs it. It also removes the awkward lumbrical-between-tendons routing problem in a buildable way.

Mechanism. Branching inextensible tendons act as a holonomic constraint; a virtual tendon Jacobian maps imposed tendon excursions onto joint motion, so the mechanism's degrees of freedom are virtually reduced and a known pose predicts the excursions. That constraint state is not permanent: external force can lose it, and it can be restored by hand by adjusting tendon forces, which makes tension, not geometry, the thing that selects which virtual DOF are live. Because the anatomical moment arms vary nonlinearly with joint angle, the printed routing surface must be cammed rather than a circular pulley.

Scale: organism 70 to 100 mm; proposed brick 60 to 130 mm.

References:
- Development of a tendon-driven robotic finger for an anthropomorphic robotic hand (2014), doi:10.1177/0278364913518357
- A four-tendon robotic finger with tendon transmission inspired by the human extensor mechanism (2020), doi:10.1088/1748-3190/abc6b5
- Biomechanical Analysis of the Human Finger Extensor Mechanism during Isometric Pressing (2014), doi:10.1371/journal.pone.0094533

Notes. Overlaps route and spool (pretension control needs a tunable spool brick, which the library has) and sits next to ratchet and jamming_string: this is selectable kinematic coupling, not passive locking or tunable stiffness, which is the new capability. Shirafuji and co-workers built a prototype to confirm the motion but the abstract does not say how it was fabricated, so no print evidence is claimed. bio_scale_mm is the whole finger tendon network (adult finger about 70-100 mm); print_scale is a full printed finger with cammed routing on the proximal segment. Confidence is lower than the joint bricks because the switching behaviour depends on tension control, not just on geometry.
