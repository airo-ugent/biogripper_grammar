---
id: blk_opposed_chamber_local_stiffening_ring
name: Opposed-chamber local stiffening ring
organism: None reported for the joint itself (vine-inspired growing robot, i.e. plant
  shoot tip eversion of Cucurbitaceae-type vines)
structure: A short reconfigurable pneumatic joint module set into a continuously growing
  soft body, with several symmetrically distributed air chambers around the tube wall,
  plus steering tendons running the length and a base station that keeps the tip everting
  in free space.
function: Hardens one chosen location along the body on demand so a growing robot
  holds a bend, sags less under load, retracts segments in sequence and carries a
  payload in free space, without stopping continuous growth.
mechanism: Pressurising the chamber ring raises that section's bending stiffness locally,
  so tendon tension is spent only on the still-compliant segments - a decoupling of
  global compliance from local rigidity; stiffness is discrete and pressure-tunable
  per module and the authors report stiffening and steering comparable to layer jamming,
  achieved at moderate pressures.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: chambers per module
  min: null
  max: null
  unit: count
  note: '''symmetrically distributed'', number not in the abstract'
- name: free-space payload held
  min: 202
  max: 202
  unit: g
  note: demonstrated transport, a bound on what a stiffened module must carry
- name: module length
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: stiffening pressure
  min: null
  max: null
  unit: kPa
  note: described only as 'moderate'; characterisation not in the retrieved text
- name: bending stiffness gain
  min: null
  max: null
  unit: '%'
  note: reported as comparable to layer jamming, no figure in the abstract
references:
- doi: null
  arxiv: '2604.15907'
  title: A Reconfigurable Pneumatic Joint Enabling Localized Selective Stiffening
    and Shape Locking in Vine-Inspired Robots
  year: 2026
  resolved: true
tags:
- lock
- stiffen
- reach
- conform
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'WEAKEST CARD - abstract only, no geometry, material or fabrication statement,
  so most parameters are deliberately null rather than guessed. OFF-CLASS BUT KEPT:
  it is pneumatic, whereas the batch class asks for tendon or servo locking; it earns
  its place as the seed''s only published alternative to jamming with an explicit
  comparison, and the ring idea transfers to our materials as a tendon-cinched printed
  collar (an inextensible PETG lattice band around a TPU core, tightened by the same
  tendon that already routes along the finger). OVERLAP: blk_rotational_layer_jamming_printed_finger,
  blk_armadillo_osteoderm_layer_jamming, blk_conform_then_lock_dual_layer_jamming,
  blk_layer_jammed_printed_lamina_finger for the stiffening, blk_tip_eversion_growth_of_vine_shoots
  for the growth, blk_regional_stiffening_patches_select for selecting which joint
  stiffens. WHAT IT ADDS: discrete pressure-tunable stiffness at a single location
  while the rest of the chain stays compliant, plus cascading retraction, which is
  a candidate for a wipe pad that stiffens only at the contact spot. bio_scale_mm
  and print_scale_mm are my estimates for a printed module; the source gives none.
  No instructions in the fetched abstract.'
provenance:
  query: stiffness locking joint
  seed: j010
  source: arxiv
  worker: j010
  batch: 3
---

# Opposed-chamber local stiffening ring

Organism: None reported for the joint itself (vine-inspired growing robot, i.e. plant shoot tip eversion of Cucurbitaceae-type vines).

Structure. A short reconfigurable pneumatic joint module set into a continuously growing soft body, with several symmetrically distributed air chambers around the tube wall, plus steering tendons running the length and a base station that keeps the tip everting in free space.

Function. Hardens one chosen location along the body on demand so a growing robot holds a bend, sags less under load, retracts segments in sequence and carries a payload in free space, without stopping continuous growth.

Mechanism. Pressurising the chamber ring raises that section's bending stiffness locally, so tendon tension is spent only on the still-compliant segments - a decoupling of global compliance from local rigidity; stiffness is discrete and pressure-tunable per module and the authors report stiffening and steering comparable to layer jamming, achieved at moderate pressures.

Scale: organism 20 to 40 mm; proposed brick 30 to 60 mm.

References:
- A Reconfigurable Pneumatic Joint Enabling Localized Selective Stiffening and Shape Locking in Vine-Inspired Robots (2026), arXiv:2604.15907

Notes. WEAKEST CARD - abstract only, no geometry, material or fabrication statement, so most parameters are deliberately null rather than guessed. OFF-CLASS BUT KEPT: it is pneumatic, whereas the batch class asks for tendon or servo locking; it earns its place as the seed's only published alternative to jamming with an explicit comparison, and the ring idea transfers to our materials as a tendon-cinched printed collar (an inextensible PETG lattice band around a TPU core, tightened by the same tendon that already routes along the finger). OVERLAP: blk_rotational_layer_jamming_printed_finger, blk_armadillo_osteoderm_layer_jamming, blk_conform_then_lock_dual_layer_jamming, blk_layer_jammed_printed_lamina_finger for the stiffening, blk_tip_eversion_growth_of_vine_shoots for the growth, blk_regional_stiffening_patches_select for selecting which joint stiffens. WHAT IT ADDS: discrete pressure-tunable stiffness at a single location while the rest of the chain stays compliant, plus cascading retraction, which is a candidate for a wipe pad that stiffens only at the contact spot. bio_scale_mm and print_scale_mm are my estimates for a printed module; the source gives none. No instructions in the fetched abstract.
