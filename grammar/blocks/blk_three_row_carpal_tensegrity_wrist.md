---
id: blk_three_row_carpal_tensegrity_wrist
name: Three-row carpal tensegrity wrist
organism: Homo sapiens (human carpus); mammalian intercalated carpal rows
structure: Two or three short rows of small carpal bones stacked between the forearm
  and the metacarpals, with an intercalated row that has no direct articulation to
  the forearm bones. The rows are bound into one column by short intrinsic ligaments
  rather than by a capsule-guided pin axis.
function: Swings the hand through a wide flexion/extension arc while still carrying
  load, and shifts the joint centre with posture instead of holding it fixed. At the
  ends of the arc the same ligament group and the engaging bone surfaces stop travel
  passively.
mechanism: Bones act as rigid struts in a discontinuous column held under continuous
  tension by ligaments, so bending is load transfer through that tension with rolling
  and gliding contact between rows, not rotation about a fixed axis. The result is
  a low-stiffness, backlash-free joint that self-centres near neutral and stiffens
  progressively as ligaments tighten and surfaces seat. A tendon-driven version reproduces
  the columns with links and through-lacing and gets the same single-DoF-in-flexion
  behaviour without bearings.
bio_scale_mm:
- 38.0
- 50.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: number of carpal rows
  min: 2
  max: 3
  unit: count
  note: Lee 2021 mimics the three rows of the human wrist; the rows move simultaneously
    and produce a single flexion/extension DoF without link interference
- name: flexion/extension travel
  min: 40
  max: 80
  unit: deg per direction
  note: human range reported as +/-40 deg (Cappello 2023); a compliant prosthetic
    wrist reached +/-80 deg (Baggetta 2024)
- name: radial/ulnar deviation travel
  min: 10
  max: 40
  unit: deg
  note: human +10 to 30 deg (Cappello 2023); +/-40 deg achieved in Baggetta 2024
- name: ligament tension preload
  min: null
  max: null
  unit: N
  note: not reported by these sources; sets the self-centring stiffness and how sharply
    travel is arrested at the ends
- name: row outer diameter
  min: 38
  max: 50
  unit: mm
  note: anthropometric wrist envelope reported in Cappello 2023
- name: target unit mass
  min: 100
  max: 120
  unit: g
  note: commercial 1-2-DoF prosthetic wrists median 116.5 g (IQR 99 g); Cappello prototype
    115 g
references:
- doi: 10.1109/lra.2021.3067237
  arxiv: null
  title: Tendon-Driven Compliant Prosthetic Wrist Consisting of Three Rows Based on
    the Concept of Tensegrity Structure
  year: 2021
  resolved: true
- doi: 10.1109/lra.2022.3208692
  arxiv: null
  title: A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance
  year: 2023
  resolved: true
- doi: 10.1109/tmech.2023.3345215
  arxiv: null
  title: A Monolithic Cable-Driven Compliant Wrist for Prosthetic Arms
  year: 2024
  resolved: true
tags:
- conform
- reach
- grasp
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Sizing: bio 38-50 mm is NOT a measured carpus; no source in this seed gives
  carpal dimensions, so the value is the anthropometric wrist envelope from Cappello
  2023 (38 mm device diameter described as smaller than the 1st-percentile female;
  commercial 1-2-DoF wrists median 50 mm diameter, IQR 8.25 mm). Print 45-80 mm: a
  two/three-row column that sits between the arm flange and the palm hub on the existing
  iso50/rm49 mount pattern, comfortably inside the 5-150 mm FDM band. Overlap: same
  discontinuous-struts-under-tension idea as jamming_string, and a wrist-specific
  relative of vertebra / intervertebral (ossicle column with a boss-and-recess lock);
  the new content is the shifting joint centre plus ligament-only end stops, which
  is exactly what a wiping wrist wants (no backlash, self-centring, energy storing
  at the ends of travel). Evidence gap: Lee 2021 built and experimentally validated
  the mechanism but the abstract never states the fabrication process, so there is
  no entry in either evidence list and promotion would rest on the mechanical argument:
  printed rows in TPU 95A or PETG laced with braided PE through a central bore is
  a coupon-sized part, but the tensioned-lacing adjustment feature and the rolling
  contact geometry are untested at wrist scale.'
provenance:
  query: prosthetic wrist flexion passive compliant
  seed: s154
  source: s2
  worker: s154
  batch: 1
---

# Three-row carpal tensegrity wrist

Organism: Homo sapiens (human carpus); mammalian intercalated carpal rows.

Structure. Two or three short rows of small carpal bones stacked between the forearm and the metacarpals, with an intercalated row that has no direct articulation to the forearm bones. The rows are bound into one column by short intrinsic ligaments rather than by a capsule-guided pin axis.

Function. Swings the hand through a wide flexion/extension arc while still carrying load, and shifts the joint centre with posture instead of holding it fixed. At the ends of the arc the same ligament group and the engaging bone surfaces stop travel passively.

Mechanism. Bones act as rigid struts in a discontinuous column held under continuous tension by ligaments, so bending is load transfer through that tension with rolling and gliding contact between rows, not rotation about a fixed axis. The result is a low-stiffness, backlash-free joint that self-centres near neutral and stiffens progressively as ligaments tighten and surfaces seat. A tendon-driven version reproduces the columns with links and through-lacing and gets the same single-DoF-in-flexion behaviour without bearings.

Scale: organism 38 to 50 mm; proposed brick 45 to 80 mm.

References:
- Tendon-Driven Compliant Prosthetic Wrist Consisting of Three Rows Based on the Concept of Tensegrity Structure (2021), doi:10.1109/lra.2021.3067237
- A 2-Degree-of-Freedom Quasi-Passive Prosthetic Wrist With Two Levels of Compliance (2023), doi:10.1109/lra.2022.3208692
- A Monolithic Cable-Driven Compliant Wrist for Prosthetic Arms (2024), doi:10.1109/tmech.2023.3345215

Notes. Sizing: bio 38-50 mm is NOT a measured carpus; no source in this seed gives carpal dimensions, so the value is the anthropometric wrist envelope from Cappello 2023 (38 mm device diameter described as smaller than the 1st-percentile female; commercial 1-2-DoF wrists median 50 mm diameter, IQR 8.25 mm). Print 45-80 mm: a two/three-row column that sits between the arm flange and the palm hub on the existing iso50/rm49 mount pattern, comfortably inside the 5-150 mm FDM band. Overlap: same discontinuous-struts-under-tension idea as jamming_string, and a wrist-specific relative of vertebra / intervertebral (ossicle column with a boss-and-recess lock); the new content is the shifting joint centre plus ligament-only end stops, which is exactly what a wiping wrist wants (no backlash, self-centring, energy storing at the ends of travel). Evidence gap: Lee 2021 built and experimentally validated the mechanism but the abstract never states the fabrication process, so there is no entry in either evidence list and promotion would rest on the mechanical argument: printed rows in TPU 95A or PETG laced with braided PE through a central bore is a coupon-sized part, but the tensioned-lacing adjustment feature and the rolling contact geometry are untested at wrist scale.
