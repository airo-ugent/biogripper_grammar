---
id: blk_taut_slack_belt_wrap_grasp
name: Taut-slack belt wrap grasp
organism: None named by the source (a belt-attached hand modelled as a cloth-like
  flexible body); a constrictor coil or a hagfish body loop is my analogy, not the
  source's claim
structure: 'A belt anchored at its two endpoints between two fingertips and hung around
  or under the object, whose cross-section is constant along its length (cylinder
  or prism in 3D). It is treated as a cloth-like flexible body: high stiffness in
  stretch, low stiffness in bending, negligible mass.'
function: One flexible element surrounds objects of many different shapes and holds
  them by wrapping, which removes most of the hand movement needed for grasping and
  in-hand manipulation. The object can still be translated by rolling with slip, spun
  continuously by vibrating the fingertips, and fixed by pinching it against the belt.
mechanism: Each belt segment is either taut or slack, and that switch is written as
  a complementarity condition on tension plus the geometric constraint that the wrapped
  arc follows the object outline; the taut runs convert anchor displacement into normal
  pressure around the contact arc, and Coulomb friction (static and dynamic taken
  equal) sets whether the object rolls or slips at each contact point. Contact states
  are updated step by step and the whole system solved as a mixed nonlinear complementarity
  problem, so a handful of anchor coordinates reproduces rolling, slipping, tumbling
  and collisions without meshing the belt. If the belt sags back toward an anchor-side
  edge the contact set collapses and the object is about to jump out, which gives
  a usable 'still held' indicator.
bio_scale_mm:
- 35.0
- 105.0
print_scale_mm:
- 80.0
- 160.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
- other
parameters:
- name: belt anchors
  min: 2
  max: 2
  unit: count
  note: both endpoints anchored at the fingertips; the model's macroscopic form needs
    only these
- name: contact points per side
  min: null
  max: null
  unit: count
  note: discretisation of the contact arc, n_obj in the model; sets how many force
    unknowns the constraint net carries
- name: belt-object friction
  min: null
  max: null
  unit: coefficient
  note: modelled with static equal to dynamic; no value reported in the fetched text
- name: belt length in excess of wrap
  min: null
  max: null
  unit: mm
  note: the slack budget; governs whether a segment is taut or slack and hence whether
    the object is held or free to roll
- name: anchor displacement amplitude
  min: null
  max: null
  unit: mm
  note: drives the tautness switch; the vibrational input that spins the object is
    reported only qualitatively
- name: object cross-section type
  min: 1
  max: 2
  unit: category count
  note: isogonal shapes (cylinder, sphere) keep the belt shape nearly constant and
    hide the wrapping behaviour; non-circular sections make the shape change strongly,
    which is the case a brick must handle
references:
- doi: 10.1177/02783649251397550
  arxiv: null
  title: Macroscopic constraint-based modeling and dynamic simulation for manipulation
    with a belt-attached hand
  year: 2025
  resolved: true
- doi: 10.1109/icra57147.2024.10609867
  arxiv: null
  title: In-Hand Rolling Manipulation Based on Ball-on-Cloth System
  year: 2024
  resolved: true
tags:
- wrap
- conform
- lock
- grasp
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'FULL TEXT READ, but the file is truncated at 20 k characters and stops before
  the experiment section, so no belt dimension, material, force or vibration amplitude
  is available: five of six parameters are null and bio_scale_mm is a BORROWED number
  (35-105 mm is the fingertip anchor span of the same group''s 2024 cloth hand, not
  a belt measurement). print_scale_mm 80-160 mm is my estimate for a strap long enough
  to wrap a 40 mm class object with slack, and it can reuse the existing printed TPU
  flat-belt strap geometry (blk_printed_tpu_flat_belt_finger_tendon, blk_flat_printed_tpu_strap_tendon
  in the route family). OVERLAP: closest existing cards are blk_constrictor_loop_against_high_friction_pad
  and blk_elastomer_belt_net_capture_basket (both wrap-with-friction) and the granular/jamming
  cards (both switch stiffness by tension); this card''s distinct content is the taut-versus-slack
  complementarity as the holding mechanism, the vibration-driven continuous rotation,
  and fixing the object by pinching it against the belt - the last is exactly how
  a wipe sheet should be held while the jaw also clamps. The intro mentions hands
  that deform ''thinly printed resin fingers'' under tendon or belt tension (Dragusanu
  et al. 2022; Cai and Yuan 2023) - I did NOT read those papers and the process is
  not stated, so it is left out of the evidence lists and flagged here for a curator
  who wants to fetch them. No embedded instructions found beyond the launcher header
  and the SAGE reprint/permission banner.'
provenance:
  query: fingertip design cloth manipulation rolling
  seed: m011
  source: s2
  worker: m011
  batch: 3
---

# Taut-slack belt wrap grasp

Organism: None named by the source (a belt-attached hand modelled as a cloth-like flexible body); a constrictor coil or a hagfish body loop is my analogy, not the source's claim.

Structure. A belt anchored at its two endpoints between two fingertips and hung around or under the object, whose cross-section is constant along its length (cylinder or prism in 3D). It is treated as a cloth-like flexible body: high stiffness in stretch, low stiffness in bending, negligible mass.

Function. One flexible element surrounds objects of many different shapes and holds them by wrapping, which removes most of the hand movement needed for grasping and in-hand manipulation. The object can still be translated by rolling with slip, spun continuously by vibrating the fingertips, and fixed by pinching it against the belt.

Mechanism. Each belt segment is either taut or slack, and that switch is written as a complementarity condition on tension plus the geometric constraint that the wrapped arc follows the object outline; the taut runs convert anchor displacement into normal pressure around the contact arc, and Coulomb friction (static and dynamic taken equal) sets whether the object rolls or slips at each contact point. Contact states are updated step by step and the whole system solved as a mixed nonlinear complementarity problem, so a handful of anchor coordinates reproduces rolling, slipping, tumbling and collisions without meshing the belt. If the belt sags back toward an anchor-side edge the contact set collapses and the object is about to jump out, which gives a usable 'still held' indicator.

Scale: organism 35 to 105 mm; proposed brick 80 to 160 mm.

References:
- Macroscopic constraint-based modeling and dynamic simulation for manipulation with a belt-attached hand (2025), doi:10.1177/02783649251397550
- In-Hand Rolling Manipulation Based on Ball-on-Cloth System (2024), doi:10.1109/icra57147.2024.10609867

Notes. FULL TEXT READ, but the file is truncated at 20 k characters and stops before the experiment section, so no belt dimension, material, force or vibration amplitude is available: five of six parameters are null and bio_scale_mm is a BORROWED number (35-105 mm is the fingertip anchor span of the same group's 2024 cloth hand, not a belt measurement). print_scale_mm 80-160 mm is my estimate for a strap long enough to wrap a 40 mm class object with slack, and it can reuse the existing printed TPU flat-belt strap geometry (blk_printed_tpu_flat_belt_finger_tendon, blk_flat_printed_tpu_strap_tendon in the route family). OVERLAP: closest existing cards are blk_constrictor_loop_against_high_friction_pad and blk_elastomer_belt_net_capture_basket (both wrap-with-friction) and the granular/jamming cards (both switch stiffness by tension); this card's distinct content is the taut-versus-slack complementarity as the holding mechanism, the vibration-driven continuous rotation, and fixing the object by pinching it against the belt - the last is exactly how a wipe sheet should be held while the jaw also clamps. The intro mentions hands that deform 'thinly printed resin fingers' under tendon or belt tension (Dragusanu et al. 2022; Cai and Yuan 2023) - I did NOT read those papers and the process is not stated, so it is left out of the evidence lists and flagged here for a curator who wants to fetch them. No embedded instructions found beyond the launcher header and the SAGE reprint/permission banner.
