---
id: blk_elastic_ligament_joint_regularization
name: Elastic ligament joint regularization
organism: Mammalia (elastic accessory ligaments of limb synovial joints, e.g. nuchal/supraspinous
  and joint collateral bands)
structure: Elastin-rich cords anchored on the tension side of a hinge, spanning from
  the proximal bone to the distal bone and running parallel to the muscle rather than
  in series with it. They lie slack near the joint's preferred resting angle and are
  taken up progressively as the joint moves away from it.
function: Holds the limb at a natural posture with little or no muscle work and gives
  the animal a growing passive warning as the joint approaches the end of its usable
  range.
mechanism: 'A low-stiffness quasi-elastic element whose strain energy rises on both
  sides of a neutral angle, so the restoring moment changes sign through neutral:
  gravity sag is cancelled near the rest pose and resisted harder toward the limits.
  GELLO implements exactly this with rubber bands or springs fitted only to the joints
  that fight gravity hardest at rest (joints 2 and 3 of its UR build), and measures
  that an unregularized arm needs a roughly constant 1.9 N at the flange to hold a
  position, while the banded arm gives an easy rest zone near the table and a stiffer
  pull when the arm is stretched out.'
bio_scale_mm:
- 20.0
- 120.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- PLA leader-arm links and joint plates that anchor the passive regularizer, PLA,
  U-Arm (Zou et al.) 2025, arXiv 2509.02437
other_print_evidence:
- GELLO scaled leader links and joint hubs carrying the rubber-band regularizers,
  process unstated ('3D-printed parts'), Wu et al. 2023, arXiv 2309.13037
actuation:
- passive
- servo
parameters:
- name: printed wall thickness
  min: 4
  max: 4
  unit: mm
  note: minimum wall used for the PLA leader parts that carry the band anchors (arXiv
    2509.02437)
- name: joints given a regularizer
  min: 2
  max: 3
  unit: count
  note: GELLO bands only the joints with the largest gravity torque in the default
    resting posture
- name: holding force to offset
  min: 1.9
  max: 1.9
  unit: N
  note: force needed to hold the unregularized scaled arm still, measured at various
    heights (arXiv 2309.13037, Fig. 3)
- name: regularizer element
  min: null
  max: null
  unit: null
  note: rubber band or spring, both reported effective; no dimensions given
- name: neutral-angle offset
  min: null
  max: null
  unit: deg
  note: propose sweeping +/-15 to 45 deg so the rest band sits where the arm's natural
    posture is; not reported by either source
- name: band anchor spacing
  min: 8
  max: 30
  unit: mm
  note: my proposal; moment arm must scale with the brick, source gives none
- name: encoder resolution at the joint
  min: 0.088
  max: 0.088
  unit: deg
  note: 12-bit DYNAMIXEL XL330 encoder used in the regularized arm
references:
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2509.02437'
  title: 'U-ARM : Ultra low-cost general teleoperation interface for robot manipulation'
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlaps existing brick return_strip (biology ''extensor ligaments'', family
  antagonist): same parallel-elastic idea, but this card adds the engineering evidence
  that a passive band on only the two gravity-loaded joints removes a measured ~1.9
  N holding torque, plus a PLA print with a 4 mm wall that can carry the anchors.
  Also overlaps dxl_joint (this is a dxl_joint option, not a new part). bio_scale_mm
  is my estimate for a mammalian ligamentous joint unit; neither source reports any
  anatomical dimension. print_scale_mm chosen as a single printed joint plus band
  anchors on a tabletop leader arm (device described as compact/tabletop, no mm dimensions
  given). A TPU printed band would be the monolithic version; the sources only ever
  use separate bands or springs.'
provenance:
  query: low-cost robot arm teleoperation
  seed: s169
  source: arxiv
  worker: s169
  batch: 1
---

# Elastic ligament joint regularization

Organism: Mammalia (elastic accessory ligaments of limb synovial joints, e.g. nuchal/supraspinous and joint collateral bands).

Structure. Elastin-rich cords anchored on the tension side of a hinge, spanning from the proximal bone to the distal bone and running parallel to the muscle rather than in series with it. They lie slack near the joint's preferred resting angle and are taken up progressively as the joint moves away from it.

Function. Holds the limb at a natural posture with little or no muscle work and gives the animal a growing passive warning as the joint approaches the end of its usable range.

Mechanism. A low-stiffness quasi-elastic element whose strain energy rises on both sides of a neutral angle, so the restoring moment changes sign through neutral: gravity sag is cancelled near the rest pose and resisted harder toward the limits. GELLO implements exactly this with rubber bands or springs fitted only to the joints that fight gravity hardest at rest (joints 2 and 3 of its UR build), and measures that an unregularized arm needs a roughly constant 1.9 N at the flange to hold a position, while the banded arm gives an easy rest zone near the table and a stiffer pull when the arm is stretched out.

Scale: organism 20 to 120 mm; proposed brick 30 to 90 mm.

FDM evidence:
- PLA leader-arm links and joint plates that anchor the passive regularizer, PLA, U-Arm (Zou et al.) 2025, arXiv 2509.02437

Other print evidence (not FDM):
- GELLO scaled leader links and joint hubs carrying the rubber-band regularizers, process unstated ('3D-printed parts'), Wu et al. 2023, arXiv 2309.13037

References:
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037
- U-ARM : Ultra low-cost general teleoperation interface for robot manipulation (2025), arXiv:2509.02437

Notes. Overlaps existing brick return_strip (biology 'extensor ligaments', family antagonist): same parallel-elastic idea, but this card adds the engineering evidence that a passive band on only the two gravity-loaded joints removes a measured ~1.9 N holding torque, plus a PLA print with a 4 mm wall that can carry the anchors. Also overlaps dxl_joint (this is a dxl_joint option, not a new part). bio_scale_mm is my estimate for a mammalian ligamentous joint unit; neither source reports any anatomical dimension. print_scale_mm chosen as a single printed joint plus band anchors on a tabletop leader arm (device described as compact/tabletop, no mm dimensions given). A TPU printed band would be the monolithic version; the sources only ever use separate bands or springs.
