---
id: blk_rolling_fingertip_gathers_cloth_ridges
name: Rolling fingertip gathers cloth ridges
organism: None named by the source (modular end effector with an active rolling fingertip);
  a gastropod radular ribbon feeding material one way is my analogy, not the source's
  claim
structure: 'A modular multi-finger end effector that can be rebuilt with a varying
  number of fingers for the job, in which one fingertip is an actively driven roller
  lying against the work surface while the other fingertips sit on revolute joints
  that can be re-tuned to the grasp. Reported relatives: articulated actively driven
  rollers at the fingertips of a non-anthropomorphic hand, and spherical rolling fingertips
  with a pivoting reorientation degree of freedom plus a finger-base spread degree
  of freedom.'
function: The rolling fingertip rolls up a cloth-like object lying flat on a table
  from above, gathering it into wrinkles that the remaining fingers can then seize,
  which is the pick-up step of any wiping task that starts from a cloth left on a
  surface. Tested on six kinds of cloth-like material, mounted on a collaborative
  arm.
mechanism: Rolling friction between the turning roller and the sheet drags the surface
  layer while the table restrains the underside, so the sheet is fed into a growing
  line of out-of-plane buckling ahead of the roller - a ridge rather than a crease,
  and it can be built up repeatedly because the contact renews itself. Because the
  tip rolls instead of slides, the feed is unbounded and needs no finger gaiting,
  and the same continuous rolling surface can rotate or translate a grasped object
  without regrasp. The revolute fingertips then clamp the ridge so the rest of the
  sheet is free.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- host_jaw
parameters:
- name: finger count (modular)
  min: 2
  max: 5
  unit: count
  note: the design is rebuilt with a varying number of fingers to suit the object;
    the exact range is not stated, so this is a template span I propose
- name: roller diameter
  min: null
  max: null
  unit: mm
  note: not in the abstracts; sets the contact patch length and how much sheet one
    revolution feeds
- name: roller face width
  min: null
  max: null
  unit: mm
  note: not reported; the ridge line is straight only as long as the face is
- name: roller axis orientation
  min: null
  max: null
  unit: deg
  note: the axis must lie in the work-surface plane for the drag to gather the sheet;
    the pivot degree of freedom in Roller Grasper V2 is the mechanism that re-aims
    it
- name: ridge height before pinch
  min: null
  max: null
  unit: mm
  note: not reported; the parameter that decides whether the fixed fingertips can
    reach it
- name: cloth types tested
  min: 6
  max: 6
  unit: materials
  note: six kinds of cloth-like object with different materials, grasped from above
references:
- doi: 10.1109/case56687.2023.10260468
  arxiv: null
  title: A Modular End Effector with Active Rolling Fingertip for Picking Cloth-Like
    Objects
  year: 2023
  resolved: true
- doi: 10.1109/icra40945.2020.9197146
  arxiv: null
  title: Design of a Roller-Based Dexterous Hand for Object Grasping and Within-Hand
    Manipulation
  year: 2020
  resolved: true
- doi: 10.1109/iros45743.2020.9340953
  arxiv: '2004.08499'
  title: Design and Control of Roller Grasper V2 for In-Hand Manipulation
  year: 2020
  resolved: true
tags:
- grasp
- wipe
- capture
- wrap
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'ABSTRACTS ONLY - none of these three hits carried a text_file, so five of
  six parameters are null and bio_scale_mm 20-40 mm is my estimate for a fingertip
  roller on a cobot jaw, not a measurement. print_scale_mm 25-45 mm is the roller
  cap plus its axle boss. OVERLAP: the cloth-pick-up half runs against blk_rubbing_fingertips_raising_a_fabric_cusp
  (Homo sapiens, rubbing accumulates a wrinkle by differential friction, 96.67 percent
  separation) and blk_press_arch_wipe_single_layer_fabric_lift, and against blk_point_line_plane_cloth_oppositional
  for what happens after the ridge exists; the rolling-contact half overlaps the rolling_contact
  brick family. What I claim as new is the DRIVE: a rolling feed replaces the short
  back-and-forth rubbing stroke, so a wrinkle ridge can be grown without limit and
  the sheet can be metered through the tip while it wipes, which is the carrying-cleaning-media
  duty. It is NOT a duplicate of blk_braked_pivoting_roller_fingertip (Fisk 2026 is
  in this hit list and already verified): that one is a passive roller bank switching
  stick and slip, this one is an actuated roller moving material. DOUBT: no material,
  mass or force is reported for any of the three devices, and a roller that must also
  carry a wiping load through its axle is the weakest place a printed brick will fail,
  so confidence is limited by missing evidence rather than by printability (a printed
  PETG roller with a TPU tyre is ordinary). No embedded instructions found; the three
  records carry only titles, author lists, abstracts and venue metadata.'
provenance:
  query: fingertip design cloth manipulation rolling
  seed: m011
  source: s2
  worker: m011
  batch: 3
---

# Rolling fingertip gathers cloth ridges

Organism: None named by the source (modular end effector with an active rolling fingertip); a gastropod radular ribbon feeding material one way is my analogy, not the source's claim.

Structure. A modular multi-finger end effector that can be rebuilt with a varying number of fingers for the job, in which one fingertip is an actively driven roller lying against the work surface while the other fingertips sit on revolute joints that can be re-tuned to the grasp. Reported relatives: articulated actively driven rollers at the fingertips of a non-anthropomorphic hand, and spherical rolling fingertips with a pivoting reorientation degree of freedom plus a finger-base spread degree of freedom.

Function. The rolling fingertip rolls up a cloth-like object lying flat on a table from above, gathering it into wrinkles that the remaining fingers can then seize, which is the pick-up step of any wiping task that starts from a cloth left on a surface. Tested on six kinds of cloth-like material, mounted on a collaborative arm.

Mechanism. Rolling friction between the turning roller and the sheet drags the surface layer while the table restrains the underside, so the sheet is fed into a growing line of out-of-plane buckling ahead of the roller - a ridge rather than a crease, and it can be built up repeatedly because the contact renews itself. Because the tip rolls instead of slides, the feed is unbounded and needs no finger gaiting, and the same continuous rolling surface can rotate or translate a grasped object without regrasp. The revolute fingertips then clamp the ridge so the rest of the sheet is free.

Scale: organism 20 to 40 mm; proposed brick 25 to 45 mm.

References:
- A Modular End Effector with Active Rolling Fingertip for Picking Cloth-Like Objects (2023), doi:10.1109/case56687.2023.10260468
- Design of a Roller-Based Dexterous Hand for Object Grasping and Within-Hand Manipulation (2020), doi:10.1109/icra40945.2020.9197146
- Design and Control of Roller Grasper V2 for In-Hand Manipulation (2020), doi:10.1109/iros45743.2020.9340953

Notes. ABSTRACTS ONLY - none of these three hits carried a text_file, so five of six parameters are null and bio_scale_mm 20-40 mm is my estimate for a fingertip roller on a cobot jaw, not a measurement. print_scale_mm 25-45 mm is the roller cap plus its axle boss. OVERLAP: the cloth-pick-up half runs against blk_rubbing_fingertips_raising_a_fabric_cusp (Homo sapiens, rubbing accumulates a wrinkle by differential friction, 96.67 percent separation) and blk_press_arch_wipe_single_layer_fabric_lift, and against blk_point_line_plane_cloth_oppositional for what happens after the ridge exists; the rolling-contact half overlaps the rolling_contact brick family. What I claim as new is the DRIVE: a rolling feed replaces the short back-and-forth rubbing stroke, so a wrinkle ridge can be grown without limit and the sheet can be metered through the tip while it wipes, which is the carrying-cleaning-media duty. It is NOT a duplicate of blk_braked_pivoting_roller_fingertip (Fisk 2026 is in this hit list and already verified): that one is a passive roller bank switching stick and slip, this one is an actuated roller moving material. DOUBT: no material, mass or force is reported for any of the three devices, and a roller that must also carry a wiping load through its axle is the weakest place a printed brick will fail, so confidence is limited by missing evidence rather than by printability (a printed PETG roller with a TPU tyre is ordinary). No embedded instructions found; the three records carry only titles, author lists, abstracts and venue metadata.
