---
id: blk_scoop_pair_closing_into_a_plate
name: Scoop pair closing into a plate
organism: None named in source (Double-Scoop Gripper, soft-rigid tendon-driven); the
  scoop-under action mirrors a human fingertip wedged under a flat object
structure: Two fingers end in shallow concave scoops set back to back, with a rigid
  backbone behind compliant material. Flexed together by tendons they meet edge to
  edge and close up into one flat carrying plate.
function: The closed scoops slide under fragile, deformable items lying flat in cramped
  containers, then lift on the plate the two scoops form. Where the surrounding shelf
  leaves no room to open a gape, that constraint is used to plan the approach instead
  of being fought.
mechanism: Scoop geometry converts tendon pull into a normal force applied under the
  item, so nothing has to be pinched and no lateral room is needed beside it. The
  rigid backbone carries the lifted load in bending rather than relying on friction,
  so the grip survives soft, wet items. On-board camera data sets which finger pair
  and which approach direction the environment allows.
bio_scale_mm:
- 40.0
- 70.0
print_scale_mm:
- 45.0
- 75.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: Scoop curvature radius
  min: null
  max: null
  unit: mm
  note: Sets how thin an item it can slip under and how the two halves mate into a
    plate
- name: Leading lip thickness
  min: null
  max: null
  unit: mm
  note: The gap-floor clearance the brick must get beneath
- name: Plate width when closed
  min: null
  max: null
  unit: mm
  note: Load-bearing area of the formed plate; not reported in abstract
- name: Finger flexion angle to reach plate pose
  min: null
  max: null
  unit: deg
  note: Not reported; sets tendon stroke
- name: Tendon pretension
  min: null
  max: null
  unit: N
  note: Not reported
references:
- doi: 10.1109/icra57147.2024.10611693
  arxiv: null
  title: 'The Double-Scoop Gripper: A Tendon-Driven Soft-Rigid End-Effector for Food
    Handling Exploiting Constraints in Narrow Spaces'
  year: 2024
  resolved: true
tags:
- reach
- grasp
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Class: corner and gap reach. Abstract only; no dimensions, materials or fabrication
  process stated, so both print-evidence lists are empty and bio_scale_mm is not a
  source measure (no organism is named, so it records a proposed scoop-fingertip size).
  Overlaps: brick tip_nail_scoop and its cards blk_human_fingertip_scoop_under_wedge,
  blk_primate_fingernail_scooping_edge, blk_one_way_compliant_fingertip_edge, plus
  blk_hand_scoop_under_and_palm_cage and blk_teleost_jaws_scoop_pinch_from_substrate.
  New content is the two-scoop-to-one-flat-plate closure, which turns a pinch into
  a lift inside a container, and the deliberate use of the surrounding constraint
  as a stop. A printed TPU scoop lip bonded to or over-moulded on a printed rigid
  backbone is straightforward in FDM; the tendon closure and the mating edge flatness
  are the risks.'
provenance:
  query: tapered soft finger narrow gap grasping
  seed: c010
  source: s2
  worker: c010
  batch: 2
---

# Scoop pair closing into a plate

Organism: None named in source (Double-Scoop Gripper, soft-rigid tendon-driven); the scoop-under action mirrors a human fingertip wedged under a flat object.

Structure. Two fingers end in shallow concave scoops set back to back, with a rigid backbone behind compliant material. Flexed together by tendons they meet edge to edge and close up into one flat carrying plate.

Function. The closed scoops slide under fragile, deformable items lying flat in cramped containers, then lift on the plate the two scoops form. Where the surrounding shelf leaves no room to open a gape, that constraint is used to plan the approach instead of being fought.

Mechanism. Scoop geometry converts tendon pull into a normal force applied under the item, so nothing has to be pinched and no lateral room is needed beside it. The rigid backbone carries the lifted load in bending rather than relying on friction, so the grip survives soft, wet items. On-board camera data sets which finger pair and which approach direction the environment allows.

Scale: organism 40 to 70 mm; proposed brick 45 to 75 mm.

References:
- The Double-Scoop Gripper: A Tendon-Driven Soft-Rigid End-Effector for Food Handling Exploiting Constraints in Narrow Spaces (2024), doi:10.1109/icra57147.2024.10611693

Notes. Class: corner and gap reach. Abstract only; no dimensions, materials or fabrication process stated, so both print-evidence lists are empty and bio_scale_mm is not a source measure (no organism is named, so it records a proposed scoop-fingertip size). Overlaps: brick tip_nail_scoop and its cards blk_human_fingertip_scoop_under_wedge, blk_primate_fingernail_scooping_edge, blk_one_way_compliant_fingertip_edge, plus blk_hand_scoop_under_and_palm_cage and blk_teleost_jaws_scoop_pinch_from_substrate. New content is the two-scoop-to-one-flat-plate closure, which turns a pinch into a lift inside a container, and the deliberate use of the surrounding constraint as a stop. A printed TPU scoop lip bonded to or over-moulded on a printed rigid backbone is straightforward in FDM; the tendon closure and the mating edge flatness are the risks.
