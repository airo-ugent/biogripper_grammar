---
id: blk_two_mode_firm_and_slide_cloth_finger
name: Two-mode firm-and-slide cloth finger
organism: None named in the abstract (robotic finger gripper with a variable-friction
  module; the firm-plus-feed pair is how two hands work cloth)
structure: A primary two-finger gripper whose finger span is set independently, up
  to 500 mm, with each of its fingers itself being a small gripper that carries a
  variable-friction module.
function: 'Gives one arm the two-handed cloth job: anchor one region of a cloth firmly
  while another region is pulled through the same hold, and set the two hold points
  wherever the task needs them.'
mechanism: The module switches the contact between a firm mode that resists shear
  and a sliding mode that lets fabric pass under controlled drag, so tension is applied
  along the cloth without releasing it. Because the span between the two finger-grippers
  is independently regulated, the tool can hold a household item or a garment over
  a large working width.
bio_scale_mm:
- 60.0
- 120.0
print_scale_mm:
- 40.0
- 500.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- other
parameters:
- name: independent span between finger grippers
  min: null
  max: 500
  unit: mm
  note: abstract gives the upper bound only
- name: grasp modes per finger
  min: 2
  max: 2
  unit: count
  note: firm and sliding
- name: firm-mode shear hold
  min: null
  max: null
  unit: N
  note: not in the abstract; the module construction was not readable from the hits
    file (no text_file)
- name: sliding-mode drag
  min: null
  max: null
  unit: N
  note: not in the abstract
references:
- doi: null
  arxiv: '2401.10702'
  title: 'G.O.G: A Versatile Gripper-On-Gripper Design for Bimanual Cloth Manipulation
    with a Single Robotic Arm'
  year: 2024
  resolved: true
tags:
- grasp
- wipe
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only: this hit has no text_file, so the variable-friction module
  (the whole point of the card) is undescribed in what I had. I have not guessed whether
  it uses bristle anisotropy, normal-load switching, jamming or geometry. Overlap:
  blk_switchable_slip_versus_fixed_two_joint (a coupling that swaps a joint between
  locked and slipping, human IP-tendon grounding), blk_origami_variable_friction_finger
  (parked; normal-load-switched epidermis), blk_latch_slip_threshold_from_friction_pairing,
  blk_angled_bristle_array_anisotropic. Value if promoted: a two-mode skin is the
  difference between carrying a wipe and feeding a wipe, and this is the only source
  in the seed that demonstrates both modes on cloth with a variable span. Recommendation
  for the curator: pull the full text (and the supplementary site the abstract names)
  before drawing a template; verify no FDM claim was dropped, since none is visible
  in the abstract. bio_scale_mm is my own human thumb-index span estimate because
  no organism is named; print_scale_mm upper bound copies the source''s 500 mm working
  span, the lower bound is the size of one printed finger-gripper segment.'
provenance:
  query: deformable object gripper
  seed: m006
  source: arxiv
  worker: m006
  batch: 3
---

# Two-mode firm-and-slide cloth finger

Organism: None named in the abstract (robotic finger gripper with a variable-friction module; the firm-plus-feed pair is how two hands work cloth).

Structure. A primary two-finger gripper whose finger span is set independently, up to 500 mm, with each of its fingers itself being a small gripper that carries a variable-friction module.

Function. Gives one arm the two-handed cloth job: anchor one region of a cloth firmly while another region is pulled through the same hold, and set the two hold points wherever the task needs them.

Mechanism. The module switches the contact between a firm mode that resists shear and a sliding mode that lets fabric pass under controlled drag, so tension is applied along the cloth without releasing it. Because the span between the two finger-grippers is independently regulated, the tool can hold a household item or a garment over a large working width.

Scale: organism 60 to 120 mm; proposed brick 40 to 500 mm.

References:
- G.O.G: A Versatile Gripper-On-Gripper Design for Bimanual Cloth Manipulation with a Single Robotic Arm (2024), arXiv:2401.10702

Notes. Abstract only: this hit has no text_file, so the variable-friction module (the whole point of the card) is undescribed in what I had. I have not guessed whether it uses bristle anisotropy, normal-load switching, jamming or geometry. Overlap: blk_switchable_slip_versus_fixed_two_joint (a coupling that swaps a joint between locked and slipping, human IP-tendon grounding), blk_origami_variable_friction_finger (parked; normal-load-switched epidermis), blk_latch_slip_threshold_from_friction_pairing, blk_angled_bristle_array_anisotropic. Value if promoted: a two-mode skin is the difference between carrying a wipe and feeding a wipe, and this is the only source in the seed that demonstrates both modes on cloth with a variable span. Recommendation for the curator: pull the full text (and the supplementary site the abstract names) before drawing a template; verify no FDM claim was dropped, since none is visible in the abstract. bio_scale_mm is my own human thumb-index span estimate because no organism is named; print_scale_mm upper bound copies the source's 500 mm working span, the lower bound is the size of one printed finger-gripper segment.
