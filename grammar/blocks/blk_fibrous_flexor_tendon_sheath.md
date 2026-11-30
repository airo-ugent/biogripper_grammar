---
id: blk_fibrous_flexor_tendon_sheath
name: Fibrous flexor tendon sheath
organism: Homo sapiens (finger flexor tendon sheath)
structure: 'A double-layered tube that envelopes the flexor tendons through palm and
  finger: a visceral synovial layer directly wrapping the tendon and a fibrous sheath
  outside it, thickened into ring-like pulley constraints over the joints. Synovial
  fluid fills the space between the two layers.'
function: It holds the tendon down against the bone during flexion so the pull rotates
  the joint instead of bowstringing away from it, and it lets the tendon glide over
  long excursions with very little friction. That keeps the mapping from tendon excursion
  to joint angle repeatable, which is what makes fingertip force predictable.
mechanism: The fibrous layer works as a chain of low-friction pulleys with an almost
  fixed moment arm, while the two synovial layers and the fluid carry the bearing
  load. Without the constraint the tendon lifts off the joint and its effective moment
  arm grows with posture, so the same motor input delivers a different joint torque.
  The printed analogue is a split channel or tube on the palmar face of a phalanx,
  printed in a low-friction filament or with a printed liner, that the cord runs through.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- five-finger anthropomorphic hand body with three-phalanx fingers and tendon-spring
  transmission, 3D-printed resin, 335 g excluding motors, Zheng 2025
actuation:
- tendon
- passive
parameters:
- name: cord diameter
  min: 0.5
  max: 1.0
  unit: mm
  note: string diameters tested for the tendon-like drive, Zheng 2025
- name: cord elastic modulus
  min: 1.4
  max: 100
  unit: GPa
  note: nylon 1.4, UHMWPE 14, aramid 100 GPa, Zheng 2025
- name: channel clearance over cord
  min: 0.2
  max: 0.6
  unit: mm
  note: proposed sliding-fit print allowance, not a value reported by any source
- name: tendon pre-tension
  min: 2
  max: 2
  unit: N
  note: to avoid slacking during identification, Li 2024
- name: tendon force range
  min: 0
  max: 15
  unit: N
  note: per-tendon forces applied in the fingertip-force validation, Li 2024
- name: moment-arm fit order
  min: 4
  max: 4
  unit: polynomial order
  note: tendon excursion versus joint angle fitted with a 4th-order polynomial, Li
    2024
- name: paired cord spacing
  min: 14
  max: 14
  unit: mm
  note: distance between the two strings in the twisted-string tests, Zheng 2025;
    reuse as spacing for paired flexor/extensor channels
references:
- doi: 10.3390/biomimetics9030151
  arxiv: null
  title: Anatomically-Inspired Robotic Finger with SMA Tendon Actuation for Enhanced
    Biomimetic Functionality
  year: 2024
  resolved: true
- doi: 10.1109/iros58592.2024.10801538
  arxiv: '2408.13044'
  title: Identification and validation of the dynamic model of a tendon-driven anthropomorphic
    finger
  year: 2024
  resolved: true
- doi: 10.3390/biomimetics10090621
  arxiv: null
  title: Data-Driven Twisted String Actuation for Lightweight and Compliant Anthropomorphic
    Dexterous Hands
  year: 2025
  resolved: true
- doi: 10.1109/lra.2023.3280829
  arxiv: null
  title: An Anthropomorphic Robotic Hand With a Soft-Rigid Hybrid Structure and Positive-
    Negative Pneumatic Actuation
  year: 2023
  resolved: true
tags:
- grasp
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: brick `route` (tendon family) already covers routing a cord; this
  brick adds the closed channel as a bearing that fixes the moment arm, and the flexor/extensor
  pair. Zhang 2023 is the same principle on a bellows: a unidirectional-stretchable
  nylon fabric strain-limiting layer that guides the working stroke and blocks the
  bulge (abstract only). No source in this seed states an FDM print of a tendon sheath,
  so fdm_evidence is empty. bio_scale_mm is a scaled estimate; Liu 2024 reports no
  absolute sheath dimensions in the readable part, upper bound near a human proximal
  phalanx (46-51 mm printed proxy, Yin 2025).'
provenance:
  query: anthropomorphic finger servo tendon combined actuation
  seed: s174
  source: s2
  worker: s174
  batch: 1
---

# Fibrous flexor tendon sheath

Organism: Homo sapiens (finger flexor tendon sheath).

Structure. A double-layered tube that envelopes the flexor tendons through palm and finger: a visceral synovial layer directly wrapping the tendon and a fibrous sheath outside it, thickened into ring-like pulley constraints over the joints. Synovial fluid fills the space between the two layers.

Function. It holds the tendon down against the bone during flexion so the pull rotates the joint instead of bowstringing away from it, and it lets the tendon glide over long excursions with very little friction. That keeps the mapping from tendon excursion to joint angle repeatable, which is what makes fingertip force predictable.

Mechanism. The fibrous layer works as a chain of low-friction pulleys with an almost fixed moment arm, while the two synovial layers and the fluid carry the bearing load. Without the constraint the tendon lifts off the joint and its effective moment arm grows with posture, so the same motor input delivers a different joint torque. The printed analogue is a split channel or tube on the palmar face of a phalanx, printed in a low-friction filament or with a printed liner, that the cord runs through.

Scale: organism 10 to 50 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- five-finger anthropomorphic hand body with three-phalanx fingers and tendon-spring transmission, 3D-printed resin, 335 g excluding motors, Zheng 2025

References:
- Anatomically-Inspired Robotic Finger with SMA Tendon Actuation for Enhanced Biomimetic Functionality (2024), doi:10.3390/biomimetics9030151
- Identification and validation of the dynamic model of a tendon-driven anthropomorphic finger (2024), doi:10.1109/iros58592.2024.10801538
- Data-Driven Twisted String Actuation for Lightweight and Compliant Anthropomorphic Dexterous Hands (2025), doi:10.3390/biomimetics10090621
- An Anthropomorphic Robotic Hand With a Soft-Rigid Hybrid Structure and Positive- Negative Pneumatic Actuation (2023), doi:10.1109/lra.2023.3280829

Notes. Overlap: brick `route` (tendon family) already covers routing a cord; this brick adds the closed channel as a bearing that fixes the moment arm, and the flexor/extensor pair. Zhang 2023 is the same principle on a bellows: a unidirectional-stretchable nylon fabric strain-limiting layer that guides the working stroke and blocks the bulge (abstract only). No source in this seed states an FDM print of a tendon sheath, so fdm_evidence is empty. bio_scale_mm is a scaled estimate; Liu 2024 reports no absolute sheath dimensions in the readable part, upper bound near a human proximal phalanx (46-51 mm printed proxy, Yin 2025).
