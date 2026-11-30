---
id: blk_fingertip_then_pad_two_stage_fabric_lift
name: Fingertip-then-pad two-stage fabric lift
organism: Homo sapiens (the human hand's fingertip-then-finger-pad sequence in cloth
  grasping; the source names it as its model and decomposes it into the two stages)
structure: A two-stage grasp in which a small fingertip contact first touches down
  and arches one fabric layer, then the broader finger pad comes into play to secure
  that lifted layer. The robotic realisation has two drive sources and three degrees
  of freedom, with the arching and grasping motions of the fabric modelled as bending
  deformation of the ply.
function: It separates and holds a single layer out of a stack of fabric for garment
  handling, reaching better than 90 percent single-layer grasp success on several
  typical elastic fabrics, and lets the hand manipulate cloth the way a person does
  it rather than in one shot.
mechanism: The stage-one point contact puts a small normal load into one ply and pulls
  its surface out of plane; because a fabric ply stretches almost not at all and bends
  easily, the deformation stays local and only the top ply reaches its friction limit
  while the plies beneath stay free, which is what prevents taking two layers. Stage
  two swaps the point for a wide pad contact that carries shear over an area, so the
  raised ply is clamped without being pulled back down. Separating the two roles lets
  one actuator drive the point and another the pad, which is why two sources and three
  degrees of freedom are enough.
bio_scale_mm:
- 12.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- host_jaw
- passive
parameters:
- name: drive sources
  min: 2
  max: 2
  unit: count
  note: 'reported: the hand is driven by two sources'
- name: degrees of freedom
  min: 3
  max: 3
  unit: count
  note: reported configuration for the fabric-layer task
- name: single-layer success rate
  min: 90
  max: null
  unit: '%'
  note: over 90 percent reported for several typical elastic fabrics; the ceiling
    is not stated
- name: fingertip contact radius
  min: null
  max: null
  unit: mm
  note: not reported; must be small enough to load one ply, and it is the parameter
    that trades against taking two layers
- name: pad contact width
  min: null
  max: null
  unit: mm
  note: not reported; sets the shear area available in stage two
- name: arch height of raised ply
  min: 2
  max: 10
  unit: mm
  note: PROPOSED; the out-of-plane lift the point stage must make, tied to fabric
    thickness, which the abstract does not give
- name: ply bending stiffness
  min: null
  max: null
  unit: N mm
  note: not reported; the fabric bending model is the source's handle on it, and a
    template should sweep it across knitted and woven wipes
references:
- doi: 10.1109/icmtim62047.2024.10629464
  arxiv: null
  title: A Fabric Layer Grasping Robotic Hand Inspired by the Cooperative Mechanism
    of Human Fingertip-Fingerpad
  year: 2024
  resolved: true
- doi: 10.1109/case56687.2023.10260468
  arxiv: null
  title: A Modular End Effector with Active Rolling Fingertip for Picking Cloth-Like
    Objects
  year: 2023
  resolved: true
tags:
- grasp
- wipe
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'ABSTRACT ONLY - no text_file for this hit, so four of seven parameters are
  null or marked PROPOSED. This is the only hit in the seed that names its organism,
  which is why it is the one card with a real biological grounding. bio_scale_mm 12-60
  mm is MY estimate, human fingertip width up to the whole finger pad, and is not
  in the source; print_scale_mm 30-80 mm is a fingertip-plus-pad insert that bolts
  to a jaw. OVERLAP: strong with blk_press_arch_wipe_single_layer_fabric_lift (press
  to raise an arch, wipe, grasp, separate - the same two-stage gesture, but that source
  names no organism and gives no dimensions) and with blk_point_line_plane_cloth_oppositional
  (Iberall''s point/line/plane virtual fingers), plus blk_fabric_ply_buckling_limited_layer_catch
  for why one ply lifts and not two, and blk_human_fingertip_pulp_point_pinch_pad.
  I keep it as a separate card because it is the only source in this seed that ties
  the two-stage gesture to an actuator count (2 drives, 3 DoF) and to a number (over
  90 percent single-layer), which is what a designer sweeping the composition grid
  needs. Zhang 2023 is cited alongside because its rolling fingertip and its revolute-joint
  fingertips are the same two-role split (make the ridge, then fix it) in a different
  mechanism. No embedded instructions found.'
provenance:
  query: fingertip design cloth manipulation rolling
  seed: m011
  source: s2
  worker: m011
  batch: 3
---

# Fingertip-then-pad two-stage fabric lift

Organism: Homo sapiens (the human hand's fingertip-then-finger-pad sequence in cloth grasping; the source names it as its model and decomposes it into the two stages).

Structure. A two-stage grasp in which a small fingertip contact first touches down and arches one fabric layer, then the broader finger pad comes into play to secure that lifted layer. The robotic realisation has two drive sources and three degrees of freedom, with the arching and grasping motions of the fabric modelled as bending deformation of the ply.

Function. It separates and holds a single layer out of a stack of fabric for garment handling, reaching better than 90 percent single-layer grasp success on several typical elastic fabrics, and lets the hand manipulate cloth the way a person does it rather than in one shot.

Mechanism. The stage-one point contact puts a small normal load into one ply and pulls its surface out of plane; because a fabric ply stretches almost not at all and bends easily, the deformation stays local and only the top ply reaches its friction limit while the plies beneath stay free, which is what prevents taking two layers. Stage two swaps the point for a wide pad contact that carries shear over an area, so the raised ply is clamped without being pulled back down. Separating the two roles lets one actuator drive the point and another the pad, which is why two sources and three degrees of freedom are enough.

Scale: organism 12 to 60 mm; proposed brick 30 to 80 mm.

References:
- A Fabric Layer Grasping Robotic Hand Inspired by the Cooperative Mechanism of Human Fingertip-Fingerpad (2024), doi:10.1109/icmtim62047.2024.10629464
- A Modular End Effector with Active Rolling Fingertip for Picking Cloth-Like Objects (2023), doi:10.1109/case56687.2023.10260468

Notes. ABSTRACT ONLY - no text_file for this hit, so four of seven parameters are null or marked PROPOSED. This is the only hit in the seed that names its organism, which is why it is the one card with a real biological grounding. bio_scale_mm 12-60 mm is MY estimate, human fingertip width up to the whole finger pad, and is not in the source; print_scale_mm 30-80 mm is a fingertip-plus-pad insert that bolts to a jaw. OVERLAP: strong with blk_press_arch_wipe_single_layer_fabric_lift (press to raise an arch, wipe, grasp, separate - the same two-stage gesture, but that source names no organism and gives no dimensions) and with blk_point_line_plane_cloth_oppositional (Iberall's point/line/plane virtual fingers), plus blk_fabric_ply_buckling_limited_layer_catch for why one ply lifts and not two, and blk_human_fingertip_pulp_point_pinch_pad. I keep it as a separate card because it is the only source in this seed that ties the two-stage gesture to an actuator count (2 drives, 3 DoF) and to a number (over 90 percent single-layer), which is what a designer sweeping the composition grid needs. Zhang 2023 is cited alongside because its rolling fingertip and its revolute-joint fingertips are the same two-role split (make the ridge, then fix it) in a different mechanism. No embedded instructions found.
