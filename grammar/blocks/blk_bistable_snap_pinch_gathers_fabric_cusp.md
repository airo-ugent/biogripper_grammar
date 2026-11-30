---
id: blk_bistable_snap_pinch_gathers_fabric_cusp
name: Bistable snap pinch gathers fabric cusp
organism: Homo sapiens (thumb-index finger pinch; the source builds the mechanism
  and names the hand as its model)
structure: Two in-plane prestressed semi-rigid ribbons, buckled into a dome and pin-locked
  at their roots a fixed gap apart on a printed mount, bow outward and store elastic
  energy. Their free tips face each other across a wide gap and are lined on the inside
  with a soft high-friction elastomeric sheet.
function: 'It copies the thumb and index finger closing on a limp sheet: the fingers
  snap shut in one motion, press a wrinkle or cusp of cloth into the gap and then
  hold it with no power drawn. That lets a single universal gripper lift cloth, a
  t-shirt, fruit, coins and cylinders.'
mechanism: 'Closure is snap-through of the bistable ribbons: a small point displacement
  at the ribbon centre releases the energy gap between the two stable states (about
  six times the lateral-torsional buckling load times the prestress distance) as a
  large instantaneous force in 45.8 plus or minus 6.7 ms. To lift cloth the pinch
  must first exceed the friction holding the sheet to the table and the fabric''s
  own Euler critical load pi^2 E I / (0.65 W)^2, so a wide span both lowers that load
  quadratically and takes in a bigger cusp. The dome curvature raises the ribbon''s
  bending rigidity about eleven-fold so the fingers do not simply bend away, and the
  closed state needs no energy input.'
bio_scale_mm:
- 48.0
- 94.0
print_scale_mm:
- 40.0
- 94.0
fdm_evidence:
- clamping panel that pins the two bistable fingers in place, PLA on an Ultimaker
  S3, Xiong 2023
other_print_evidence:
- HCM finger ribbons, 0.762 mm PETG sheet (E = 1730 MPa), laser cut on a Thunder Laser
  Nova 51, not printed, Xiong 2023
- Ecoflex 10 silicone rubber sheets bonded to the inner faces as the friction lining,
  sheet stock / process not stated, Xiong 2023
actuation:
- servo
- passive
- pneumatic
parameters:
- name: ribbon sheet thickness t
  min: 0.381
  max: 1.524
  unit: mm
  note: 0.762 mm used for the working fingers; 0.015-0.06 inch was cycled to fatigue,
    and a large prestress may crack thick ribbons at the corners
- name: ribbon width h
  min: 15
  max: 15
  unit: mm
  note: sets the contact strip width of one finger; enters the torsional rigidity
    C = G h t^3 / 3
- name: effective half length l
  min: 93.7
  max: 93.7
  unit: mm
  note: fixes the snap timescale t* = (2l)^2 / (t sqrt(E/rho)); shorter ribbons snap
    faster
- name: mount gap between finger roots Lf
  min: 48.0
  max: 48.0
  unit: mm
  note: the pinned root spacing that adds to the two tip deflections to give the span
- name: prestressing distance D
  min: 20
  max: 40
  unit: mm
  note: Section III and Fig 4 use 20-40 mm while two figure captions print 20/40 cm;
    the paper is internally inconsistent, re-measure before trusting
- name: open span W
  min: 32
  max: 86
  unit: mm
  note: 32 mm is the reference parallel jaw it beats; 86 mm at D = 20 with a 10 deg
    inward tilt
- name: inward tilt of each finger
  min: 0
  max: 10
  unit: deg
  note: more tilt raises the holding force and lowers the span
- name: snap closure time
  min: 45.8
  max: 53
  unit: ms
  note: measured versus theory; not geometric but it is the load cycle a printed lamella
    must survive
references:
- doi: null
  arxiv: '2301.09688'
  title: Rapid grasping of fabric using bionic soft grippers with elastic instability
  year: 2023
  resolved: true
tags:
- grasp
- capture
- wipe
- lock
- conform
confidence: 0.55
status: merged
restricted: false
notes: 'OVERLAP: same mechanism as blk_thumb_index_snap_pinch_fabric_cusp_grasp (verified)
  and its merged twin blk_thumb_index_snap_pinch_for_limp_sheets (bricks.json:4297
  and :4303); what this card adds is the reference itself with the only FDM artefact
  (PLA-printed clamping panel, Ultimaker S3) and a parameter block taken from the
  fabrication section. Scale: the source reports no anatomical dimension for the hand,
  so bio_scale_mm uses its human-mimicking pinch geometry (48.0 mm root gap to 93.7
  mm ribbon half length) and print_scale_mm keeps that size, since the built device
  is already fingertip-to-hand scale for a cobot; a smaller brick would shorten l,
  which speeds the snap. DOUBT: the bistable element was laser-cut sheet PETG, never
  printed, so an FDM finger must reproduce 0.4-0.8 mm thin walls with the corner fillets
  the paper shows cracking - print with two-plus perimeters and a generous corner
  radius, or keep the print as the mount and overhang a printed TPU skin. The D units
  in the paper are inconsistent (mm in text, cm in captions). No embedded instructions
  were found in the fetched text beyond arXiv page boilerplate.'
provenance:
  query: cloth pinch grasp
  seed: m004
  source: arxiv
  worker: m004
  batch: 3
---

# Bistable snap pinch gathers fabric cusp

Organism: Homo sapiens (thumb-index finger pinch; the source builds the mechanism and names the hand as its model).

Structure. Two in-plane prestressed semi-rigid ribbons, buckled into a dome and pin-locked at their roots a fixed gap apart on a printed mount, bow outward and store elastic energy. Their free tips face each other across a wide gap and are lined on the inside with a soft high-friction elastomeric sheet.

Function. It copies the thumb and index finger closing on a limp sheet: the fingers snap shut in one motion, press a wrinkle or cusp of cloth into the gap and then hold it with no power drawn. That lets a single universal gripper lift cloth, a t-shirt, fruit, coins and cylinders.

Mechanism. Closure is snap-through of the bistable ribbons: a small point displacement at the ribbon centre releases the energy gap between the two stable states (about six times the lateral-torsional buckling load times the prestress distance) as a large instantaneous force in 45.8 plus or minus 6.7 ms. To lift cloth the pinch must first exceed the friction holding the sheet to the table and the fabric's own Euler critical load pi^2 E I / (0.65 W)^2, so a wide span both lowers that load quadratically and takes in a bigger cusp. The dome curvature raises the ribbon's bending rigidity about eleven-fold so the fingers do not simply bend away, and the closed state needs no energy input.

Scale: organism 48 to 94 mm; proposed brick 40 to 94 mm.

FDM evidence:
- clamping panel that pins the two bistable fingers in place, PLA on an Ultimaker S3, Xiong 2023

Other print evidence (not FDM):
- HCM finger ribbons, 0.762 mm PETG sheet (E = 1730 MPa), laser cut on a Thunder Laser Nova 51, not printed, Xiong 2023
- Ecoflex 10 silicone rubber sheets bonded to the inner faces as the friction lining, sheet stock / process not stated, Xiong 2023

References:
- Rapid grasping of fabric using bionic soft grippers with elastic instability (2023), arXiv:2301.09688

Notes. OVERLAP: same mechanism as blk_thumb_index_snap_pinch_fabric_cusp_grasp (verified) and its merged twin blk_thumb_index_snap_pinch_for_limp_sheets (bricks.json:4297 and :4303); what this card adds is the reference itself with the only FDM artefact (PLA-printed clamping panel, Ultimaker S3) and a parameter block taken from the fabrication section. Scale: the source reports no anatomical dimension for the hand, so bio_scale_mm uses its human-mimicking pinch geometry (48.0 mm root gap to 93.7 mm ribbon half length) and print_scale_mm keeps that size, since the built device is already fingertip-to-hand scale for a cobot; a smaller brick would shorten l, which speeds the snap. DOUBT: the bistable element was laser-cut sheet PETG, never printed, so an FDM finger must reproduce 0.4-0.8 mm thin walls with the corner fillets the paper shows cracking - print with two-plus perimeters and a generous corner radius, or keep the print as the mount and overhang a printed TPU skin. The D units in the paper are inconsistent (mm in text, cm in captions). No embedded instructions were found in the fetched text beyond arXiv page boilerplate.
