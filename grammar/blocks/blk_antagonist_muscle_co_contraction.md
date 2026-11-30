---
id: blk_antagonist_muscle_co_contraction
name: Antagonist muscle co-contraction stiffening
organism: Vertebrata (joint antagonistic muscle pairs, abstracted)
structure: Two opposing tendon sets run the length of a flexible column or joint and
  are anchored at both ends, with an elastic element at each joint biasing it back
  to rest; in the animal these are the flexor and extensor sheets on either side of
  a joint, and in the robot they are motorised linear rails with load cells, sometimes
  with air pressure in the core as well.
function: The animal holds any posture and raises joint stiffness simply by firing
  both muscle sets at once, without moving, and relaxes them to become compliant again.
mechanism: 'Co-contraction puts both lines in tension, so deflecting the column stretches
  a taut line while the other can only slacken: net bending stiffness follows the
  common tension over a wide range, and internal pressure stiffens the core further.
  A beam-mechanics model tracks the stiffness levels and the tip force against the
  environment. Switching stiffness between segments is also an actuation trick: three
  stiffenable segments were steered in a plane by a single tendon pair, with a multibody
  model matching the real arm to under 3 percent position error.'
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- host_jaw
parameters:
- name: tendon_pairs
  min: 1.0
  max: 2.0
  unit: null
  note: one antagonistic pair can drive a whole multi-segment arm if stiffness is
    switched per segment
- name: stiffenable_segments
  min: 3.0
  max: 3.0
  unit: null
  note: 'Wockenfuß et al. 2022: three particle-jamming backbone segments'
- name: joint_sweep_deg
  min: 0.0
  max: 75.0
  unit: deg
  note: per-joint operating angle reported for a comparable tendon-driven soft finger
- name: bias_spring_N_per_mm
  min: 0.8
  max: 1.8
  unit: N/mm
  note: return spring graded distal to proximal (DIP 0.8, PIP 1.2, MP 1.8) so the
    finger curls from the root first
- name: pulley_radius_mm
  min: 5.0
  max: 5.0
  unit: mm
  note: joint pulley radius setting tendon force to torque
- name: kinematic_error_pct
  min: 0.0
  max: 3.0
  unit: '%'
  note: multibody (rigid bodies plus rotational springs) forward-kinematics position
    error under gravity, better than a constant-curvature model
references:
- doi: 10.1109/iros.2018.8593674
  arxiv: null
  title: Static Kinematics for an Antagonistically Actuated Robot Based on a Beam-Mechanics-Based
    Model
  year: 2018
  resolved: true
- doi: 10.1109/lra.2022.3149031
  arxiv: null
  title: Design, Modeling and Validation of a Tendon-Driven Soft Continuum Robot for
    Planar Motion Based on Variable Stiffness Structures
  year: 2022
  resolved: true
- doi: 10.1088/0964-1726/20/10/105015
  arxiv: null
  title: Design of a variable-stiffness robotic hand using pneumatic soft rubber actuators
  year: 2011
  resolved: true
- doi: 10.3390/robotics12050128
  arxiv: null
  title: Tendon-Driven Variable-Stiffness Pneumatic Soft Gripper Robot
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- reach
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Cheapest stiffness switch for our architecture: the host jaw already tensions
  the flexor line, so a printed elastic antagonist gives co-contraction for free -
  no vacuum pump, no extra motor, and stiffness rises with grip force exactly where
  a scraping task needs it. Overlaps: return_strip is the elastic element used here
  as a parameter, route is the tendon routing, dxl_wrist and wrist are the mounts,
  and log_spiral covers continuum geometry rather than its stiffening. Abstraction
  warning: these sources describe engineered antagonistic tendon-plus-pneumatic stacks
  and do not name antagonist muscles, which is standard vertebrate limb physiology
  I am mapping onto; bio scale is general knowledge, and the printed 25-60 mm is a
  wrist-sized choice. Evidence gaps: Stilli et al. 2018 report ''variable stiffness
  values'' with no range in the abstract, so treat the range as unquantified, and
  Wockenfuß et al. 2022 reach the low actuator count with particle jamming (vacuum),
  which is the part we would replace with the tendon-compression or layer route.'
provenance:
  query: variable stiffness mechanism tendon-driven soft robot
  seed: s043
  source: s2
  worker: s043
  batch: 1
---

# Antagonist muscle co-contraction stiffening

Organism: Vertebrata (joint antagonistic muscle pairs, abstracted).

Structure. Two opposing tendon sets run the length of a flexible column or joint and are anchored at both ends, with an elastic element at each joint biasing it back to rest; in the animal these are the flexor and extensor sheets on either side of a joint, and in the robot they are motorised linear rails with load cells, sometimes with air pressure in the core as well.

Function. The animal holds any posture and raises joint stiffness simply by firing both muscle sets at once, without moving, and relaxes them to become compliant again.

Mechanism. Co-contraction puts both lines in tension, so deflecting the column stretches a taut line while the other can only slacken: net bending stiffness follows the common tension over a wide range, and internal pressure stiffens the core further. A beam-mechanics model tracks the stiffness levels and the tip force against the environment. Switching stiffness between segments is also an actuation trick: three stiffenable segments were steered in a plane by a single tendon pair, with a multibody model matching the real arm to under 3 percent position error.

Scale: organism 30 to 150 mm; proposed brick 25 to 60 mm.

References:
- Static Kinematics for an Antagonistically Actuated Robot Based on a Beam-Mechanics-Based Model (2018), doi:10.1109/iros.2018.8593674
- Design, Modeling and Validation of a Tendon-Driven Soft Continuum Robot for Planar Motion Based on Variable Stiffness Structures (2022), doi:10.1109/lra.2022.3149031
- Design of a variable-stiffness robotic hand using pneumatic soft rubber actuators (2011), doi:10.1088/0964-1726/20/10/105015
- Tendon-Driven Variable-Stiffness Pneumatic Soft Gripper Robot (2023), doi:10.3390/robotics12050128

Notes. Cheapest stiffness switch for our architecture: the host jaw already tensions the flexor line, so a printed elastic antagonist gives co-contraction for free - no vacuum pump, no extra motor, and stiffness rises with grip force exactly where a scraping task needs it. Overlaps: return_strip is the elastic element used here as a parameter, route is the tendon routing, dxl_wrist and wrist are the mounts, and log_spiral covers continuum geometry rather than its stiffening. Abstraction warning: these sources describe engineered antagonistic tendon-plus-pneumatic stacks and do not name antagonist muscles, which is standard vertebrate limb physiology I am mapping onto; bio scale is general knowledge, and the printed 25-60 mm is a wrist-sized choice. Evidence gaps: Stilli et al. 2018 report 'variable stiffness values' with no range in the abstract, so treat the range as unquantified, and Wockenfuß et al. 2022 reach the low actuator count with particle jamming (vacuum), which is the part we would replace with the tendon-compression or layer route.
