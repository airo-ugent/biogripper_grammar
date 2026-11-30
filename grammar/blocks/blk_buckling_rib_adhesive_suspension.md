---
id: blk_buckling_rib_adhesive_suspension
name: Buckling-rib adhesive suspension
organism: Gekkonidae (geckos) toe, abstracted; engineered suspension in the farmHand
  prototype
structure: A dry-adhesive patch is hung off the finger backbone on a small array of
  slender ribs instead of being bonded to a solid shell, so the pad sits proud of
  the phalanx face in a deployable frame. Each finger carries several such suspended
  patches along its length.
function: Keeps every adhesive patch at high contact area while the multi-phalangeal
  finger curls around an object, so a compliant-hand that would normally lose to a
  parallel jaw on strength can stick and unstick on curved surfaces. In the animal
  the same job is done by the soft digital cushion and lamellar arrangement under
  the toe.
mechanism: The ribs are sized to buckle at a chosen load, which makes the suspension
  soft normal to the surface while it stays stiff in shear, so an applied sideways
  load is shared along the rib chain rather than peeling from one edge. Limiting the
  peak normal stress is what lets the whole pad area contribute; releasing is just
  reversing the shear, and the buckled ribs spring the pad back to neutral.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: rib wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed for single-extrusion TPU/PETG; abstract gives no dimensions
- name: rib height (normal suspension travel)
  min: 3
  max: 12
  unit: mm
  note: proposed; must exceed the buckle stroke to be useful
- name: ribs per adhesive patch
  min: 3
  max: 8
  unit: count
  note: proposed; source says shear load sharing along a rib array
- name: adhesive patch footprint
  min: 8
  max: 30
  unit: mm
  note: proposed; three principles named in source are high contact area, shear load
    sharing, even normal stress
- name: patch spacing along finger
  min: 5
  max: 20
  unit: mm
  note: proposed; sets how much curvature the finger can cover
- name: buckle trigger load per rib
  min: null
  max: null
  unit: N
  note: not reported in the abstract
references:
- doi: 10.1126/scirobotics.abi9773
  arxiv: null
  title: From grasping to manipulation with gecko-inspired adhesives on a multifinger
    gripper
  year: 2021
  resolved: true
- doi: 10.1073/pnas.1620344114
  arxiv: null
  title: Controllable load sharing for soft adhesive interfaces on three-dimensional
    surfaces
  year: 2017
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the adhesive FACE is already covered by blk_gecko_setal_fibrillar_array,
  blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_directional_micro_wedge_traction,
  and bucking structures by blk_buckling_planta_adaptive_finger, blk_sector_angle_tuned_buckling_cascade
  and the wrist_buckle_ring template; what this card adds is a suspension that shares
  SHEAR load across a multi-finger hand, which no existing brick names. bio_scale_mm
  is the gecko toe-pad level implied by the spatula-seta-lamella-toe hierarchy, not
  a measurement from this source (the abstract reports no sizes); print_scale_mm is
  my proposal for one fingertip pad plus its rib frame. All parameter values except
  the named design principles are proposed. No FDM or filament printing is stated
  anywhere in this seed''s hits, so fdm_evidence is empty and the class requirement
  is unmet here.'
provenance:
  query: gecko adhesive tendon-driven gripper load sharing
  seed: g032
  source: s2
  worker: g032
  batch: 3
---

# Buckling-rib adhesive suspension

Organism: Gekkonidae (geckos) toe, abstracted; engineered suspension in the farmHand prototype.

Structure. A dry-adhesive patch is hung off the finger backbone on a small array of slender ribs instead of being bonded to a solid shell, so the pad sits proud of the phalanx face in a deployable frame. Each finger carries several such suspended patches along its length.

Function. Keeps every adhesive patch at high contact area while the multi-phalangeal finger curls around an object, so a compliant-hand that would normally lose to a parallel jaw on strength can stick and unstick on curved surfaces. In the animal the same job is done by the soft digital cushion and lamellar arrangement under the toe.

Mechanism. The ribs are sized to buckle at a chosen load, which makes the suspension soft normal to the surface while it stays stiff in shear, so an applied sideways load is shared along the rib chain rather than peeling from one edge. Limiting the peak normal stress is what lets the whole pad area contribute; releasing is just reversing the shear, and the buckled ribs spring the pad back to neutral.

Scale: organism 8 to 30 mm; proposed brick 20 to 60 mm.

References:
- From grasping to manipulation with gecko-inspired adhesives on a multifinger gripper (2021), doi:10.1126/scirobotics.abi9773
- Controllable load sharing for soft adhesive interfaces on three-dimensional surfaces (2017), doi:10.1073/pnas.1620344114

Notes. Overlap: the adhesive FACE is already covered by blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_directional_micro_wedge_traction, and bucking structures by blk_buckling_planta_adaptive_finger, blk_sector_angle_tuned_buckling_cascade and the wrist_buckle_ring template; what this card adds is a suspension that shares SHEAR load across a multi-finger hand, which no existing brick names. bio_scale_mm is the gecko toe-pad level implied by the spatula-seta-lamella-toe hierarchy, not a measurement from this source (the abstract reports no sizes); print_scale_mm is my proposal for one fingertip pad plus its rib frame. All parameter values except the named design principles are proposed. No FDM or filament printing is stated anywhere in this seed's hits, so fdm_evidence is empty and the class requirement is unmet here.
