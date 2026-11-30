---
id: blk_fingernail_plate_behind_the_pad
name: Fingernail plate behind the pad
organism: Homo sapiens (primate fingernail with the fingertip pulp)
structure: A thin, stiff, curved nail plate covers the dorsal side of the distal phalanx
  and its free edge sits just beyond the soft pulp, so nail and pad form one asymmetric
  contact body with a hard rim behind a soft face.
function: 'The nail gives the soft pad a hard counter-face and a fine line edge, which
  is what lets a finger lift a sheet from a stack, pick a card or peel an orange skin.
  PLATO reports the same gains in its robotic fingertip: better pinch stability and
  force transmission through dorsal contacts on edge-sensitive tasks.'
mechanism: Contact is organised in a fixed order, the rigid rim engages first and
  fixes where the soft layer can buckle, then the pulp takes the load against that
  unyielding backing. In the strain-energy model behind the PLATO design, nail and
  pulp stiffnesses plus the contact geometry decide how the tip splits between bending
  and indentation, so deformation lands at the object edge instead of in the whole
  fingertip. The same rigid rim lets a load applied on the back of the fingertip be
  transmitted into the grasp and read back as proprioceptive information.
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 8.0
- 20.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: length_mm
  min: 8.0
  max: 30.0
  unit: mm
  note: library tip range; the rim version only makes sense at the small end so the
    nail edge stays within reach of the pad edge
- name: rim_thickness_mm
  min: null
  max: null
  unit: mm
  note: no source value; a PETG or PLA rim must clear the 0.8 mm min wall of the tip
    bricks, and thinner rims track the nail's low bending stiffness better
- name: rim_embed_depth_mm
  min: null
  max: null
  unit: mm
  note: how far the rigid rim is buried in the soft pad; PLATO frames this as a stiffness-and-geometry
    choice in its bending-indentation model but gives no dimension in the abstract
- name: hard_to_soft_stiffness_contrast
  min: null
  max: null
  unit: null
  note: PLATO's stated design lever (material stiffness and contact geometry govern
    deformation partitioning); no ratio published in the abstract, propose PLA or
    PETG rim against tpu95a pad
- name: pad_layer_over_rim_mm
  min: null
  max: null
  unit: mm
  note: thickness of pulp left in front of the rim, the parameter that decides whether
    the rim bites an edge or the pad simply bulges past it
references:
- doi: null
  arxiv: '2602.05156'
  title: 'PLATO Hand: Shaping Contact Behavior with Fingernails for Precise Manipulation'
  year: 2026
  resolved: true
tags:
- conform
- grasp
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: no library brick has a load-bearing rigid element inside a soft tip;
  pad_pocket embeds a sensor, pad_plain is homogeneous, pad_scales is a texture, so
  this is a new tip family. Kept separate from the dual-stiffness pad card because
  the mechanism is a hard thin RIM that localises contact to a line, not a soft bulk
  layer over a flat backing. Both print-evidence lists are empty on purpose: the PLATO
  abstract never says the fingertip was printed, so I have no basis to place it in
  either. Confidence is capped by that absence plus our single-material-per-part print
  reality, where the rim means a two-part assembly or an insert rather than one print.
  bio_scale_mm is not source-reported; it is the human nail-plus-pad width and length
  envelope scaled to the 8 to 20 mm tip brick. Tasks it maps onto are exactly ours:
  paper singulation, card picking and peeling are edge-engagement and scraping actions.
  Only the abstract was available for this paper.'
provenance:
  query: compliant fingertip design
  seed: s052
  source: arxiv
  worker: s052
  batch: 1
---

# Fingernail plate behind the pad

Organism: Homo sapiens (primate fingernail with the fingertip pulp).

Structure. A thin, stiff, curved nail plate covers the dorsal side of the distal phalanx and its free edge sits just beyond the soft pulp, so nail and pad form one asymmetric contact body with a hard rim behind a soft face.

Function. The nail gives the soft pad a hard counter-face and a fine line edge, which is what lets a finger lift a sheet from a stack, pick a card or peel an orange skin. PLATO reports the same gains in its robotic fingertip: better pinch stability and force transmission through dorsal contacts on edge-sensitive tasks.

Mechanism. Contact is organised in a fixed order, the rigid rim engages first and fixes where the soft layer can buckle, then the pulp takes the load against that unyielding backing. In the strain-energy model behind the PLATO design, nail and pulp stiffnesses plus the contact geometry decide how the tip splits between bending and indentation, so deformation lands at the object edge instead of in the whole fingertip. The same rigid rim lets a load applied on the back of the fingertip be transmitted into the grasp and read back as proprioceptive information.

Scale: organism 10 to 18 mm; proposed brick 8 to 20 mm.

References:
- PLATO Hand: Shaping Contact Behavior with Fingernails for Precise Manipulation (2026), arXiv:2602.05156

Notes. Overlap: no library brick has a load-bearing rigid element inside a soft tip; pad_pocket embeds a sensor, pad_plain is homogeneous, pad_scales is a texture, so this is a new tip family. Kept separate from the dual-stiffness pad card because the mechanism is a hard thin RIM that localises contact to a line, not a soft bulk layer over a flat backing. Both print-evidence lists are empty on purpose: the PLATO abstract never says the fingertip was printed, so I have no basis to place it in either. Confidence is capped by that absence plus our single-material-per-part print reality, where the rim means a two-part assembly or an insert rather than one print. bio_scale_mm is not source-reported; it is the human nail-plus-pad width and length envelope scaled to the 8 to 20 mm tip brick. Tasks it maps onto are exactly ours: paper singulation, card picking and peeling are edge-engagement and scraping actions. Only the abstract was available for this paper.
