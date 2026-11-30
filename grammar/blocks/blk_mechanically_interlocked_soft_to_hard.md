---
id: blk_mechanically_interlocked_soft_to_hard
name: Mechanically interlocked soft-to-hard print seam
organism: None in source - an engineered polymer-polymer interface, not a biological
  structure. It behaves like a graded soft-tissue-to-stiff-element attachment (tendon
  enthesis) but I have no source here for that biology and do not claim it
structure: 'At the seam, the hard and the soft melt are blended in a static intermixer
  mounted inside the nozzle, so every deposited bead carries both phases and the transition
  is an interpenetrating volume a few bead-widths thick instead of a planar bond line.
  The printed brick is the junction itself: one half stiff enough to be a servo horn
  or segment socket interface, the other half soft enough to be the pad, skin or tendon
  sheath.'
function: 'Function is stated for the printed part because the source reports no organism:
  it keeps a soft fingertip pad, sheath or skin bonded to a rigid segment through
  repeated flexure, which is where glued or simply overmoulded elastomer-to-thermoplastic
  joints fail first in a cleaning gripper.'
mechanism: A three-order-of-magnitude modulus step puts nearly all the strain into
  a flat interface, and immiscible thermoplastics bond weakly there, so the joint
  peels under cycling. Intermixing before deposition replaces that surface with mechanically
  keyed, entangled strands, so separating the sides must pull interlocked material
  apart rather than unzip a plane. The authors measured at least 12 times higher adjacent-fibre
  bond strength than side-by-side co-extrusion, and graded fingers showed no noticeable
  interface failure after 10,000 operation cycles where side-by-side samples delaminated
  before 10,000.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 8.0
- 40.0
fdm_evidence:
- Intermixed co-extrusion of chemically immiscible rigid and soft stretchable thermoplastics
  in one FDM pass, benchmarked against side-by-side co-extrusion on the same multi-input
  system with a replaceable static-intermixer nozzle, Abu Hasan Khondoker 2019
other_print_evidence: []
actuation:
- passive
parameters:
- name: Bond strength gain of intermixed over side-by-side deposition
  min: 12
  max: 12
  unit: x
  note: 'source: ''at least 12 times higher'' between adjacent deposited fibres'
- name: Modulus mismatch the seam must survive
  min: 500
  max: 1000
  unit: '-'
  note: 'source: nearly three orders of magnitude between the two polymers'
- name: Flexure cycles without interface failure
  min: 10000
  max: 10000
  unit: cycles
  note: 'source: graded fingers; side-by-side controls delaminated before 10,000'
- name: Transition-zone width
  min: 1
  max: 6
  unit: mm
  note: not in source; proposed as 2-4 bead widths so a brick template can step it
- name: Bead width of the co-extrudate
  min: 0.4
  max: 0.9
  unit: mm
  note: proposed FDM range, not a source value
- name: Minimum hard-phase wall at the joint
  min: 1.2
  max: 3
  unit: mm
  note: proposed, 3-4 perimeters; not in source
- name: Intermixer element count in the nozzle
  min: null
  max: null
  unit: count
  note: not given in the abstract; needed to replicate the blend, a full-text follow-up
    value
references:
- doi: 10.1089/3dp.2018.0102
  arxiv: null
  title: Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with
    Intermixed Extrudate of Hard and Soft Thermoplastics
  year: 2019
  resolved: true
tags:
- conform
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Proposed as an attachment/interface brick (how a pad or sheath stays on a
  segment), which I could not find in the library: the nearest names are blk_graded_density_printed_joint_carrier
  (bricks.json:1995, one material, density grading), blk_printed_pre_coiled_bilayer_strip
  (:3274) and blk_shear_loaded_elastomer_pad_rcc_mount (:3706); I could not read their
  bodies to rule them out because bricks.json exposes only id/name/organism/status.
  bio_scale_mm is deliberately [0,0]: the source reports no organism and I refuse
  to invent an animal size for it. print_scale_mm [8,40] mm is the junction brick
  footprint (rigid half plus soft half), my proposal, not a source number. Confidence
  is only 0.5 because the mechanism depends on the intermixer nozzle and two extruders
  - a stock single-extruder TPU/PETG machine cannot reproduce an interlocked melt,
  only a glued or stitched joint, which is precisely the case this brick is meant
  to beat.'
provenance:
  query: tendon-driven robotic hand servo motor 3D printing
  seed: v037
  source: crossref
  worker: v037
  batch: 2
---

# Mechanically interlocked soft-to-hard print seam

Organism: None in source - an engineered polymer-polymer interface, not a biological structure. It behaves like a graded soft-tissue-to-stiff-element attachment (tendon enthesis) but I have no source here for that biology and do not claim it.

Structure. At the seam, the hard and the soft melt are blended in a static intermixer mounted inside the nozzle, so every deposited bead carries both phases and the transition is an interpenetrating volume a few bead-widths thick instead of a planar bond line. The printed brick is the junction itself: one half stiff enough to be a servo horn or segment socket interface, the other half soft enough to be the pad, skin or tendon sheath.

Function. Function is stated for the printed part because the source reports no organism: it keeps a soft fingertip pad, sheath or skin bonded to a rigid segment through repeated flexure, which is where glued or simply overmoulded elastomer-to-thermoplastic joints fail first in a cleaning gripper.

Mechanism. A three-order-of-magnitude modulus step puts nearly all the strain into a flat interface, and immiscible thermoplastics bond weakly there, so the joint peels under cycling. Intermixing before deposition replaces that surface with mechanically keyed, entangled strands, so separating the sides must pull interlocked material apart rather than unzip a plane. The authors measured at least 12 times higher adjacent-fibre bond strength than side-by-side co-extrusion, and graded fingers showed no noticeable interface failure after 10,000 operation cycles where side-by-side samples delaminated before 10,000.

Scale: organism 0 to 0 mm; proposed brick 8 to 40 mm.

FDM evidence:
- Intermixed co-extrusion of chemically immiscible rigid and soft stretchable thermoplastics in one FDM pass, benchmarked against side-by-side co-extrusion on the same multi-input system with a replaceable static-intermixer nozzle, Abu Hasan Khondoker 2019

References:
- Tendon-Driven Functionally Gradient Soft Robotic Gripper 3D Printed with Intermixed Extrudate of Hard and Soft Thermoplastics (2019), doi:10.1089/3dp.2018.0102

Notes. Proposed as an attachment/interface brick (how a pad or sheath stays on a segment), which I could not find in the library: the nearest names are blk_graded_density_printed_joint_carrier (bricks.json:1995, one material, density grading), blk_printed_pre_coiled_bilayer_strip (:3274) and blk_shear_loaded_elastomer_pad_rcc_mount (:3706); I could not read their bodies to rule them out because bricks.json exposes only id/name/organism/status. bio_scale_mm is deliberately [0,0]: the source reports no organism and I refuse to invent an animal size for it. print_scale_mm [8,40] mm is the junction brick footprint (rigid half plus soft half), my proposal, not a source number. Confidence is only 0.5 because the mechanism depends on the intermixer nozzle and two extruders - a stock single-extruder TPU/PETG machine cannot reproduce an interlocked melt, only a glued or stitched joint, which is precisely the case this brick is meant to beat.
