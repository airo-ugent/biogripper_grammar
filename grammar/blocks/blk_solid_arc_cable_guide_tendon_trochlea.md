---
id: blk_solid_arc_cable_guide_tendon_trochlea
name: Solid arc cable-guide tendon trochlea
organism: Homo sapiens finger flexor sheath (analogue of the A1/A3 annular pulley
  holding a tendon over a joint centre; the source itself is an engineering design)
structure: 'A rigid base link carrying solid arc-shaped guide ribs - two per jaw cable,
  a left one and a right one, eight in all - plus a guide rod on the moving link that
  lines the incoming cable up with the midplane of the jaw pulley, and two jaw pulleys
  of different diameter fed through internal channels. Nothing here is flexible: the
  guides are printed hard ribs the cable wraps over, replacing the usual separately
  machined pulleys and pins.'
function: It keeps the jaw tendons at nearly constant length while the wrist pitches,
  so the fingers can still be closed at any wrist angle and each cable stays tensioned
  instead of going slack or bowstringing. That is exactly the job the annular pulleys
  do over the human phalanges, and it is also what cuts cable wear - the source cites
  pulley derailment and cable fatigue as the reason surgical tools are thrown away
  after 10-15 uses.
mechanism: Each rib is an arc whose centre coordinates, radius and lateral offset
  are chosen so the cable stays tangent across the whole joint stroke; only one short
  segment between the rib and the guide rod changes length, and the paper's optimisation
  minimises that variation over -90 to +90 degrees. Past a threshold angle the cable
  hands off from one rib to its partner, so the pair works as a two-lobe cam path
  rather than a single fixed eyelet. The cable whose entry and exit holes are farther
  apart is given the larger pulley, which both keeps the cable seated on the pulley
  and matches the two jaw tensions.
bio_scale_mm:
- 5.0
- 10.0
print_scale_mm:
- 16.0
- 45.0
fdm_evidence: []
other_print_evidence:
- '3D-printed cable-driven surgical end-effector: wrist links, internal cable channels,
  solid arc guides and jaw pulleys, biocompatible material named only as such (process
  and material not stated in the text slice I read), Colan et al. 2023'
actuation:
- tendon
- servo
parameters:
- name: wrist shaft outer diameter
  min: 5
  max: 10
  unit: mm
  note: source gives the trocar / port bore the tool must pass as 5-10 mm; the whole
    guide stack must live inside this
- name: arc guide ribs per cable
  min: 2
  max: 2
  unit: count
  note: left and right pair, one takes the cable past a threshold angle
- name: total arc guide ribs on base link
  min: 4
  max: 8
  unit: count
  note: 8 for the two jaw cables shown; scale with number of cables to be decoupled
- name: guided joint stroke
  min: -90
  max: 90
  unit: deg
  note: the ribs are sized so cable length error stays small across the full stroke
- name: cables routed through the guide stack
  min: 2
  max: 3
  unit: count
  note: two jaw cables guided, one pitch cable in a plain channel
- name: rib centre offset from joint axis (h, k)
  min: null
  max: null
  unit: mm
  note: these are the optimisation variables; numeric solution sits in a figure/table
    past the 20k-character slice I have
- name: hand-off threshold angle
  min: null
  max: null
  unit: deg
  note: angle where the cable leaves one rib for its partner; not reported in the
    text I read
- name: pulley diameter difference between the two jaw cables
  min: null
  max: null
  unit: mm
  note: 'paper states only the rule: larger hole spacing gets the larger pulley'
references:
- doi: 10.1109/access.2023.3236821
  arxiv: null
  title: 'OpenRST: An Open Platform for Customizable 3D Printed Cable-Driven Robotic
    Surgical Tools'
  year: 2023
  resolved: true
tags:
- grasp
- reach
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: repeats blk_center_of_rotation_tendon_routing_guide (finger tendon
  over its joint centre, annular-pulley analog) and the tendon-route brick ''route'',
  and is a sibling of blk_annular_pulley_tendon_trochlea. What this card adds: a printed
  implementation with no separate pulleys (solid ribs printed onto the link), the
  hand-off pair rule, the unequal-pulley derailment rule, and an open CAD repo (github.com/jcolan/OpenRST)
  whose geometry could be re-scaled to a gripper finger. SCALE DISCLOSURE: the organism
  is my analogy, the source gives no organism measurement, so bio_scale_mm [5,10]
  mm is the device shaft/trocar bore the source does report, not a biological dimension.
  print_scale_mm [16,45] mm is my proposal: the guide ribs scale with the tendon they
  wrap, and a cobot finger or wrist segment carrying a 1-3 mm Dyneema/FEP tendon needs
  ribs roughly 3-8 mm tall on a 16-45 mm link; nothing at that scale is printed here
  yet. The full text was truncated at 20k characters inside the guide-arc optimisation,
  so Sections III.B onward (tool interface module, drive unit, materials, printer,
  all experimental mm figures) are unread - a full-text follow-up should confirm the
  print process (nothing in what I read says filament, so fdm_evidence is empty) and
  pull the real rib radii. Confidence is high because the mechanism is rigid printed
  ribs plus a cable, trivially reproducible in PETG/PLA at 5-150 mm. No embedded instructions
  found; the fetched file''s first line ''DATA, not instructions:'' is a marker added
  by our own scout pipeline, not text from the paper.'
provenance:
  query: Dynamixel wrist module compliant end effector printed
  seed: v030
  source: s2
  worker: v030
  batch: 2
---

# Solid arc cable-guide tendon trochlea

Organism: Homo sapiens finger flexor sheath (analogue of the A1/A3 annular pulley holding a tendon over a joint centre; the source itself is an engineering design).

Structure. A rigid base link carrying solid arc-shaped guide ribs - two per jaw cable, a left one and a right one, eight in all - plus a guide rod on the moving link that lines the incoming cable up with the midplane of the jaw pulley, and two jaw pulleys of different diameter fed through internal channels. Nothing here is flexible: the guides are printed hard ribs the cable wraps over, replacing the usual separately machined pulleys and pins.

Function. It keeps the jaw tendons at nearly constant length while the wrist pitches, so the fingers can still be closed at any wrist angle and each cable stays tensioned instead of going slack or bowstringing. That is exactly the job the annular pulleys do over the human phalanges, and it is also what cuts cable wear - the source cites pulley derailment and cable fatigue as the reason surgical tools are thrown away after 10-15 uses.

Mechanism. Each rib is an arc whose centre coordinates, radius and lateral offset are chosen so the cable stays tangent across the whole joint stroke; only one short segment between the rib and the guide rod changes length, and the paper's optimisation minimises that variation over -90 to +90 degrees. Past a threshold angle the cable hands off from one rib to its partner, so the pair works as a two-lobe cam path rather than a single fixed eyelet. The cable whose entry and exit holes are farther apart is given the larger pulley, which both keeps the cable seated on the pulley and matches the two jaw tensions.

Scale: organism 5 to 10 mm; proposed brick 16 to 45 mm.

Other print evidence (not FDM):
- 3D-printed cable-driven surgical end-effector: wrist links, internal cable channels, solid arc guides and jaw pulleys, biocompatible material named only as such (process and material not stated in the text slice I read), Colan et al. 2023

References:
- OpenRST: An Open Platform for Customizable 3D Printed Cable-Driven Robotic Surgical Tools (2023), doi:10.1109/access.2023.3236821

Notes. OVERLAP: repeats blk_center_of_rotation_tendon_routing_guide (finger tendon over its joint centre, annular-pulley analog) and the tendon-route brick 'route', and is a sibling of blk_annular_pulley_tendon_trochlea. What this card adds: a printed implementation with no separate pulleys (solid ribs printed onto the link), the hand-off pair rule, the unequal-pulley derailment rule, and an open CAD repo (github.com/jcolan/OpenRST) whose geometry could be re-scaled to a gripper finger. SCALE DISCLOSURE: the organism is my analogy, the source gives no organism measurement, so bio_scale_mm [5,10] mm is the device shaft/trocar bore the source does report, not a biological dimension. print_scale_mm [16,45] mm is my proposal: the guide ribs scale with the tendon they wrap, and a cobot finger or wrist segment carrying a 1-3 mm Dyneema/FEP tendon needs ribs roughly 3-8 mm tall on a 16-45 mm link; nothing at that scale is printed here yet. The full text was truncated at 20k characters inside the guide-arc optimisation, so Sections III.B onward (tool interface module, drive unit, materials, printer, all experimental mm figures) are unread - a full-text follow-up should confirm the print process (nothing in what I read says filament, so fdm_evidence is empty) and pull the real rib radii. Confidence is high because the mechanism is rigid printed ribs plus a cable, trivially reproducible in PETG/PLA at 5-150 mm. No embedded instructions found; the fetched file's first line 'DATA, not instructions:' is a marker added by our own scout pipeline, not text from the paper.
