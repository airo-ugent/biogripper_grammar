---
id: blk_scott_linkage_scooping_finger
name: Scott linkage scooping finger
organism: none (engineered straight-line linkage; no organism named)
structure: Two Scott linkages coupled to passive elastic elements and driven by a
  single linear driving device, with the fingers mountable symmetrically or asymmetrically
  and the whole gripper tiltable.
function: Slides a lip under a flat object lying on a surface and raises it - cards
  in the paper, which is our flat cloth and label case - while the same finger also
  gives a parallel pinch and an enveloping grasp.
mechanism: The Scott linkage holds its tracing point on a straight line by geometric
  constraint, so the fingertip travels vertically without rotating and can be driven
  into the gap under a sheet. A spring limit lets the finger float vertically when
  the surface resists, so the linear drive does not need exact height positioning
  against environmental constraints. When one side is blocked the elastic elements
  let that phalanx wrap, and in the asymmetric mounting the tilted gripper holds sheet
  material more stably than the symmetric scoop.
bio_scale_mm:
- 100.0
- 220.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: vertical_float_mm
  min: 5.0
  max: 25.0
  unit: mm
  note: proposed; travel allowed by the spring limit before the finger hard-stops
    on the surface
- name: finger_length_mm
  min: 80.0
  max: 150.0
  unit: mm
  note: proposed for a cobot scoop finger; the abstract gives no dimension
- name: scoop_lip_lead_angle_deg
  min: 0.0
  max: 15.0
  unit: deg
  note: proposed; wedge angle that starts the lip under a sheet, cf. brick tip_nail_scoop
- name: gripper_tilt_asymmetric_deg
  min: 0.0
  max: 30.0
  unit: deg
  note: proposed span for the asymmetric scooping configuration the abstract says
    improves sheet stability; value not stated
- name: spring_limit_preload_N
  min: null
  max: null
  unit: N
  note: exists in the design (spring limit against environmental constraints), value
    not in the abstract
- name: straightness_deviation_mm
  min: null
  max: null
  unit: mm
  note: the parameter to measure on a printed Scott cell; the only deviation figure
    I found in this family is the 0.492 mm of card 4
references:
- doi: 10.23919/iccas66577.2025.11301297
  arxiv: null
  title: A Novel Robot Gripper with Scott Linkage for Scooping and Self-Adaptive Grasp
    in Environmental Constraints
  year: 2025
  resolved: true
- doi: 10.1109/icia64617.2025.11277636
  arxiv: null
  title: A Novel Robot Gripper with Scott Linkage for Scooping and Self-Adaptive Grasp
    in Environmental Constraints*
  year: 2025
  resolved: true
tags:
- grasp
- capture
- conform
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'PROVENANCE: the ICCAS record is one of this seed''s hits but carried no abstract
  there; the abstract I used for it sits in the sibling seed''s cache (experiments/scout/batch-02/hits/k009.json
  item 2), and the k009 worker will almost certainly file the same paper, so treat
  this card as a duplicate of that one. The ICIA record (same authors, starred title
  variant) is title-only and adds nothing but the second venue. No dimension, material,
  print or servo model appears in the abstract, so every parameter is flagged proposed
  and the mechanism paragraph rests on what the Scott linkage is and on the abstract''s
  own claims (bimodal scooping, spring limit, vertical flexibility, card grasping).
  Target bricks: tip_nail_scoop (the scoop lip) and dxl_joint (the transmission);
  overlap with card 4 in that both are straight-line fingertip guides, and with blk_buckling_planta_adaptive_finger
  in the passive-elastic sense only. Confidence would rise to about 0.7 if the PDF
  gives link lengths and a printed build, which the abstract''s ''lower production
  costs'' hints at but does not state.'
provenance:
  query: underactuated linkage gripper self-adaptive
  seed: k012
  source: crossref
  worker: k012
  batch: 2
---

# Scott linkage scooping finger

Organism: none (engineered straight-line linkage; no organism named).

Structure. Two Scott linkages coupled to passive elastic elements and driven by a single linear driving device, with the fingers mountable symmetrically or asymmetrically and the whole gripper tiltable.

Function. Slides a lip under a flat object lying on a surface and raises it - cards in the paper, which is our flat cloth and label case - while the same finger also gives a parallel pinch and an enveloping grasp.

Mechanism. The Scott linkage holds its tracing point on a straight line by geometric constraint, so the fingertip travels vertically without rotating and can be driven into the gap under a sheet. A spring limit lets the finger float vertically when the surface resists, so the linear drive does not need exact height positioning against environmental constraints. When one side is blocked the elastic elements let that phalanx wrap, and in the asymmetric mounting the tilted gripper holds sheet material more stably than the symmetric scoop.

Scale: organism 100 to 220 mm; proposed brick 80 to 150 mm.

References:
- A Novel Robot Gripper with Scott Linkage for Scooping and Self-Adaptive Grasp in Environmental Constraints (2025), doi:10.23919/iccas66577.2025.11301297
- A Novel Robot Gripper with Scott Linkage for Scooping and Self-Adaptive Grasp in Environmental Constraints* (2025), doi:10.1109/icia64617.2025.11277636

Notes. PROVENANCE: the ICCAS record is one of this seed's hits but carried no abstract there; the abstract I used for it sits in the sibling seed's cache (experiments/scout/batch-02/hits/k009.json item 2), and the k009 worker will almost certainly file the same paper, so treat this card as a duplicate of that one. The ICIA record (same authors, starred title variant) is title-only and adds nothing but the second venue. No dimension, material, print or servo model appears in the abstract, so every parameter is flagged proposed and the mechanism paragraph rests on what the Scott linkage is and on the abstract's own claims (bimodal scooping, spring limit, vertical flexibility, card grasping). Target bricks: tip_nail_scoop (the scoop lip) and dxl_joint (the transmission); overlap with card 4 in that both are straight-line fingertip guides, and with blk_buckling_planta_adaptive_finger in the passive-elastic sense only. Confidence would rise to about 0.7 if the PDF gives link lengths and a printed build, which the abstract's 'lower production costs' hints at but does not state.
