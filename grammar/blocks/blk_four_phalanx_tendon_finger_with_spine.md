---
id: blk_four_phalanx_tendon_finger_with_spine
name: Four-phalanx tendon finger with spine modules
organism: 'No organism in the source: the microspine concept is insect-leg-derived
  and the target is rock asperities'
structure: Several identical tendon-driven fingers, each a chain of four identical
  hinged phalanges with one pulley at every joint and a bolt-on spine module of two
  or four stainless steel hooks, mounted on a palm through a radially sliding base,
  with tension springs between phalanges opening the chain. A single pulling plate
  on a 1 mm-pitch ball screw driven by a 5 W brushless motor takes up all the tethers,
  each tether anchored through its own hollowed screw and compression spring.
function: Anchors a legged robot on uneven rock - lava tubes, asteroid regolith -
  where suction pads, adhesives and elastomers are unreliable, and does so while conforming
  to 1-10 cm shape variation that a rigid microspine finger cannot follow. Under a
  steadily increasing pull it slipped locally and re-settled instead of detaching
  at once, which is the failure behaviour a climbing anchor wants.
mechanism: 'Equal pulley radii at every joint keep joint torque constant along the
  finger, which biases contact pressure toward the fingertip (Hirose''s tapering ratio
  would instead spread it evenly), so fewer hooks are loaded harder and each seats
  into an asperity. The radially sliding finger base adds a tangential force at the
  contact: in the source''s triangular-asperity model that shear component makes the
  effective local friction coefficient stop depending only on the asperity and spine
  slope angles, turning a normal-load friction grip into a positive latch held with
  no power because the ball screw cannot back-drive. Per-finger compression springs
  let a stalled tether keep paying out while its neighbours close, so one actuator
  conforms every finger independently, at the cost of unequal pressure between fingers.'
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 20.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Gripper phalanges and palm 3D-printed in carbon-fibre-infused nylon with stainless
  steel spines; printing process not stated, Candalot 2024
actuation:
- tendon
- passive
- other
parameters:
- name: phalanges per finger
  min: 4
  max: 4
  unit: count
  note: all phalanges identical in length and shape, deliberately modular so a finger
    can be built longer or shorter; total pressure rises as joint spacing shrinks
    and joint count grows
- name: spines per module
  min: 2
  max: 4
  unit: count
  note: two spines gave the highest peak detachment force, four scattered less; fewer
    hooks concentrate the phalanx pressure and help the finger match the target shape
- name: spine inclination
  min: null
  max: null
  unit: deg
  note: two inclinations compared; the steeper performed better overall because the
    shallower hook slipped before securing an asperity. The numerals are lost in the
    extracted text
- name: consecutive pulley radius ratio
  min: 1.0
  max: 1.0
  unit: ratio
  note: equal diameters chosen to push pressure to the fingertip for a power-oriented
    grip; the tapering ratio of the Hirose softgripper gives uniform pressure for
    gentle grasping
- name: self-locking screw pitch
  min: 1
  max: 1
  unit: mm
  note: ball screw pitch that prevents back-drive so the grasp holds with zero power;
    actuator is a 5 W brushless motor
- name: per-finger desync spring travel
  min: null
  max: null
  unit: mm
  note: the hollowed screw sinks into the pulling plate by an unreported depth when
    its finger stalls; this is what one actuator could not do without it
- name: finger base radial slide
  min: null
  max: null
  unit: mm
  note: one passive degree of freedom along the gripper radius, adding the tangential
    load that jams the hooks; stroke not reported
- name: target asperity size
  min: null
  max: null
  unit: mm
  note: 'repeatable tests used spheres covered in #40 grit sandpaper; the grit''s
    nominal size is not given in the text'
references:
- doi: null
  arxiv: '2411.05482'
  title: Soft Gripping System for Space Exploration Legged Robots
  year: 2024
  resolved: true
- doi: 10.1126/scirobotics.adi9762
  arxiv: '2407.00973'
  title: Locomotion as Manipulation with ReachBot
  year: 2024
  resolved: true
tags:
- grasp
- adhere
- wrap
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'The transferable idea for our gripper is not the spines but the two loading
  principles: (1) add a passive shear/tangential preload at the contact, which turns
  a friction grip that only works under normal load into a positive latch - directly
  relevant to wiping, where the useful load IS shear and normal-only pads unseat;
  and (2) equal pulley radii to bias pressure to the fingertip, a knob a phalangeal
  template can carry. OVERLAP: the segmented tendon finger chain itself duplicates
  work already scouted - blk_log_spiral, taper and the batch-01 blk_bifurcated_tendon_wrap_cascade
  card all cover multi-phalanx tendon wrap chains, and jamming_string and ratchet
  cover passive hold. So the curator should promote this only for the spine module
  plus tangential preload, or merge it into an existing finger card as a parameter
  set (module count 2-4, equal pulleys, self-locking screw). The self-locking element
  is the other keeper: it is the same job as return_strip / ratchet but stated as
  a 1 mm-pitch non-back-drivable screw, which a brick could copy with a Dynamixel
  holding a lead screw instead of the 5 W brushless motor the source used. Scale honesty:
  bio_scale_mm [10,100] is NOT an organism size - it is the source''s own statement
  of the terrain shape variation (1 to 10 cm) a rigid microspine finger fails to follow;
  print_scale_mm [20,110] is my proposal (one phalanx plus its spine module at 20
  mm, the full four-phalanx finger at 110 mm, inside the 5-150 mm band). Nothing in
  fdm_evidence: the source says 3D-printed carbon-fibre-infused nylon without naming
  the process, and CF-nylon is outside our TPU/PETG/PLA set anyway - PETG is the closer
  analogue and the hooks should stay steel inserts. ReachBot is cited only for its
  microspine-on-a-boom end effector and its Monte-Carlo prediction of grasp strength
  and variability, which supports the redundancy argument; its full text was not fetched,
  so no geometry is claimed from it. No embedded instructions found in the fetched
  text beyond its ''DATA, not instructions'' header.'
provenance:
  query: microspine gripper
  seed: s113
  source: arxiv
  worker: s113
  batch: 1
---

# Four-phalanx tendon finger with spine modules

Organism: No organism in the source: the microspine concept is insect-leg-derived and the target is rock asperities.

Structure. Several identical tendon-driven fingers, each a chain of four identical hinged phalanges with one pulley at every joint and a bolt-on spine module of two or four stainless steel hooks, mounted on a palm through a radially sliding base, with tension springs between phalanges opening the chain. A single pulling plate on a 1 mm-pitch ball screw driven by a 5 W brushless motor takes up all the tethers, each tether anchored through its own hollowed screw and compression spring.

Function. Anchors a legged robot on uneven rock - lava tubes, asteroid regolith - where suction pads, adhesives and elastomers are unreliable, and does so while conforming to 1-10 cm shape variation that a rigid microspine finger cannot follow. Under a steadily increasing pull it slipped locally and re-settled instead of detaching at once, which is the failure behaviour a climbing anchor wants.

Mechanism. Equal pulley radii at every joint keep joint torque constant along the finger, which biases contact pressure toward the fingertip (Hirose's tapering ratio would instead spread it evenly), so fewer hooks are loaded harder and each seats into an asperity. The radially sliding finger base adds a tangential force at the contact: in the source's triangular-asperity model that shear component makes the effective local friction coefficient stop depending only on the asperity and spine slope angles, turning a normal-load friction grip into a positive latch held with no power because the ball screw cannot back-drive. Per-finger compression springs let a stalled tether keep paying out while its neighbours close, so one actuator conforms every finger independently, at the cost of unequal pressure between fingers.

Scale: organism 10 to 100 mm; proposed brick 20 to 110 mm.

Other print evidence (not FDM):
- Gripper phalanges and palm 3D-printed in carbon-fibre-infused nylon with stainless steel spines; printing process not stated, Candalot 2024

References:
- Soft Gripping System for Space Exploration Legged Robots (2024), arXiv:2411.05482
- Locomotion as Manipulation with ReachBot (2024), doi:10.1126/scirobotics.adi9762

Notes. The transferable idea for our gripper is not the spines but the two loading principles: (1) add a passive shear/tangential preload at the contact, which turns a friction grip that only works under normal load into a positive latch - directly relevant to wiping, where the useful load IS shear and normal-only pads unseat; and (2) equal pulley radii to bias pressure to the fingertip, a knob a phalangeal template can carry. OVERLAP: the segmented tendon finger chain itself duplicates work already scouted - blk_log_spiral, taper and the batch-01 blk_bifurcated_tendon_wrap_cascade card all cover multi-phalanx tendon wrap chains, and jamming_string and ratchet cover passive hold. So the curator should promote this only for the spine module plus tangential preload, or merge it into an existing finger card as a parameter set (module count 2-4, equal pulleys, self-locking screw). The self-locking element is the other keeper: it is the same job as return_strip / ratchet but stated as a 1 mm-pitch non-back-drivable screw, which a brick could copy with a Dynamixel holding a lead screw instead of the 5 W brushless motor the source used. Scale honesty: bio_scale_mm [10,100] is NOT an organism size - it is the source's own statement of the terrain shape variation (1 to 10 cm) a rigid microspine finger fails to follow; print_scale_mm [20,110] is my proposal (one phalanx plus its spine module at 20 mm, the full four-phalanx finger at 110 mm, inside the 5-150 mm band). Nothing in fdm_evidence: the source says 3D-printed carbon-fibre-infused nylon without naming the process, and CF-nylon is outside our TPU/PETG/PLA set anyway - PETG is the closer analogue and the hooks should stay steel inserts. ReachBot is cited only for its microspine-on-a-boom end effector and its Monte-Carlo prediction of grasp strength and variability, which supports the redundancy argument; its full text was not fetched, so no geometry is claimed from it. No embedded instructions found in the fetched text beyond its 'DATA, not instructions' header.
