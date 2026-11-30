---
id: blk_bidirectional_antagonistic_tendon
name: Bidirectional antagonistic tendon routing
organism: Homo sapiens (palmar flexor and dorsal extensor tendons of the finger)
structure: Each joint is served by two tendons wound on its rotation axis in opposite
  directions, running side by side in two parallel grooves of a miniature bearing
  pulley at the hinge. The hinge is symmetric about the neutral pose and the finger
  is mirror-symmetric palmar to dorsal.
function: It lets a human-scale finger close around an object from either face of
  the palm, roughly doubling the graspable workspace without reorienting the wrist.
  Both flexion and extension are actively driven, so no spring return fixes the neutral
  pose.
mechanism: Because one spool takes up both tendons, the flexor and extensor roles
  swap depending on which side of neutral the joint sits, and tendon excursions stay
  equal and opposite, which is what prevents slack or over-tension. Axis-neutral routing
  (MCP flexor tendons crossing the abduction axis, PIP tendons crossing both MCP axes)
  decouples the joints, while straight runs, filleted bends and rolling bearings stop
  friction from climbing with tension. A fixed 4 mm/6 mm pulley pair couples PIP to
  DIP at 3:2 for human-like curling.
bio_scale_mm:
- 21.0
- 92.0
print_scale_mm:
- 25.0
- 120.0
fdm_evidence:
- Finger and hand structure with symmetric hinge and double-grooved pulley housing,
  PLA Tough+ on a Bambu Lab H2S, Lee 2026
- Flexible finger joints in NinjaFlex TPU85A with rigid PLA fingers and hand, tendon-driven
  soft hand, Naz 2025
other_print_evidence:
- Soft grip pads on every phalanx, flexible 80A resin on a Formlabs Form 4, Lee 2026
actuation:
- tendon
- servo
parameters:
- name: FE tendon routing radius
  min: 4.25
  max: 5.7
  unit: mm
  note: 'source: 4.25 MCP, 4.5 PIP, 4.8 CMC, 5.7 thumb MCP'
- name: AbAd tendon routing radius
  min: 9.0
  max: 10.0
  unit: mm
  note: 'source: 10 mm MCP, 9 mm CMC'
- name: motor spool radius
  min: 3.0
  max: 3.0
  unit: mm
  note: source; helically grooved to hold a constant winding radius
- name: PIP-DIP coupling pulley radii
  min: 4.0
  max: 6.0
  unit: mm
  note: source, giving the 3:2 human-like coupling
- name: tendon diameter
  min: 0.6
  max: 0.6
  unit: mm
  note: 'source: 8-strand braided Dyneema No. 10'
- name: tendon tensile strength
  min: 42
  max: 42
  unit: kgf
  note: source rating for the same braided line
- name: bidirectional joint range
  min: -135
  max: 135
  unit: deg
  note: 'source: +/-90 MCP/PIP/IP FE, +/-60 DIP FE, +/-35 AbAd, +/-135 CMC FE'
- name: phalanx lengths
  min: 21
  max: 44
  unit: mm
  note: 'source: 44 proximal, 27 middle, 21 distal, from an adult male middle finger'
references:
- doi: null
  arxiv: '2609.36241'
  title: Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic
    Hand with Bidirectional Operation
  year: 2026
  resolved: true
- doi: 10.1109/iccma67641.2025.11369672
  arxiv: null
  title: Tendon Driven Assistive Hand for Mirror Based Robotic Therapy
  year: 2025
  resolved: true
- doi: 10.1109/lra.2025.3597487
  arxiv: null
  title: 'The Folding Hand: Anthropomorphic Robotic Hands With a Compact Reconfigurable
    Humanoid Palm Design'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'Class caveat: this is a routing and spool brick, not a passive lock. Holding
  a pose here needs closed-loop co-tension, so tags carry stiffen rather than lock;
  the true lock-and-hold yield of s019 is the leadscrew and clutch cards. It fills
  two registry gaps named in the brief - `route` and `spool` both have no source card
  - and it removes the need for `return_strip` at the joints it drives. bio_scale_mm
  spans one phalanx (21 mm) to a whole digit (44+27+21 = 92 mm); print_scale_mm is
  25-120 mm because the source printed exactly this finger at human scale. High confidence:
  same geometry, same process. Naz 2025 is cited for its printed-joint evidence only;
  its abstract names ''3D printing'' and two filament materials (NinjaFlex TPU85A,
  PLA) without naming the process, so I list it under fdm_evidence on the material
  evidence and disclose that here. Lu 2025 is abstract-only, cited as a second tendon-routing
  finger with passive rotating MCP bases. The Lee prototype runs on Robotis XL330-M288-T
  (Dynamixel) servos with 0.6 mm Dyneema tendons, 29 N fingertip force and 3.0 percent
  transmission error, so this card is also evidence for the dynamixel-integrated-joints
  class.'
provenance:
  query: tendon locking mechanism robotic hand passive hold
  seed: s019
  source: s2
  worker: s019
  batch: 1
---

# Bidirectional antagonistic tendon routing

Organism: Homo sapiens (palmar flexor and dorsal extensor tendons of the finger).

Structure. Each joint is served by two tendons wound on its rotation axis in opposite directions, running side by side in two parallel grooves of a miniature bearing pulley at the hinge. The hinge is symmetric about the neutral pose and the finger is mirror-symmetric palmar to dorsal.

Function. It lets a human-scale finger close around an object from either face of the palm, roughly doubling the graspable workspace without reorienting the wrist. Both flexion and extension are actively driven, so no spring return fixes the neutral pose.

Mechanism. Because one spool takes up both tendons, the flexor and extensor roles swap depending on which side of neutral the joint sits, and tendon excursions stay equal and opposite, which is what prevents slack or over-tension. Axis-neutral routing (MCP flexor tendons crossing the abduction axis, PIP tendons crossing both MCP axes) decouples the joints, while straight runs, filleted bends and rolling bearings stop friction from climbing with tension. A fixed 4 mm/6 mm pulley pair couples PIP to DIP at 3:2 for human-like curling.

Scale: organism 21 to 92 mm; proposed brick 25 to 120 mm.

FDM evidence:
- Finger and hand structure with symmetric hinge and double-grooved pulley housing, PLA Tough+ on a Bambu Lab H2S, Lee 2026
- Flexible finger joints in NinjaFlex TPU85A with rigid PLA fingers and hand, tendon-driven soft hand, Naz 2025

Other print evidence (not FDM):
- Soft grip pads on every phalanx, flexible 80A resin on a Formlabs Form 4, Lee 2026

References:
- Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic Hand with Bidirectional Operation (2026), arXiv:2609.36241
- Tendon Driven Assistive Hand for Mirror Based Robotic Therapy (2025), doi:10.1109/iccma67641.2025.11369672
- The Folding Hand: Anthropomorphic Robotic Hands With a Compact Reconfigurable Humanoid Palm Design (2025), doi:10.1109/lra.2025.3597487

Notes. Class caveat: this is a routing and spool brick, not a passive lock. Holding a pose here needs closed-loop co-tension, so tags carry stiffen rather than lock; the true lock-and-hold yield of s019 is the leadscrew and clutch cards. It fills two registry gaps named in the brief - `route` and `spool` both have no source card - and it removes the need for `return_strip` at the joints it drives. bio_scale_mm spans one phalanx (21 mm) to a whole digit (44+27+21 = 92 mm); print_scale_mm is 25-120 mm because the source printed exactly this finger at human scale. High confidence: same geometry, same process. Naz 2025 is cited for its printed-joint evidence only; its abstract names '3D printing' and two filament materials (NinjaFlex TPU85A, PLA) without naming the process, so I list it under fdm_evidence on the material evidence and disclose that here. Lu 2025 is abstract-only, cited as a second tendon-routing finger with passive rotating MCP bases. The Lee prototype runs on Robotis XL330-M288-T (Dynamixel) servos with 0.6 mm Dyneema tendons, 29 N fingertip force and 3.0 percent transmission error, so this card is also evidence for the dynamixel-integrated-joints class.
