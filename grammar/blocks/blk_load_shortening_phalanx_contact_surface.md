---
id: blk_load_shortening_phalanx_contact_surface
name: Load-shortening phalanx contact surface
organism: Homo sapiens (human finger)
structure: 'A finger''s palmar contact surface is not a fixed length: the flexor and
  extensor muscle bellies bulge and the soft palmar tissue compresses as the finger
  flexes, so the surface that actually bears on an object shortens and shifts with
  posture. The source''s engineered copy is a three-phalanx finger in which each phalanx
  is a four-bar linkage whose internal link rides on a slide rail against springs.'
function: Changing the contact surface with finger posture is what lets a single human
  finger wrap a slender or thin object and still envelop a large-volume one, widening
  the graspable range without adding joints. The robot finger uses it to pick thin
  objects up off a surface and to pass from a parallel to an enveloping grasp on its
  own.
mechanism: With no contact the springs hold each phalanx at full length and the finger
  keeps a parallel-jaw geometry. When a phalanx bears on the object, that load compresses
  its spring-loaded internal link, shortening the phalanx's contact length by up to
  roughly a third while its joint angle locks; the distal phalanges then decouple
  and bend further around the object. Retraction is ordered proximal-to-distal, and
  one motor performs both grasping and finger-base reconfiguration, giving five grasp
  modes.
bio_scale_mm:
- 51.0
- 70.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: phalanx contact length, unloaded
  min: 51
  max: 70
  unit: mm
  note: 'source Table III: proximal 70, middle 55, distal 51 mm; total finger contact
    length 176 mm'
- name: phalanx contact length, fully retracted
  min: 26
  max: 40
  unit: mm
  note: 'Table III: 40 / 26 / 36 mm, total 102 mm, i.e. 74 mm of contact shortening'
- name: fractional shortening per phalanx
  min: 29.4
  max: 52.7
  unit: '%'
  note: Table III ratios; the shortest total contact length is 57.95% of the original
- name: retracting-element stiffness
  min: 0.55
  max: 1.0
  unit: N/mm
  note: tension springs 1.0 N/mm at the MCP and 0.8 N/mm at the PIP, compression spring
    0.55 N/mm at the DIP
- name: prismatic element envelope
  min: 4.8
  max: 22.5
  unit: mm
  note: MGN7 slide rail 7 x 4.8 mm and MGN7C slider block 17 x 22.5 x 6.5 mm; a printed
    brick must replace these with a printed prismatic flexure or lattice
- name: fingers per gripper
  min: 3
  max: 3
  unit: count
  note: three fingers arranged crosswise on both sides of the palm
- name: driving motors
  min: 1
  max: 1
  unit: count
  note: one servo (6.6 Nm nominal, 120 rpm) through a 15:1 worm and gear/rack set;
    up to 198 Nm at the output
- name: grasping modes
  min: 5
  max: 5
  unit: count
  note: combination of phalanx retraction with finger-base reconfiguration
references:
- doi: null
  arxiv: '2403.12502'
  title: Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human
    Finger
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: nearest existing cards are ''Single-DOF four-bar finger linkage'',
  ''Four-bar knuckle with tendon phalanges'', ''Single-servo linkage-coupled finger
  joints'' and the flexure/dxl_joint bricks; none carries a load-shortening phalanx,
  and ''Hyperextending fingertip on contact'' is the passive tip-side analogue. Contribution
  is a measured shortening budget (a phalanx can give up 30-53% of its contact length
  once it bears load) and the proximal-to-distal retraction order, which is what lets
  one finger hold a slender object. bio_scale_mm and every length come from the paper''s
  human-scaled robotic phalanges (Tables I-III); no cadaver measurement is given,
  so treat the biology as the paper''s stated inspiration rather than a measured anatomical
  value. Print scale: keep a single segment at 50-70 mm as in the source, up to ~150
  mm for a full three-phalanx finger. Prototype uses off-the-shelf linear rails and
  steel springs and no printing is claimed for any part, hence both evidence lists
  empty; confidence is limited by substituting printed TPU flexures for the rail/spring
  pair and by friction in a printed prismatic joint.'
provenance:
  query: slender gripper
  seed: c002
  source: arxiv
  worker: c002
  batch: 2
---

# Load-shortening phalanx contact surface

Organism: Homo sapiens (human finger).

Structure. A finger's palmar contact surface is not a fixed length: the flexor and extensor muscle bellies bulge and the soft palmar tissue compresses as the finger flexes, so the surface that actually bears on an object shortens and shifts with posture. The source's engineered copy is a three-phalanx finger in which each phalanx is a four-bar linkage whose internal link rides on a slide rail against springs.

Function. Changing the contact surface with finger posture is what lets a single human finger wrap a slender or thin object and still envelop a large-volume one, widening the graspable range without adding joints. The robot finger uses it to pick thin objects up off a surface and to pass from a parallel to an enveloping grasp on its own.

Mechanism. With no contact the springs hold each phalanx at full length and the finger keeps a parallel-jaw geometry. When a phalanx bears on the object, that load compresses its spring-loaded internal link, shortening the phalanx's contact length by up to roughly a third while its joint angle locks; the distal phalanges then decouple and bend further around the object. Retraction is ordered proximal-to-distal, and one motor performs both grasping and finger-base reconfiguration, giving five grasp modes.

Scale: organism 51 to 70 mm; proposed brick 50 to 150 mm.

References:
- Under-actuated Robotic Gripper with Multiple Grasping Modes Inspired by Human Finger (2024), arXiv:2403.12502

Notes. Overlap: nearest existing cards are 'Single-DOF four-bar finger linkage', 'Four-bar knuckle with tendon phalanges', 'Single-servo linkage-coupled finger joints' and the flexure/dxl_joint bricks; none carries a load-shortening phalanx, and 'Hyperextending fingertip on contact' is the passive tip-side analogue. Contribution is a measured shortening budget (a phalanx can give up 30-53% of its contact length once it bears load) and the proximal-to-distal retraction order, which is what lets one finger hold a slender object. bio_scale_mm and every length come from the paper's human-scaled robotic phalanges (Tables I-III); no cadaver measurement is given, so treat the biology as the paper's stated inspiration rather than a measured anatomical value. Print scale: keep a single segment at 50-70 mm as in the source, up to ~150 mm for a full three-phalanx finger. Prototype uses off-the-shelf linear rails and steel springs and no printing is claimed for any part, hence both evidence lists empty; confidence is limited by substituting printed TPU flexures for the rail/spring pair and by friction in a printed prismatic joint.
