---
id: blk_cactus_two_step_spine_then_root
name: Cactus two-step spine-then-root anchoring
organism: Selenicereus setaceus (Cactaceae, climbing cactus); stem spines born in
  soft areoles on the ridges, plus adventitious adhesive roots
structure: A slender climbing stem with a triangular cross-section whose three edges
  carry spines, each starting in a soft axillary bud (an areole). The adhesive roots
  begin deeper, inside the hard wood cylinder, and grow outward by tunnelling through
  the soft tissue until they break through the skin onto the support.
function: 'It keeps a long, whip-like, wind-swaying stem attached to its host: the
  spines catch the stem the moment it touches, and the roots later set a far stronger
  permanent anchor. The first step buys time for the second.'
mechanism: The two anchor types are separated in both engagement time and capacity
  - a pre-formed hook grabs elastically on contact, while a root anchor is built slowly
  by growth into the substrate. Field tensile tests give a mean single-spine strength
  of 2.8 N (enough for 2.62 m, or 285 g, of stem) against 13.71 N per root (12.91
  m, 1398 g), roughly five times the capacity for the same element count. The soft
  areole under each spine lets the hook deflect and shed shock instead of tearing
  a notch in the stem.
bio_scale_mm:
- 2620.0
- 12910.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: first_stage_hold_force
  min: 2.8
  max: 2.8
  unit: N
  note: mean strength of a single spine, field tensile test
- name: second_stage_hold_force
  min: 13.71
  max: 13.71
  unit: N
  note: mean strength of a single adhesive root, same tests
- name: stage_strength_ratio
  min: 4.9
  max: 4.9
  unit: dimensionless
  note: 13.71/2.8, computed from the two reported means; the capacity gap the brick
    must reproduce
- name: stem_cross_section_sides
  min: 3
  max: 3
  unit: count
  note: triangular stem; spines sit on the edges
- name: first_stage_self_load
  min: 285
  max: 285
  unit: g
  note: stem mass one spine could carry, reported as 2.62 m of stem
- name: second_stage_self_load
  min: 1398
  max: 1398
  unit: g
  note: stem mass one root could carry, reported as 12.91 m of stem
- name: second_stage_prong_diameter
  min: 2
  max: 6
  unit: mm
  note: proposed; the printed stand-in for a root that tunnels out through the soft
    body behind a rim
- name: spine_root_compliance
  min: null
  max: null
  unit: shore
  note: spines start in soft areole tissue; no modulus in the abstract read - a TPU
    root under a PETG tip would span it
references:
- doi: 10.3390/biomimetics8020220
  arxiv: null
  title: 'Failure without Tears: Two-Step Attachment in a Climbing Cactus'
  year: 2023
  resolved: true
tags:
- capture
- lock
- adhere
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'bio_scale_mm is deliberately not an element size: the paper dimensions neither
  spines nor roots, and the only sizes it reports are the equivalent supported stem
  lengths (2.62 m and 12.91 m), which I converted to mm; read it as the load scale
  of one anchor, not the anchor''s footprint. print_scale_mm 30-60 mm is my proposal
  for a fingertip anchor pad - an instant hook catch plus a slower second-stage prong
  pushed through a gap or behind a lip, which is how I would hook a cloth on a curved
  face or catch the edge of a grille. Overlap: the two-stage idea is new among the
  plant cards but has engineering cousins in the library - blk_granular_jamming_growing_spine
  (a slow strong anchor built in place), blk_two_stage_cam_path_deploying_finger,
  blk_two_stage_flexure_hinge_with_end_stop, and blk_root_tip_penetration_of_gaps
  for the tunnelling second stage; the soft-root/hard-spine contrast repeats blk_resilin_graded_bristle_socket.
  One reference, and I saw its abstract only: the abstract cuts off at ''of interest
  for technical applications, particularly f...'', so the paper probably does discuss
  printed analogues that I could not read - a curator should check that section before
  treating the empty fdm_evidence list as final. Confidence 0.5: the hook stage prints
  easily, an anchor that tunnels through its own soft body and then carries five times
  the load is something I have not seen printed.'
provenance:
  query: climbing rattan hooks cirrus
  seed: b015
  source: openalex
  worker: b015
  batch: 3
---

# Cactus two-step spine-then-root anchoring

Organism: Selenicereus setaceus (Cactaceae, climbing cactus); stem spines born in soft areoles on the ridges, plus adventitious adhesive roots.

Structure. A slender climbing stem with a triangular cross-section whose three edges carry spines, each starting in a soft axillary bud (an areole). The adhesive roots begin deeper, inside the hard wood cylinder, and grow outward by tunnelling through the soft tissue until they break through the skin onto the support.

Function. It keeps a long, whip-like, wind-swaying stem attached to its host: the spines catch the stem the moment it touches, and the roots later set a far stronger permanent anchor. The first step buys time for the second.

Mechanism. The two anchor types are separated in both engagement time and capacity - a pre-formed hook grabs elastically on contact, while a root anchor is built slowly by growth into the substrate. Field tensile tests give a mean single-spine strength of 2.8 N (enough for 2.62 m, or 285 g, of stem) against 13.71 N per root (12.91 m, 1398 g), roughly five times the capacity for the same element count. The soft areole under each spine lets the hook deflect and shed shock instead of tearing a notch in the stem.

Scale: organism 2620 to 12910 mm; proposed brick 30 to 60 mm.

References:
- Failure without Tears: Two-Step Attachment in a Climbing Cactus (2023), doi:10.3390/biomimetics8020220

Notes. bio_scale_mm is deliberately not an element size: the paper dimensions neither spines nor roots, and the only sizes it reports are the equivalent supported stem lengths (2.62 m and 12.91 m), which I converted to mm; read it as the load scale of one anchor, not the anchor's footprint. print_scale_mm 30-60 mm is my proposal for a fingertip anchor pad - an instant hook catch plus a slower second-stage prong pushed through a gap or behind a lip, which is how I would hook a cloth on a curved face or catch the edge of a grille. Overlap: the two-stage idea is new among the plant cards but has engineering cousins in the library - blk_granular_jamming_growing_spine (a slow strong anchor built in place), blk_two_stage_cam_path_deploying_finger, blk_two_stage_flexure_hinge_with_end_stop, and blk_root_tip_penetration_of_gaps for the tunnelling second stage; the soft-root/hard-spine contrast repeats blk_resilin_graded_bristle_socket. One reference, and I saw its abstract only: the abstract cuts off at 'of interest for technical applications, particularly f...', so the paper probably does discuss printed analogues that I could not read - a curator should check that section before treating the empty fdm_evidence list as final. Confidence 0.5: the hook stage prints easily, an anchor that tunnels through its own soft body and then carries five times the load is something I have not seen printed.
