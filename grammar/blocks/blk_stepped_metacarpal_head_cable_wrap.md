---
id: blk_stepped_metacarpal_head_cable_wrap
name: Stepped metacarpal head cable wrap
organism: Homo sapiens (metacarpal head condyle under the flexor tendon)
structure: The knuckle surface that the flexor cable wraps is stepped rather than
  a single smooth cylinder, and the joints run on bearings; the source lists both
  as the hand's low-friction features alongside 1:1 digit proportions. In the hand
  the metacarpal head is a cam whose effective radius changes through flexion while
  the tendon rides it inside its pulley.
function: It holds the cable's moment arm near the designed value through the curl
  and keeps the cable sawing into the printed knuckle, which is what preserves the
  fixed joint-angle ratio the analytic model assumes and the friction that otherwise
  makes the ratio configuration-dependent.
mechanism: A stepped wrap face presents different radii at successive bands of flexion,
  so the cable length pulled per degree of joint turns stays near the constant the
  routing geometry was solved with, while a bearing takes the cable's radial load
  off the printed wall. The paper names both devices without any dimension, coefficient
  or bearing designation, and its bearings are commercial parts rather than printed
  ones. A printed version therefore substitutes a hard, low-friction wrap face and
  must live with a moment arm that still varies, which is the residual error the compensation
  model then absorbs.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: knuckle wrap width
  min: 15
  max: 25
  unit: mm
  note: human metacarpal head scale, general anatomy; the source reports proportions
    only
- name: number of steps on the wrap face
  min: null
  max: null
  unit: steps
  note: '''stepped metacarpal heads'' stated with no geometry; sweep 1 to 3 steps
    as the template knob'
- name: step height
  min: null
  max: null
  unit: mm
  note: not in the extracted text; must stay near the layer height so the cable does
    not catch on a ledge
- name: wrap radius per joint
  min: null
  max: null
  unit: mm
  note: the pulley radius at DIP, PIP and MCP sets the coupling ratio; the source's
    DIP:PIP:MCP ratio numerals render blank in our scrape
- name: guide-to-joint-centre distance
  min: null
  max: null
  unit: mm
  note: the fixed distance and initial included angle that set the cosine-law MCP
    mapping; values lost in extraction
- name: servo hub radius
  min: null
  max: null
  unit: mm
  note: the first gain stage between commanded servo angle and joint angle; cables
    wind on hubs in the palm
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.5
status: parked
restricted: false
notes: 'Overlap: heavy. blk_metacarpal_condyle_tensioning_cam, blk_annular_pulley_tendon_trochlea,
  blk_finger_flexor_sheath_annular_pulleys, blk_center_of_rotation_tendon_routing_guide
  and blk_carpal_tunnel_retinacular_restraint all already cover a cam or guide that
  holds the cable''s moment arm and cuts rub, and the last of those raises the same
  doubt about H-PAC''s non-printed bearings in its notes. This card''s only new content
  is the word ''stepped'' from the source''s low-friction clause, which the figure-eight
  and cable-spring cards each relegated to a note, so it is a weak card and the curator
  may prefer to merge it into blk_metacarpal_condyle_tensioning_cam as a second reference.
  print_scale_mm 12-30 mm is one knuckle segment, matched to the human head width
  rather than any source dimension. Confidence 0.5 because every geometry number is
  missing and a stepped printed wrap face under cyclic wiping loads is exactly the
  part these sources leave unverified: no wear, friction coefficient or material is
  reported anywhere in the extracted text, and the source''s own solution uses metal
  bearings. Both evidence lists empty - no fabrication process is stated. No instruction-like
  text in the fetched full text.'
provenance:
  query: H-PAC Hand
  seed: f05
  source: arxiv
  worker: f05
  batch: 2
---

# Stepped metacarpal head cable wrap

Organism: Homo sapiens (metacarpal head condyle under the flexor tendon).

Structure. The knuckle surface that the flexor cable wraps is stepped rather than a single smooth cylinder, and the joints run on bearings; the source lists both as the hand's low-friction features alongside 1:1 digit proportions. In the hand the metacarpal head is a cam whose effective radius changes through flexion while the tendon rides it inside its pulley.

Function. It holds the cable's moment arm near the designed value through the curl and keeps the cable sawing into the printed knuckle, which is what preserves the fixed joint-angle ratio the analytic model assumes and the friction that otherwise makes the ratio configuration-dependent.

Mechanism. A stepped wrap face presents different radii at successive bands of flexion, so the cable length pulled per degree of joint turns stays near the constant the routing geometry was solved with, while a bearing takes the cable's radial load off the printed wall. The paper names both devices without any dimension, coefficient or bearing designation, and its bearings are commercial parts rather than printed ones. A printed version therefore substitutes a hard, low-friction wrap face and must live with a moment arm that still varies, which is the residual error the compensation model then absorbs.

Scale: organism 15 to 25 mm; proposed brick 12 to 30 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlap: heavy. blk_metacarpal_condyle_tensioning_cam, blk_annular_pulley_tendon_trochlea, blk_finger_flexor_sheath_annular_pulleys, blk_center_of_rotation_tendon_routing_guide and blk_carpal_tunnel_retinacular_restraint all already cover a cam or guide that holds the cable's moment arm and cuts rub, and the last of those raises the same doubt about H-PAC's non-printed bearings in its notes. This card's only new content is the word 'stepped' from the source's low-friction clause, which the figure-eight and cable-spring cards each relegated to a note, so it is a weak card and the curator may prefer to merge it into blk_metacarpal_condyle_tensioning_cam as a second reference. print_scale_mm 12-30 mm is one knuckle segment, matched to the human head width rather than any source dimension. Confidence 0.5 because every geometry number is missing and a stepped printed wrap face under cyclic wiping loads is exactly the part these sources leave unverified: no wear, friction coefficient or material is reported anywhere in the extracted text, and the source's own solution uses metal bearings. Both evidence lists empty - no fabrication process is stated. No instruction-like text in the fetched full text.
