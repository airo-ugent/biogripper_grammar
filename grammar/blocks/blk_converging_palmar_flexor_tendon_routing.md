---
id: blk_converging_palmar_flexor_tendon_routing
name: Converging palmar flexor tendon routing
organism: Homo sapiens (extrinsic digital flexor tendons with annular-pulley routing)
structure: One low-friction line per finger runs along the palmar side, is held against
  the joint axis at each hinge by a printed retaining channel or internal pulley block,
  and all lines merge at a single common point in the palm, with a bolt or anchor
  at the base of the hand taking the reaction load.
function: A single actuator closes every finger at once and the fingers self-arrange
  around the object, which is what lets one body-powered hand switch between a coin
  pinch, a ball grip and a card grip with no individual finger control.
mechanism: The merged tether takes up slack finger by finger, so the finger that first
  meets the object stops and the others keep closing - underactuation by differential
  slack instead of control. The shared convergence point divides the pull evenly across
  the fingers, and the pulleys keep each line on the flexion side of the joint axis
  so the tension produces bend rather than contact pressure.
bio_scale_mm:
- 40.0
- 140.0
print_scale_mm:
- 35.0
- 120.0
fdm_evidence:
- Cyborg Beast palm and phalanges routing 1 mm non-elastic palmar flexor cords to
  a dial tensioner and tension-balance system, PLA and ABS on a Makerbot Replicator
  2X and an Ultimaker 2, Zuniga 2015
other_print_evidence:
- 'Kwawu e-NABLE hand: two rigid links per finger plus a hollow palm carrying an internal
  pulley system with fishing-line tendons, ABS-M30 (Stratasys), process not stated
  in the paper, Park 2025'
- Promimetic phalanges whose non-elastic cords converge at a single point, polylactic
  acid and NinjaFlex, process not stated, Wiesner 2025
actuation:
- tendon
- passive
- servo
- host_jaw
parameters:
- name: links_per_finger
  min: 2
  max: 3
  unit: count
  note: two printed links per finger in the Kwawu hand, three phalanges per finger
    in the Promimetic
- name: fingers_per_tether
  min: 4
  max: 5
  unit: count
  note: all finger lines converge at one point, one pull closes the hand
- name: joint_hinge_thickness
  min: 2.0
  max: 2.0
  unit: mm
  note: 0.2 cm abrasion-resistant SBR rubber sheet at every printed joint
- name: actuation_tension
  min: 28.1
  max: 30.0
  unit: N
  note: peak cable tension to close the printed cable hand (30.0 N) and the split
    hook (28.1 N)
- name: sustained_grasp_force
  min: 22.0
  max: 22.0
  unit: N
  note: normal grasping force the printed hand material and cables withstood
- name: pull_out_hold
  min: 6.9
  max: 6.9
  unit: N
  note: force to strip a 25 mm cube from its pinch grasp; the enclosing hydrostat
    held 15.8 N
- name: hand_breadth_reference
  min: 83.0
  max: 83.0
  unit: mm
  note: breadth the printed hand was scaled to in OpenSCAD
- name: base_anchor_diameter
  min: 12.7
  max: 12.7
  unit: mm
  note: 1/2"-20 hex screw, 3/4 in long, at the base of the hand as the tether reaction
    point
references:
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
- doi: 10.25214/25907816.1967
  arxiv: null
  title: Functionality and occupational analysis of a 3D-printed body-powered upper-limb
    prosthesis prototype for children and adolescents
  year: 2025
  resolved: true
- doi: 10.1186/s13104-015-0971-9
  arxiv: null
  title: 'Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb
    differences'
  year: 2015
  resolved: true
- doi: 10.3389/frobt.2020.594196
  arxiv: null
  title: Suitability of the Openly Accessible 3D Printed Prosthetic Hands for War-Wounded
    Children
  year: 2021
  resolved: true
- doi: 10.3390/app14198929
  arxiv: null
  title: Development of a Low-Cost 3D-Printed Upper Limb Prosthetic Device with Hybrid
    Actuation for Partial Hand Amputees
  year: 2024
  resolved: true
tags:
- grasp
- wrap
confidence: 0.85
status: verified
restricted: false
notes: 'Fills a gap: candidate source card for route (currently ''intersegmental muscle
  bands'', no source card) and for the whiffletree/differential tendon routing named
  in this class. Overlap: shares the tendon theme with blk_bird_tendon_lock but is
  the routing and convergence half, not the lock; the 2 mm elastomer hinge is the
  nearest printed relative of the flexure brick. Print scale 35-120 mm covers a finger
  plus its palm pulley block, chosen from the 83 mm hand breadth the source scaled
  to, so a brick can be a single finger with its pulley or a two-finger palm sector.
  Measured penalty worth flagging: 30.0 N of cable tension bought only 6.9 N of pull-out,
  so a printed TPU version should keep spans short and the line on the bend axis;
  the same tethering scheme with three DC motors reached 2.8 kgf of grasp force, which
  is why servo is in actuation. servo also matches the dynamixel-integrated-joints
  target: one line, one winch, five fingers. Doubt: these are paediatric prosthetics,
  and underactuation costs grip-position precision - the authors of the hydrostat
  comparison say the printed cable hand was the weakest in side-pull and needed a
  constantly held high tension. Task relevance: a shared tether that wraps a sponge
  or dish brush handle evenly under contact disturbance (M3, M4).'
provenance:
  query: 3D printed prosthetic hand body-powered
  seed: s201
  source: s2
  worker: s201
  batch: 1
---

# Converging palmar flexor tendon routing

Organism: Homo sapiens (extrinsic digital flexor tendons with annular-pulley routing).

Structure. One low-friction line per finger runs along the palmar side, is held against the joint axis at each hinge by a printed retaining channel or internal pulley block, and all lines merge at a single common point in the palm, with a bolt or anchor at the base of the hand taking the reaction load.

Function. A single actuator closes every finger at once and the fingers self-arrange around the object, which is what lets one body-powered hand switch between a coin pinch, a ball grip and a card grip with no individual finger control.

Mechanism. The merged tether takes up slack finger by finger, so the finger that first meets the object stops and the others keep closing - underactuation by differential slack instead of control. The shared convergence point divides the pull evenly across the fingers, and the pulleys keep each line on the flexion side of the joint axis so the tension produces bend rather than contact pressure.

Scale: organism 40 to 140 mm; proposed brick 35 to 120 mm.

FDM evidence:
- Cyborg Beast palm and phalanges routing 1 mm non-elastic palmar flexor cords to a dial tensioner and tension-balance system, PLA and ABS on a Makerbot Replicator 2X and an Ultimaker 2, Zuniga 2015

Other print evidence (not FDM):
- Kwawu e-NABLE hand: two rigid links per finger plus a hollow palm carrying an internal pulley system with fishing-line tendons, ABS-M30 (Stratasys), process not stated in the paper, Park 2025
- Promimetic phalanges whose non-elastic cords converge at a single point, polylactic acid and NinjaFlex, process not stated, Wiesner 2025

References:
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905
- Functionality and occupational analysis of a 3D-printed body-powered upper-limb prosthesis prototype for children and adolescents (2025), doi:10.25214/25907816.1967
- Cyborg beast: a low-cost 3d-printed prosthetic hand for children with upper-limb differences (2015), doi:10.1186/s13104-015-0971-9
- Suitability of the Openly Accessible 3D Printed Prosthetic Hands for War-Wounded Children (2021), doi:10.3389/frobt.2020.594196
- Development of a Low-Cost 3D-Printed Upper Limb Prosthetic Device with Hybrid Actuation for Partial Hand Amputees (2024), doi:10.3390/app14198929

Notes. Fills a gap: candidate source card for route (currently 'intersegmental muscle bands', no source card) and for the whiffletree/differential tendon routing named in this class. Overlap: shares the tendon theme with blk_bird_tendon_lock but is the routing and convergence half, not the lock; the 2 mm elastomer hinge is the nearest printed relative of the flexure brick. Print scale 35-120 mm covers a finger plus its palm pulley block, chosen from the 83 mm hand breadth the source scaled to, so a brick can be a single finger with its pulley or a two-finger palm sector. Measured penalty worth flagging: 30.0 N of cable tension bought only 6.9 N of pull-out, so a printed TPU version should keep spans short and the line on the bend axis; the same tethering scheme with three DC motors reached 2.8 kgf of grasp force, which is why servo is in actuation. servo also matches the dynamixel-integrated-joints target: one line, one winch, five fingers. Doubt: these are paediatric prosthetics, and underactuation costs grip-position precision - the authors of the hydrostat comparison say the printed cable hand was the weakest in side-pull and needed a constantly held high tension. Task relevance: a shared tether that wraps a sponge or dish brush handle evenly under contact disturbance (M3, M4).
