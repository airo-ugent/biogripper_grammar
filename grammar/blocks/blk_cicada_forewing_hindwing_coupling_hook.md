---
id: blk_cicada_forewing_hindwing_coupling_hook
name: Cicada forewing-hindwing coupling hook
organism: Cicada Diceroprocta apache (Cicadidae), forewing trailing-edge and hindwing
  leading-edge coupling ridges
structure: Each of the two wing edges carries a ridge with a hook-shaped cross-section
  that drops over the other ridge and runs along the span. The real cross-section
  is complex and interlocks from top and bottom; the printed copy is a simplified
  open hook because the true shape cannot be built in one pass.
function: It connects the two pairs of wings into one larger flight surface during
  flight and disconnects quickly after landing so the wings can be overlapped and
  stored compactly.
mechanism: 'Engagement is geometric interference driven by rotation: as the forewing
  pivots into flight position its edge ridge catches the hindwing ridge, drags it
  along, and the two lock and behave as one leaf. Release needs an out-of-plane flex
  that lifts the hook over its own overhang, so the joint is stiff in the working
  plane and cheap to open perpendicular to it. The simplified hook cross-section was
  chosen specifically so FDM could print it without support material.'
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence:
- hook-shaped forewing/hindwing coupling ridges FDM-printed in polypropylene (PP)
  on PP film, with the hindwing printed from the reverse side and flipped for assembly,
  Saito 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: coupling_ridge_length_mm
  min: 20
  max: 100
  unit: mm
  note: the source only gives the 100 mm model wing span; the lower bound is our proposed
    brick size
- name: print_in_place_gap_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: gap the same paper leaves between print-in-place features (crease facets);
    proposed as the hook-to-groove clearance, not a reported coupling value
- name: hook_cross_section
  min: null
  max: null
  unit: '-'
  note: 'real cicada: groove plus hook-section ridges interlocking from top and bottom;
    printed: single-side open hook that needs no support'
- name: follower_leaf_count
  min: 1
  max: 2
  unit: '-'
  note: one driven ridge pulling one or two follower leaves
- name: engagement_rotation_deg
  min: null
  max: null
  unit: deg
  note: forewing rotates from stowed to flight position; angle not reported
- name: stack_direction
  min: null
  max: null
  unit: '-'
  note: stowage by backward overlap of the two leaves (source)
references:
- doi: 10.1038/s41598-021-98242-y
  arxiv: null
  title: Insect wing 3D printing
  year: 2021
  resolved: true
tags:
- lock
- wrap
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'The source reports no quantitative coupling value - no peel, shear or holding
  force, no hook dimension - so every number here is either the 100 x 50 mm model
  wing size or a flagged proposal. bio_scale 50-100 mm is the printed model scale,
  not a measured cicada wing. print_scale 15-40 mm chosen as a ridge long enough to
  span two fingertip or segment leaves on a cobot gripper. Overlaps intervertebral
  (boss-and-recess lock: a per-joint round boss, whereas this is a continuous spanwise
  slide-and-catch ridge) and ratchet (tooth one-way; here one-wayness comes from the
  hook overhang cross-section). The transferable FDM lesson is the support-free hook
  profile: the biological shape is stronger but unprintable from one side, so the
  template should carry two profiles, printable one-pass and moulded/bi-material.'
provenance:
  query: bioinspired seed hooks 3D printed
  seed: c004
  source: openalex
  worker: c004
  batch: 4
---

# Cicada forewing-hindwing coupling hook

Organism: Cicada Diceroprocta apache (Cicadidae), forewing trailing-edge and hindwing leading-edge coupling ridges.

Structure. Each of the two wing edges carries a ridge with a hook-shaped cross-section that drops over the other ridge and runs along the span. The real cross-section is complex and interlocks from top and bottom; the printed copy is a simplified open hook because the true shape cannot be built in one pass.

Function. It connects the two pairs of wings into one larger flight surface during flight and disconnects quickly after landing so the wings can be overlapped and stored compactly.

Mechanism. Engagement is geometric interference driven by rotation: as the forewing pivots into flight position its edge ridge catches the hindwing ridge, drags it along, and the two lock and behave as one leaf. Release needs an out-of-plane flex that lifts the hook over its own overhang, so the joint is stiff in the working plane and cheap to open perpendicular to it. The simplified hook cross-section was chosen specifically so FDM could print it without support material.

Scale: organism 50 to 100 mm; proposed brick 15 to 40 mm.

FDM evidence:
- hook-shaped forewing/hindwing coupling ridges FDM-printed in polypropylene (PP) on PP film, with the hindwing printed from the reverse side and flipped for assembly, Saito 2021

References:
- Insect wing 3D printing (2021), doi:10.1038/s41598-021-98242-y

Notes. The source reports no quantitative coupling value - no peel, shear or holding force, no hook dimension - so every number here is either the 100 x 50 mm model wing size or a flagged proposal. bio_scale 50-100 mm is the printed model scale, not a measured cicada wing. print_scale 15-40 mm chosen as a ridge long enough to span two fingertip or segment leaves on a cobot gripper. Overlaps intervertebral (boss-and-recess lock: a per-joint round boss, whereas this is a continuous spanwise slide-and-catch ridge) and ratchet (tooth one-way; here one-wayness comes from the hook overhang cross-section). The transferable FDM lesson is the support-free hook profile: the biological shape is stronger but unprintable from one side, so the template should carry two profiles, printable one-pass and moulded/bi-material.
