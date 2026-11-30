---
id: blk_modular_palm_with_adjustable_digit_bases
name: Modular palm with adjustable digit bases
organism: None reported - printed palm hub of a multi-digit hand, carrying the human-style
  opposable thumb that Shaw 2023 names as its kinematic template
structure: 'One printed palm plate repeats the same digit-root interface, so the length
  or number of fingers and the distances between them can be changed for a task or
  a repair without redrawing the fingers. Base placement and mounting angle are free
  variables rather than fixed geometry: PACT optimises link lengths, joint offsets,
  mounting angles and base placements as one set, constrained by servo-servo interference,
  assembly clearances and a flat-hand protrusion limit.'
function: 'It turns the palm into a parameterised hub instead of a one-off part: fewer
  distinct printed parts means in-house repair with a cheap printer, and re-laying
  the digit bases is the cheap route to a bigger thumb-to-finger contact area. For
  the gripper library this is the brick that decides what a finger set can reach and
  grasp, independently of the finger design.'
mechanism: Versatility is scored as opposability volume, the intersection of the thumb
  workspace with each finger's workspace over sampled joint configurations, so moving
  a base or tilting a digit root changes the score as directly as adding DoF. LEAP
  Hand's index, middle and ring volumes rise from Allegro's 409,135 / 348,809 / 204,281
  mm3 to 1,125,556 / 1,056,746 / 804,618 mm3, with LEAP-C in between, from the same
  motors and parts plus better-placed joints. Because the bound on placement is the
  servo bodies colliding and the fingers poking out of a flat hand, the printable
  design space is a clearance problem, not a joint problem.
bio_scale_mm:
- 80.0
- 105.0
print_scale_mm:
- 90.0
- 140.0
fdm_evidence:
- LEAP Hand hard palm and interchangeable finger parts printed on a commodity filament
  printer, printed palm explicitly named - Shaw 2023
other_print_evidence:
- PACT Hand fabricated and validated by teleoperation and an imitation-learning demonstration,
  additive process not stated in the abstract - Sasazaki 2026
actuation:
- servo
- passive
parameters:
- name: digits_on_palm
  min: 3
  max: 5
  unit: count
  note: source states the number of fingers is a modularity variable; the two hands
    compared here are four-digit plus thumb designs and the ROBEL/D'Manus comparison
    runs on two fingers and a thumb
- name: inter_finger_base_spacing
  min: 15
  max: 30
  unit: mm
  note: proposed; the source names inter-finger distance as a design variable but
    gives no value
- name: digit_base_mounting_angle
  min: 0
  max: 45
  unit: deg
  note: proposed span for the splayed fan of a palm; PACT lists mounting angles among
    the optimised parameters without publishing values in the abstract
- name: finger_length_scale
  min: 0.7
  max: 1.3
  unit: x baseline link
  note: modularity variable named by Shaw 2023 ('the length or number of fingers');
    scale rather than absolute
- name: palm_plate_thickness
  min: 3
  max: 6
  unit: mm
  note: proposed; must carry the reaction of four or five digit roots and is the obvious
    place for the mount families (iso50, rm49, rq85_finger) to bolt in
- name: opposability_volume_per_digit
  min: 204281
  max: 1125556
  unit: mm^3
  note: Table II worst-to-best; the metric to maximise while spacing the bases
- name: flat_hand_protrusion_limit
  min: null
  max: null
  unit: mm
  note: named as an assembly constraint by PACT, value not in the abstract; bounds
    how far a digit base may stand proud of the palm
- name: servos_per_hand
  min: 12
  max: 17
  unit: count
  note: 17 for the PACT hand; LEAP's count is not in the text read, and neither source
    names a servo model
references:
- doi: null
  arxiv: '2309.06440'
  title: 'LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2610.18443'
  title: 'PACT: Posture-Aligned Co-Design Technique for Hand Configuration and Retargeting
    in Multi-Finger Imitation Learning'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.8
status: merged
restricted: false
notes: 'OVERLAP: expected to merge into the palm brick (currently ''palm'', family
  hub, biology brittle-star central disc) rather than stand beside it, and it touches
  blk_articulated_primate_palm_carpus, blk_thumb_saddle_cmc_opposition_joint and blk_thumb_abduction_palm_plane_scoop;
  its unique content is the printed, deliberately re-lay-out-able digit-base interface
  plus the opposability-volume numbers. LEAP-C Hand is the useful control here - same
  motors and printed parts, older joint layout - so a template could carry the layout
  change alone. print_scale_mm proposed from Fig. 2 (hand larger than a human hand),
  not from a dimension. I deliberately did not claim a specific thumb-base position:
  the text read does not give LEAP''s thumb geometry. bio_scale_mm is an adult human
  palm estimate; the sources report no anatomy size.'
provenance:
  query: LEAP Hand
  seed: v003
  source: arxiv
  worker: v003
  batch: 2
---

# Modular palm with adjustable digit bases

Organism: None reported - printed palm hub of a multi-digit hand, carrying the human-style opposable thumb that Shaw 2023 names as its kinematic template.

Structure. One printed palm plate repeats the same digit-root interface, so the length or number of fingers and the distances between them can be changed for a task or a repair without redrawing the fingers. Base placement and mounting angle are free variables rather than fixed geometry: PACT optimises link lengths, joint offsets, mounting angles and base placements as one set, constrained by servo-servo interference, assembly clearances and a flat-hand protrusion limit.

Function. It turns the palm into a parameterised hub instead of a one-off part: fewer distinct printed parts means in-house repair with a cheap printer, and re-laying the digit bases is the cheap route to a bigger thumb-to-finger contact area. For the gripper library this is the brick that decides what a finger set can reach and grasp, independently of the finger design.

Mechanism. Versatility is scored as opposability volume, the intersection of the thumb workspace with each finger's workspace over sampled joint configurations, so moving a base or tilting a digit root changes the score as directly as adding DoF. LEAP Hand's index, middle and ring volumes rise from Allegro's 409,135 / 348,809 / 204,281 mm3 to 1,125,556 / 1,056,746 / 804,618 mm3, with LEAP-C in between, from the same motors and parts plus better-placed joints. Because the bound on placement is the servo bodies colliding and the fingers poking out of a flat hand, the printable design space is a clearance problem, not a joint problem.

Scale: organism 80 to 105 mm; proposed brick 90 to 140 mm.

FDM evidence:
- LEAP Hand hard palm and interchangeable finger parts printed on a commodity filament printer, printed palm explicitly named - Shaw 2023

Other print evidence (not FDM):
- PACT Hand fabricated and validated by teleoperation and an imitation-learning demonstration, additive process not stated in the abstract - Sasazaki 2026

References:
- LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning (2023), arXiv:2309.06440
- PACT: Posture-Aligned Co-Design Technique for Hand Configuration and Retargeting in Multi-Finger Imitation Learning (2026), arXiv:2610.18443

Notes. OVERLAP: expected to merge into the palm brick (currently 'palm', family hub, biology brittle-star central disc) rather than stand beside it, and it touches blk_articulated_primate_palm_carpus, blk_thumb_saddle_cmc_opposition_joint and blk_thumb_abduction_palm_plane_scoop; its unique content is the printed, deliberately re-lay-out-able digit-base interface plus the opposability-volume numbers. LEAP-C Hand is the useful control here - same motors and printed parts, older joint layout - so a template could carry the layout change alone. print_scale_mm proposed from Fig. 2 (hand larger than a human hand), not from a dimension. I deliberately did not claim a specific thumb-base position: the text read does not give LEAP's thumb geometry. bio_scale_mm is an adult human palm estimate; the sources report no anatomy size.
