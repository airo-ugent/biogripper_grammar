---
id: blk_spring_biased_roller_nip_cloth_draw_in
name: Spring-biased roller-nip cloth draw-in
organism: None reported (US Postal Service sack-handling end-effector; the source
  names no organism and claims no biological model)
structure: Two parallel rollers set side by side and pressed toward each other by
  a single spring, so the land between them closes onto anything thinner than the
  spring's free standoff. Both roller faces grip the sheet only by friction; nothing
  in the device is shaped to pierce, hook or seal the cloth.
function: It seizes a limp woven sack at any point along its body, with no need to
  find an edge or align the object, and holds it while the carrier moves. Driven inward,
  the rollers also pull additional material into the land, so a loose sheet is fed
  in and bundled rather than merely clamped.
mechanism: Inward rotation makes roller-surface friction carry the sheet into the
  converging wedge between the two cylinders, so the cloth piles up in the nip. The
  spring, not a controller, supplies the normal load, hence holding force is spring
  preload times contact friction and the gap self-adjusts over seams and thickness
  changes. Axial pull on the held sheet drives it deeper into the converging wedge,
  raising normal force, so the grip tightens against pull-out instead of slipping.
bio_scale_mm:
- 80.0
- 350.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: roller diameter
  min: 12
  max: 30
  unit: mm
  note: Proposed for a fingertip-scale brick; the source gives no dimensions.
- name: roller face width (nip line length)
  min: 20
  max: 80
  unit: mm
  note: Proposed; sets how wide a cloth strip the nip can seize in one pass.
- name: free nip gap before spring closure
  min: 0
  max: 3
  unit: mm
  note: Proposed; sets the thinnest cloth that still gets drawn in and the spare travel
    over seams.
- name: spring closing force at the nip
  min: 5
  max: 60
  unit: N
  note: Proposed; the source says only that the spring pushes with 'sufficient force
    to hold the sack material'.
- name: roller face hardness
  min: 40
  max: 95
  unit: Shore A
  note: Proposed TPU sleeve range; the source requires friction against the cloth
    but names no material.
- name: wrap angle of cloth carried into the nip
  min: 60
  max: 300
  unit: deg
  note: Proposed; the friction feed gain rises with wrap, as in a capstan.
- name: inward surface speed
  min: 5
  max: 100
  unit: mm/s
  note: Proposed; the source states the rollers are powered to spin inward but gives
    no speed.
- name: spring rate seen at the nip
  min: 1
  max: 20
  unit: N/mm
  note: Proposed; a low rate lets the nip follow cloth thickness and seam bumps without
    control.
references:
- doi: 10.1115/1.1649981
  arxiv: null
  title: A Practical Robotic End-Effector for Grasping Postal Sacks
  year: 2004
  resolved: true
tags:
- grasp
- capture
- lock
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'New capability for the cloth-holding class: an opposed-roller friction nip
  that draws a limp sheet in and self-tightens, which the library does not yet hold.
  Overlaps in family but not in mechanism: ''Load-switched roller-and-pad friction
  fingertip'', ''Compliant active roller fingertip'' and ''Braked pivoting roller
  fingertip'' are single rollers used as a contact bearing, not a converging nip;
  the closest cloth-handling relative is ''Radular one-way cloth feed slot'' (one-way
  feed, no holding normal load from a spring) and ''Twist-to-wrap inextensible fabric
  sleeve'' (wraps rather than nips). Complementary to ''Hook-patch carrier for loop-faced
  pads'' and ''Needle array carrier for foam pads'' for pad retention, since a nip
  holds a cloth without damaging it. bio_scale_mm [80, 350] is my estimate of the
  handled workpiece (a filled postal sack), not a reported measurement; the source
  gives no dimensions. print_scale_mm [50, 110] is chosen as a two-roller yoke that
  mounts on a cobot fingertip, roller dia 12-30 mm plus a printed leaf-spring instead
  of a coil spring. No FDM evidence and no print evidence at all: Kazerooni 2004 describes
  a machined prototype (''the first prototype end-effector, designed for the U.S.
  Postal Service'') and never mentions printing, so both evidence lists are empty
  by rule. Confidence 0.5 reflects that the TPU rollers, printed flexure spring and
  yoke are printable while the draw-in action needs a small motor per roller, which
  is host hardware rather than a printed brick. Same device appears earlier as ''A
  robotic end-effector for grasping postal sacks'' (doi 10.1109/aim.2003.1225105)
  but its abstract field was empty in the hits file, so I did not cite it. No full
  text was available for this seed and no embedded instructions were encountered in
  any fetched content.'
provenance:
  query: cloth grasping end effector
  seed: m021
  source: crossref
  worker: m021
  batch: 3
---

# Spring-biased roller-nip cloth draw-in

Organism: None reported (US Postal Service sack-handling end-effector; the source names no organism and claims no biological model).

Structure. Two parallel rollers set side by side and pressed toward each other by a single spring, so the land between them closes onto anything thinner than the spring's free standoff. Both roller faces grip the sheet only by friction; nothing in the device is shaped to pierce, hook or seal the cloth.

Function. It seizes a limp woven sack at any point along its body, with no need to find an edge or align the object, and holds it while the carrier moves. Driven inward, the rollers also pull additional material into the land, so a loose sheet is fed in and bundled rather than merely clamped.

Mechanism. Inward rotation makes roller-surface friction carry the sheet into the converging wedge between the two cylinders, so the cloth piles up in the nip. The spring, not a controller, supplies the normal load, hence holding force is spring preload times contact friction and the gap self-adjusts over seams and thickness changes. Axial pull on the held sheet drives it deeper into the converging wedge, raising normal force, so the grip tightens against pull-out instead of slipping.

Scale: organism 80 to 350 mm; proposed brick 50 to 110 mm.

References:
- A Practical Robotic End-Effector for Grasping Postal Sacks (2004), doi:10.1115/1.1649981

Notes. New capability for the cloth-holding class: an opposed-roller friction nip that draws a limp sheet in and self-tightens, which the library does not yet hold. Overlaps in family but not in mechanism: 'Load-switched roller-and-pad friction fingertip', 'Compliant active roller fingertip' and 'Braked pivoting roller fingertip' are single rollers used as a contact bearing, not a converging nip; the closest cloth-handling relative is 'Radular one-way cloth feed slot' (one-way feed, no holding normal load from a spring) and 'Twist-to-wrap inextensible fabric sleeve' (wraps rather than nips). Complementary to 'Hook-patch carrier for loop-faced pads' and 'Needle array carrier for foam pads' for pad retention, since a nip holds a cloth without damaging it. bio_scale_mm [80, 350] is my estimate of the handled workpiece (a filled postal sack), not a reported measurement; the source gives no dimensions. print_scale_mm [50, 110] is chosen as a two-roller yoke that mounts on a cobot fingertip, roller dia 12-30 mm plus a printed leaf-spring instead of a coil spring. No FDM evidence and no print evidence at all: Kazerooni 2004 describes a machined prototype ('the first prototype end-effector, designed for the U.S. Postal Service') and never mentions printing, so both evidence lists are empty by rule. Confidence 0.5 reflects that the TPU rollers, printed flexure spring and yoke are printable while the draw-in action needs a small motor per roller, which is host hardware rather than a printed brick. Same device appears earlier as 'A robotic end-effector for grasping postal sacks' (doi 10.1109/aim.2003.1225105) but its abstract field was empty in the hits file, so I did not cite it. No full text was available for this seed and no embedded instructions were encountered in any fetched content.
