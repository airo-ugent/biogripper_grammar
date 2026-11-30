---
id: blk_opposition_nail_edge_for_severing
name: Opposition nail edge for severing
organism: 'None - device part: cutting nail built into the Thumb tactile fingertip
  of an asymmetric two-finger harvesting gripper, working against a Pillow pad'
structure: An asymmetric gripper copying thumb-to-finger opposition, whose Thumb tactile
  fingertip carries a built-in nail edge while the opposing Pillow tactile pad forms
  the compliant counter-surface. Grasp state and force are read closed-loop from structural
  similarity of both fingertip camera images instead of a wrist load cell.
function: Severs a strawberry pedicel during the cut phase of a pick cycle, so one
  grasp harvests the fruit without a separate cutter, with reported minimal fruit
  damage on live potted plants.
mechanism: A hard thin edge is driven across a compliant counter-face in opposition,
  so the stem is pinched and sheared locally while the soft pad carries the surrounding
  load and keeps the fruit undamaged. It is the same rigid-edge-plus-soft-backing
  combination as the nail-backed push finger, but loaded in shear across the edge
  rather than in compression along it.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: nail_edge_t_mm
  min: 0.8
  max: 2
  unit: mm
  note: Not stated in the abstract; proposed edge band matching tip_nail_scoop.
- name: exposed_nail_l_mm
  min: 6
  max: 18
  unit: mm
  note: Not stated; proposed so the edge clears the compliant pad and reaches a stem.
- name: opposition_angle_deg
  min: 30
  max: 90
  unit: deg
  note: Not stated; shear angle between nail edge and stem at the cut.
- name: stem_d_mm
  min: 1
  max: 6
  unit: mm
  note: Not stated; strawberry pedicel scale, proposed as the template span.
references:
- doi: 10.1109/tase.2026.3697535
  arxiv: null
  title: A Humanoid TacTip Gripper With SSIM-CNN Recognition for Strawberry Harvesting
  year: 2026
  resolved: true
tags:
- capture
- grasp
- scrape
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract-only card: no text file came with this hit, so no fabrication claim
  of any kind is made and both evidence lists are empty because the source as read
  states none, not because it does not print. TacTip fingertips are normally moulded
  silicone over printed shells, which would belong in other_print_evidence only once
  a read text says so. Overlap: shares the rigid-edge-on-compliant-body principle
  with tip_nail_scoop and with the nail-backed push card above; the distinct content
  is the function, a nail used as a shear edge against a soft counter-pad, which for
  this library maps to parting a cleaning cloth, scraping a cured drip off an edge,
  or tearing a debris film, and which no existing brick covers. No measured values
  available (no cutting force, no success rate number, no dimension in the abstract),
  so every parameter is proposed and labelled. bio_scale_mm [10, 30] is an assumed
  fingertip scale, not reported. Value is as a pointer for a later full-text pull,
  hence the low confidence. Organism is none plus the device part: the source imitates
  human thumb-finger opposition but builds a gripper, so no primate taxon is named.
  No embedded instructions found (abstract text only).'
provenance:
  query: fingernail gripper
  seed: rp028b
  source: s2
  worker: rp028b
  batch: 4
---

# Opposition nail edge for severing

Organism: None - device part: cutting nail built into the Thumb tactile fingertip of an asymmetric two-finger harvesting gripper, working against a Pillow pad.

Structure. An asymmetric gripper copying thumb-to-finger opposition, whose Thumb tactile fingertip carries a built-in nail edge while the opposing Pillow tactile pad forms the compliant counter-surface. Grasp state and force are read closed-loop from structural similarity of both fingertip camera images instead of a wrist load cell.

Function. Severs a strawberry pedicel during the cut phase of a pick cycle, so one grasp harvests the fruit without a separate cutter, with reported minimal fruit damage on live potted plants.

Mechanism. A hard thin edge is driven across a compliant counter-face in opposition, so the stem is pinched and sheared locally while the soft pad carries the surrounding load and keeps the fruit undamaged. It is the same rigid-edge-plus-soft-backing combination as the nail-backed push finger, but loaded in shear across the edge rather than in compression along it.

Scale: organism 10 to 30 mm; proposed brick 12 to 30 mm.

References:
- A Humanoid TacTip Gripper With SSIM-CNN Recognition for Strawberry Harvesting (2026), doi:10.1109/tase.2026.3697535

Notes. Abstract-only card: no text file came with this hit, so no fabrication claim of any kind is made and both evidence lists are empty because the source as read states none, not because it does not print. TacTip fingertips are normally moulded silicone over printed shells, which would belong in other_print_evidence only once a read text says so. Overlap: shares the rigid-edge-on-compliant-body principle with tip_nail_scoop and with the nail-backed push card above; the distinct content is the function, a nail used as a shear edge against a soft counter-pad, which for this library maps to parting a cleaning cloth, scraping a cured drip off an edge, or tearing a debris film, and which no existing brick covers. No measured values available (no cutting force, no success rate number, no dimension in the abstract), so every parameter is proposed and labelled. bio_scale_mm [10, 30] is an assumed fingertip scale, not reported. Value is as a pointer for a later full-text pull, hence the low confidence. Organism is none plus the device part: the source imitates human thumb-finger opposition but builds a gripper, so no primate taxon is named. No embedded instructions found (abstract text only).
