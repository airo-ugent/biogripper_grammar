---
id: blk_sacrificial_printed_finger_link
name: Sacrificial printed finger link
organism: None in source (engineered link; named analog is an echinoderm autotomy
  plane)
structure: In a servo-driven four-finger hand the power path from motor to fingertip
  holds one deliberately weakest printed part, a size-optimised sacrificial linkage,
  while motor, gearbox and frame stay stronger than any load the finger can impose.
  H4ND is humanoid in form factor, 16 DOF, four fingers, 0.590 kg.
function: 'It takes the damage that would otherwise kill the hand: under abuse the
  cheap printed link breaks first, is swapped, and the hand works again, in a reported
  mean repair time under five minutes on a roughly 500 USD platform.'
mechanism: 'The failure location is set by geometry rather than control: only the
  sacrificial part has a section below what the servo and fingertip can drive through
  the chain, so overload fractures there instead of at the motor or the frame. Because
  that part is small and printable, a hand-level failure becomes a consumable. The
  same geometry still carries a stated 4.50 kg maximum payload with a 0.25 s finger
  closing time.'
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- H4ND servo-driven four-finger hand with replaceable 3D-printed sacrificial linkages
  (material and process not stated in the abstract), Kosanovic & Vaz 2024
actuation:
- servo
parameters:
- name: sacrificial link section thickness
  min: null
  max: null
  unit: mm
  note: the source calls the linkages size-optimised but reports no section, notch
    or wall value; a template must set it by coupon test
- name: finger link length
  min: 40
  max: 90
  unit: mm
  note: my proposal for a link inside a humanoid four-finger hand; the abstract gives
    no part dimensions
- name: maximum payload
  min: 4.5
  max: 4.5
  unit: kg
  note: stated; the sacrificial link must survive this and fail above it
- name: finger closing time
  min: 0.25
  max: 0.25
  unit: s
  note: stated; sets the impact energy an overload brings
- name: mean repair time
  min: null
  max: 5
  unit: min
  note: under 5 min, i.e. a field-swappable part, which is the target a brick must
    meet
references:
- doi: 10.1109/ur61395.2024.10597461
  arxiv: null
  title: 'Introducing H4ND: Hyper-resilient, 4-Fingered, Nimble, Dexterous Anthropomorphic
    Robot Hand Optimized for Research'
  year: 2024
  resolved: true
tags:
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: the printed implementation of blk_autotomy_plane_sacrificial_breakage,
  whose fdm_evidence and other_print_evidence lists are both empty, so this is that
  mechanism''s first printed version and its first payload number. bio_scale_mm is
  adopted from that card, not measured; print_scale_mm is my choice for a link reprintable
  in minutes. Only the abstract was available and it names no material, so fdm_evidence
  stays empty by the no-inference rule. Doubt: a printed notch fractures along its
  layer direction, so the break may not follow the drawing.'
provenance:
  query: robot gripper cleaning wiping servo 3D printed
  seed: v028
  source: s2
  worker: v028
  batch: 2
---

# Sacrificial printed finger link

Organism: None in source (engineered link; named analog is an echinoderm autotomy plane).

Structure. In a servo-driven four-finger hand the power path from motor to fingertip holds one deliberately weakest printed part, a size-optimised sacrificial linkage, while motor, gearbox and frame stay stronger than any load the finger can impose. H4ND is humanoid in form factor, 16 DOF, four fingers, 0.590 kg.

Function. It takes the damage that would otherwise kill the hand: under abuse the cheap printed link breaks first, is swapped, and the hand works again, in a reported mean repair time under five minutes on a roughly 500 USD platform.

Mechanism. The failure location is set by geometry rather than control: only the sacrificial part has a section below what the servo and fingertip can drive through the chain, so overload fractures there instead of at the motor or the frame. Because that part is small and printable, a hand-level failure becomes a consumable. The same geometry still carries a stated 4.50 kg maximum payload with a 0.25 s finger closing time.

Scale: organism 2 to 25 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- H4ND servo-driven four-finger hand with replaceable 3D-printed sacrificial linkages (material and process not stated in the abstract), Kosanovic & Vaz 2024

References:
- Introducing H4ND: Hyper-resilient, 4-Fingered, Nimble, Dexterous Anthropomorphic Robot Hand Optimized for Research (2024), doi:10.1109/ur61395.2024.10597461

Notes. OVERLAP: the printed implementation of blk_autotomy_plane_sacrificial_breakage, whose fdm_evidence and other_print_evidence lists are both empty, so this is that mechanism's first printed version and its first payload number. bio_scale_mm is adopted from that card, not measured; print_scale_mm is my choice for a link reprintable in minutes. Only the abstract was available and it names no material, so fdm_evidence stays empty by the no-inference rule. Doubt: a printed notch fractures along its layer direction, so the break may not follow the drawing.
