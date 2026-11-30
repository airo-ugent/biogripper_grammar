---
id: blk_leaf_cutter_ant_criss_cross_mandible
name: Leaf-cutter ant criss-cross mandible joint
organism: Atta vollenweideri (Chaco leaf-cutter ant), mandibles and their basal articulation
structure: 'A pair of stout blade-like mandibles on a dicondylic basal articulation
  that is not a single fixed pin: two condyles and sockets allow yaw about a near-vertical
  axis and pitch about a near-horizontal one, with the pitch component available mainly
  at small gape.'
function: The same jaws cut vegetation, carry fragments, dig, move brood and fight.
  The extra pitch lets either mandible pass to the upper side as the jaws close (criss-cross),
  observed in freely cutting ants and treated as functionally important for the scissoring
  cut.
mechanism: 'Rigid-body kinematics from a multi-camera rig on restrained ants show
  mandible motion fills a kinematic space needing more than one rotation: yaw dominates
  at large opening angles while yaw and pitch combine at small opening angles. That
  coupling makes the two cutting edges slide past each other like scissor blades instead
  of meeting face to face, so shearing rather than squeezing severs fibre.'
bio_scale_mm:
- 1.0
- 6.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pitch_dof_deg
  min: 5
  max: 20
  unit: deg
  note: source states yaw and pitch coupling at small gape but gives no amplitude
- name: yaw_to_pitch_gape_threshold_deg
  min: 30
  max: 70
  unit: deg
  note: not reported; print a joint whose pitch frees only below this gape
- name: crossing_offset_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: out-of-plane offset of one tip above the other when closed; needed for shear
- name: blade_edge_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: thin leading edge of each mandible blade
- name: axis_spacing_mm
  min: 2
  max: 6
  unit: mm
  note: separation of the two condylar axes sets pitch at small gape
- name: mandible_length_mm
  min: 15
  max: 40
  unit: mm
  note: printed jaw blade on a fingertip module
references:
- doi: 10.1098/rstb.2022.0546
  arxiv: null
  title: 'Three-dimensional kinematics of leaf-cutter ant mandibles: not all dicondylic
    joints are simple hinges'
  year: 2023
  resolved: true
tags:
- grasp
- clean
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Purely kinematic source: no forces, no dimensions, no prints. bio_scale_mm
  [1,6] is an INFERENCE (mandible length across Atta worker polymorphism), not a reported
  figure. Value: a two-axis condylar jaw joint whose pitch unlocks only near closure,
  so the tips cross and shear whatever is trapped between them - the plausible way
  to strip hair or fibre off a wiped surface after gripping it. Overlap: no library
  brick crosses two jaw axes this way; nearest are wrist_cross_flexure (two-axis cross
  flexure) and vertebra or dxl_joint (single-axis links); pair with ratchet if the
  crossing must be held. Build risk is tolerance: print the condylar pair as a fit
  with 0.2-0.4 mm clearance in PLA/PETG, or as a TPU 95A flexure. Confidence 0.5 covers
  reproducing the crossing kinematics only; no cutting performance is measured anywhere
  in the source.'
provenance:
  query: beetle mandible inspired gripper
  seed: c024
  source: openalex
  worker: c024
  batch: 4
---

# Leaf-cutter ant criss-cross mandible joint

Organism: Atta vollenweideri (Chaco leaf-cutter ant), mandibles and their basal articulation.

Structure. A pair of stout blade-like mandibles on a dicondylic basal articulation that is not a single fixed pin: two condyles and sockets allow yaw about a near-vertical axis and pitch about a near-horizontal one, with the pitch component available mainly at small gape.

Function. The same jaws cut vegetation, carry fragments, dig, move brood and fight. The extra pitch lets either mandible pass to the upper side as the jaws close (criss-cross), observed in freely cutting ants and treated as functionally important for the scissoring cut.

Mechanism. Rigid-body kinematics from a multi-camera rig on restrained ants show mandible motion fills a kinematic space needing more than one rotation: yaw dominates at large opening angles while yaw and pitch combine at small opening angles. That coupling makes the two cutting edges slide past each other like scissor blades instead of meeting face to face, so shearing rather than squeezing severs fibre.

Scale: organism 1 to 6 mm; proposed brick 15 to 40 mm.

References:
- Three-dimensional kinematics of leaf-cutter ant mandibles: not all dicondylic joints are simple hinges (2023), doi:10.1098/rstb.2022.0546

Notes. Purely kinematic source: no forces, no dimensions, no prints. bio_scale_mm [1,6] is an INFERENCE (mandible length across Atta worker polymorphism), not a reported figure. Value: a two-axis condylar jaw joint whose pitch unlocks only near closure, so the tips cross and shear whatever is trapped between them - the plausible way to strip hair or fibre off a wiped surface after gripping it. Overlap: no library brick crosses two jaw axes this way; nearest are wrist_cross_flexure (two-axis cross flexure) and vertebra or dxl_joint (single-axis links); pair with ratchet if the crossing must be held. Build risk is tolerance: print the condylar pair as a fit with 0.2-0.4 mm clearance in PLA/PETG, or as a TPU 95A flexure. Confidence 0.5 covers reproducing the crossing kinematics only; no cutting performance is measured anywhere in the source.
