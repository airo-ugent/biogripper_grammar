---
id: blk_fabric_ply_pressure_collar_joint_brake
name: Fabric-ply pressure collar joint brake
organism: None named in the source (engineered fabric-reinforced elastomeric ring
  acting on a joint modelled on the human DIP)
structure: An elastomeric ring with one concentric annular cavity, seated in the knuckle
  between the two rigid finger links, wrapped on its outside by a single bonded inextensible
  fabric ply and fed by a silicone tube.
function: Sets how stiff the fingertip knuckle is, so one finger can bend back around
  a cloth during the approach and then hold a rigid pinch during the wipe stroke.
mechanism: Pressurising the cavity wants to expand the ring, but the bonded ply blocks
  outward (hoop) expansion, so the wall grows inward and squeezes the revolute joint,
  raising its resisting torque as pressure rises. Venting returns the joint to a soft
  state that the pressing fingertip bends passively. The joint was characterised by
  driving the tip backward and reading the resisting torque from a 6-axis force sensor
  at pressures from 0 to 150 kPa.
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence:
- the two rigid links and joint hardware that the collar clamps were printed in PETG
  by fused deposition modelling, Tran 2024
other_print_evidence:
- 'the collar itself: silicone rubber (Shore 25A) cast in two moulding stages in 3D-printed
  male and female moulds, then sealed and glued with a fabric ply, Tran 2024'
actuation:
- pneumatic
- passive
parameters:
- name: supply pressure
  min: 0
  max: 150
  unit: kPa
  note: sole stated numeric range; swept at fixed steps with the joint angle
- name: elastomer hardness
  min: 25
  max: 25
  unit: Shore A
  note: cast silicone, soft enough to grow inward against a bonded ply
- name: collar inner diameter over the joint
  min: 10
  max: 24
  unit: mm
  note: my proposal for a printed knuckle size, not from the source; its own ring
    length and diameters were lost in extraction
- name: inextensible ply areal coverage
  min: null
  max: null
  unit: dimensionless
  note: one fabric layer over the outer wall is enough to force inward-only growth;
    coverage fraction not quantified
- name: annular cavity width
  min: null
  max: null
  unit: mm
  note: cross-section stated in the paper, digits lost to empty math symbols
- name: annular cavity height
  min: null
  max: null
  unit: mm
  note: as above
- name: fabric ply thickness
  min: null
  max: null
  unit: mm
  note: stated in the paper, lost in extraction
- name: feed tube bore
  min: null
  max: null
  unit: mm
  note: silicone tube inner and outer diameters stated in the paper, lost in extraction
references:
- doi: null
  arxiv: '2410.05789'
  title: Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable
    Thin Objects
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Printed-brick reading: a TPU cuff with an internal annular channel and an
  embedded inextensible band (printed TPU skin over a woven tape, or a high-infill
  outer shell) that tightens onto a knuckle when pressurised. Overlap: blk_sponge_contractile_wringing_collar
  (a contractile collar that squeezes a soft body, but Porifera-grounded and wringing-oriented),
  blk_overlapping_laminate_layer_jamming and blk_tendon_driven_finger_with_jamming_sheath
  (constraint-driven stiffening), blk_helical_electrostatic_layer_jamming_sleeve (same
  joint-brake job, different physics), blk_buckling_honeycomb_bimodal_stiffness (bimodal
  instead of continuously pressure-set). What is new here is an inextensible-ply cuff
  that brakes a hinge from inside a printed finger, and a measured torque-versus-pressure
  protocol. Honest limits: no organism is named for the collar, so this card belongs
  to the stiffness-switching class as much as to cloth holding; its role in this seed
  is the holding-force regulator behind card 1. FDM evidence is for the clamped links,
  not for the collar, which is cast - I did not upgrade the casting to a filament
  print. bio_scale_mm is my own estimate of a human DIP size; print_scale_mm is my
  choice so the cuff fits between a printed fingertip and a finger body.'
provenance:
  query: deformable object gripper
  seed: m006
  source: arxiv
  worker: m006
  batch: 3
---

# Fabric-ply pressure collar joint brake

Organism: None named in the source (engineered fabric-reinforced elastomeric ring acting on a joint modelled on the human DIP).

Structure. An elastomeric ring with one concentric annular cavity, seated in the knuckle between the two rigid finger links, wrapped on its outside by a single bonded inextensible fabric ply and fed by a silicone tube.

Function. Sets how stiff the fingertip knuckle is, so one finger can bend back around a cloth during the approach and then hold a rigid pinch during the wipe stroke.

Mechanism. Pressurising the cavity wants to expand the ring, but the bonded ply blocks outward (hoop) expansion, so the wall grows inward and squeezes the revolute joint, raising its resisting torque as pressure rises. Venting returns the joint to a soft state that the pressing fingertip bends passively. The joint was characterised by driving the tip backward and reading the resisting torque from a 6-axis force sensor at pressures from 0 to 150 kPa.

Scale: organism 10 to 18 mm; proposed brick 12 to 30 mm.

FDM evidence:
- the two rigid links and joint hardware that the collar clamps were printed in PETG by fused deposition modelling, Tran 2024

Other print evidence (not FDM):
- the collar itself: silicone rubber (Shore 25A) cast in two moulding stages in 3D-printed male and female moulds, then sealed and glued with a fabric ply, Tran 2024

References:
- Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable Thin Objects (2024), arXiv:2410.05789

Notes. Printed-brick reading: a TPU cuff with an internal annular channel and an embedded inextensible band (printed TPU skin over a woven tape, or a high-infill outer shell) that tightens onto a knuckle when pressurised. Overlap: blk_sponge_contractile_wringing_collar (a contractile collar that squeezes a soft body, but Porifera-grounded and wringing-oriented), blk_overlapping_laminate_layer_jamming and blk_tendon_driven_finger_with_jamming_sheath (constraint-driven stiffening), blk_helical_electrostatic_layer_jamming_sleeve (same joint-brake job, different physics), blk_buckling_honeycomb_bimodal_stiffness (bimodal instead of continuously pressure-set). What is new here is an inextensible-ply cuff that brakes a hinge from inside a printed finger, and a measured torque-versus-pressure protocol. Honest limits: no organism is named for the collar, so this card belongs to the stiffness-switching class as much as to cloth holding; its role in this seed is the holding-force regulator behind card 1. FDM evidence is for the clamped links, not for the collar, which is cast - I did not upgrade the casting to a filament print. bio_scale_mm is my own estimate of a human DIP size; print_scale_mm is my choice so the cuff fits between a printed fingertip and a finger body.
