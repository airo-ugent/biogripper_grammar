---
id: blk_antagonistic_flexor_extensor_co
name: Antagonistic flexor-extensor co-contraction stiffening
organism: Mammalia (vertebrate antagonistic muscle pairs at a limb joint)
structure: A flexor group and an extensor group on opposite sides of one hinge, each
  joining the digit through its own tendon and series elastic, so the two torques
  can be summed or opposed at the joint. The printed counterpart is a two-motor joint
  whose stiffness is set by how the current is split between them.
function: Co-contraction raises joint stiffness and damping without changing posture,
  which steadies a limb during a fast push or a wipe and lets the same joint soften
  again for wrapping. Reciprocal release returns it to a low-impedance state for safe
  contact.
mechanism: Both actuators are torque-controlled from phase current through a low-ratio
  backdrivable train, so the commanded currents add at the joint and an impedance
  controller makes it behave as a virtual mass-spring-damper. In the antagonistic
  finger the two actuator torques are split by a differential that drives one joint
  with their sum and the other with their difference, so posture and stiffness come
  from the same pair of motors (Hu et al., as recounted in arXiv 2308.10409). The
  fluid version of the same principle reports an active low-frequency endpoint impedance
  range of 50 dB using direct-drive brushless motors with internal-pressure force
  feedback.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Majority-3D-printed quasi-direct-drive hand with differential gear trains, process
  and material not stated (Jay Best 2023, arXiv 2308.10409; Best and Fakhari 2024,
  arXiv 2405.18730)
actuation:
- servo
- hydraulic
- other
parameters:
- name: actuators per joint
  min: 2
  max: 2
  unit: '-'
  note: antagonistic pair; sum for one joint, difference for the next
- name: gear reduction
  min: 1
  max: 10
  unit: ratio
  note: quasi-direct-drive bound for usable current-to-torque control (arXiv 2308.10409)
- name: reported working reductions
  min: 4
  max: 9
  unit: ratio
  note: 4:1 linkage hand and 9:1 belt TriFinger, both backdrivable and current-torque
    controlled
- name: active impedance range
  min: 50
  max: 50
  unit: dB
  note: low-frequency endpoint Z-width with fluid actuators plus DD brushless motors
    (arXiv 2004.01269)
- name: passive (untuned) impedance
  min: 9.5
  max: 50.1
  unit: N/m
  note: floor of the range, motors unpowered (arXiv 2608.09198)
- name: joint pod envelope (motor diameter)
  min: 46.5
  max: 69
  unit: mm
  note: sizes the two opposing motor mounts (arXiv 2609.29031)
- name: control update rate
  min: 20
  max: 20
  unit: Hz
  note: policy rate used with the proprioceptive DD gripper; printed elasticity must
    not resonate below this
references:
- doi: null
  arxiv: '2308.10409'
  title: Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robot Hand
  year: 2023
  resolved: true
- doi: null
  arxiv: '2405.18730'
  title: Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robotic Hand
  year: 2024
  resolved: true
- doi: null
  arxiv: '2004.01269'
  title: Series Elastic Force Control for Soft Robotic Fluid Actuators
  year: 2020
  resolved: true
- doi: null
  arxiv: '2608.09198'
  title: Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical
    Interaction
  year: 2026
  resolved: true
tags:
- stiffen
- grasp
- conform
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps jamming_string and tip_bistable for the stiffness-switching class,
  but this is actuator-level stiffness switching rather than material or geometry
  jamming: nothing in the brick changes state, only the current split between two
  motors changes, so it can be retuned mid-wipe at the control rate. Overlaps dxl_joint
  as a second-servo variant of it. print_scale_mm spans one joint with two opposed
  motor mounts, derived from the 46.5-69 mm motor diameters in the sources. Confidence
  is mid: a printed compliant element in series plus two mounts prints easily in PETG
  with a TPU spring, but the sum-and-difference differential that makes the antagonism
  useful is the same FDM friction risk as the card-1 joint, and the 50 dB figure comes
  from a fluid-actuated gripper, not a printed one (the source says ''fluid-based''
  without naming pneumatic or hydraulic, so ''other'' is in actuation). No source
  here is anatomical; the antagonistic-pair description is my framing and bio_scale_mm
  is my estimate for a mammalian digit joint with its muscle-tendon pairs.'
provenance:
  query: direct drive gripper
  seed: s164
  source: arxiv
  worker: s164
  batch: 1
---

# Antagonistic flexor-extensor co-contraction stiffening

Organism: Mammalia (vertebrate antagonistic muscle pairs at a limb joint).

Structure. A flexor group and an extensor group on opposite sides of one hinge, each joining the digit through its own tendon and series elastic, so the two torques can be summed or opposed at the joint. The printed counterpart is a two-motor joint whose stiffness is set by how the current is split between them.

Function. Co-contraction raises joint stiffness and damping without changing posture, which steadies a limb during a fast push or a wipe and lets the same joint soften again for wrapping. Reciprocal release returns it to a low-impedance state for safe contact.

Mechanism. Both actuators are torque-controlled from phase current through a low-ratio backdrivable train, so the commanded currents add at the joint and an impedance controller makes it behave as a virtual mass-spring-damper. In the antagonistic finger the two actuator torques are split by a differential that drives one joint with their sum and the other with their difference, so posture and stiffness come from the same pair of motors (Hu et al., as recounted in arXiv 2308.10409). The fluid version of the same principle reports an active low-frequency endpoint impedance range of 50 dB using direct-drive brushless motors with internal-pressure force feedback.

Scale: organism 40 to 120 mm; proposed brick 50 to 110 mm.

Other print evidence (not FDM):
- Majority-3D-printed quasi-direct-drive hand with differential gear trains, process and material not stated (Jay Best 2023, arXiv 2308.10409; Best and Fakhari 2024, arXiv 2405.18730)

References:
- Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robot Hand (2023), arXiv:2308.10409
- Development of a Novel Impedance-Controlled Quasi-Direct-Drive Robotic Hand (2024), arXiv:2405.18730
- Series Elastic Force Control for Soft Robotic Fluid Actuators (2020), arXiv:2004.01269
- Ultra-Low-Impedance Robotic Gripper for High-Bandwidth and Transparent Physical Interaction (2026), arXiv:2608.09198

Notes. Overlaps jamming_string and tip_bistable for the stiffness-switching class, but this is actuator-level stiffness switching rather than material or geometry jamming: nothing in the brick changes state, only the current split between two motors changes, so it can be retuned mid-wipe at the control rate. Overlaps dxl_joint as a second-servo variant of it. print_scale_mm spans one joint with two opposed motor mounts, derived from the 46.5-69 mm motor diameters in the sources. Confidence is mid: a printed compliant element in series plus two mounts prints easily in PETG with a TPU spring, but the sum-and-difference differential that makes the antagonism useful is the same FDM friction risk as the card-1 joint, and the 50 dB figure comes from a fluid-actuated gripper, not a printed one (the source says 'fluid-based' without naming pneumatic or hydraulic, so 'other' is in actuation). No source here is anatomical; the antagonistic-pair description is my framing and bio_scale_mm is my estimate for a mammalian digit joint with its muscle-tendon pairs.
