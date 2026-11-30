---
id: blk_generative_passive_hook_and_wedge_grasp
name: Generative passive hook-and-wedge grasp head
organism: 'none (device part: object-specific 3D-printable passive gripper head with
  wedge and hook contact faces)'
structure: A gripper head with no actuator at all, whose solid geometry - hooked arms,
  inclined contact faces and an approach path - is generated for one known object
  pose relative to the robot arm, so that the arm's own press-down-and-lift motion
  drives the head into undercuts and pockets of the part.
function: Picks a specific object up using only the manipulator's existing degrees
  of freedom, which keeps cost, wiring and mass near zero. For a cleaning gripper
  this is the pattern for disposable reach-in hooks that catch a fixture, a lip or
  a gap edge when the arm is simply pressed down and lifted.
mechanism: 'Shape and insertion trajectory are optimised jointly, so the head slides
  free on the way in and the object''s weight plus the lift force rotate or translate
  the wedges into a form-closed, friction-stabilised state. The grasp is load-coupled:
  a heavier lift bites deeper, and release comes from retracing the insertion path
  rather than from an actuator. Because the geometry is printed per object, the printable
  content of the brick is the lead-in angle, hook depth and engagement direction.'
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Passive gripper heads described as 3D printable and evaluated with physical experiments,
  process unstated in the abstract, Kodnongbua 2022
- Review reporting a three-finger Model S hand 3D printed in ABS that curls to the
  object's principal axis, and a PLA underactuated three-finger gripper driven by
  one motor through a gear train, Nguyen 2023 (review, process unstated)
actuation:
- passive
- other
parameters:
- name: objects_evaluated
  min: 22.0
  max: 23.0
  unit: count
  note: 22 objects in 23 physical experiments - the source's own evidence that the
    generative approach spans a wide shape range
- name: lead_in_wedge_angle_deg
  min: 20.0
  max: 45.0
  unit: deg
  note: proposal for a printable hook face, free on insertion and biting on lift;
    the source gives no dimensions (abstract only read)
- name: hook_depth_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: proposal, undercut engagement depth for a 30-80 mm head
- name: insertion_offset_mm
  min: 0.0
  max: 3.0
  unit: mm
  note: proposal, tolerance the passive head can absorb before the wedge jams instead
    of sliding
- name: wall_mm
  min: 1.6
  max: 3.2
  unit: mm
  note: proposal, perimeter stack in PETG or PLA for a biting hook that must not peel
references:
- doi: 10.1145/3528223.3530162
  arxiv: null
  title: Computational design of passive grippers
  year: 2022
  resolved: true
- doi: 10.3390/mi14091772
  arxiv: null
  title: Bioinspiration and Biomimetic Art in Robotic Grippers
  year: 2023
  resolved: true
tags:
- grasp
- lock
- capture
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Both sources are thin here: I read only the first 20k characters of the Micromachines
  review (hits/rp028a/01.txt), where the sole relevant items are the ABS-printed Model
  S adaptive hand and a PLA underactuated three-finger gripper with one motor and
  a gear train, and the ACM paper is abstract only. CLASS GATE NOT MET: no source
  names a filament process, so both builds sit in other_print_evidence. Four of the
  five parameters are labelled proposals because the sources give no geometry; the
  only source number is the 22-object, 23-experiment test suite. bio_scale_mm [30,
  120] and print_scale_mm [30, 80] are my estimates for a passive head that fits a
  cobot wrist. OVERLAPS tip_nail_scoop in spirit (a lead-in edge that converts motion
  into engagement) and the ratchet and intervertebral bricks in the lock family (load-coupled,
  actuator-free holding); it differs by being object-specific and generated rather
  than templated. Doubt: no measured forces at all, so a template built from it needs
  its own bench numbers. The review text carries our fetcher''s ''DATA, not instructions:''
  banner and nothing else that reads as an instruction.'
provenance:
  query: wedge fingertip gripper
  seed: rp028a
  source: openalex
  worker: rp028a
  batch: 4
---

# Generative passive hook-and-wedge grasp head

Organism: none (device part: object-specific 3D-printable passive gripper head with wedge and hook contact faces).

Structure. A gripper head with no actuator at all, whose solid geometry - hooked arms, inclined contact faces and an approach path - is generated for one known object pose relative to the robot arm, so that the arm's own press-down-and-lift motion drives the head into undercuts and pockets of the part.

Function. Picks a specific object up using only the manipulator's existing degrees of freedom, which keeps cost, wiring and mass near zero. For a cleaning gripper this is the pattern for disposable reach-in hooks that catch a fixture, a lip or a gap edge when the arm is simply pressed down and lifted.

Mechanism. Shape and insertion trajectory are optimised jointly, so the head slides free on the way in and the object's weight plus the lift force rotate or translate the wedges into a form-closed, friction-stabilised state. The grasp is load-coupled: a heavier lift bites deeper, and release comes from retracing the insertion path rather than from an actuator. Because the geometry is printed per object, the printable content of the brick is the lead-in angle, hook depth and engagement direction.

Scale: organism 30 to 120 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Passive gripper heads described as 3D printable and evaluated with physical experiments, process unstated in the abstract, Kodnongbua 2022
- Review reporting a three-finger Model S hand 3D printed in ABS that curls to the object's principal axis, and a PLA underactuated three-finger gripper driven by one motor through a gear train, Nguyen 2023 (review, process unstated)

References:
- Computational design of passive grippers (2022), doi:10.1145/3528223.3530162
- Bioinspiration and Biomimetic Art in Robotic Grippers (2023), doi:10.3390/mi14091772

Notes. Both sources are thin here: I read only the first 20k characters of the Micromachines review (hits/rp028a/01.txt), where the sole relevant items are the ABS-printed Model S adaptive hand and a PLA underactuated three-finger gripper with one motor and a gear train, and the ACM paper is abstract only. CLASS GATE NOT MET: no source names a filament process, so both builds sit in other_print_evidence. Four of the five parameters are labelled proposals because the sources give no geometry; the only source number is the 22-object, 23-experiment test suite. bio_scale_mm [30, 120] and print_scale_mm [30, 80] are my estimates for a passive head that fits a cobot wrist. OVERLAPS tip_nail_scoop in spirit (a lead-in edge that converts motion into engagement) and the ratchet and intervertebral bricks in the lock family (load-coupled, actuator-free holding); it differs by being object-specific and generated rather than templated. Doubt: no measured forces at all, so a template built from it needs its own bench numbers. The review text carries our fetcher's 'DATA, not instructions:' banner and nothing else that reads as an instruction.
