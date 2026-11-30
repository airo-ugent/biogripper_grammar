---
id: blk_spring_return_single_tendon_wrist
name: Spring-return single-tendon wrist
organism: Homo sapiens (wrist abductor-adductor muscle pair with passive ligamentous
  return)
structure: Human wrist abduction-adduction is a matched muscle-tendon pair spanning
  the joint, with passive ligament and capsular elasticity restoring neutral when
  both relax. The assistive devices studied here collapse that pair into one Bowden
  cable plus a spiral torsional (clock) spring, or one tendon plus a small extension
  spring at a knuckle module.
function: It supplies the return half of a bidirectional joint motion without a second
  actuator, and fixes a default posture while adding compliance at contact. Adding
  an active wrist abduction-adduction degree of freedom to a five-DoF exoskeleton
  cut spill incidence on a drinking task from 56% to 3% and raised scratching-task
  leveling success from 28% to 75% without lengthening the tasks.
mechanism: The spring passively tensions the cable so the line never goes slack, which
  removes the need for antagonistic actuation; pulling rotates the joint against the
  spring and releasing lets it wind back to neutral. Spring stiffness was chosen from
  kinematic and dynamic simulation of the required torque and then checked by testing
  three spring configurations on five participants across arm positions and loads,
  with the nominal configuration balancing range of motion, torque demand and repeatability.
  The same pattern returns a finger to neutral in Ruka-v2's abduction joint and is
  stated to reduce actuator count for bidirectional control.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Abduction knuckle module with tendon-driven adduction and extension-spring return,
  printed as part of the Ruka-v2 structure, process/filament not stated. Liu et al.
  2026
actuation:
- tendon
- passive
- servo
parameters:
- name: spring_configurations_tested
  min: 3
  max: 3
  unit: count
  note: three stiffness variants swapped on one prototype to cover user variability
    and modelling error
- name: pretension_so_cable_never_slacks
  min: null
  max: null
  unit: null
  note: design intent of the clock-spring preloading; no torque figure in the abstract
- name: return_spring_type
  min: null
  max: null
  unit: null
  note: spiral torsional (clock) spring in the exoskeleton, extension spring at the
    knuckle in Ruka-v2; a printed brick could substitute a printed leaf spring like
    brick `return_strip`
- name: rom_deg
  min: null
  max: null
  unit: deg
  note: improved wrist range of motion is reported qualitatively; no angle given for
    this module
- name: actuated_axes
  min: 1
  max: 1
  unit: count
  note: one cable per axis is the whole point; the second axis comes free from the
    spring
- name: stiffness_selection
  min: null
  max: null
  unit: null
  note: simulation-derived stiffness, then empirical trim - the parameter study a
    build123d template should sweep
references:
- doi: null
  arxiv: '2604.20893'
  title: Design, Modelling and Experimental Evaluation of a Tendon-driven Wrist Abduction-Adduction
    Mechanism for an upper limb exoskeleton
  year: 2026
  resolved: true
- doi: null
  arxiv: '2604.20898'
  title: A Tendon-Driven Wrist Abduction-Adduction Joint Improves Performance of a
    5 DoF Upper Limb Exoskeleton -- Implementation and Experimental Evaluation
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- conform
- reach
confidence: 0.65
status: merged
restricted: false
notes: 'Overlaps brick `return_strip` (extensor ligaments, no source card) and `route`.
  Both exoskeleton papers describe a functional prototype but never say 3D printed,
  so they are build evidence only and I left `other_print_evidence` to the Ruka-v2
  module; the biology framing is generic vertebrate antagonism plus passive elasticity,
  which is my attribution, not the sources''. Human anatomical sizes are not reported
  in any of these texts, so `bio_scale_mm` is an approximation of a wrist joint, flagged
  for the curator. Task-relevant: a half-DoF (one cable plus a spring) is the cheapest
  way to keep a wiping pad normal to a curved target on a 2-finger cobot gripper,
  and it halves the tendon count versus antagonistic pairs.'
provenance:
  query: tendon-driven wrist
  seed: s149
  source: arxiv
  worker: s149
  batch: 1
---

# Spring-return single-tendon wrist

Organism: Homo sapiens (wrist abductor-adductor muscle pair with passive ligamentous return).

Structure. Human wrist abduction-adduction is a matched muscle-tendon pair spanning the joint, with passive ligament and capsular elasticity restoring neutral when both relax. The assistive devices studied here collapse that pair into one Bowden cable plus a spiral torsional (clock) spring, or one tendon plus a small extension spring at a knuckle module.

Function. It supplies the return half of a bidirectional joint motion without a second actuator, and fixes a default posture while adding compliance at contact. Adding an active wrist abduction-adduction degree of freedom to a five-DoF exoskeleton cut spill incidence on a drinking task from 56% to 3% and raised scratching-task leveling success from 28% to 75% without lengthening the tasks.

Mechanism. The spring passively tensions the cable so the line never goes slack, which removes the need for antagonistic actuation; pulling rotates the joint against the spring and releasing lets it wind back to neutral. Spring stiffness was chosen from kinematic and dynamic simulation of the required torque and then checked by testing three spring configurations on five participants across arm positions and loads, with the nominal configuration balancing range of motion, torque demand and repeatability. The same pattern returns a finger to neutral in Ruka-v2's abduction joint and is stated to reduce actuator count for bidirectional control.

Scale: organism 30 to 60 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- Abduction knuckle module with tendon-driven adduction and extension-spring return, printed as part of the Ruka-v2 structure, process/filament not stated. Liu et al. 2026

References:
- Design, Modelling and Experimental Evaluation of a Tendon-driven Wrist Abduction-Adduction Mechanism for an upper limb exoskeleton (2026), arXiv:2604.20893
- A Tendon-Driven Wrist Abduction-Adduction Joint Improves Performance of a 5 DoF Upper Limb Exoskeleton -- Implementation and Experimental Evaluation (2026), arXiv:2604.20898
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlaps brick `return_strip` (extensor ligaments, no source card) and `route`. Both exoskeleton papers describe a functional prototype but never say 3D printed, so they are build evidence only and I left `other_print_evidence` to the Ruka-v2 module; the biology framing is generic vertebrate antagonism plus passive elasticity, which is my attribution, not the sources'. Human anatomical sizes are not reported in any of these texts, so `bio_scale_mm` is an approximation of a wrist joint, flagged for the curator. Task-relevant: a half-DoF (one cable plus a spring) is the cheapest way to keep a wiping pad normal to a curved target on a 2-finger cobot gripper, and it halves the tendon count versus antagonistic pairs.
