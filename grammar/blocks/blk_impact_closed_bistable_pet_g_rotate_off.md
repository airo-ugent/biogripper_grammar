---
id: blk_impact_closed_bistable_pet_g_rotate_off
name: Impact-closed bistable PET-G rotate-off gripper
organism: None reported in source (engineered passive aerial-perching gripper; the
  avian perching analogue is our library's own gloss, not the paper's)
structure: A two-jaw end effector whose jaws are held apart by a bistable spring element
  and whose closing stroke is a short guided snap-through travel. Body and jaws are
  a single printed PET-G assembly weighing 290 g, sized to enclose objects up to 150
  mm across, with an opening linkage keyed to the host vehicle's yaw.
function: Closes by itself on impact with a perch and holds it with no actuation or
  sensing, then opens only when the host robot rotates about its vertical axis, giving
  repeated passive grab-and-release.
mechanism: Impact supplies the energy that drives the spring over its snap-through
  threshold, so the jaws jump to the closed stable state within 45 ms and stay there
  on the far side of the energy barrier without power. The open state is likewise
  a stored-shape minimum, so nothing is loaded continuously. Host yaw is mechanically
  coupled into the jaws to push the mechanism back through snap-through in the other
  direction, which is the release.
bio_scale_mm:
- 150.0
- 150.0
print_scale_mm:
- 70.0
- 150.0
fdm_evidence:
- Whole SPARO passive gripper (290 g, 15 cm grasp envelope) printed from PET-G, Domislović
  2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: max enclosed object diameter
  min: null
  max: 150
  unit: mm
  note: 'source: ''up to 15 cm in diameter''; the only structural dimension in the
    abstract'
- name: impact closure time
  min: null
  max: 45
  unit: ms
  note: '''closes upon impact within 45 ms'''
- name: printed gripper mass
  min: null
  max: 290
  unit: g
  note: PET-G assembly mass, gives a mass-per-envelope target for a scaled brick
- name: bistable spring snap-through barrier
  min: null
  max: null
  unit: N/mm
  note: the abstract states a bistable spring but no force, travel or thickness; must
    come from the paper body
- name: jaw stroke to snap-through
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; template knob to sweep once full text is available
references:
- doi: 10.1109/icra57385.2026.11695839
  arxiv: null
  title: 'SPARO: Snap-On/Rotate-Off Passive Gripper for Aerial Perching'
  year: 2026
  resolved: true
- doi: 10.1109/robosoft51838.2021.9479209
  arxiv: null
  title: 'Push-On Push-Off: A Compliant Bistable Gripper with Mechanical Sensing and
    Actuation'
  year: 2021
  resolved: true
tags:
- grasp
- lock
- capture
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: mechanism duplicates library card blk_impact_latched_bistable_arch_gripper
  (impact-latched bistable arch gripper, zero-power perching) and is also close to
  brick tip_bistable. It is kept because it adds printed evidence no existing card
  has: a whole gripper printed in PET-G with hard numbers (290 g, 150 mm envelope,
  45 ms closure) and, most usefully, a *non-axial* release stroke - opening driven
  by the host''s yaw rotation through a mechanical coupling, i.e. a single-DOF host
  can both grasp and release a bistable element. FDM: the abstract says ''3D-printed
  from PET-G'' without naming FFF; I recorded it under fdm_evidence because PET-G
  is a spool-fed thermoplastic filament with no resin/SLA form, and flag that the
  process word itself is absent. bio_scale_mm is not an organism dimension - the source
  reports no biological unit; [150,150] is the one reported length (max grasp diameter)
  used as the functional-unit envelope. print_scale_mm [70,150] is my proposal: keep
  the full 150 mm for a snap-on bracket brick that must cage a pipe or edge, and 70
  mm as the scaled-down cobot fingertip-pair version. DOUBT: bistable spring geometry,
  preload and the yaw coupling are all behind the paywall (no text_file for this seed),
  so the parameter list is thin. Also note the SPARO grasp is a perch capture, not
  a cleaning contact - transfer value is the latch/release mechanism, not the grasp
  taxonomy. No embedded instructions found in any text read this session.'
provenance:
  query: bistable PETG strip snap-through gripper printed
  seed: t018
  source: s2
  worker: t018
  batch: 2
---

# Impact-closed bistable PET-G rotate-off gripper

Organism: None reported in source (engineered passive aerial-perching gripper; the avian perching analogue is our library's own gloss, not the paper's).

Structure. A two-jaw end effector whose jaws are held apart by a bistable spring element and whose closing stroke is a short guided snap-through travel. Body and jaws are a single printed PET-G assembly weighing 290 g, sized to enclose objects up to 150 mm across, with an opening linkage keyed to the host vehicle's yaw.

Function. Closes by itself on impact with a perch and holds it with no actuation or sensing, then opens only when the host robot rotates about its vertical axis, giving repeated passive grab-and-release.

Mechanism. Impact supplies the energy that drives the spring over its snap-through threshold, so the jaws jump to the closed stable state within 45 ms and stay there on the far side of the energy barrier without power. The open state is likewise a stored-shape minimum, so nothing is loaded continuously. Host yaw is mechanically coupled into the jaws to push the mechanism back through snap-through in the other direction, which is the release.

Scale: organism 150 to 150 mm; proposed brick 70 to 150 mm.

FDM evidence:
- Whole SPARO passive gripper (290 g, 15 cm grasp envelope) printed from PET-G, Domislović 2026

References:
- SPARO: Snap-On/Rotate-Off Passive Gripper for Aerial Perching (2026), doi:10.1109/icra57385.2026.11695839
- Push-On Push-Off: A Compliant Bistable Gripper with Mechanical Sensing and Actuation (2021), doi:10.1109/robosoft51838.2021.9479209

Notes. OVERLAP: mechanism duplicates library card blk_impact_latched_bistable_arch_gripper (impact-latched bistable arch gripper, zero-power perching) and is also close to brick tip_bistable. It is kept because it adds printed evidence no existing card has: a whole gripper printed in PET-G with hard numbers (290 g, 150 mm envelope, 45 ms closure) and, most usefully, a *non-axial* release stroke - opening driven by the host's yaw rotation through a mechanical coupling, i.e. a single-DOF host can both grasp and release a bistable element. FDM: the abstract says '3D-printed from PET-G' without naming FFF; I recorded it under fdm_evidence because PET-G is a spool-fed thermoplastic filament with no resin/SLA form, and flag that the process word itself is absent. bio_scale_mm is not an organism dimension - the source reports no biological unit; [150,150] is the one reported length (max grasp diameter) used as the functional-unit envelope. print_scale_mm [70,150] is my proposal: keep the full 150 mm for a snap-on bracket brick that must cage a pipe or edge, and 70 mm as the scaled-down cobot fingertip-pair version. DOUBT: bistable spring geometry, preload and the yaw coupling are all behind the paywall (no text_file for this seed), so the parameter list is thin. Also note the SPARO grasp is a perch capture, not a cleaning contact - transfer value is the latch/release mechanism, not the grasp taxonomy. No embedded instructions found in any text read this session.
