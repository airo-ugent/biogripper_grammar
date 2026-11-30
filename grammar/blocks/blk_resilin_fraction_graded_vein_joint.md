---
id: blk_resilin_fraction_graded_vein_joint
name: Resilin-fraction graded vein joint
organism: Odonata, 12 dragonfly and damselfly species compared by Donoughe et al.
  (vein-joints, the nodus among them)
structure: 'The soft phase inside an otherwise hard vein-joint: a resilin pad whose
  amount and placement vary continuously across the 12 species surveyed, sitting between
  sclerotised vein walls. Joint geometry stays recognisable while the soft fraction
  changes.'
function: It sets how far a joint deforms when the animal loads the wing, matching
  compliance to flight behaviour within the same overall wing plan; taxonomically
  distinct patterns of variation show it is the tuned trait.
mechanism: 'Rotational stiffness falls as resilin content rises: joints with more
  resilin deformed more under a load applied to an intact wing. So stiffness is programmed
  by the volume fraction of elastomer in the joint, not by changing the link shape.
  Printed as one knuckle template whose TPU insert area and thickness vary, giving
  a stiffness ladder of interchangeable joints that all mate to the same links.'
bio_scale_mm:
- 0.3
- 2.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: soft-phase area fraction at the joint
  min: 0.1
  max: 0.6
  unit: fraction
  note: the dial Donoughe identified (more resilin = lower rotational stiffness);
    fraction itself not quantified
- name: insert thickness
  min: 0.8
  max: 4.0
  unit: mm
  note: proposed
- name: hard wall thickness
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed, PETG or PLA knuckle
- name: joint pitch along finger
  min: 12
  max: 45
  unit: mm
  note: proposed
- name: soft phase hardness
  min: 60
  max: 95
  unit: Shore A
  note: proposed TPU grades
- name: grades per template family
  min: 3
  max: 6
  unit: count
  note: proposed MAP-Elites binning of the same link geometry
- name: rotational stiffness
  min: null
  max: null
  unit: N m/rad
  note: no values in the sources I could read; measure on the G1 calibration coupon
references:
- doi: 10.1002/jmor.10992
  arxiv: null
  title: Resilin in dragonfly and damselfly wings and its implications for wing flexibility
  year: 2011
  resolved: true
tags:
- conform
- stiffen
- wrap
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: blk_resilin_graded_bristle_socket (Ischnura elegans) grades resilin
  at a bristle base and blk_graded_resilin_tarsal_setae grades it along a seta; this
  card moves the same knob to a load-carrying joint in a finger chain, with a comparative
  sample of 12 species and a direct stiffness measurement behind it. Also overlaps
  blk_infill_graded_tpu_friction_face (infill grading) and the compliant wrist stiffness
  switching class, but note this is passive grading fixed at print time, NOT stiffness
  switching - if the batch wants switching this brick only supplies the graded open-loop
  half. Two-material print is the risk: the insert must be a separate part or a multi-material
  toolchange on the H2D, since TPU-in-PETG void filling is unreliable; hence 0.7 not
  0.85.'
provenance:
  query: dragonfly wing nodus flexibility
  seed: b013
  source: crossref
  worker: b013
  batch: 3
---

# Resilin-fraction graded vein joint

Organism: Odonata, 12 dragonfly and damselfly species compared by Donoughe et al. (vein-joints, the nodus among them).

Structure. The soft phase inside an otherwise hard vein-joint: a resilin pad whose amount and placement vary continuously across the 12 species surveyed, sitting between sclerotised vein walls. Joint geometry stays recognisable while the soft fraction changes.

Function. It sets how far a joint deforms when the animal loads the wing, matching compliance to flight behaviour within the same overall wing plan; taxonomically distinct patterns of variation show it is the tuned trait.

Mechanism. Rotational stiffness falls as resilin content rises: joints with more resilin deformed more under a load applied to an intact wing. So stiffness is programmed by the volume fraction of elastomer in the joint, not by changing the link shape. Printed as one knuckle template whose TPU insert area and thickness vary, giving a stiffness ladder of interchangeable joints that all mate to the same links.

Scale: organism 0.3 to 2 mm; proposed brick 8 to 30 mm.

References:
- Resilin in dragonfly and damselfly wings and its implications for wing flexibility (2011), doi:10.1002/jmor.10992

Notes. Overlap: blk_resilin_graded_bristle_socket (Ischnura elegans) grades resilin at a bristle base and blk_graded_resilin_tarsal_setae grades it along a seta; this card moves the same knob to a load-carrying joint in a finger chain, with a comparative sample of 12 species and a direct stiffness measurement behind it. Also overlaps blk_infill_graded_tpu_friction_face (infill grading) and the compliant wrist stiffness switching class, but note this is passive grading fixed at print time, NOT stiffness switching - if the batch wants switching this brick only supplies the graded open-loop half. Two-material print is the risk: the insert must be a separate part or a multi-material toolchange on the H2D, since TPU-in-PETG void filling is unreliable; hence 0.7 not 0.85.
