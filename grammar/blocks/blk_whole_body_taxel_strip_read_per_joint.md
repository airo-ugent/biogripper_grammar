---
id: blk_whole_body_taxel_strip_read_per_joint
name: Whole-body taxel strip read per joint
organism: Serpentes (snake trunk skin between adjacent ventral scutes, where body-surface
  contact is detected); the source's version is 207 virtual normal-pressure taxels
  on the COBRA robot
structure: Normal-pressure taxels spread evenly over every link of an articulated
  body, 207 of them along an 11-joint chain whose identical 1-DoF modules alternate
  their axes perpendicularly, grouped so that each joint's controller sees only the
  taxels on the two links that flank it.
function: The body feels where and how hard it is being pressed, so it can infer roughness
  and slope from the contact pattern and switch gait - sidewinding on a slope, rolling
  on smooth ground - instead of ploughing blindly, and shift load off a jammed segment
  before damaging itself.
mechanism: 'Each joint carries a small local selector that turns a one-second window
  of its own few taxel readings into a hard one-hot pick from a pre-trained gait library.
  A soft weighted mixture failed: the selectors converged on the average of all gaits
  and stopped using touch, so the discrete choice is load-bearing. Global coherence
  comes from training with a centralised critic over all sensors while executing only
  on local signals, which is what keeps the per-brick channel count small.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: taxels_per_brick
  min: 12
  max: 20
  unit: count
  note: my arithmetic from 207 taxels over 11 joint modules, about 19 per module reading
    two adjacent links
- name: taxel_pitch_mm
  min: 5
  max: 15
  unit: mm
  note: my proposal for a printed pocket array on a fingertip or segment
- name: local_neighbourhood_links
  min: 2
  max: 2
  unit: count
  note: each selector reads only the two links flanking its joint, which bounds the
    harness per brick
- name: joint_axis_index_deg
  min: 90
  max: 90
  unit: deg
  note: identical 1-DoF modules inter-placed perpendicularly along the chain
- name: modules_in_chain
  min: 11
  max: 11
  unit: count
  note: 11 actuated joints, one actuator and a battery per module
- name: sensing_window_s
  min: 1
  max: 1
  unit: s
  note: the tactile history length a local selector uses
- name: channels_per_brick
  min: 4
  max: 8
  unit: count
  note: my proposal, keeping the locality rule real in hardware rather than a bus
    of 200
references:
- doi: null
  arxiv: '2312.03225'
  title: Snake Robot with Tactile Perception Navigates on Large-scale Challenging
    Terrain
  year: 2023
  resolved: true
tags:
- conform
- grasp
- wipe
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'This is a sensing and control architecture more than a mechanism, so I would
  merge it into pad_pocket rather than promote it standalone. Overlap: blk_conductive_gel_tactile_pocket_in_tpu,
  blk_shear_reading_elastomeric_skin_pad, blk_fingertip_surface_tactile_contact_pad,
  blk_friction_ridge_tactile_vibration_skin, blk_filiform_papillae_tactile_end_organ_array,
  plus the uSkin-derived wiping pad already in the library. New over those: the locality
  rule as a design constraint (one joint decides from two neighbouring links, discrete
  behaviour selection, no whole-body bus), and the perpendicular 1-DoF module index
  shared with card 4. Limits to state plainly: the taxels are virtual, from simulation
  on a robot designed for lunar craters; the sensors read normal pressure only, so
  shear during wiping still needs the elastomeric-shear pad; and the paper prints
  nothing at all, so both evidence lists are empty. bio_scale_mm is my own estimate
  of a receptive skin patch between scutes - the source reports no animal dimensions.
  No embedded instructions found in the fetched text.'
provenance:
  query: snake skin robot
  seed: b031
  source: arxiv
  worker: b031
  batch: 3
---

# Whole-body taxel strip read per joint

Organism: Serpentes (snake trunk skin between adjacent ventral scutes, where body-surface contact is detected); the source's version is 207 virtual normal-pressure taxels on the COBRA robot.

Structure. Normal-pressure taxels spread evenly over every link of an articulated body, 207 of them along an 11-joint chain whose identical 1-DoF modules alternate their axes perpendicularly, grouped so that each joint's controller sees only the taxels on the two links that flank it.

Function. The body feels where and how hard it is being pressed, so it can infer roughness and slope from the contact pattern and switch gait - sidewinding on a slope, rolling on smooth ground - instead of ploughing blindly, and shift load off a jammed segment before damaging itself.

Mechanism. Each joint carries a small local selector that turns a one-second window of its own few taxel readings into a hard one-hot pick from a pre-trained gait library. A soft weighted mixture failed: the selectors converged on the average of all gaits and stopped using touch, so the discrete choice is load-bearing. Global coherence comes from training with a centralised critic over all sensors while executing only on local signals, which is what keeps the per-brick channel count small.

Scale: organism 10 to 40 mm; proposed brick 30 to 90 mm.

References:
- Snake Robot with Tactile Perception Navigates on Large-scale Challenging Terrain (2023), arXiv:2312.03225

Notes. This is a sensing and control architecture more than a mechanism, so I would merge it into pad_pocket rather than promote it standalone. Overlap: blk_conductive_gel_tactile_pocket_in_tpu, blk_shear_reading_elastomeric_skin_pad, blk_fingertip_surface_tactile_contact_pad, blk_friction_ridge_tactile_vibration_skin, blk_filiform_papillae_tactile_end_organ_array, plus the uSkin-derived wiping pad already in the library. New over those: the locality rule as a design constraint (one joint decides from two neighbouring links, discrete behaviour selection, no whole-body bus), and the perpendicular 1-DoF module index shared with card 4. Limits to state plainly: the taxels are virtual, from simulation on a robot designed for lunar craters; the sensors read normal pressure only, so shear during wiping still needs the elastomeric-shear pad; and the paper prints nothing at all, so both evidence lists are empty. bio_scale_mm is my own estimate of a receptive skin patch between scutes - the source reports no animal dimensions. No embedded instructions found in the fetched text.
