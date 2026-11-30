---
id: blk_reciprocal_finger_collateral_ligament
name: Reciprocal finger collateral ligament pair
organism: Homo sapiens (human finger metacarpophalangeal joint)
structure: 'Two parallel collagen bands run dorsopalmarly from the metacarpal head
  to the base of the proximal phalanx on each side of a finger knuckle: a thicker
  proper collateral band and, superficial and volar to it, an accessory band that
  blends into the palmar plate. The thumb ulnar collateral pair measures 4-8 mm across
  and 12-14 mm long, with its attachments as small dense footprints rather than points
  on the joint line.'
function: They stop the knuckle from gapping sideways under valgus or varus load while
  leaving flexion and extension free, and they alternate so at least one of the pair
  is taut through the whole arc. Cadaver sectioning shows the lateral collateral band
  by itself is the primary side-to-side restraint, with the extensor hood and palmar
  plate contributing little.
mechanism: The proper band wrinkles slack in extension and pulls straight near 30
  degrees of flexion, while the accessory band is taut in full extension and slackens
  as the joint closes - cam action of the metacarpal condyle on two anchors set at
  different wrap angles. A printed knuckle copies this with two thin tension-only
  TPU stays, one dorsal and one volar of the hinge axis, so lateral stiffness rises
  exactly when the finger presses a surface and stays low while it reaches. Because
  both bands carry load only in tension, they cost almost nothing in flexion resistance
  and need no actuation beyond the joint angle.
bio_scale_mm:
- 4.0
- 14.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: band_width_mm
  min: 4.0
  max: 8.0
  unit: mm
  note: measured width of the thumb ulnar collateral band (Avery 2017)
- name: band_length_mm
  min: 12.0
  max: 14.0
  unit: mm
  note: measured length of the same band
- name: origin_dorsal_offset_mm
  min: 4.2
  max: 4.2
  unit: mm
  note: centre of origin from the dorsal surface of the metacarpal head
- name: origin_proximal_offset_mm
  min: 5.3
  max: 5.3
  unit: mm
  note: centre of origin proximal to the articular surface
- name: insertion_volar_offset_mm
  min: 2.8
  max: 2.8
  unit: mm
  note: insertion centre from the volar surface of the phalangeal base
- name: insertion_distal_offset_mm
  min: 3.4
  max: 3.4
  unit: mm
  note: insertion centre distal to the phalangeal base
- name: proper_band_peak_tautness_deg
  min: 20.0
  max: 30.0
  unit: deg
  note: flexion at which the proper band gives maximum side stability; pins used clinically
    hold 20-30 deg
- name: laxity_fault_threshold_deg
  min: 15.0
  max: 30.0
  unit: deg
  note: side opening read as a failed restraint (30 deg absolute, or 15 deg over the
    contralateral side); a calibration target for the printed pair
references:
- doi: 10.1007/s12178-017-9381-z
  arxiv: null
  title: Thumb collateral ligament injuries in the athlete
  year: 2017
  resolved: true
- doi: 10.1016/j.morpho.2024.100770
  arxiv: null
  title: 'The mechanics of the collateral ligaments in the metacarpophalangeal joints:
    A scoping review'
  year: 2024
  resolved: true
- doi: 10.1016/0363-5023(92)90134-b
  arxiv: null
  title: A biomechanical study of the collateral ligaments of the proximal interphalangeal
    joint
  year: 1992
  resolved: true
- doi: 10.1148/radiol.2222010181
  arxiv: null
  title: MR Imaging of the Metacarpophalangeal Joints of the Fingers
  year: 2002
  resolved: true
- doi: 10.1002/jum.14575
  arxiv: null
  title: 'Injuries to the Collateral Ligaments of the Metacarpophalangeal and Interphalangeal
    Joints: Sonographic Appearance'
  year: 2018
  resolved: true
tags:
- stiffen
- grasp
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'print_scale_mm 8-30 mm chosen so a stay spans one knuckle of a 60-180 mm finger
  inside the existing segment envelope (vertebra width_mm 6-25, height_mm 6-30, pitch_mm
  3-20; grammar/bricks/vertebra.yaml), at roughly 1-2x the human band so the printed
  band can be laid at the 0.8 mm minimum TPU wall (grammar/bricks/*.yaml printability.min_wall_mm).
  No source printed anything, so both evidence lists are empty by rule. Overlap: closest
  to return_strip (grammar/bricks/return_strip.yaml, ''extensor ligaments'', thickness
  2-5 mm, pretension 0-30 N) but that brick is a single out-of-plane flexion antagonist,
  whereas this is a dorsal/volar in-plane pair with reciprocal angle-selective tension
  and no pretension input; it is also new against flexure, whose single-material hinge
  has no angular selectivity, and against ratchet, which locks rather than modulates.
  Suggest a new level-2 brick (family segment or antagonist, two bands, pin2 ports,
  one pretension parameter per band). ''tendon'' in actuation refers only to an optional
  pretension line, by analogy to the graft that surgeons tension and fix with screws;
  the sources describe no robotic version.'
provenance:
  query: ligament joint human finger collateral
  seed: s207
  source: openalex
  worker: s207
  batch: 1
---

# Reciprocal finger collateral ligament pair

Organism: Homo sapiens (human finger metacarpophalangeal joint).

Structure. Two parallel collagen bands run dorsopalmarly from the metacarpal head to the base of the proximal phalanx on each side of a finger knuckle: a thicker proper collateral band and, superficial and volar to it, an accessory band that blends into the palmar plate. The thumb ulnar collateral pair measures 4-8 mm across and 12-14 mm long, with its attachments as small dense footprints rather than points on the joint line.

Function. They stop the knuckle from gapping sideways under valgus or varus load while leaving flexion and extension free, and they alternate so at least one of the pair is taut through the whole arc. Cadaver sectioning shows the lateral collateral band by itself is the primary side-to-side restraint, with the extensor hood and palmar plate contributing little.

Mechanism. The proper band wrinkles slack in extension and pulls straight near 30 degrees of flexion, while the accessory band is taut in full extension and slackens as the joint closes - cam action of the metacarpal condyle on two anchors set at different wrap angles. A printed knuckle copies this with two thin tension-only TPU stays, one dorsal and one volar of the hinge axis, so lateral stiffness rises exactly when the finger presses a surface and stays low while it reaches. Because both bands carry load only in tension, they cost almost nothing in flexion resistance and need no actuation beyond the joint angle.

Scale: organism 4 to 14 mm; proposed brick 8 to 30 mm.

References:
- Thumb collateral ligament injuries in the athlete (2017), doi:10.1007/s12178-017-9381-z
- The mechanics of the collateral ligaments in the metacarpophalangeal joints: A scoping review (2024), doi:10.1016/j.morpho.2024.100770
- A biomechanical study of the collateral ligaments of the proximal interphalangeal joint (1992), doi:10.1016/0363-5023(92)90134-b
- MR Imaging of the Metacarpophalangeal Joints of the Fingers (2002), doi:10.1148/radiol.2222010181
- Injuries to the Collateral Ligaments of the Metacarpophalangeal and Interphalangeal Joints: Sonographic Appearance (2018), doi:10.1002/jum.14575

Notes. print_scale_mm 8-30 mm chosen so a stay spans one knuckle of a 60-180 mm finger inside the existing segment envelope (vertebra width_mm 6-25, height_mm 6-30, pitch_mm 3-20; grammar/bricks/vertebra.yaml), at roughly 1-2x the human band so the printed band can be laid at the 0.8 mm minimum TPU wall (grammar/bricks/*.yaml printability.min_wall_mm). No source printed anything, so both evidence lists are empty by rule. Overlap: closest to return_strip (grammar/bricks/return_strip.yaml, 'extensor ligaments', thickness 2-5 mm, pretension 0-30 N) but that brick is a single out-of-plane flexion antagonist, whereas this is a dorsal/volar in-plane pair with reciprocal angle-selective tension and no pretension input; it is also new against flexure, whose single-material hinge has no angular selectivity, and against ratchet, which locks rather than modulates. Suggest a new level-2 brick (family segment or antagonist, two bands, pin2 ports, one pretension parameter per band). 'tendon' in actuation refers only to an optional pretension line, by analogy to the graft that surgeons tension and fix with screws; the sources describe no robotic version.
