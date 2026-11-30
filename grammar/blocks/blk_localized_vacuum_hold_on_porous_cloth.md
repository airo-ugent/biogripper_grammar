---
id: blk_localized_vacuum_hold_on_porous_cloth
name: Localized vacuum hold on porous cloth
organism: None named in the abstract (flexible and porous handled materials; the closest
  library analog is a sucker rim sealing on a deformable surface)
structure: A small-footprint localized pneumatic gripping tool made for flexible and
  porous materials, lifted from one accessible edge rather than around the object.
function: Picks up and lifts a sheet or a soft pad off a line or conveyor when only
  one edge can be reached, where a flat suction cup would leak and flap.
mechanism: Grip is generated locally at the tool rather than by surrounding the object,
  and the tool's orientation and position are continuously adjusted during the lift;
  that lowers the gripping force needed and cuts the vibration that the through-material
  airflow otherwise sets up. The source validates on four materials differing in mass,
  friction and flexibility.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
- servo
parameters:
- name: materials validated
  min: 4
  max: 4
  unit: count
  note: varying mass, friction and flexibility
- name: contact footprint
  min: null
  max: null
  unit: mm
  note: localized gripping; the abstract gives no size
- name: gripping-force reduction by re-orientation
  min: null
  max: null
  unit: percent
  note: reported as significant, unquantified in the abstract
- name: material porosity
  min: null
  max: null
  unit: percent
  note: the design target class is flexible and porous; no value stated
references:
- doi: null
  arxiv: '2501.05198'
  title: 'Dexterous Manipulation of Deformable Objects via Pneumatic Gripping: Lifting
    by One End'
  year: 2025
  resolved: true
tags:
- grasp
- wipe
- adhere
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Abstract only (no text_file), and it is a lifting strategy more than a brick
  mechanism, so I kept the confidence low: what transfers is that a wet cloth or open-cell
  sponge leaks a vacuum pad, and hold on a porous wipe is set by approach orientation
  as much as by suction area. Overlap: blk_fingertip_suction_single_point_adhesion,
  blk_needle_anchor_with_suction_sealed_backing_ring, blk_octopus_sucker_rim_seal
  / blk_cephalopod_sucker_rim_seal, blk_echinoderm_tube_foot_suction_disc, blk_remora_adaptive_suction_disc.
  Deliberately not carded from this seed: the electroadhesion hit arXiv 2403.06327
  duplicates blk_directional_cut_pattern_electroadhesive_pad, and the deformable-discrimination,
  DeformerNet, DLO-Splatting and TacSpin hits are perception, planning or state-estimation
  work with no contact mechanism to print (the 2204.06343 dataset does note polyurethane
  foams are separable by stiffness alone, which is useful for sensing, not for a brick).
  A full-text pull of 2501.05198 and 2401.10702 would settle whether either prints
  in filament.'
provenance:
  query: deformable object gripper
  seed: m006
  source: arxiv
  worker: m006
  batch: 3
---

# Localized vacuum hold on porous cloth

Organism: None named in the abstract (flexible and porous handled materials; the closest library analog is a sucker rim sealing on a deformable surface).

Structure. A small-footprint localized pneumatic gripping tool made for flexible and porous materials, lifted from one accessible edge rather than around the object.

Function. Picks up and lifts a sheet or a soft pad off a line or conveyor when only one edge can be reached, where a flat suction cup would leak and flap.

Mechanism. Grip is generated locally at the tool rather than by surrounding the object, and the tool's orientation and position are continuously adjusted during the lift; that lowers the gripping force needed and cuts the vibration that the through-material airflow otherwise sets up. The source validates on four materials differing in mass, friction and flexibility.

Scale: organism 10 to 40 mm; proposed brick 25 to 80 mm.

References:
- Dexterous Manipulation of Deformable Objects via Pneumatic Gripping: Lifting by One End (2025), arXiv:2501.05198

Notes. Abstract only (no text_file), and it is a lifting strategy more than a brick mechanism, so I kept the confidence low: what transfers is that a wet cloth or open-cell sponge leaks a vacuum pad, and hold on a porous wipe is set by approach orientation as much as by suction area. Overlap: blk_fingertip_suction_single_point_adhesion, blk_needle_anchor_with_suction_sealed_backing_ring, blk_octopus_sucker_rim_seal / blk_cephalopod_sucker_rim_seal, blk_echinoderm_tube_foot_suction_disc, blk_remora_adaptive_suction_disc. Deliberately not carded from this seed: the electroadhesion hit arXiv 2403.06327 duplicates blk_directional_cut_pattern_electroadhesive_pad, and the deformable-discrimination, DeformerNet, DLO-Splatting and TacSpin hits are perception, planning or state-estimation work with no contact mechanism to print (the 2204.06343 dataset does note polyurethane foams are separable by stiffness alone, which is useful for sensing, not for a brick). A full-text pull of 2501.05198 and 2401.10702 would settle whether either prints in filament.
