---
id: blk_hornet_tarsus_sawtooth_grip_pads
name: Hornet tarsus sawtooth grip pads
organism: Vespa / Vespidae (hornet) tarsus; the robot copy states it is scaled proportionally
  from hornet tarsus morphology
structure: The hornet tarsus is a short chain of segments whose ventral faces carry
  soft, deformable adhesive pads textured with asymmetric, backward-leaning ridges.
  The robotic copy reproduces the segments as an underactuated cable-driven chain,
  adds a pulley-like wrap to raise the joint torque and puts a torsion spring in every
  joint so it reopens by itself.
function: One tarsus lets the insect grip, adhere and release on very different surfaces
  with no vacuum and no glue. On the robot, the pad array is what held 35 objects
  of mixed size, shape and weight at a reported 100 percent grasp success, against
  81.90 percent for a commercial soft gripper and 91.43 percent for a rigid one.
mechanism: Under normal preload the soft ridge array sinks into the loops, pores or
  cut skin of a compliant target; the steep ridge face catches and the shallow face
  lets the pad peel away, so friction is strongly directional. That asymmetry turns
  a modest squeeze force into a hold that survives the shear stroke a wipe or scrape
  applies, which is exactly how a cloth or sponge would be pulled off a plain smooth
  pad. Nothing active, suction or adhesive is needed to keep the hold once the preload
  exists.
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Asymmetric sawtooth-surface soft adhesive pads attached at the tarsus segments of
  a compliant cable-driven gripper; the process is not stated in the record I could
  read (Phodapol 2023, publisher abstract page only)
- Adhesive pads bonded on the surface of a one-piece gripper 3D-printed in thermoplastic
  polyurethane; the abstract names TPU but not the process, so it is not claimed as
  FDM (Paderon 2025)
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: ridge pitch
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; want two or three ridges engaging one knitted-fibre loop (about
    0.3 to 1 mm), so pitch must stay coarse enough to print
- name: ridge height
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed; 0.4 mm is roughly the FDM floor at a 0.4 mm nozzle
- name: ridge flank angle (asymmetry)
  min: 30
  max: 80
  unit: deg
  note: steep catch face against a shallow slip face; the direction of the source's
    asymmetric sawtooth
- name: pad hardness
  min: 20
  max: 60
  unit: Shore A
  note: proposed TPU filament range; soft enough to sink into loops and foam pores
- name: pad thickness over rigid backing
  min: 2
  max: 6
  unit: mm
  note: proposed; thick enough to carry the ridges, thin enough to conform to a curved
    wipe surface
- name: pad face per segment
  min: 12
  max: 40
  unit: mm
  note: proposed; one tarsal-segment face per printed brick
- name: working normal preload
  min: 2
  max: 15
  unit: N
  note: proposed for cloth and sponge holding; the source reports grasp success, not
    forces
references:
- doi: 10.1109/lra.2023.3251186
  arxiv: null
  title: Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads
    for Versatile and Stable Object Grasping
  year: 2023
  resolved: true
- doi: 10.1109/robio66223.2025.11376158
  arxiv: null
  title: Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile
    Object Grasping
  year: 2025
  resolved: true
tags:
- grasp
- conform
- adhere
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the library already holds blk_hornet_tarsal_chain_with_sawtooth_pads
  (status parked, same 2023 source), plus blk_zoned_directional_tarsal_pads, blk_squirrel_claw_asperity_hook_lock
  and the pad_microspine brick. What this card adds is (a) the same group''s 2025
  print-in-place successor as a second reference for the pad-plus-compliant-chain
  combination, and (b) a directional-ridge parameter set aimed at cloth loops and
  foam skin rather than general grasping, which is the gap this seed is for. bio_scale_mm
  [4, 12] is my own estimate for the tarsus of a hornet in the 25 to 35 mm body range;
  the source reports no measurement, and print_scale_mm [20, 45] is a printed fingertip
  pad sized off the gripper''s proportional scaling. fdm_evidence is empty on purpose:
  neither source names fused filament, so the TPU print sits in other_print_evidence.
  Doubt: I could only read the SDU Pure landing page for the 2023 paper (abstract
  plus citation export), so no pad geometry, hardness or force figure comes from a
  full text. No instruction of any kind was present in the fetched page beyond bibliographic
  data.'
provenance:
  query: sponge grasp gripper compliant object
  seed: m010
  source: s2
  worker: m010
  batch: 3
---

# Hornet tarsus sawtooth grip pads

Organism: Vespa / Vespidae (hornet) tarsus; the robot copy states it is scaled proportionally from hornet tarsus morphology.

Structure. The hornet tarsus is a short chain of segments whose ventral faces carry soft, deformable adhesive pads textured with asymmetric, backward-leaning ridges. The robotic copy reproduces the segments as an underactuated cable-driven chain, adds a pulley-like wrap to raise the joint torque and puts a torsion spring in every joint so it reopens by itself.

Function. One tarsus lets the insect grip, adhere and release on very different surfaces with no vacuum and no glue. On the robot, the pad array is what held 35 objects of mixed size, shape and weight at a reported 100 percent grasp success, against 81.90 percent for a commercial soft gripper and 91.43 percent for a rigid one.

Mechanism. Under normal preload the soft ridge array sinks into the loops, pores or cut skin of a compliant target; the steep ridge face catches and the shallow face lets the pad peel away, so friction is strongly directional. That asymmetry turns a modest squeeze force into a hold that survives the shear stroke a wipe or scrape applies, which is exactly how a cloth or sponge would be pulled off a plain smooth pad. Nothing active, suction or adhesive is needed to keep the hold once the preload exists.

Scale: organism 4 to 12 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Asymmetric sawtooth-surface soft adhesive pads attached at the tarsus segments of a compliant cable-driven gripper; the process is not stated in the record I could read (Phodapol 2023, publisher abstract page only)
- Adhesive pads bonded on the surface of a one-piece gripper 3D-printed in thermoplastic polyurethane; the abstract names TPU but not the process, so it is not claimed as FDM (Paderon 2025)

References:
- Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads for Versatile and Stable Object Grasping (2023), doi:10.1109/lra.2023.3251186
- Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile Object Grasping (2025), doi:10.1109/robio66223.2025.11376158

Notes. Overlap: the library already holds blk_hornet_tarsal_chain_with_sawtooth_pads (status parked, same 2023 source), plus blk_zoned_directional_tarsal_pads, blk_squirrel_claw_asperity_hook_lock and the pad_microspine brick. What this card adds is (a) the same group's 2025 print-in-place successor as a second reference for the pad-plus-compliant-chain combination, and (b) a directional-ridge parameter set aimed at cloth loops and foam skin rather than general grasping, which is the gap this seed is for. bio_scale_mm [4, 12] is my own estimate for the tarsus of a hornet in the 25 to 35 mm body range; the source reports no measurement, and print_scale_mm [20, 45] is a printed fingertip pad sized off the gripper's proportional scaling. fdm_evidence is empty on purpose: neither source names fused filament, so the TPU print sits in other_print_evidence. Doubt: I could only read the SDU Pure landing page for the 2023 paper (abstract plus citation export), so no pad geometry, hardness or force figure comes from a full text. No instruction of any kind was present in the fetched page beyond bibliographic data.
