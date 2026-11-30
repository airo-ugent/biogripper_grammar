---
id: blk_tpu_leaf_spring_impact_snap_through
name: TPU leaf-spring impact snap-through gripper
organism: none; engineered bistable trigger bar with two parallel leaf springs driving
  a six-panel enveloping gripper (origami-inspired, no biological model)
structure: Symmetric six-link cage of six isosceles-triangle panels joined by seven
  revolute joints and reduced to one DOF, with a central trigger bar held by two base-mounted
  leaf springs. A five-link intermediate mechanism (six revolute plus one prismatic
  joint) converts the bar's linear jump into rotation of the root joint.
function: 'For the device: contact with an object alone closes and latches the grip,
  and the closed state is held with zero energy input, so no timed control is needed.
  Release is a reverse push past the same instability.'
mechanism: Impact loads both leaf springs in bending until they pass their snap-through
  peak, where stored elastic energy releases and the bar jumps to the second stable
  position, swinging the panels closed. The stable positions need no energy to hold,
  so grasp force comes from spring stiffness and spacing rather than an actuator.
  Panel geometry fixes the closed state through theta2 = arccos((2b-2l)/2a), which
  sets the smallest object still fully enclosed.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- Gripper body and panels printed in PLA, the two leaf springs printed in TPU (Wang
  2025)
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: leaf_spring_t_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: spring thickness named as a key parameter for passive grasping; no numeric
    value in the source, range proposed for printed TPU
- name: spring_spacing_mm
  min: 10
  max: 40
  unit: mm
  note: centre distance between the two leaf springs, the other named key parameter;
    no value legible
- name: panel_edge_l_mm
  min: 20
  max: 60
  unit: mm
  note: o1-o2 link length of the panel cage; sets graspable object size, unreported
- name: trigger_travel_mm
  min: 3
  max: 12
  unit: mm
  note: linear stroke of the trigger bar through the snap peak, proposed
- name: closed_joint_angle_deg
  min: 45
  max: 120
  unit: deg
  note: from eq. (18); a and b are panel local coordinates
- name: facet_wall_mm
  min: 1.6
  max: 3.2
  unit: mm
  note: PLA panel wall, proposed; petg is the drop-in for a wiping tool
references:
- doi: 10.1007/978-981-96-0771-6_20
  arxiv: null
  title: Design and Analysis of an Origami-Inspired Gripper with Passive Bistable
    Grasping Capability
  year: 2025
  resolved: true
tags:
- grasp
- lock
- wrap
- conform
confidence: 0.75
status: parked
restricted: false
notes: 'The seed''s only printed FDM bistable gripper: PLA panels plus TPU leaf springs,
  validated passively grasping a flexible ball, a rigid ball and a toy doll. NO measured
  snap force, trigger force or snap time appears anywhere in the accessible text (it
  ends at the qualitative experiment), so all numbers above are proposals; the two
  named stiffness parameters are leaf-spring thickness and spring spacing. Kinematics:
  one DOF with theta1 = theta3 = theta6 and theta2 = theta4 = theta5 = theta7, so
  a single push path closes the cage. Disclosure on the evidence field: the paper
  says only ''3D printed using PLA'' and ''3D printed using TPU'' without naming FDM/FFF;
  PLA and TPU are filaments, so I kept it in fdm_evidence rather than discard the
  seed''s only filament build. Overlap: restates tip_bistable (flytrap snap) and the
  library''s push-triggered bistable helical origami coil; carded under the brief''s
  exception because it adds a printed PLA/TPU build and a linear-snap-to-rotary-wrap
  conversion stage the coil lacks. print_scale_mm chosen as a two-jaw module enveloping
  40-90 mm, matching the ball/toy captures and a cobot finger.'
provenance:
  query: bistable origami gripper printed
  seed: s018
  source: openalex
  worker: s018
  batch: 4
---

# TPU leaf-spring impact snap-through gripper

Organism: none; engineered bistable trigger bar with two parallel leaf springs driving a six-panel enveloping gripper (origami-inspired, no biological model).

Structure. Symmetric six-link cage of six isosceles-triangle panels joined by seven revolute joints and reduced to one DOF, with a central trigger bar held by two base-mounted leaf springs. A five-link intermediate mechanism (six revolute plus one prismatic joint) converts the bar's linear jump into rotation of the root joint.

Function. For the device: contact with an object alone closes and latches the grip, and the closed state is held with zero energy input, so no timed control is needed. Release is a reverse push past the same instability.

Mechanism. Impact loads both leaf springs in bending until they pass their snap-through peak, where stored elastic energy releases and the bar jumps to the second stable position, swinging the panels closed. The stable positions need no energy to hold, so grasp force comes from spring stiffness and spacing rather than an actuator. Panel geometry fixes the closed state through theta2 = arccos((2b-2l)/2a), which sets the smallest object still fully enclosed.

Scale: organism 40 to 90 mm; proposed brick 45 to 90 mm.

FDM evidence:
- Gripper body and panels printed in PLA, the two leaf springs printed in TPU (Wang 2025)

References:
- Design and Analysis of an Origami-Inspired Gripper with Passive Bistable Grasping Capability (2025), doi:10.1007/978-981-96-0771-6_20

Notes. The seed's only printed FDM bistable gripper: PLA panels plus TPU leaf springs, validated passively grasping a flexible ball, a rigid ball and a toy doll. NO measured snap force, trigger force or snap time appears anywhere in the accessible text (it ends at the qualitative experiment), so all numbers above are proposals; the two named stiffness parameters are leaf-spring thickness and spring spacing. Kinematics: one DOF with theta1 = theta3 = theta6 and theta2 = theta4 = theta5 = theta7, so a single push path closes the cage. Disclosure on the evidence field: the paper says only '3D printed using PLA' and '3D printed using TPU' without naming FDM/FFF; PLA and TPU are filaments, so I kept it in fdm_evidence rather than discard the seed's only filament build. Overlap: restates tip_bistable (flytrap snap) and the library's push-triggered bistable helical origami coil; carded under the brief's exception because it adds a printed PLA/TPU build and a linear-snap-to-rotary-wrap conversion stage the coil lacks. print_scale_mm chosen as a two-jaw module enveloping 40-90 mm, matching the ball/toy captures and a cobot finger.
