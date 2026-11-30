---
id: blk_articulated_primate_palm_carpus
name: Articulated primate palm carpus
organism: Primates, incl. Homo sapiens (carpus and metacarpal row)
structure: 'The palm is not one plate: carpal rows and the mobile metacarpals of the
  ring and little finger let it cup, widen and tilt as a unit. ISyHand copies this
  as an articulated palm driven by its own on-joint servos, so groups of fingers reorient
  relative to a fixed ray set.'
function: Cupping and metacarpal spread let a hand enclose large or irregular objects
  and change a ray's angle of attack without moving the arm. For a cleaning end-effector
  it is how one brick aims several fingers at a concave surface at once.
mechanism: 'Put the bus servo in the hub instead of the ray: one joint between palm
  sub-plates re-aims a whole ray group, at a cost the authors themselves call a modest
  sacrifice in anthropomorphism. ISyHand shows the payoff quantitatively on in-hand
  cube reorientation, where the articulated palm outperforms a fixed palm of the same
  design; RAPID Hand''s optimised motor layout and DexLink''s spatial linkages push
  the same principle, that dexterity bought near the base is cheaper than dexterity
  bought at the tip.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Open-source hand of off-the-shelf Dynamixel servos, fasteners and 3D-printed parts,
  ~4 h assembly, ~1300 USD, process unstated, Richardson 2025
- Human-hand-sized linkage hand embedding all actuation, sensing and transmission
  in 320 g, under 400 USD, process unstated, Wu 2026
actuation:
- servo
- passive
parameters:
- name: palm sub-plates
  min: 2
  max: 2
  unit: count
  note: inferred from the phrase 'articulated palm' only; the accessible text states
    neither the number of palm joints nor their axes, so re-read the paper's mechanism
    section before templating
- name: assembly time target
  min: 4
  max: 4
  unit: h
  note: ISyHand and LEAP Hand both quote 4 h from off-the-shelf bus servos plus printed
    parts; a build-time ceiling for a hub brick set
- name: cost ceiling
  min: 1300
  max: 2000
  unit: USD
  note: ISyHand ~1300 USD, LEAP Hand ~2000 USD, both including motors; the frame is
    printed parts and fasteners
- name: hub mass
  min: null
  max: null
  unit: g
  note: only DexLink reports a whole-hand mass (320 g) among these abstracts; no palm
    geometry is published
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2606.17418'
  title: 'DexLink Hand: A Compact, Affordable, 16-DOF Linkage-Driven Hand with Human-Like
    Dexterity'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2510.16931'
  title: 'RAPID Hand Prototype: Design of an Affordable, Fully-Actuated Biomimetic
    Hand for Dexterous Teleoperation'
  year: 2025
  resolved: true
tags:
- grasp
- reach
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: competes directly with bricks palm (brittle-star central disc, passive
  hub) and dxl_wrist; this card''s contribution is an actuated hub that re-aims ray
  groups, plus a Dynamixel-explicit reference (Richardson 2025 names off-the-shelf
  Dynamixel motors), which the existing palm brick lacks. Evidence is thin by construction:
  no full text was published for this hit in hits/s162/ (only three text_files exist),
  so most parameters are null by design rather than omitted. fdm_evidence is empty
  because the abstract says only ''3D-printed parts'' and the rule forbids inferring
  the process. A hub brick that fully houses a Dynamixel is structurally ordinary
  but is the largest print in the set, hence confidence 0.5 and the 60-110 mm proposal.'
provenance:
  query: low-cost dexterous hand
  seed: s162
  source: arxiv
  worker: s162
  batch: 1
---

# Articulated primate palm carpus

Organism: Primates, incl. Homo sapiens (carpus and metacarpal row).

Structure. The palm is not one plate: carpal rows and the mobile metacarpals of the ring and little finger let it cup, widen and tilt as a unit. ISyHand copies this as an articulated palm driven by its own on-joint servos, so groups of fingers reorient relative to a fixed ray set.

Function. Cupping and metacarpal spread let a hand enclose large or irregular objects and change a ray's angle of attack without moving the arm. For a cleaning end-effector it is how one brick aims several fingers at a concave surface at once.

Mechanism. Put the bus servo in the hub instead of the ray: one joint between palm sub-plates re-aims a whole ray group, at a cost the authors themselves call a modest sacrifice in anthropomorphism. ISyHand shows the payoff quantitatively on in-hand cube reorientation, where the articulated palm outperforms a fixed palm of the same design; RAPID Hand's optimised motor layout and DexLink's spatial linkages push the same principle, that dexterity bought near the base is cheaper than dexterity bought at the tip.

Scale: organism 40 to 90 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Open-source hand of off-the-shelf Dynamixel servos, fasteners and 3D-printed parts, ~4 h assembly, ~1300 USD, process unstated, Richardson 2025
- Human-hand-sized linkage hand embedding all actuation, sensing and transmission in 320 g, under 400 USD, process unstated, Wu 2026

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236
- DexLink Hand: A Compact, Affordable, 16-DOF Linkage-Driven Hand with Human-Like Dexterity (2026), arXiv:2606.17418
- RAPID Hand Prototype: Design of an Affordable, Fully-Actuated Biomimetic Hand for Dexterous Teleoperation (2025), arXiv:2510.16931

Notes. Overlap: competes directly with bricks palm (brittle-star central disc, passive hub) and dxl_wrist; this card's contribution is an actuated hub that re-aims ray groups, plus a Dynamixel-explicit reference (Richardson 2025 names off-the-shelf Dynamixel motors), which the existing palm brick lacks. Evidence is thin by construction: no full text was published for this hit in hits/s162/ (only three text_files exist), so most parameters are null by design rather than omitted. fdm_evidence is empty because the abstract says only '3D-printed parts' and the rule forbids inferring the process. A hub brick that fully houses a Dynamixel is structurally ordinary but is the largest print in the set, hence confidence 0.5 and the 60-110 mm proposal.
