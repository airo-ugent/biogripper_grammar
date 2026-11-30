---
id: blk_pre_stretched_bistable_finger_with
name: Pre-stretched bistable finger with constriction ring
organism: None reported (silicone three-finger soft gripper; morphological computation,
  no biological model)
structure: A soft three-finger gripper moulded in one silicone elastomer, whose inside
  face is bonded to a second thin silicone sheet that was stretched in all directions
  and clamped flat before bonding. A separate thin silicone layer cut into a strip,
  rolled and bonded into a ring is wrapped around the fingers, and a small sealed
  pneumatic chamber exists only to fine-tune the relative depth of the two equilibrium
  states.
function: Strain energy is loaded in at manufacture and dumped into the closing motion,
  so contact with an unknown object snaps the fingers shut in about 21 ms and the
  grasp is then held with zero power; the same is true in the open state. The ring
  sits outside the gripping surface, so the object only ever meets soft elastomer.
mechanism: 'Two superposed systems: pre-stretched fingers that want to curl toward
  the closed state, and a ring with its own two low-energy mirror states that resists
  that curl, which yields two potential-energy minima separated by a snap-through
  barrier. Moving the ring toward the base lowers the open-state energy and the snap-through
  energy but also the grip force; moving it toward the tips raises all three and closes
  fastest; halving ring thickness changes things only slightly, so ring width and
  thickness are the fine-trim knobs, and adding rings raises grip force arbitrarily.
  Raising finger curvature increases the open-state energy while lowering the barrier,
  and trimming ring width until gravity alone closes the gripper inverts the stability
  so base orientation becomes the actuator.'
bio_scale_mm:
- 80.0
- 130.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- mould for the base three-finger gripper, 3D printed (process and material not stated),
  Thuruthel 2019
actuation:
- passive
- pneumatic
parameters:
- name: finger curvature (FEA cases)
  min: 0.2
  max: 0.25
  unit: dimensionless
  note: increase raises open-state energy and grip force while reducing the snap-through
    energy; in the moulded version this is made by the pre-strain amount.
- name: ring position along finger
  min: null
  max: null
  unit: fraction of finger length from base
  note: 'qualitative only: toward the base lowers snap-through energy and grip force,
    toward the tip raises both and shortens closing time. No tabulated values in the
    text I read.'
- name: ring thickness
  min: null
  max: null
  unit: mm
  note: halving it reduced the open-state energy only slightly, which is why thickness
    and width are the precision trim.
- name: ring width
  min: null
  max: null
  unit: mm
  note: clipping width down is the demonstrated way to reach gravity-triggered closing.
- name: number of stacked rings
  min: 1
  max: null
  unit: rings
  note: one per finger is the baseline; the source adds rings in the same way to raise
    gripping force without stating a maximum.
- name: biaxial pre-stretch of the bonded layer
  min: null
  max: null
  unit: percent strain
  note: stretch all directions, clamp, bond, release; the release bends the gripper
    uniformly to its new equilibrium. Stretch level not stated.
- name: contact-to-close time
  min: 0.021
  max: 0.04
  unit: s
  note: 0.021 s for the nominal gripper at 960 fps, 0.03-0.04 s for the trimmed low-barrier
    version, whose lower equivalent stiffness closes more slowly.
- name: elastomer stiffness family
  min: null
  max: null
  unit: Shore A
  note: Dragon Skin 30 fingers, Ecoflex 30 pre-stretched layer and ring, Sil-Poxy
    adhesive; higher modulus buys higher force at the same bend angle.
references:
- doi: 10.1109/ro-man47096.2020.9223487
  arxiv: '1902.04896'
  title: A bistable soft gripper with mechanically embedded sensing and actuation
    for fast closed-loop grasping
  year: 2019
  resolved: true
- doi: null
  arxiv: '2111.04046'
  title: 'GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional
    Snap-Through Structure'
  year: 2021
  resolved: true
- doi: null
  arxiv: '2301.09179'
  title: Design of Bistable Soft Deployable Structures via a Kirigami-inspired Planar
    Fabrication Approach
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
- capture
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same trigger-by-impact family as blk_impact_latched_bistable_arch_gripper,
  and the pre-stretch-release shell route of blk_kirigami_stretch_relief_skin_wrap
  / blk_multi_stable_kirigami_trigger_segment. Kept as a separate card because the
  two-knob energy tuning (opposing external ring against a pre-stretched skin) plus
  the reversible-stability trick is not in any existing brick. The 2021 granary gripper
  is cited as a second demonstration of the same principle in a chamber palm: a 3D
  snap-through bistable body giving purely mechanical sensing and actuation plus enveloping,
  pinching and caging grasps; it is fabricated by integrated mould technology, which
  the abstract does not describe as a print, so I record no print evidence for it.
  The 2023 kirigami paper is cited as the planar route to the same bistable shell
  (pre-stretch plus kirigami buckling, demonstrated as a delicate-object bistable
  soft gripper and a flytrap-style capture robot), which is the same strain-mismatch
  physics as this card''s bonded pre-stretched layer; it states no filament process.
  Scales: bio_scale_mm 80-130 mm is a bookkeeper''s three-finger gripper size, not
  a reported number - the portion of the full text I could read gives no gripper dimensions
  (only the FEA geometry figure); print_scale_mm 60-120 mm is one printed finger plus
  its ring for a cobot fingertip. Confidence capped at 0.6 because every compliant
  element here is moulded silicone; only the mould was printed.'
provenance:
  query: bistable gripper
  seed: t004
  source: arxiv
  worker: t004
  batch: 2
---

# Pre-stretched bistable finger with constriction ring

Organism: None reported (silicone three-finger soft gripper; morphological computation, no biological model).

Structure. A soft three-finger gripper moulded in one silicone elastomer, whose inside face is bonded to a second thin silicone sheet that was stretched in all directions and clamped flat before bonding. A separate thin silicone layer cut into a strip, rolled and bonded into a ring is wrapped around the fingers, and a small sealed pneumatic chamber exists only to fine-tune the relative depth of the two equilibrium states.

Function. Strain energy is loaded in at manufacture and dumped into the closing motion, so contact with an unknown object snaps the fingers shut in about 21 ms and the grasp is then held with zero power; the same is true in the open state. The ring sits outside the gripping surface, so the object only ever meets soft elastomer.

Mechanism. Two superposed systems: pre-stretched fingers that want to curl toward the closed state, and a ring with its own two low-energy mirror states that resists that curl, which yields two potential-energy minima separated by a snap-through barrier. Moving the ring toward the base lowers the open-state energy and the snap-through energy but also the grip force; moving it toward the tips raises all three and closes fastest; halving ring thickness changes things only slightly, so ring width and thickness are the fine-trim knobs, and adding rings raises grip force arbitrarily. Raising finger curvature increases the open-state energy while lowering the barrier, and trimming ring width until gravity alone closes the gripper inverts the stability so base orientation becomes the actuator.

Scale: organism 80 to 130 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- mould for the base three-finger gripper, 3D printed (process and material not stated), Thuruthel 2019

References:
- A bistable soft gripper with mechanically embedded sensing and actuation for fast closed-loop grasping (2019), doi:10.1109/ro-man47096.2020.9223487
- GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional Snap-Through Structure (2021), arXiv:2111.04046
- Design of Bistable Soft Deployable Structures via a Kirigami-inspired Planar Fabrication Approach (2023), arXiv:2301.09179

Notes. Overlap: same trigger-by-impact family as blk_impact_latched_bistable_arch_gripper, and the pre-stretch-release shell route of blk_kirigami_stretch_relief_skin_wrap / blk_multi_stable_kirigami_trigger_segment. Kept as a separate card because the two-knob energy tuning (opposing external ring against a pre-stretched skin) plus the reversible-stability trick is not in any existing brick. The 2021 granary gripper is cited as a second demonstration of the same principle in a chamber palm: a 3D snap-through bistable body giving purely mechanical sensing and actuation plus enveloping, pinching and caging grasps; it is fabricated by integrated mould technology, which the abstract does not describe as a print, so I record no print evidence for it. The 2023 kirigami paper is cited as the planar route to the same bistable shell (pre-stretch plus kirigami buckling, demonstrated as a delicate-object bistable soft gripper and a flytrap-style capture robot), which is the same strain-mismatch physics as this card's bonded pre-stretched layer; it states no filament process. Scales: bio_scale_mm 80-130 mm is a bookkeeper's three-finger gripper size, not a reported number - the portion of the full text I could read gives no gripper dimensions (only the FEA geometry figure); print_scale_mm 60-120 mm is one printed finger plus its ring for a cobot fingertip. Confidence capped at 0.6 because every compliant element here is moulded silicone; only the mould was printed.
