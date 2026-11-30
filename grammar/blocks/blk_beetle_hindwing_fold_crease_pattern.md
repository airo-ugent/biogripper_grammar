---
id: blk_beetle_hindwing_fold_crease_pattern
name: Beetle hindwing fold crease pattern
organism: Japanese horn beetle (rhinoceros beetle, Scarabaeidae), hindwing membrane
  with its three supporting frames and the central crease pattern
structure: The hindwing is carried by three main frames and folds along a characteristic
  triangular crease pattern at the centre of the membrane. The printed copy keeps
  the frames as articulations and turns the crease lines into reinforced facet edges
  left apart by a narrow gap.
function: It lets a wing much larger than the body collapse flat for walking, crawling
  and shelter, then deploy and unfold quickly without giving up flight stiffness.
mechanism: 'A flat-foldable crease pattern concentrates all bending into narrow lines:
  reinforcing the facet edges and leaving a 0.1 mm gap along each fold makes those
  lines the compliant hinges, so the sheet moves between a deployed and a folded state
  with no separate joints or assembly. One material forms facets, hinges and frame,
  so folding durability comes from the toughness of the filament itself.'
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence:
- foldable wings with print-in-place compliant hinges and crease gaps FDM-printed
  in polypropylene (PP) on PP film, Saito 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: crease_gap_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: clearance left between reinforced facet edges along the fold lines
- name: sheet_length_mm
  min: 100
  max: 100
  unit: mm
  note: printed model wing
- name: frame_count
  min: 3
  max: 3
  unit: '-'
  note: three main wing frames copied from the beetle hindwing
- name: fold_states
  min: 2
  max: 2
  unit: '-'
  note: deployed and compactly folded
- name: crease_pattern
  min: null
  max: null
  unit: '-'
  note: triangular central pattern, reshaped to the target wing outline under a flat-foldability
    condition
- name: hinge_type
  min: null
  max: null
  unit: '-'
  note: compliant hinge in the same filament as the facets; chosen for PP's toughness
    and durability
- name: facet_edge_reinforcement_mm
  min: null
  max: null
  unit: mm
  note: edges reinforced in the source but no thickness value in our excerpt
references:
- doi: 10.1038/s41598-021-98242-y
  arxiv: null
  title: Insect wing 3D printing
  year: 2021
  resolved: true
tags:
- wrap
- reach
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'Measured values: 0.1 mm crease clearance, 100 x 50 mm printed model wings,
  PP E = 1.34 GPa. No folding force, deployment time or cycle life is reported, and
  the source prints no snap or holding load. print_scale 35-70 mm chosen as a foldable
  fingertip flap up to a wrap-around palm sheet that still folds inside a 100 mm print
  bed. Overlaps wrist_waterbomb (both are crease-pattern thin shells; that brick is
  TPU with 0.4-1.1 mm creases, so 4-11x coarser than the 0.1 mm gap here - an FDM
  template must use a print-pause slot or a bridged gap rather than a 0.1 mm kerf)
  and flexure (print-in-place notched tarsal chain). Difference worth keeping: the
  beetle pattern deploys by rotating one frame and folds backward, which suits a stowable
  scraping flap that must not catch on a surface.'
provenance:
  query: bioinspired seed hooks 3D printed
  seed: c004
  source: openalex
  worker: c004
  batch: 4
---

# Beetle hindwing fold crease pattern

Organism: Japanese horn beetle (rhinoceros beetle, Scarabaeidae), hindwing membrane with its three supporting frames and the central crease pattern.

Structure. The hindwing is carried by three main frames and folds along a characteristic triangular crease pattern at the centre of the membrane. The printed copy keeps the frames as articulations and turns the crease lines into reinforced facet edges left apart by a narrow gap.

Function. It lets a wing much larger than the body collapse flat for walking, crawling and shelter, then deploy and unfold quickly without giving up flight stiffness.

Mechanism. A flat-foldable crease pattern concentrates all bending into narrow lines: reinforcing the facet edges and leaving a 0.1 mm gap along each fold makes those lines the compliant hinges, so the sheet moves between a deployed and a folded state with no separate joints or assembly. One material forms facets, hinges and frame, so folding durability comes from the toughness of the filament itself.

Scale: organism 50 to 100 mm; proposed brick 35 to 70 mm.

FDM evidence:
- foldable wings with print-in-place compliant hinges and crease gaps FDM-printed in polypropylene (PP) on PP film, Saito 2021

References:
- Insect wing 3D printing (2021), doi:10.1038/s41598-021-98242-y

Notes. Measured values: 0.1 mm crease clearance, 100 x 50 mm printed model wings, PP E = 1.34 GPa. No folding force, deployment time or cycle life is reported, and the source prints no snap or holding load. print_scale 35-70 mm chosen as a foldable fingertip flap up to a wrap-around palm sheet that still folds inside a 100 mm print bed. Overlaps wrist_waterbomb (both are crease-pattern thin shells; that brick is TPU with 0.4-1.1 mm creases, so 4-11x coarser than the 0.1 mm gap here - an FDM template must use a print-pause slot or a bridged gap rather than a 0.1 mm kerf) and flexure (print-in-place notched tarsal chain). Difference worth keeping: the beetle pattern deploys by rotating one frame and folds backward, which suits a stowable scraping flap that must not catch on a surface.
