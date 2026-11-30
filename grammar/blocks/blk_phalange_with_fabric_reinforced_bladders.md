---
id: blk_phalange_with_fabric_reinforced_bladders
name: Phalange with fabric-reinforced bladders
organism: 'Homo sapiens (finger: rigid phalanges, two rotational joints, soft tissue
  envelope, tendon coordination)'
structure: A finger of 3D-printed rigid phalanges 46-51 mm long, hinged at two joints,
  with a pair of fabric-reinforced pneumatic bladders per joint taking the place of
  the flexor tendons. The rigid core gives hinge-jointed geometry, the fabric gives
  anisotropic expansion, so the joint gets two rotational degrees of freedom with
  high radial stiffness but axial compliance.
function: The two joints act in sequence to produce enveloping, pinching and flipping
  gestures, and the proximal-distal synergy is what levers a thin object up off a
  surface. The rigid skeleton also lets the same finger sustain a 1 kg payload, which
  a wholly soft finger cannot.
mechanism: The fabric sleeve permits expansion along the finger and blocks it radially,
  so working pressure rises to a 240 kPa critical burst, 2.18 times an unreinforced
  bladder, without losing the compliance a collision needs. Differential inflation
  of the two bladders at a joint sets the bend, and coordinating the two joints produces
  the flip. Elastomer recovery returns the finger in under 2 s after an impact, so
  a scoop-into-a-corner that jams simply springs back.
bio_scale_mm:
- 46.0
- 51.0
print_scale_mm:
- 46.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Rigid phalanges, 46-51 mm each, 3D-printed; material and process not stated in the
  abstract, Yin 2025
actuation:
- pneumatic
parameters:
- name: Printed phalange length
  min: 46
  max: 51
  unit: mm
  note: Source-reported size of the printed rigid segment
- name: Joints per finger
  min: 2
  max: 2
  unit: count
  note: Proximal and distal, driven in synergy to flip thin objects
- name: Rotational degrees of freedom
  min: 2
  max: 2
  unit: count
  note: Per finger, from the hinge joints
- name: Critical burst pressure with fabric reinforcement
  min: 240
  max: 240
  unit: kPa
  note: 2.18x a non-reinforced bladder
- name: Operating pressure for rated force
  min: 200
  max: 200
  unit: kPa
  note: Gives the 4.77 N fingertip force
- name: Fingertip force
  min: 4.77
  max: 4.77
  unit: N
  note: At 200 kPa
- name: Post-impact recovery time
  min: 0
  max: 2
  unit: s
  note: Reported as under 2 s
- name: Payload as an assembled gripper
  min: 1000
  max: 1000
  unit: g
  note: Modular gripper sustaining 1 kg
references:
- doi: 10.1017/s0263574725102014
  arxiv: null
  title: 'Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation
    for adaptive and human-like grasping'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- stiffen
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Class: corner and gap reach, via thin-object flipping with proximal-distal
  joint synergy, which is how a finger gets under something lying on a shelf floor
  without room to open. Abstract only, so the fabric, bladder and elastomer details
  are unconfirmed beyond what the abstract states. Overlaps: brick dxl_joint and blk_human_metacarpophalangeal_knuckle_joint,
  blk_four_bar_knuckle_with_tendon_phalanges, blk_human_mcp_joint_lateral_compliant_finger_base;
  the fabric anisotropy principle with blk_twist_to_wrap_inextensible_fabric_sleeve
  and blk_vacuum_jammed_interlocked_printed_fabric. New here is a set of numbers for
  a two-joint hybrid segment: printed phalange size 46-51 mm, 2.18x burst-pressure
  gain from fabric banding, 4.77 N at 200 kPa, 1 kg gripper payload. fdm_evidence
  empty because ''3D-printed'' is not qualified as filament/FDM; the print record
  sits in other_print_evidence.'
provenance:
  query: tapered soft finger narrow gap grasping
  seed: c010
  source: s2
  worker: c010
  batch: 2
---

# Phalange with fabric-reinforced bladders

Organism: Homo sapiens (finger: rigid phalanges, two rotational joints, soft tissue envelope, tendon coordination).

Structure. A finger of 3D-printed rigid phalanges 46-51 mm long, hinged at two joints, with a pair of fabric-reinforced pneumatic bladders per joint taking the place of the flexor tendons. The rigid core gives hinge-jointed geometry, the fabric gives anisotropic expansion, so the joint gets two rotational degrees of freedom with high radial stiffness but axial compliance.

Function. The two joints act in sequence to produce enveloping, pinching and flipping gestures, and the proximal-distal synergy is what levers a thin object up off a surface. The rigid skeleton also lets the same finger sustain a 1 kg payload, which a wholly soft finger cannot.

Mechanism. The fabric sleeve permits expansion along the finger and blocks it radially, so working pressure rises to a 240 kPa critical burst, 2.18 times an unreinforced bladder, without losing the compliance a collision needs. Differential inflation of the two bladders at a joint sets the bend, and coordinating the two joints produces the flip. Elastomer recovery returns the finger in under 2 s after an impact, so a scoop-into-a-corner that jams simply springs back.

Scale: organism 46 to 51 mm; proposed brick 46 to 120 mm.

Other print evidence (not FDM):
- Rigid phalanges, 46-51 mm each, 3D-printed; material and process not stated in the abstract, Yin 2025

References:
- Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation for adaptive and human-like grasping (2025), doi:10.1017/s0263574725102014

Notes. Class: corner and gap reach, via thin-object flipping with proximal-distal joint synergy, which is how a finger gets under something lying on a shelf floor without room to open. Abstract only, so the fabric, bladder and elastomer details are unconfirmed beyond what the abstract states. Overlaps: brick dxl_joint and blk_human_metacarpophalangeal_knuckle_joint, blk_four_bar_knuckle_with_tendon_phalanges, blk_human_mcp_joint_lateral_compliant_finger_base; the fabric anisotropy principle with blk_twist_to_wrap_inextensible_fabric_sleeve and blk_vacuum_jammed_interlocked_printed_fabric. New here is a set of numbers for a two-joint hybrid segment: printed phalange size 46-51 mm, 2.18x burst-pressure gain from fabric banding, 4.77 N at 200 kPa, 1 kg gripper payload. fdm_evidence empty because '3D-printed' is not qualified as filament/FDM; the print record sits in other_print_evidence.
