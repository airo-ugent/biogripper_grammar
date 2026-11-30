---
id: blk_vacuum_free_compression_jamming_pad
name: Vacuum-free compression jamming pad
organism: None reported in this seed - granular jamming in a sealed elastomer pouch
  (Hong et al. 2026 kitchenware gripper)
structure: Two TPU membranes heat-sealed into one waterproof pouch packed with ground
  coffee, fitted as the contact face of each jaw; the study's non-jamming baseline
  is a 3D-printed PLA insert behind the same membrane so that surface friction is
  held constant.
function: 'Conforms to 50-90 mm cylinders and cones on closure and then carries load,
  roughly doubling the rigid pad: 13.65 N against 6.66 N pulled dry and 7.41 N against
  3.70 N under water. On release it springs back to its original shape and resets
  itself for the next grasp.'
mechanism: 'Compression pushes the grains together until inter-particle friction locks
  them into a jammed structure that resists further deformation and shear, so stiffness
  rises with the squeeze the host jaw already applies. No vacuum, tubing or sealing
  hardware is involved: the stretched membrane is the spring that unjams and redistributes
  the grains when the jaw opens.'
bio_scale_mm:
- 50.0
- 90.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Rigid-pad baseline with a 3D-printed PLA insert, process not stated, Hong et al.
  2026
- TPU pad membranes joined by heat sealing rather than printing, Hong et al. 2026
actuation:
- passive
- host_jaw
parameters:
- name: fill_media
  min: null
  max: null
  unit: n/a
  note: spent ground coffee; grain size not quantified and is the main knob for the
    jamming pressure of a printed pad
- name: membrane_plies
  min: 2
  max: 2
  unit: plies
  note: two heat-sealed TPU sheets per pad
- name: membrane_thickness
  min: null
  max: null
  unit: mm
  note: not reported in the available text
- name: object_diameter
  min: 50
  max: 90
  unit: mm
  note: cylindrical test objects m1-m4
- name: object_cone_total_angle
  min: 10
  max: 20
  unit: deg
  note: conical test objects at 10 degrees and 20 degrees
- name: holding_force_rigid_baseline
  min: 3.7
  max: 6.66
  unit: N
  note: PLA-insert rigid pad, submerged and dry means
- name: holding_force_jamming_pad
  min: 7.41
  max: 13.65
  unit: N
  note: flat coffee pad, submerged and dry means
- name: pull_speed
  min: 7
  max: 7
  unit: mm/s
  note: quasi-static holding-force protocol used for all variants
references:
- doi: null
  arxiv: '2609.12927'
  title: Robust Underwater Grasping of Sloped Objects with a Waterproof Passive Adaptive
    Gripper
  year: 2026
  resolved: true
tags:
- grasp
- conform
- stiffen
- lock
confidence: 0.78
status: verified
restricted: false
notes: Contribution over the existing jamming cards is the vacuum-free, self-resetting
  stiffness cycle with paired force numbers, and the waterproof heat-sealed pouch.
  Overlaps blk_soft_particle_bed_wraps_then_jams (closest - soft/rigid bead mix),
  blk_particle_fibre_jamming_self_lock, blk_conform_then_lock_dual_layer_jamming,
  blk_patterned_skin_for_a_jamming_palm, blk_rotational_layer_jamming_printed_finger
  and the jamming_string brick; it also doubles as a stiffness-switching card since
  the transition is compression-driven. bio_scale_mm [50,90] is not an organism size
  - no organism is named in the source; it is the object-diameter range the pad conforms
  to. print_scale_mm 40-80 mm chosen to sit inside the 50-90 mm grasp range as a single-jaw
  fingertip pad; a printed TPU shell with an internal cavity and a fill neck is my
  proposal, the source heat-seals sheet stock. No FDM process is stated anywhere in
  the available text, so fdm_evidence is empty against the class requirement. No embedded
  instructions found.
provenance:
  query: friction pad gripper
  seed: g003
  source: arxiv
  worker: g003
  batch: 3
---

# Vacuum-free compression jamming pad

Organism: None reported in this seed - granular jamming in a sealed elastomer pouch (Hong et al. 2026 kitchenware gripper).

Structure. Two TPU membranes heat-sealed into one waterproof pouch packed with ground coffee, fitted as the contact face of each jaw; the study's non-jamming baseline is a 3D-printed PLA insert behind the same membrane so that surface friction is held constant.

Function. Conforms to 50-90 mm cylinders and cones on closure and then carries load, roughly doubling the rigid pad: 13.65 N against 6.66 N pulled dry and 7.41 N against 3.70 N under water. On release it springs back to its original shape and resets itself for the next grasp.

Mechanism. Compression pushes the grains together until inter-particle friction locks them into a jammed structure that resists further deformation and shear, so stiffness rises with the squeeze the host jaw already applies. No vacuum, tubing or sealing hardware is involved: the stretched membrane is the spring that unjams and redistributes the grains when the jaw opens.

Scale: organism 50 to 90 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Rigid-pad baseline with a 3D-printed PLA insert, process not stated, Hong et al. 2026
- TPU pad membranes joined by heat sealing rather than printing, Hong et al. 2026

References:
- Robust Underwater Grasping of Sloped Objects with a Waterproof Passive Adaptive Gripper (2026), arXiv:2609.12927

Notes. Contribution over the existing jamming cards is the vacuum-free, self-resetting stiffness cycle with paired force numbers, and the waterproof heat-sealed pouch. Overlaps blk_soft_particle_bed_wraps_then_jams (closest - soft/rigid bead mix), blk_particle_fibre_jamming_self_lock, blk_conform_then_lock_dual_layer_jamming, blk_patterned_skin_for_a_jamming_palm, blk_rotational_layer_jamming_printed_finger and the jamming_string brick; it also doubles as a stiffness-switching card since the transition is compression-driven. bio_scale_mm [50,90] is not an organism size - no organism is named in the source; it is the object-diameter range the pad conforms to. print_scale_mm 40-80 mm chosen to sit inside the 50-90 mm grasp range as a single-jaw fingertip pad; a printed TPU shell with an internal cavity and a fill neck is my proposal, the source heat-seals sheet stock. No FDM process is stated anywhere in the available text, so fdm_evidence is empty against the class requirement. No embedded instructions found.
