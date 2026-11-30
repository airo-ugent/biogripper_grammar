---
id: blk_one_tendon_wrap_and_shear_adhesive_grasp
name: One-tendon wrap-and-shear adhesive grasp
organism: Gekkonidae (geckos) toe roll-in; underactuated adhesive grippers (Hirano
  and Chen groups)
structure: Fingers on printed flexure hinges with adhesive pads on their inner faces,
  closed by one tendon; a linear spring-damper sits in the load path and the joints
  have adjustable stiffness, so the whole attach sequence is a single pull.
function: Lets a gripper close onto a smooth or curved object and switch its adhesion
  on in the same motion, removing the usual two-step press-then-shear routine and
  the complex activation mechanisms of earlier adhesive grippers. It also lets a free-flying
  arm land and perch on a flat panel without bouncing away.
mechanism: Tensioning the tendon wraps the fingers and simultaneously drags each pad
  tangentially across the surface, so normal contact and the shear that activates
  gecko adhesion happen together. The spring-damper holds the impact reaction low
  enough that the arm is not thrown off while the pads settle, and controllable joint
  stiffness fixes the posture while adhesion is loaded. Grasp force follows the adhesive
  contact area actually achieved, which the authors model and verify.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: finger length
  min: 40
  max: 90
  unit: mm
  note: proposed for a cobot fingertip; sources give no link lengths
- name: pad face width
  min: 8
  max: 25
  unit: mm
  note: proposed; adhesion scales with achieved contact area in the 2020 model
- name: approach velocity at touchdown
  min: 0
  max: 72.5
  unit: mm/s
  note: 'source: demonstrated perching limit (2024)'
- name: approach angle misalignment tolerated
  min: 0
  max: 33.0
  unit: deg
  note: 'source: demonstrated limit (2024)'
- name: hinge compliances per finger
  min: 1
  max: 3
  unit: count
  note: proposed; matches multi-joint underactuated wrap
- name: actuators for full attach
  min: 1
  max: 1
  unit: count
  note: 'source: single actuator, one-step attach and adhere (2020)'
references:
- doi: 10.1109/icra40945.2020.9196806
  arxiv: null
  title: Underactuated Gecko Adhesive Gripper for Simple and Versatile Grasp
  year: 2020
  resolved: true
- doi: 10.1109/icra57147.2024.10610685
  arxiv: null
  title: Autonomous Perching on Flat Surfaces for Free-Flying Robots with Gecko Adhesive
    Gripper
  year: 2024
  resolved: true
- doi: 10.22215/etd/2019-13643
  arxiv: null
  title: Design and Adaptive Control of a Tendon-Driven Manipulator for the Capture
    of Non-Cooperative Space Targets
  year: 2019
  resolved: true
tags:
- adhere
- wrap
- grasp
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_load_tensioned_passive_perching_grasp is the closest existing
  brick (impact-loaded perching); blk_gecko_toe_pad_self_peeling_release covers the
  release half; the mechanism shell itself is the flexure / route / spool families
  already in the library. print_scale_mm proposed for one printed finger of a cobot
  gripper; bio_scale_mm is a toe-pad level not reported by these sources. Kernot 2019
  is cited because the same one-tendon-plus-gecko-interface architecture needed adaptive
  control to overcome cable-sheath hysteresis, which is a warning for any printed
  tendon version: shear accuracy sets adhesion repeatability (its open-text file is
  front matter only, so no sizes or materials could be confirmed). No FDM evidence
  in any of the three sources.'
provenance:
  query: gecko adhesive tendon-driven gripper load sharing
  seed: g032
  source: s2
  worker: g032
  batch: 3
---

# One-tendon wrap-and-shear adhesive grasp

Organism: Gekkonidae (geckos) toe roll-in; underactuated adhesive grippers (Hirano and Chen groups).

Structure. Fingers on printed flexure hinges with adhesive pads on their inner faces, closed by one tendon; a linear spring-damper sits in the load path and the joints have adjustable stiffness, so the whole attach sequence is a single pull.

Function. Lets a gripper close onto a smooth or curved object and switch its adhesion on in the same motion, removing the usual two-step press-then-shear routine and the complex activation mechanisms of earlier adhesive grippers. It also lets a free-flying arm land and perch on a flat panel without bouncing away.

Mechanism. Tensioning the tendon wraps the fingers and simultaneously drags each pad tangentially across the surface, so normal contact and the shear that activates gecko adhesion happen together. The spring-damper holds the impact reaction low enough that the arm is not thrown off while the pads settle, and controllable joint stiffness fixes the posture while adhesion is loaded. Grasp force follows the adhesive contact area actually achieved, which the authors model and verify.

Scale: organism 8 to 30 mm; proposed brick 40 to 90 mm.

References:
- Underactuated Gecko Adhesive Gripper for Simple and Versatile Grasp (2020), doi:10.1109/icra40945.2020.9196806
- Autonomous Perching on Flat Surfaces for Free-Flying Robots with Gecko Adhesive Gripper (2024), doi:10.1109/icra57147.2024.10610685
- Design and Adaptive Control of a Tendon-Driven Manipulator for the Capture of Non-Cooperative Space Targets (2019), doi:10.22215/etd/2019-13643

Notes. Overlap: blk_load_tensioned_passive_perching_grasp is the closest existing brick (impact-loaded perching); blk_gecko_toe_pad_self_peeling_release covers the release half; the mechanism shell itself is the flexure / route / spool families already in the library. print_scale_mm proposed for one printed finger of a cobot gripper; bio_scale_mm is a toe-pad level not reported by these sources. Kernot 2019 is cited because the same one-tendon-plus-gecko-interface architecture needed adaptive control to overcome cable-sheath hysteresis, which is a warning for any printed tendon version: shear accuracy sets adhesion repeatability (its open-text file is front matter only, so no sizes or materials could be confirmed). No FDM evidence in any of the three sources.
