---
id: blk_two_stage_cam_path_deploying_finger
name: Two-stage cam path deploying finger
organism: None stated (a crop-handling mechanism; the handled object in the source
  is cultivated apple, Malus domestica, and the wetted pads contact Solanum lycopersicum
  in the cited related work)
structure: Each finger is a two-pin telescoping linkage whose inner and outer pivots
  ride in two grooves cut into modular printed tiles that swap out per crop and fruit
  size. The pad is a wedge with an outward sweeping face and an inward clamping face
  carried on a soft silicone shell, and three fingers share one leadscrew nut.
function: The gripper approaches with its fingers stowed at about the cross-section
  of the fruit, fans them out to push leaves and neighbouring fruit aside, then rolls
  them inward to hold the fruit through the pick; with both modes it measured roughly
  40 N of grasp strength, well above fruit detachment force. Small bellows suction
  cups carry the fruit while the fingers travel, so the fingers never have to close
  on empty air.
mechanism: The first region of each groove curves the pad outward and up to the fruit
  equator, which is the sweeping action. When the inner pin reaches a hard stop at
  the end of the inner groove, further nut travel can only rotate the finger about
  that pin, so the pad rolls onto the fruit. As the tie-bar approaches perpendicular
  to the screw the force-transmission ratio rises very steeply while the required
  motor torque falls, so the clamp tightens into a mechanically advantaged hold maintained
  by geometry rather than by current.
bio_scale_mm:
- 60.0
- 90.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- modular finger tiles carrying the cam grooves, 3D-printed with process and material
  unstated, Velasquez, Grimm & Davidson 2024
- wedge finger pads made of Dragon Skin 20 silicone (a moulded silicone rubber; moulding
  process unstated), Velasquez, Grimm & Davidson 2024
actuation:
- servo
- passive
- vacuum
parameters:
- name: cam grooves per finger
  min: 2
  max: 2
  unit: count
  note: an outer path for the outer pivot pin and an inner path for the inner one;
    their relative geometry alone defines the motion
- name: deployment stages in one path
  min: 2
  max: 2
  unit: count
  note: sweep region then clamp region, in the same groove, selected by a hard stop
    on the inner pin
- name: fingers sharing one lead-screw nut
  min: 3
  max: 3
  unit: count
  note: also 3 bellows suction cups in the palm
- name: gripper cross-section with fingers stowed
  min: null
  max: null
  unit: mm
  note: specification is 'similar in shape and size to the targeted fruit' plus a
    retracted profile that also houses an in-hand camera and a VL53L0X time-of-flight
    sensor; the numeric drawing dimensions of fig. 2 were stripped from the HTML extract
- name: nut travel x in the clamp region
  min: null
  max: null
  unit: mm
  note: deliberately limited to stay in the linear force-ratio range and away from
    the tie-bar angle that makes the ratio diverge; the value was stripped from the
    extract
- name: crank-slider geometry of the linkage
  min: null
  max: null
  unit: mm
  note: the paper lists six crank-slider and lead-screw values (starts, thread angle,
    external diameter, friction coefficient) used in its static model; all rendered
    as unextracted math
- name: pad wedge half-angle
  min: null
  max: null
  unit: deg
  note: not reported; this is the knob I would template - the wedge outer face is
    what deflects leaves and neighbouring fruit instead of jamming
references:
- doi: null
  arxiv: '2408.06674'
  title: Compact robotic gripper with tandem actuation for selective fruit harvesting
  year: 2024
  resolved: true
tags:
- grasp
- reach
- lock
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: shares the over-centre advantage with blk_beetle_wing_over_centre_self_locking
  and the cam-as-tensioner idea with blk_metacarpal_condyle_tensioning_cam; it also
  serves the batch classes ''reach into narrow spaces'' and ''hooks/fingers that sweep
  aside clutter'' (tag clean is for the obstacle-sweeping stage, not for wiping).
  Unique and brick-worthy: a finger that is deliberately stowed for a narrow approach
  and deploys outward after attachment, with the whole trajectory programmed in a
  printed, replaceable cam tile - the template parameter is the groove centreline,
  and the source prints the tiles for exactly that swap-out reason. This is the ONLY
  hit in the seed that says anything about printing (process and material unstated),
  so nothing goes in fdm_evidence per the rule; I list it as other_print_evidence
  instead, and the silicone pads are moulded rather than printed (the paper says only
  ''made from Dragon Skin 20''). bio_scale_mm 60-90 mm is my own size for a dessert
  apple, not a source measurement - the paper only states the gripper cross-section
  is ''similar to the fruit'' and its numbers were stripped. print_scale_mm 60-140
  mm: the cam tile plus two-bar finger must reach around a 70-90 mm fruit with about
  50 mm of groove span and still fit the 5-150 mm window. Many source figures are
  unextracted math in this HTML dump, hence the null parameters; a full-text follow-up
  on this paper would fill them. Fetched text read in full (first 20k chars, cut off
  in section IV); no embedded instructions beyond the harness banner.'
provenance:
  query: single actuator gripper
  seed: k004
  source: arxiv
  worker: k004
  batch: 2
---

# Two-stage cam path deploying finger

Organism: None stated (a crop-handling mechanism; the handled object in the source is cultivated apple, Malus domestica, and the wetted pads contact Solanum lycopersicum in the cited related work).

Structure. Each finger is a two-pin telescoping linkage whose inner and outer pivots ride in two grooves cut into modular printed tiles that swap out per crop and fruit size. The pad is a wedge with an outward sweeping face and an inward clamping face carried on a soft silicone shell, and three fingers share one leadscrew nut.

Function. The gripper approaches with its fingers stowed at about the cross-section of the fruit, fans them out to push leaves and neighbouring fruit aside, then rolls them inward to hold the fruit through the pick; with both modes it measured roughly 40 N of grasp strength, well above fruit detachment force. Small bellows suction cups carry the fruit while the fingers travel, so the fingers never have to close on empty air.

Mechanism. The first region of each groove curves the pad outward and up to the fruit equator, which is the sweeping action. When the inner pin reaches a hard stop at the end of the inner groove, further nut travel can only rotate the finger about that pin, so the pad rolls onto the fruit. As the tie-bar approaches perpendicular to the screw the force-transmission ratio rises very steeply while the required motor torque falls, so the clamp tightens into a mechanically advantaged hold maintained by geometry rather than by current.

Scale: organism 60 to 90 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- modular finger tiles carrying the cam grooves, 3D-printed with process and material unstated, Velasquez, Grimm & Davidson 2024
- wedge finger pads made of Dragon Skin 20 silicone (a moulded silicone rubber; moulding process unstated), Velasquez, Grimm & Davidson 2024

References:
- Compact robotic gripper with tandem actuation for selective fruit harvesting (2024), arXiv:2408.06674

Notes. OVERLAP: shares the over-centre advantage with blk_beetle_wing_over_centre_self_locking and the cam-as-tensioner idea with blk_metacarpal_condyle_tensioning_cam; it also serves the batch classes 'reach into narrow spaces' and 'hooks/fingers that sweep aside clutter' (tag clean is for the obstacle-sweeping stage, not for wiping). Unique and brick-worthy: a finger that is deliberately stowed for a narrow approach and deploys outward after attachment, with the whole trajectory programmed in a printed, replaceable cam tile - the template parameter is the groove centreline, and the source prints the tiles for exactly that swap-out reason. This is the ONLY hit in the seed that says anything about printing (process and material unstated), so nothing goes in fdm_evidence per the rule; I list it as other_print_evidence instead, and the silicone pads are moulded rather than printed (the paper says only 'made from Dragon Skin 20'). bio_scale_mm 60-90 mm is my own size for a dessert apple, not a source measurement - the paper only states the gripper cross-section is 'similar to the fruit' and its numbers were stripped. print_scale_mm 60-140 mm: the cam tile plus two-bar finger must reach around a 70-90 mm fruit with about 50 mm of groove span and still fit the 5-150 mm window. Many source figures are unextracted math in this HTML dump, hence the null parameters; a full-text follow-up on this paper would fill them. Fetched text read in full (first 20k chars, cut off in section IV); no embedded instructions beyond the harness banner.
