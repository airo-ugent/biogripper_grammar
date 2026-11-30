---
id: blk_tendon_driven_finger_with_jamming_sheath
name: Tendon-driven finger with jamming sheath
organism: Homo sapiens (finger with a driven knuckle and tendon-coupled interphalangeal
  joints); octopus sucker copied at the fingertip
structure: A human finger closes all three joints from a few tendon lines, with the
  knuckle dominant and the two interphalangeal joints coupled by the same line and
  routed close to the joint centres. In Fang et al.'s copy, four modular soft fingers
  each carry a layered jamming structure over a tendon, a base shaft on a torsion
  spring, and an octopus-mimicking suction cup at the tip.
function: 'The tendon arrangement lets one pull wrap the whole finger around an unknown
  shape. The robot adds a stiffenable sheath so the same finger can also hold a load
  as a rigid link, which is what buys the four grasp modes the authors demonstrate:
  wrap, pinch, hook and suck.'
mechanism: 'Tendon pull bends the finger, while the torsion spring at the base shaft
  yields only to relative rotation, decoupling bending deformation from rotation so
  the jamming laminate is not pre-loaded by the wrong motion. Jamming the sheath''s
  stacked layers converts the compliant finger into a load-bearing beam, and variable
  stiffness is the knob that selects among grasp modes; the finger control model and
  a multimode control strategy are built from that decoupling. Yamashita et al. show
  the useful inversion of the same physics: a particle layer inside the hand skeleton,
  evacuated after contact, raises the torque needed to move the joints, so a follower
  hand keeps its grasp when the leader changes posture and there is no haptic feedback.
  Zhao et al. remove the slack that otherwise makes underactuated tendon strokes inconsistent,
  by defining active and passive tendon-length constraints and an equal-stroke chord-to-arc
  mapping, then detect contact from encoder speed decay alone. Liu and Sawada replace
  the bias springs with agonist-antagonist SMA wire pairs, and Tao et al. get the
  same hybrid effect by combining antagonistic tendon co-contraction with layer jamming
  along an origami pneumatic backbone.'
bio_scale_mm:
- 20.0
- 46.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Custom 3D-printed blocks forming the SMA-wire tendon robotic finger, assembled with
  LEGO Technic, process not stated, Liu and Sawada 2023
actuation:
- tendon
- servo
- pneumatic
- sma
parameters:
- name: proximal phalanx length
  min: 32
  max: 46
  unit: mm
  note: index/middle/ring/little in the adult-size prosthetic prototype, Zhao 2026
- name: middle phalanx length
  min: 20
  max: 25
  unit: mm
  note: Zhao 2026
- name: distal phalanx length
  min: 20
  max: 22
  unit: mm
  note: Zhao 2026
- name: thumb link lengths (distal, proximal, metacarpal)
  min: 25
  max: 57
  unit: mm
  note: 25 / 30 / 57 mm, Zhao 2026
- name: jamming layer count in the sheath
  min: null
  max: null
  unit: count
  note: not stated in the accessible abstract
- name: base torsion spring rate (bending/rotation decoupling)
  min: null
  max: null
  unit: N m/rad
  note: the spring exists to decouple bending from rotation; no value in the abstract
- name: peak single-finger driving force
  min: 2.8
  max: 2.8
  unit: N
  note: Zhao 2026, the tendon load budget a printed finger and sheath must carry
- name: tendon DOF per actuator
  min: 3
  max: 3
  unit: joint DOF
  note: one motor per finger drives three joints by tendon underactuation, Zhao 2026
references:
- doi: 10.1089/soro.2020.0065
  arxiv: null
  title: Multimode Grasping Soft Gripper Achieved by Layer Jamming Structure and Tendon-Driven
    Mechanism
  year: 2021
  resolved: true
- doi: 10.1109/sii64115.2026.11404610
  arxiv: null
  title: Development of Hand Skeleton with Jamming Transition for Improved Object
    Grasp Retention Force and Stable Leader-Follower Teleoperation Grasping in Soft
    Robotic Hand
  year: 2026
  resolved: true
- doi: 10.1109/tase.2026.3700107
  arxiv: null
  title: Decoupling Control of a Multi-Segment Hybrid-Actuated Soft Origami Continuum
    Robot Through Variable Stiffness
  year: 2026
  resolved: true
- doi: 10.3390/biomimetics11040257
  arxiv: null
  title: A Lightweight and Versatile Prosthetic Hand for Daily Grasping
  year: 2026
  resolved: true
- doi: 10.1109/icma57826.2023.10216073
  arxiv: null
  title: An SMA Wire-based Tendon Actuator and its Application on Robotic Fingers
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- stiffen
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'This is the seed''s flagship hit but it is abstract-only, and the decisive
  point is UNRESOLVED: nothing in Fang et al.''s abstract says the layer jamming is
  vacuum-free; the only vacuum explicitly named is the octopus-mimicking fingertip
  sucker, which is a separate function from the stiffness switch. So the seed question
  (''tendon-driven layer jamming without vacuum'') is answered by this paper only
  as a pointer, and the vacuum-free realisations actually in the library are ''Rotational
  layer jamming printed finger'' and ''Cross-layer jamming finger body'' - this card
  overlaps both, and its distinct contribution is the base torsion spring that decouples
  bending from rotation (relevant to the wrist/segment family) plus the jamming-as-a-brake
  reading from Yamashita. Separately, the exact-topical-match paper ''Multi-fingered
  robotic hand based on hybrid mechanism of tendon-driven and jamming transition''
  (Mizushima, K. et al., IEEE RoboSoft 2018, doi 10.1109/robosoft.2018.8404948, 61
  citations) returned an EMPTY abstract and no full text in this batch, so I have
  deliberately not cited it as a reference under the rule that I must have seen the
  abstract; the orchestrator should queue it for a follow-up fetch - it is the closest
  thing in this seed to a vacuum-free tendon jamming finger. Finger dimensions come
  from Zhao 2026 (a prosthetic, adult-size, 176.6 g hand with 6 motors for 14 DOF
  reproducing 24 of 33 Feix grasps), used only to set scale and the 2.8 N tendon budget;
  print_scale_mm [60, 120] mm is the sum of its three phalanges (about 72-91 mm) rounded
  out to a full printed digit with base and tip. No FDM evidence: Fang states soft
  fingers and silicone-style construction nowhere in what I read, so I assert no print
  for it.'
provenance:
  query: tendon-driven layer jamming finger without vacuum
  seed: r033
  source: s2
  worker: r033
  batch: 2
---

# Tendon-driven finger with jamming sheath

Organism: Homo sapiens (finger with a driven knuckle and tendon-coupled interphalangeal joints); octopus sucker copied at the fingertip.

Structure. A human finger closes all three joints from a few tendon lines, with the knuckle dominant and the two interphalangeal joints coupled by the same line and routed close to the joint centres. In Fang et al.'s copy, four modular soft fingers each carry a layered jamming structure over a tendon, a base shaft on a torsion spring, and an octopus-mimicking suction cup at the tip.

Function. The tendon arrangement lets one pull wrap the whole finger around an unknown shape. The robot adds a stiffenable sheath so the same finger can also hold a load as a rigid link, which is what buys the four grasp modes the authors demonstrate: wrap, pinch, hook and suck.

Mechanism. Tendon pull bends the finger, while the torsion spring at the base shaft yields only to relative rotation, decoupling bending deformation from rotation so the jamming laminate is not pre-loaded by the wrong motion. Jamming the sheath's stacked layers converts the compliant finger into a load-bearing beam, and variable stiffness is the knob that selects among grasp modes; the finger control model and a multimode control strategy are built from that decoupling. Yamashita et al. show the useful inversion of the same physics: a particle layer inside the hand skeleton, evacuated after contact, raises the torque needed to move the joints, so a follower hand keeps its grasp when the leader changes posture and there is no haptic feedback. Zhao et al. remove the slack that otherwise makes underactuated tendon strokes inconsistent, by defining active and passive tendon-length constraints and an equal-stroke chord-to-arc mapping, then detect contact from encoder speed decay alone. Liu and Sawada replace the bias springs with agonist-antagonist SMA wire pairs, and Tao et al. get the same hybrid effect by combining antagonistic tendon co-contraction with layer jamming along an origami pneumatic backbone.

Scale: organism 20 to 46 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Custom 3D-printed blocks forming the SMA-wire tendon robotic finger, assembled with LEGO Technic, process not stated, Liu and Sawada 2023

References:
- Multimode Grasping Soft Gripper Achieved by Layer Jamming Structure and Tendon-Driven Mechanism (2021), doi:10.1089/soro.2020.0065
- Development of Hand Skeleton with Jamming Transition for Improved Object Grasp Retention Force and Stable Leader-Follower Teleoperation Grasping in Soft Robotic Hand (2026), doi:10.1109/sii64115.2026.11404610
- Decoupling Control of a Multi-Segment Hybrid-Actuated Soft Origami Continuum Robot Through Variable Stiffness (2026), doi:10.1109/tase.2026.3700107
- A Lightweight and Versatile Prosthetic Hand for Daily Grasping (2026), doi:10.3390/biomimetics11040257
- An SMA Wire-based Tendon Actuator and its Application on Robotic Fingers (2023), doi:10.1109/icma57826.2023.10216073

Notes. This is the seed's flagship hit but it is abstract-only, and the decisive point is UNRESOLVED: nothing in Fang et al.'s abstract says the layer jamming is vacuum-free; the only vacuum explicitly named is the octopus-mimicking fingertip sucker, which is a separate function from the stiffness switch. So the seed question ('tendon-driven layer jamming without vacuum') is answered by this paper only as a pointer, and the vacuum-free realisations actually in the library are 'Rotational layer jamming printed finger' and 'Cross-layer jamming finger body' - this card overlaps both, and its distinct contribution is the base torsion spring that decouples bending from rotation (relevant to the wrist/segment family) plus the jamming-as-a-brake reading from Yamashita. Separately, the exact-topical-match paper 'Multi-fingered robotic hand based on hybrid mechanism of tendon-driven and jamming transition' (Mizushima, K. et al., IEEE RoboSoft 2018, doi 10.1109/robosoft.2018.8404948, 61 citations) returned an EMPTY abstract and no full text in this batch, so I have deliberately not cited it as a reference under the rule that I must have seen the abstract; the orchestrator should queue it for a follow-up fetch - it is the closest thing in this seed to a vacuum-free tendon jamming finger. Finger dimensions come from Zhao 2026 (a prosthetic, adult-size, 176.6 g hand with 6 motors for 14 DOF reproducing 24 of 33 Feix grasps), used only to set scale and the 2.8 N tendon budget; print_scale_mm [60, 120] mm is the sum of its three phalanges (about 72-91 mm) rounded out to a full printed digit with base and tip. No FDM evidence: Fang states soft fingers and silicone-style construction nowhere in what I read, so I assert no print for it.
