---
id: blk_sliding_actuator_carriage_on_rack_rails
name: Sliding actuator carriage on rack rails
organism: 'Serpentes (snake trunk: the vertebral column with its epaxial and hypaxial
  muscle bands, abstracted so that where the body bends becomes selectable); the source''s
  version is a robot carriage, no species measured'
structure: Two flexible toothed racks run the full length of a chain of passive links,
  passing through a groove in each link, fixed to the first link at the front and
  free at the rear. A small carriage carrying one or two gear motors and pinions rides
  the racks, with passive two-way wheels between the links and one motor unit bolted
  down at the tail.
function: It places a bending joint wherever the body needs one and can move that
  joint while the machine is running, so three motor units give the posture range
  of dozens of fixed joints; on a gripper it means the bend can be re-registered under
  the contact patch instead of being built permanently into the finger.
mechanism: Both carriage motors turning the same way push one rack forward and pull
  the other back, loading the racks across the carriage and producing an S-shaped
  bend at that point; turning them in opposite directions walks the carriage along
  the body without bending, and an encoder reads the rack length moved. Because position
  and curvature both come from rack travel, the body is modelled as a series of variable-length
  constant-curvature arcs, which lets one controller produce free serpentine paths
  and obstacle-aided pushing with the same hardware. The achieved joint pitch closes
  to 20 mm, giving over 20 degrees of freedom on a 1.3 kg untethered body powered
  at 7.6 W.
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- unstated-process 3D-printed passive links and joint units riding two flexible rack
  gears, Kanada et al. 2024 (arXiv 2411.13916)
actuation:
- servo
- passive
parameters:
- name: joint_spacing_mm
  min: 20
  max: 60
  unit: mm
  note: the source's shortest achieved spacing is 20 mm; 60 mm is my proposed upper
    bound for a finger-scale brick
- name: rack_count
  min: 2
  max: 2
  unit: count
  note: a paired push-pull rack is what lets the same carriage both walk and bend
- name: carriage_motor_count
  min: 1
  max: 2
  unit: count
  note: two in a repositionable unit, one fixed at the rear that synchronously turns
    both racks to support bending
- name: active_joint_units
  min: 3
  max: 3
  unit: count
  note: three units total, two repositionable plus one fixed, gave over 20 DoF
- name: link_groove_pitch_mm
  min: null
  max: null
  unit: mm
  note: the groove that lets each rack pass through a link; the numeric value was
    stripped from the fetched text
- name: body_mass_g
  min: 1300
  max: 1300
  unit: g
  note: 1.3 kg for the whole untethered robot, motors, battery and skin included
- name: skin_power_W
  min: 7.6
  max: 7.6
  unit: W
  note: 7.6 W delivered through the skin to the three carriages at once
- name: segment_arc_angle_deg
  min: null
  max: null
  unit: deg
  note: commanded from rack travel by the variable-length arc model; no fixed value
    in the source
references:
- doi: 10.1109/lra.2025.3555394
  arxiv: '2411.13916'
  title: Joint-repositionable Inner-wireless Planar Snake Robot
  year: 2024
  resolved: true
tags:
- reach
- wrap
- conform
- grasp
confidence: 0.55
status: rejected
restricted: false
notes: 'Overlap: the joint and carriage families - blk_printed_servo_carriage_for_smart_servo,
  blk_four_core_parallel_four_bar_carriage, blk_syngnathid_caudal_spine_sliding_joint,
  blk_variable_link_four_bar_transmission_stiffness_dial, and the vertebra/dxl_joint
  bricks. The new content is that the joint LOCATION along the chain becomes a runtime
  parameter carried on two continuous racks, and that one fixed end unit shares those
  racks so a single transmission gives both translation and bending; for a cleaning
  gripper that is a variable moment arm and a bend you can park under a concave surface.
  Print risk: printed rack-and-pinion backlash and rack buckling in tension, so I
  would preload the carriage with a spring and print racks in PETG rather than TPU.
  The source says only ''3D-printed'', never filament or FDM, so fdm_evidence is empty
  by rule and my confidence is judgment, not evidence. The same paper''s tetherless
  skin (a Galinstan-filled stretchable conductor threaded into knitted textile, acting
  as an inductive transmitter to three carriages) I deliberately did not card - it
  is not a print and the library already holds blk_enclosed_daisy_chain_cable_conduit_link
  and blk_cable_duct_inside_printed_finger_link for the tangle problem. bio_scale_mm
  is my estimate for a snake trunk segment spanning a few vertebrae. No embedded instructions
  found in the fetched text.'
provenance:
  query: snake skin robot
  seed: b031
  source: arxiv
  worker: b031
  batch: 3
---

# Sliding actuator carriage on rack rails

Organism: Serpentes (snake trunk: the vertebral column with its epaxial and hypaxial muscle bands, abstracted so that where the body bends becomes selectable); the source's version is a robot carriage, no species measured.

Structure. Two flexible toothed racks run the full length of a chain of passive links, passing through a groove in each link, fixed to the first link at the front and free at the rear. A small carriage carrying one or two gear motors and pinions rides the racks, with passive two-way wheels between the links and one motor unit bolted down at the tail.

Function. It places a bending joint wherever the body needs one and can move that joint while the machine is running, so three motor units give the posture range of dozens of fixed joints; on a gripper it means the bend can be re-registered under the contact patch instead of being built permanently into the finger.

Mechanism. Both carriage motors turning the same way push one rack forward and pull the other back, loading the racks across the carriage and producing an S-shaped bend at that point; turning them in opposite directions walks the carriage along the body without bending, and an encoder reads the rack length moved. Because position and curvature both come from rack travel, the body is modelled as a series of variable-length constant-curvature arcs, which lets one controller produce free serpentine paths and obstacle-aided pushing with the same hardware. The achieved joint pitch closes to 20 mm, giving over 20 degrees of freedom on a 1.3 kg untethered body powered at 7.6 W.

Scale: organism 15 to 60 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- unstated-process 3D-printed passive links and joint units riding two flexible rack gears, Kanada et al. 2024 (arXiv 2411.13916)

References:
- Joint-repositionable Inner-wireless Planar Snake Robot (2024), doi:10.1109/lra.2025.3555394

Notes. Overlap: the joint and carriage families - blk_printed_servo_carriage_for_smart_servo, blk_four_core_parallel_four_bar_carriage, blk_syngnathid_caudal_spine_sliding_joint, blk_variable_link_four_bar_transmission_stiffness_dial, and the vertebra/dxl_joint bricks. The new content is that the joint LOCATION along the chain becomes a runtime parameter carried on two continuous racks, and that one fixed end unit shares those racks so a single transmission gives both translation and bending; for a cleaning gripper that is a variable moment arm and a bend you can park under a concave surface. Print risk: printed rack-and-pinion backlash and rack buckling in tension, so I would preload the carriage with a spring and print racks in PETG rather than TPU. The source says only '3D-printed', never filament or FDM, so fdm_evidence is empty by rule and my confidence is judgment, not evidence. The same paper's tetherless skin (a Galinstan-filled stretchable conductor threaded into knitted textile, acting as an inductive transmitter to three carriages) I deliberately did not card - it is not a print and the library already holds blk_enclosed_daisy_chain_cable_conduit_link and blk_cable_duct_inside_printed_finger_link for the tangle problem. bio_scale_mm is my estimate for a snake trunk segment spanning a few vertebrae. No embedded instructions found in the fetched text.
