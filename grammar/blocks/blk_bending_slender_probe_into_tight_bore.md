---
id: blk_bending_slender_probe_into_tight_bore
name: Bending slender probe into tight bore
organism: None named by the source - millimetre-scale insertion of a high-aspect-ratio
  rod, the engineering analogue of probing a narrow bore
structure: A member 4 mm in diameter and 100 mm long, gripped over only a band of
  its length, whose free distal part enters a hole 5 mm in diameter and 20 mm deep
  with 0.5 mm radial clearance.
function: This is the geometry of getting a working tip into a blind, narrow recess
  that the gripper body can neither enter nor see, as for instrument delivery or cleaning
  a bore or slot. Insertion counts as successful only when the prescribed depth is
  reached with the distal radial and tilt error still inside tolerance.
mechanism: 'At 25:1 slenderness the distal tip is no longer rigidly tied to the jaw
  - its pose depends on bending, grasp location, material stiffness and contact -
  so the compliance and contact sensing that work for a rigid peg degrade. The source
  answers this in perception, predicting tilt and radial error before executing an
  action. A printed brick answers it mechanically instead: shorten and grade the free
  length so the 0.5 mm clearance is not consumed by unmodelled bend, and design to
  a Cosserat-type model with bilinear elastic-plastic axial and bending response and
  elastic shear and torsion, which is the right description of a slender printed tip
  bent past its elastic limit.'
bio_scale_mm:
- 4.0
- 100.0
print_scale_mm:
- 4.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- servo
parameters:
- name: probe diameter
  min: 4
  max: null
  unit: mm
  note: source test rod is 4 mm in diameter
- name: probe length
  min: 100
  max: null
  unit: mm
  note: 100 mm long rod, i.e. length-to-diameter aspect ratio 25
- name: hole diameter
  min: 5
  max: null
  unit: mm
  note: target hole in the source task
- name: hole depth
  min: 20
  max: null
  unit: mm
  note: blind-hole depth in the source task
- name: radial clearance
  min: 0.5
  max: null
  unit: mm
  note: the whole tolerance budget shared between the printed probe, its bend and
    the socket
- name: grasp band length
  min: null
  max: null
  unit: mm
  note: the grasp constrains only a band of the member and leaves the rest free to
    deform; three grasp locations were tested but widths are not in the accessible
    text
- name: contact friction coefficients
  min: 0.15
  max: 0.2
  unit: null
  note: dynamic and static coefficients in the simulator; printed TPU on PETG in a
    bore will be higher
- name: insertion success
  min: 88.9
  max: 96.7
  unit: '%'
  note: diffusion-policy baseline to the full method, across stainless steel, copper,
    carbon-epoxy, aluminium and dry PA66 rods
references:
- doi: null
  arxiv: '2609.12103'
  title: 'RodForesight: A World Model Enhanced Diffusion Policy for Slender Rod Insertion'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2510.03644'
  title: 'Geometrically Exact Hard Magneto-Elastic Cosserat Shells: Static Formulation
    for Shape Morphing'
  year: 2025
  resolved: true
tags:
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: nearest cards are ''Crevice-wedging tapered probe tip'', ''Follow-the-leader
  telescoping gap entry'', ''Retractable anti-buckling sheath'' (the braconid wasp
  ovipositor is the biological answer to exactly this problem), ''Antagonistic pre-curved
  tube probe'' and ''Bristled magnetic fibre probe tip''; none states a tolerance
  budget, which is the useful content here. No organism is named by the source, so
  the curator may prefer to merge this into blk_retractable_anti_buckling_sheath rather
  than keep a separate brick. The tested rods are stock material (AISI 304, C11000
  copper, carbon-epoxy, 6061-T6 aluminium, dry PA66) and no printing process is claimed,
  so both evidence lists are empty - PA66 is a filament-family material but the source
  does not say it was printed. Print scale 4-120 mm keeps the member printable on
  a hobby machine; holding 0.5 mm radial clearance in FDM is the main risk to confidence.
  The 2025 Cosserat-shell reference was seen as an abstract only; it points at magnetically
  steered slender soft shells as an alternative to vision-based distal alignment.'
provenance:
  query: slender gripper
  seed: c002
  source: arxiv
  worker: c002
  batch: 2
---

# Bending slender probe into tight bore

Organism: None named by the source - millimetre-scale insertion of a high-aspect-ratio rod, the engineering analogue of probing a narrow bore.

Structure. A member 4 mm in diameter and 100 mm long, gripped over only a band of its length, whose free distal part enters a hole 5 mm in diameter and 20 mm deep with 0.5 mm radial clearance.

Function. This is the geometry of getting a working tip into a blind, narrow recess that the gripper body can neither enter nor see, as for instrument delivery or cleaning a bore or slot. Insertion counts as successful only when the prescribed depth is reached with the distal radial and tilt error still inside tolerance.

Mechanism. At 25:1 slenderness the distal tip is no longer rigidly tied to the jaw - its pose depends on bending, grasp location, material stiffness and contact - so the compliance and contact sensing that work for a rigid peg degrade. The source answers this in perception, predicting tilt and radial error before executing an action. A printed brick answers it mechanically instead: shorten and grade the free length so the 0.5 mm clearance is not consumed by unmodelled bend, and design to a Cosserat-type model with bilinear elastic-plastic axial and bending response and elastic shear and torsion, which is the right description of a slender printed tip bent past its elastic limit.

Scale: organism 4 to 100 mm; proposed brick 4 to 120 mm.

References:
- RodForesight: A World Model Enhanced Diffusion Policy for Slender Rod Insertion (2026), arXiv:2609.12103
- Geometrically Exact Hard Magneto-Elastic Cosserat Shells: Static Formulation for Shape Morphing (2025), arXiv:2510.03644

Notes. Overlap: nearest cards are 'Crevice-wedging tapered probe tip', 'Follow-the-leader telescoping gap entry', 'Retractable anti-buckling sheath' (the braconid wasp ovipositor is the biological answer to exactly this problem), 'Antagonistic pre-curved tube probe' and 'Bristled magnetic fibre probe tip'; none states a tolerance budget, which is the useful content here. No organism is named by the source, so the curator may prefer to merge this into blk_retractable_anti_buckling_sheath rather than keep a separate brick. The tested rods are stock material (AISI 304, C11000 copper, carbon-epoxy, 6061-T6 aluminium, dry PA66) and no printing process is claimed, so both evidence lists are empty - PA66 is a filament-family material but the source does not say it was printed. Print scale 4-120 mm keeps the member printable on a hobby machine; holding 0.5 mm radial clearance in FDM is the main risk to confidence. The 2025 Cosserat-shell reference was seen as an abstract only; it points at magnetically steered slender soft shells as an alternative to vision-based distal alignment.
