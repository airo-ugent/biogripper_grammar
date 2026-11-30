---
id: blk_thumb_index_snap_pinch_for_limp_sheets
name: Thumb-index snap pinch for limp sheets
organism: Homo sapiens (thumb-index finger pinch)
structure: Two opposed digit tips whose pulps are soft, high-friction and slightly
  curved, closing along a curved rather than straight trajectory. Under the pulp,
  the digit acts as a semi-rigid curved beam prestressed into a dome-like shape.
function: Picks up a limp cloth by pressing a wide span of it into a fold and pinching
  the resulting cusp, without tearing or damaging the sheet.
mechanism: 'A prestressed ribbon snaps through buckling: it stores elastic energy,
  then closes a wide gap in tens of milliseconds, and holds the grasp with no further
  energy. The large span lowers the force needed to buckle the sheet below its Euler
  critical load, so the fabric wrinkles and a cusp is trapped; friction plus geometric
  interlocking on the coated pulp do the holding.'
bio_scale_mm:
- 60.0
- 90.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence:
- Gripper clamping panel holding the two snap fingers, PLA printed on an Ultimaker
  S3, Xiong et al. 2023
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: ribbon effective half-length l
  min: 60
  max: 94
  unit: mm
  note: 93.7 mm gave the 86 mm span; shorten proportionally for a cobot fingertip
- name: ribbon thickness t
  min: 0.381
  max: 1.524
  unit: mm
  note: 0.015-0.06 in sheets tested; the inset of the fatigue figure shows corner
    cracking at the thick end
- name: ribbon width h
  min: 10
  max: 20
  unit: mm
  note: 15 mm in the source; sets torsional rigidity C = Ght^3/3 and therefore the
    snap load
- name: prestressing distance D
  min: 20
  max: 40
  unit: mm
  note: sets span, snap force and energy (U = 6 Pcr D); large D cracks thick ribbons
- name: grip span W
  min: 40
  max: 86
  unit: mm
  note: several times the actuation stroke; span enters the fabric buckling load as
    1/W^2
- name: finger inward tilt angle
  min: 0
  max: 10
  unit: deg
  note: 10 deg tilt raises holding force at the cost of span
- name: skeleton modulus E
  min: 1700
  max: 1750
  unit: MPa
  note: semi-rigid PETG in the source; the fingers were laser cut, not printed
- name: snap closure time
  min: 46
  max: 53
  unit: ms
  note: measured 45.8 +/- 6.7 ms against 53 ms from the scaling law t* = (2l)^2 /
    sqrt(E t^2 / rho_s)
references:
- doi: null
  arxiv: '2301.09688'
  title: Rapid grasping of fabric using bionic soft grippers with elastic instability
  year: 2023
  resolved: true
- doi: null
  arxiv: '2410.05789'
  title: Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable
    Thin Objects
  year: 2024
  resolved: true
tags:
- grasp
- capture
- conform
- lock
confidence: 0.75
status: merged
restricted: false
notes: 'OVERLAP: adds a second, animal-based snap instance next to tip_bistable (Venus
  flytrap leaf); the value it adds is measured span/speed/prestress parameters and
  the fabric-specific design rule (span must exceed the sheet''s buckling length),
  which the flytrap card cannot give. The pulp coating idea duplicates pad_plain /
  pad_scales (friction tip). The 2410.05789 abstract is the second, independent statement
  that the human two-finger soft fingertip is what lifts fabric and paper, and reports
  an eight-fold reduction in gripping distance. print_scale_mm chosen as a fingertip-scale
  pair of snap ribbons (50-90 mm span) so it fits a cobot parallel jaw while keeping
  the source''s span-to-stroke advantage; the source printed only the PLA clamping
  panel (an Ultimaker S3, i.e. FDM) and laser-cut the PETG ribbons, so the ribbon
  process is deliberately kept out of fdm_evidence. DOUBT: the source writes D in
  mm in the text but as 20 cm / 40 cm in two figure captions; I read it as mm. Fabric
  holding forces were only 0.5-1.3 N and a t-shirt lifted in 50% of trials, so a single
  brick pair is a light-media picker, not a heavy-media picker.'
provenance:
  query: fabric gripper
  seed: s178
  source: arxiv
  worker: s178
  batch: 1
---

# Thumb-index snap pinch for limp sheets

Organism: Homo sapiens (thumb-index finger pinch).

Structure. Two opposed digit tips whose pulps are soft, high-friction and slightly curved, closing along a curved rather than straight trajectory. Under the pulp, the digit acts as a semi-rigid curved beam prestressed into a dome-like shape.

Function. Picks up a limp cloth by pressing a wide span of it into a fold and pinching the resulting cusp, without tearing or damaging the sheet.

Mechanism. A prestressed ribbon snaps through buckling: it stores elastic energy, then closes a wide gap in tens of milliseconds, and holds the grasp with no further energy. The large span lowers the force needed to buckle the sheet below its Euler critical load, so the fabric wrinkles and a cusp is trapped; friction plus geometric interlocking on the coated pulp do the holding.

Scale: organism 60 to 90 mm; proposed brick 50 to 90 mm.

FDM evidence:
- Gripper clamping panel holding the two snap fingers, PLA printed on an Ultimaker S3, Xiong et al. 2023

References:
- Rapid grasping of fabric using bionic soft grippers with elastic instability (2023), arXiv:2301.09688
- Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable Thin Objects (2024), arXiv:2410.05789

Notes. OVERLAP: adds a second, animal-based snap instance next to tip_bistable (Venus flytrap leaf); the value it adds is measured span/speed/prestress parameters and the fabric-specific design rule (span must exceed the sheet's buckling length), which the flytrap card cannot give. The pulp coating idea duplicates pad_plain / pad_scales (friction tip). The 2410.05789 abstract is the second, independent statement that the human two-finger soft fingertip is what lifts fabric and paper, and reports an eight-fold reduction in gripping distance. print_scale_mm chosen as a fingertip-scale pair of snap ribbons (50-90 mm span) so it fits a cobot parallel jaw while keeping the source's span-to-stroke advantage; the source printed only the PLA clamping panel (an Ultimaker S3, i.e. FDM) and laser-cut the PETG ribbons, so the ribbon process is deliberately kept out of fdm_evidence. DOUBT: the source writes D in mm in the text but as 20 cm / 40 cm in two figure captions; I read it as mm. Fabric holding forces were only 0.5-1.3 N and a t-shirt lifted in 50% of trials, so a single brick pair is a light-media picker, not a heavy-media picker.
