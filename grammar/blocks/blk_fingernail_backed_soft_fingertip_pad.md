---
id: blk_fingernail_backed_soft_fingertip_pad
name: Fingernail-backed soft fingertip pad
organism: Primates, incl. Homo sapiens (fingertip pulp with dorsal nail plate)
structure: A deformable fingertip cap printed in 60 A shore TPU filament, with a hard
  fingernail feature embedded behind the contact face; the surrounding palm and finger
  faces are left flat so thin tactile sensors can be bonded on.
function: The soft pulp conforms for delicate pinching of very small objects such
  as plucked berries, while the nail gives a stiff backing at the contact edge so
  precision grips do not slide off a soft free rim.
mechanism: Under pinch load the compliant shell flattens onto the object and the rigid
  nail behind it stops the pad rolling away, so shear is carried inside the pad instead
  of being lost at an unsupported edge. The ISyHand build measures 3.5 N from thumb-index
  pinch through these caps and states they can be modified to take fingertip tactile
  sensors.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 18.0
- 30.0
fdm_evidence:
- ISyHand deformable fingertips with embedded fingernails, Recreus Filaflex 60A TPU
  filament, Richardson 2025
- ISyHand finger and palm linkages that the caps mount to, Fillamentum CPE HG100,
  Richardson 2025
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: cap durometer
  min: 60
  max: 60
  unit: Shore A
  note: set by the filament chosen (Filaflex 60A), not by a separate measurement
- name: nail backing
  min: null
  max: null
  unit: boolean geometry
  note: stated as embedded fingernails; the source gives no nail dimensions, angle
    or depth
- name: cap wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; the only numeric constraint is that the cap deforms and still
    transmits 3.5 N pinch
- name: sensor-bearing flat face
  min: null
  max: null
  unit: n/a
  note: palm and finger surfaces are flat for thin tactile sensors; fingertips modifiable
    for fingertip sensors
- name: pinch force through the caps
  min: 3.5
  max: 5.6
  unit: N
  note: 3.5 N thumb+index, 5.6 N when middle finger and palm join the pinch; means
    of five trials
- name: reference digit scale
  min: 255
  max: 255
  unit: mm
  note: length of the hand the caps were printed for, useful for scaling the cap up
    or down
references:
- doi: null
  arxiv: '2509.26236'
  title: 'ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- scrape
- wipe
confidence: 0.9
status: merged
restricted: false
notes: 'OVERLAP: strongest new evidence for the library template tip_nail_scoop and
  its cards blk_nail_backed_slanted_peeling_lip, blk_fingernail_plate_behind_the_pad,
  blk_primate_fingernail_leading_edge, blk_primate_fingernail_scooping_edge; the soft-pad
  side also touches pad_plain (blk_mammalian_fingertip_digital_pulp), and the flat
  sensor-bearing faces touch pad_pocket (blk_human_palmar_pad_with_foam_core). What
  this source adds over those is printed proof: a 60 A TPU FDM fingertip cap with
  the nail incorporated, and a measured pinch force, plus the design line that fingertip
  geometry is intentionally modifiable for sensors. CAVEAT: the paper says ''embedded
  fingernails'' but never states whether the nail is multi-material printed, insert-moulded,
  or pressed/glued in after printing, so a single-extruder TPU brick must assume the
  third route (hard nail insert into a printed cap) and be tested for edge lift. bio_scale_mm
  12-20 mm is a typical adult fingertip pad, not a figure from the source, which reports
  only hand-level sizes; print_scale_mm is the same cap scaled toward a cobot finger.'
provenance:
  query: ISyHand
  seed: v013
  source: arxiv
  worker: v013
  batch: 2
---

# Fingernail-backed soft fingertip pad

Organism: Primates, incl. Homo sapiens (fingertip pulp with dorsal nail plate).

Structure. A deformable fingertip cap printed in 60 A shore TPU filament, with a hard fingernail feature embedded behind the contact face; the surrounding palm and finger faces are left flat so thin tactile sensors can be bonded on.

Function. The soft pulp conforms for delicate pinching of very small objects such as plucked berries, while the nail gives a stiff backing at the contact edge so precision grips do not slide off a soft free rim.

Mechanism. Under pinch load the compliant shell flattens onto the object and the rigid nail behind it stops the pad rolling away, so shear is carried inside the pad instead of being lost at an unsupported edge. The ISyHand build measures 3.5 N from thumb-index pinch through these caps and states they can be modified to take fingertip tactile sensors.

Scale: organism 12 to 20 mm; proposed brick 18 to 30 mm.

FDM evidence:
- ISyHand deformable fingertips with embedded fingernails, Recreus Filaflex 60A TPU filament, Richardson 2025
- ISyHand finger and palm linkages that the caps mount to, Fillamentum CPE HG100, Richardson 2025

References:
- ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm (2025), arXiv:2509.26236

Notes. OVERLAP: strongest new evidence for the library template tip_nail_scoop and its cards blk_nail_backed_slanted_peeling_lip, blk_fingernail_plate_behind_the_pad, blk_primate_fingernail_leading_edge, blk_primate_fingernail_scooping_edge; the soft-pad side also touches pad_plain (blk_mammalian_fingertip_digital_pulp), and the flat sensor-bearing faces touch pad_pocket (blk_human_palmar_pad_with_foam_core). What this source adds over those is printed proof: a 60 A TPU FDM fingertip cap with the nail incorporated, and a measured pinch force, plus the design line that fingertip geometry is intentionally modifiable for sensors. CAVEAT: the paper says 'embedded fingernails' but never states whether the nail is multi-material printed, insert-moulded, or pressed/glued in after printing, so a single-extruder TPU brick must assume the third route (hard nail insert into a printed cap) and be tested for edge lift. bio_scale_mm 12-20 mm is a typical adult fingertip pad, not a figure from the source, which reports only hand-level sizes; print_scale_mm is the same cap scaled toward a cobot finger.
