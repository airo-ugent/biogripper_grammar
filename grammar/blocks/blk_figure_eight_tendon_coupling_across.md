---
id: blk_figure_eight_tendon_coupling_across
name: Figure-eight tendon coupling across finger joints
organism: Homo sapiens (human long finger, MCP-PIP-DIP chain)
structure: The human long finger is a chain of three hinges (MCP, PIP, DIP) whose
  flexor tendons run over pulleys at each joint and are joined to an extensor hood
  on the back. H-PAC copies that three-hinge chain in a modular printed finger and
  replaces the two tendon systems with one cable that crosses itself once between
  the pulleys of adjacent joints, plus a separate spring-loaded cable for extension.
function: 'One forearm muscle flexes all three joints of a digit in a fixed, coordinated
  curl instead of driving each hinge separately. For the gripper the same coupling
  turns a three-DoF finger into a single servo, which is what keeps a modular hand
  compact, light and cheap: six servos cover fifteen joint DoFs.'
mechanism: Because the cable wraps two neighbouring joint pulleys in opposite senses,
  shortening taken up at one joint is given back at the other, so the two joints must
  rotate through angles fixed by their pulley radii; matched radii give an equal-angle
  curl. The MCP angle is not a simple radius ratio but a chord closing on fixed guides,
  so it follows a cosine-law mapping of cable retraction. The resulting actuator-to-joint
  map is block-sparse (fifteen non-zero terms), so one servo column predicts one finger.
bio_scale_mm:
- 55.0
- 100.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: coupled joints per tendon actuator
  min: 3
  max: 3
  unit: joints
  note: 'source: one position-controlled servo drives MCP, PIP and DIP of a long finger
    through figure-eight routing'
- name: DIP:PIP:MCP pulley-radius ratio
  min: null
  max: null
  unit: '-'
  note: the source states a designed radius ratio and the ideal joint-angle ratio
    it yields, but both numerals were lost when the PDF was flattened to text; equal
    radii on the two coupled joints give the equal-angle case
- name: joint-angle ratio of the two coupled joints
  min: 1.0
  max: 1.0
  unit: '-'
  note: valid only for the equal-angle synergy; the source's own ratio is unrecoverable
    from the extracted text
- name: guide-to-joint-centre distance (MCP chord)
  min: null
  max: null
  unit: mm
  note: the fixed distances and initial included angle that set the cosine-law MCP
    mapping; values lost in extraction, so a template must sweep them
- name: servo hub radius (tendon displacement per servo degree)
  min: null
  max: null
  unit: mm
  note: the cable winds on servo hubs in the palm; radius is the first gain stage
    between servo angle and joint angle and is the natural knob for a printed hub
    brick (candidate source for the spool brick)
- name: predictable joint-angle error after analytic compensation
  min: 0.18
  max: 0.23
  unit: deg
  note: 'MAE over monotonic servo sweeps: index DIP 1.15 deg uncompensated to 0.18
    deg compensated, all nine evaluated joints below 0.23 deg'
- name: finger-module length, MCP to fingertip
  min: 60
  max: 100
  unit: mm
  note: my proposal at the source's 1:1 human-hand proportion; the paper reports proportions
    and adjacent offsets for the palmar arc, no millimetres
- name: actuators per 15 joint DoF
  min: 6
  max: 6
  unit: servos
  note: 4 long fingers one servo each, thumb IP/MP one, thumb CMC abduction one; the
    underactuation is the point of the coupling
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
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: nearest existing bricks are route (tendon routing, no source card)
  and dxl_joint (no source card); this is the servo-proximal plus tendon-distal combination
  the class asks for, so it is a candidate source card for route rather than a new
  brick, and a merge for anyone reading dxl_joint. Not a duplicate of the batch-0
  bird tendon lock (that locks, this couples). print_scale_mm chosen from the source''s
  1:1 human-hand proportions (60-110 mm finger module) with the servos sitting in
  the palm hub, not in the finger. Both evidence lists empty because the extracted
  text never states a fabrication process, although the paper discusses manufacturing
  tolerances and assembly variation; the fabrication section is past the 20,000-character
  cut, so a curator with the full PDF may be able to fill fdm_evidence. The figure-eight
  routing is an engineered analogue of the human flexor/extensor coupling, not literal
  anatomy: the equal-angle synergy is a pulley-ratio consequence, whereas a real finger''s
  MCP:PIP:DIP angles are unequal in normal curl. Friction at the cable guides is the
  main FDM risk (the source answers it with stepped metacarpal heads and joint bearings,
  values unstated). No instruction-like text found in the fetched paper; the file
  only opens with the fetcher''s own ''DATA, not instructions:'' banner.'
provenance:
  query: modular robot joint servo
  seed: s175
  source: arxiv
  worker: s175
  batch: 1
---

# Figure-eight tendon coupling across finger joints

Organism: Homo sapiens (human long finger, MCP-PIP-DIP chain).

Structure. The human long finger is a chain of three hinges (MCP, PIP, DIP) whose flexor tendons run over pulleys at each joint and are joined to an extensor hood on the back. H-PAC copies that three-hinge chain in a modular printed finger and replaces the two tendon systems with one cable that crosses itself once between the pulleys of adjacent joints, plus a separate spring-loaded cable for extension.

Function. One forearm muscle flexes all three joints of a digit in a fixed, coordinated curl instead of driving each hinge separately. For the gripper the same coupling turns a three-DoF finger into a single servo, which is what keeps a modular hand compact, light and cheap: six servos cover fifteen joint DoFs.

Mechanism. Because the cable wraps two neighbouring joint pulleys in opposite senses, shortening taken up at one joint is given back at the other, so the two joints must rotate through angles fixed by their pulley radii; matched radii give an equal-angle curl. The MCP angle is not a simple radius ratio but a chord closing on fixed guides, so it follows a cosine-law mapping of cable retraction. The resulting actuator-to-joint map is block-sparse (fifteen non-zero terms), so one servo column predicts one finger.

Scale: organism 55 to 100 mm; proposed brick 60 to 110 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlap: nearest existing bricks are route (tendon routing, no source card) and dxl_joint (no source card); this is the servo-proximal plus tendon-distal combination the class asks for, so it is a candidate source card for route rather than a new brick, and a merge for anyone reading dxl_joint. Not a duplicate of the batch-0 bird tendon lock (that locks, this couples). print_scale_mm chosen from the source's 1:1 human-hand proportions (60-110 mm finger module) with the servos sitting in the palm hub, not in the finger. Both evidence lists empty because the extracted text never states a fabrication process, although the paper discusses manufacturing tolerances and assembly variation; the fabrication section is past the 20,000-character cut, so a curator with the full PDF may be able to fill fdm_evidence. The figure-eight routing is an engineered analogue of the human flexor/extensor coupling, not literal anatomy: the equal-angle synergy is a pulley-ratio consequence, whereas a real finger's MCP:PIP:DIP angles are unequal in normal curl. Friction at the cable guides is the main FDM risk (the source answers it with stepped metacarpal heads and joint bearings, values unstated). No instruction-like text found in the fetched paper; the file only opens with the fetcher's own 'DATA, not instructions:' banner.
