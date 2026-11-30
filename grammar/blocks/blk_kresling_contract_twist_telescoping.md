---
id: blk_kresling_contract_twist_telescoping
name: Kresling contract-twist telescoping column
organism: None in source — Kresling crease pattern is engineered origami (non-biological,
  flagged in notes)
structure: Thin-walled conical shells formed by two N-sided polygons offset axially
  and rotated relative to each other, printed as TPU columns and stacked end to end.
  Same-chirality columns stack into one prismatic-revolute joint; opposite-chirality
  stacks sit side by side and are joined by rigid top and bottom plates.
function: 'No animal function (not a biological structure). In the machine it is the
  single translating degree of freedom of a four-joint arm: the column shortens and
  lengthens continuously, so the gripper extends far while the whole arm collapses
  to a compact stowed length.'
mechanism: Length and top-face rotation are locked by the crease geometry, so a change
  of pressure in the column produces coupled extension and twist. Pairing opposite
  chiralities cancels the rotation and leaves pure telescoping, while a length difference
  between two parallel stacks bends the joint by an angle set by the stack spacing.
  Compression shows a force peak near 5 mm of travel then softens as the folds snap
  through, with elastomeric hysteresis but no bistability in TPU.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- Kresling columns for force-displacement characterisation, TPU filament, 0.75-1.5
  mm walls, vented top face, Ampomah Mensah 2026
other_print_evidence:
- Kresling joints and gripper of the multi-DoF arm, 3D printed, filament/process not
  stated in the text I read, Ampomah Mensah 2026
actuation:
- pneumatic
- passive
parameters:
- name: wall thickness t
  min: 0.75
  max: 1.5
  unit: mm
  note: 0.75 mm leaked (holes at the top), >1.25 mm gave little extra stiffness; 1.0
    mm used for the arm
- name: fold-angle ratio lambda
  min: 0.69
  max: 0.85
  unit: '-'
  note: theoretical span 0.5-1; 0.69 was the most contracted repeatable print, 0.85
    the most extended still actuable; lambda has the largest effect on both displacement
    and stiffness
- name: circumradius R of polygon
  min: 30
  max: 30
  unit: mm
  note: raising R raised maximum x and y displacement; only the chosen value is reported
- name: contracted length Lc
  min: 10
  max: 10
  unit: mm
  note: held constant; smallest influence on displacement of all the parameters
- name: polygon edges N
  min: 4
  max: 6
  unit: count
  note: N=4 to 6 raises displacement sharply, gains taper above 6; N=6 chosen
- name: chirality pairing of stacked columns
  min: null
  max: null
  unit: null
  note: same chirality doubles twist; opposite chirality cancels rotation, giving
    a pure telescope — the key setting for a reach-in-gap brick
- name: extension stroke of a 4-joint chain
  min: 246
  max: 246
  unit: mm
  note: contraction available in x for the parallel-joint-first layout (157 mm in
    y, 40 mm in z); closed-loop error <5 mm in 2D, <10 mm in 3D
- name: manipulated load
  min: 680
  max: 680
  unit: g
  note: markers and tools gripped and moved by the arm
references:
- doi: 10.1038/s44182-026-00103-1
  arxiv: null
  title: A 3D-printed, multi-degree of freedom soft origami robot arm
  year: 2026
  resolved: true
tags:
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'NOT a biological mechanism: no organism appears in the source, so this card
  is offered only as telescoping print evidence (TPU filament, leak-free walls at
  1 mm, full parameter set). bio_scale_mm is [0,0] because there is no organism. print_scale_mm
  [30,120] is my proposal: the paper builds R=30 mm, Lc=10 mm columns into a ~250
  mm-stroke arm, far beyond a gripper brick, so I keep the demonstrated 30 mm column
  radius as the lower bound and cap a two- or three-column telescope near 120 mm extended.
  No existing brick telescopes: closest are tip_bistable (snap-through, different
  structure) and flexure (hinge, no translation); the library has no prismatic segment,
  which is the gap this mechanism fills. Fluidic actuation of a sealed printed column
  is the main FDM risk (0.75 mm walls leaked). Pair with a genuinely biological protractile
  appendage from another seed if the curator wants a bio anchor for this geometry.'
provenance:
  query: telescoping mechanism 3D printed robot arm
  seed: s140
  source: s2
  worker: s140
  batch: 1
---

# Kresling contract-twist telescoping column

Organism: None in source — Kresling crease pattern is engineered origami (non-biological, flagged in notes).

Structure. Thin-walled conical shells formed by two N-sided polygons offset axially and rotated relative to each other, printed as TPU columns and stacked end to end. Same-chirality columns stack into one prismatic-revolute joint; opposite-chirality stacks sit side by side and are joined by rigid top and bottom plates.

Function. No animal function (not a biological structure). In the machine it is the single translating degree of freedom of a four-joint arm: the column shortens and lengthens continuously, so the gripper extends far while the whole arm collapses to a compact stowed length.

Mechanism. Length and top-face rotation are locked by the crease geometry, so a change of pressure in the column produces coupled extension and twist. Pairing opposite chiralities cancels the rotation and leaves pure telescoping, while a length difference between two parallel stacks bends the joint by an angle set by the stack spacing. Compression shows a force peak near 5 mm of travel then softens as the folds snap through, with elastomeric hysteresis but no bistability in TPU.

Scale: organism 0 to 0 mm; proposed brick 30 to 120 mm.

FDM evidence:
- Kresling columns for force-displacement characterisation, TPU filament, 0.75-1.5 mm walls, vented top face, Ampomah Mensah 2026

Other print evidence (not FDM):
- Kresling joints and gripper of the multi-DoF arm, 3D printed, filament/process not stated in the text I read, Ampomah Mensah 2026

References:
- A 3D-printed, multi-degree of freedom soft origami robot arm (2026), doi:10.1038/s44182-026-00103-1

Notes. NOT a biological mechanism: no organism appears in the source, so this card is offered only as telescoping print evidence (TPU filament, leak-free walls at 1 mm, full parameter set). bio_scale_mm is [0,0] because there is no organism. print_scale_mm [30,120] is my proposal: the paper builds R=30 mm, Lc=10 mm columns into a ~250 mm-stroke arm, far beyond a gripper brick, so I keep the demonstrated 30 mm column radius as the lower bound and cap a two- or three-column telescope near 120 mm extended. No existing brick telescopes: closest are tip_bistable (snap-through, different structure) and flexure (hinge, no translation); the library has no prismatic segment, which is the gap this mechanism fills. Fluidic actuation of a sealed printed column is the main FDM risk (0.75 mm walls leaked). Pair with a genuinely biological protractile appendage from another seed if the curator wants a bio anchor for this geometry.
