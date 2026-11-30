---
id: blk_giraffe_tongue_licking_wipe_stroke
name: Giraffe tongue licking wipe stroke
organism: Giraffa camelopardalis (giraffe)
structure: The distal tongue can be flattened into a broad, soft, wetted lip that
  is pressed against a wall, bar or trunk and swept repeatedly; the organ is long,
  mobile and independently steerable, so the contact patch is set by the animal rather
  than by the shape of the substrate.
function: Licking of walls, bars and trees is one of the tongue's habitual surface
  actions and is performed for long bouts - up to about a quarter of the day and nearly
  half including simultaneous licking and rumination in a highly stereotyped captive
  female - falling sharply when coarse browse is added. A salivary-stimulation role
  during rumination has been proposed for the behaviour.
mechanism: A soft, wide, low-stiffness tip is loaded normal to the surface and translated,
  so the skin conforms to the asperities and the whole contact patch shears against
  them instead of a hard edge. Wetting by saliva lowers the force needed to lift loose
  surface material and the flattened tongue carries it away in one direction. Repeated
  flat-surface stroking is by far the highest-cycle action of the organ, so the durability
  demand on the facing, not the reach, is what the anatomy selects for.
bio_scale_mm:
- 300.0
- 500.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: flattened tip width
  min: 12
  max: 40
  unit: mm
  note: proposed
- name: tip edge curvature radius
  min: 8
  max: 30
  unit: mm
  note: proposed; keeps a broad conforming band rather than a cutting edge
- name: stroke length
  min: 30
  max: 150
  unit: mm
  note: proposed
- name: conformable skin span
  min: 10
  max: 60
  unit: mm
  note: proposed
- name: relief depth of fluid-holding channels
  min: 0.3
  max: 1.5
  unit: mm
  note: analogue of the saliva film carried in the surface grooves; proposed, printable
    in one wall
references:
- doi: 10.1017/s0962728600024052
  arxiv: null
  title: The Effect of Increasing Dietary Fibre on Feeding, Rumination and Oral Stereotypies
    in Captive Giraffes (Giraffa Camelopardalis)
  year: 2001
  resolved: true
- doi: 10.1002/zoo.21248
  arxiv: null
  title: Nocturnal behavior in captive giraffe (Giraffa camelopardalis)--A pilot study.
  year: 2016
  resolved: true
- doi: 10.1002/zoo.70024
  arxiv: null
  title: A Review of Approaches for Addressing Oral Stereotypic Behavior in Zoo-Housed
    Giraffes.
  year: 2025
  resolved: true
tags:
- wipe
- conform
- clean
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Weakest card and clearly marked as behaviour-derived: the three sources are
  ethology/welfare papers that record licking of bars, walls and trees and how often
  it happens, but none measures contact area, load, stroke speed or tongue tip geometry,
  so every parameter is my proposal and only the frequency claim is sourced (25% and
  44% of day and night on oral stereotypies before hay, dropping to 15% and 24% after,
  for the female in Baxter and Plowman 2001; licking higher at night than day in Duggan
  et al. 2016). Its one genuine engineering contribution to the wiping family is a
  duty-cycle argument - a wipe tip may be the highest-cycle element on the gripper,
  so choose the skin for fatigue life. Overlaps pad_plain and the conforming pads
  and skins class; keep it only if a later seed brings measurable lick kinematics.
  bio_scale_mm [300,500] repeats the estimated tongue length used on card 1 for the
  same reason. print_scale_mm [20,60] chosen as a replaceable wipe pad rather than
  a whole finger.'
provenance:
  query: giraffe tongue prehensile
  seed: s073
  source: s2
  worker: s073
  batch: 1
---

# Giraffe tongue licking wipe stroke

Organism: Giraffa camelopardalis (giraffe).

Structure. The distal tongue can be flattened into a broad, soft, wetted lip that is pressed against a wall, bar or trunk and swept repeatedly; the organ is long, mobile and independently steerable, so the contact patch is set by the animal rather than by the shape of the substrate.

Function. Licking of walls, bars and trees is one of the tongue's habitual surface actions and is performed for long bouts - up to about a quarter of the day and nearly half including simultaneous licking and rumination in a highly stereotyped captive female - falling sharply when coarse browse is added. A salivary-stimulation role during rumination has been proposed for the behaviour.

Mechanism. A soft, wide, low-stiffness tip is loaded normal to the surface and translated, so the skin conforms to the asperities and the whole contact patch shears against them instead of a hard edge. Wetting by saliva lowers the force needed to lift loose surface material and the flattened tongue carries it away in one direction. Repeated flat-surface stroking is by far the highest-cycle action of the organ, so the durability demand on the facing, not the reach, is what the anatomy selects for.

Scale: organism 300 to 500 mm; proposed brick 20 to 60 mm.

References:
- The Effect of Increasing Dietary Fibre on Feeding, Rumination and Oral Stereotypies in Captive Giraffes (Giraffa Camelopardalis) (2001), doi:10.1017/s0962728600024052
- Nocturnal behavior in captive giraffe (Giraffa camelopardalis)--A pilot study. (2016), doi:10.1002/zoo.21248
- A Review of Approaches for Addressing Oral Stereotypic Behavior in Zoo-Housed Giraffes. (2025), doi:10.1002/zoo.70024

Notes. Weakest card and clearly marked as behaviour-derived: the three sources are ethology/welfare papers that record licking of bars, walls and trees and how often it happens, but none measures contact area, load, stroke speed or tongue tip geometry, so every parameter is my proposal and only the frequency claim is sourced (25% and 44% of day and night on oral stereotypies before hay, dropping to 15% and 24% after, for the female in Baxter and Plowman 2001; licking higher at night than day in Duggan et al. 2016). Its one genuine engineering contribution to the wiping family is a duty-cycle argument - a wipe tip may be the highest-cycle element on the gripper, so choose the skin for fatigue life. Overlaps pad_plain and the conforming pads and skins class; keep it only if a later seed brings measurable lick kinematics. bio_scale_mm [300,500] repeats the estimated tongue length used on card 1 for the same reason. print_scale_mm [20,60] chosen as a replaceable wipe pad rather than a whole finger.
