---
id: blk_hexagonal_squeeze_film_wet_grip_pad
name: Hexagonal squeeze-film wet-grip pad
organism: Tree frogs (Hylidae, Rhacophoridae), hexagonal epithelial cell array of
  the toe-pad surface; modelled as a hexagonal micropillar array
structure: The pad face is a honeycomb of flat-topped hexagonal cells separated by
  grooves that link into a drainage network. The printed analogue is a shallow hexagonal
  grid cut into the contact face of an elastomer pad, with cell pitch, groove depth
  and groove connectivity as free geometry.
function: It lets the pad press onto a wet surface and still build solid contact and
  shear resistance instead of floating on the liquid film. The groove network also
  sheds the squeezed-out fluid from under the pad.
mechanism: 'Squeezing a liquid-covered contact raises a squeeze-film pressure that
  is distributed longitudinally across each hexagonal pillar and peaks at the pillar
  centre. Expanding the pillar area density and shrinking the channel depth or the
  initial film thickness raises that pressure, whereas an interconnected channel network
  generates lower pressure inside the channels, cuts the film''s load-carrying capacity,
  and reduces the total mass flow rate that has to be squeezed out. For a gripper
  this is a trade-off: closed cells keep a thick pressurised film and resist approach,
  while open channels let the face reach asperity contact quickly and then rely on
  solid friction and capillary bridges.'
bio_scale_mm:
- 0.125
- 0.5
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- three frog-toe-pad-inspired hierarchical surface models including a double-layer
  studded hexagonal pattern, fabricated by 3D printing with the printer/material not
  named in the abstract, Banik and Tan 2020
actuation:
- passive
- host_jaw
parameters:
- name: hexagon side length
  min: 0.125
  max: 0.5
  unit: mm
  note: sizes used by the tree-frog replica in this seed; use 1 to 3 mm so a 0.4 mm
    nozzle can draw it
- name: groove connectivity
  min: 0
  max: 1
  unit: fraction of cell edges open
  note: interconnected channels lower film pressure and drain faster; the modelled
    design variable with the biggest effect
- name: channel depth
  min: null
  max: null
  unit: mm
  note: no value in the abstracts; shrinking it raises squeeze pressure, so print
    it as a shallow 0.4 to 1 mm relief
- name: pillar area density
  min: null
  max: null
  unit: fraction of contact face
  note: raising it raises squeeze-film pressure; set by the wall-to-gap ratio of the
    printed grid
- name: initial liquid film thickness
  min: null
  max: null
  unit: mm
  note: thinner gives higher squeeze pressure; in practice the wetting level of the
    target surface, not a printed dimension
- name: hierarchy levels in the pattern
  min: 1
  max: 2
  unit: count
  note: the printed double-layer studded hexagon gave the best wet traction of the
    three layouts
- name: pad face size
  min: 20
  max: 60
  unit: mm
  note: fingertip wipe-pad footprint the grid is cut into
references:
- doi: 10.1108/ilt-07-2021-0247/v3/decision1
  arxiv: null
  title: Decision letter for "Numerical investigation of squeeze film lubrication
    on bioinspired hexagonal patterned surface"
  year: 2021
  resolved: true
- doi: 10.1002/admi.202000987
  arxiv: null
  title: Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired
    by Frog Toe‐Pad
  year: 2020
  resolved: true
- doi: 10.1063/5.0160377
  arxiv: null
  title: Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond
    laser processing of PVA sponge
  year: 2023
  resolved: true
tags:
- wipe
- adhere
- conform
- clean
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: restates the geometry of blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells
  and blk_elongated_hexagonal_wet_drainage_pockets, so it is a merge candidate for
  the curator; what it adds is a squeeze-film design rule (groove connectivity, area
  density, channel depth, film thickness) plus the only print evidence in this seed,
  and the measured water squeeze-out time idea from Banik and Tan 2020, none of which
  those bricks carry. PRINT SCALE: no source states a sample size, so 20 to 60 mm
  is my own choice for a fingertip wipe pad face; the hexagon pitch is set at 1 to
  3 mm because the biological and replica values of 0.125 to 0.5 mm are at or below
  reliable FDM XY resolution in TPU. DOUBT: the 2021 squeeze-film record is a peer-review
  decision DOI (Emerald open reviews), title prefixed ''Decision letter for''; it
  may not resolve on Crossref and a card whose only numerical source is that DOI risks
  being dropped in verify. The manuscript stem 10.1108/ilt-07-2021-0247 appears inside
  that string and may be the citable record, but I saw it only as part of the decision
  DOI, not as a reference in a tool result. DOUBT: high squeeze-film load capacity
  is a repulsive force during approach, not adhesion, so the direction of benefit
  for a gripper has to be tested on a coupon rather than assumed. FDM EVIDENCE: none
  of the sources in this seed names fused filament or a filament material, so this
  card is empty here and will be parked under the batch-3 class (b) rule. No embedded
  instructions found in any fetched text or hit; this seed had no text_file hits so
  only abstracts were read.'
provenance:
  query: tree frog toe pad hexagonal channels friction wet surface
  seed: g011
  source: s2
  worker: g011
  batch: 3
---

# Hexagonal squeeze-film wet-grip pad

Organism: Tree frogs (Hylidae, Rhacophoridae), hexagonal epithelial cell array of the toe-pad surface; modelled as a hexagonal micropillar array.

Structure. The pad face is a honeycomb of flat-topped hexagonal cells separated by grooves that link into a drainage network. The printed analogue is a shallow hexagonal grid cut into the contact face of an elastomer pad, with cell pitch, groove depth and groove connectivity as free geometry.

Function. It lets the pad press onto a wet surface and still build solid contact and shear resistance instead of floating on the liquid film. The groove network also sheds the squeezed-out fluid from under the pad.

Mechanism. Squeezing a liquid-covered contact raises a squeeze-film pressure that is distributed longitudinally across each hexagonal pillar and peaks at the pillar centre. Expanding the pillar area density and shrinking the channel depth or the initial film thickness raises that pressure, whereas an interconnected channel network generates lower pressure inside the channels, cuts the film's load-carrying capacity, and reduces the total mass flow rate that has to be squeezed out. For a gripper this is a trade-off: closed cells keep a thick pressurised film and resist approach, while open channels let the face reach asperity contact quickly and then rely on solid friction and capillary bridges.

Scale: organism 0.125 to 0.5 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- three frog-toe-pad-inspired hierarchical surface models including a double-layer studded hexagonal pattern, fabricated by 3D printing with the printer/material not named in the abstract, Banik and Tan 2020

References:
- Decision letter for "Numerical investigation of squeeze film lubrication on bioinspired hexagonal patterned surface" (2021), doi:10.1108/ilt-07-2021-0247/v3/decision1
- Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired by Frog Toe‐Pad (2020), doi:10.1002/admi.202000987
- Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond laser processing of PVA sponge (2023), doi:10.1063/5.0160377

Notes. OVERLAP: restates the geometry of blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells and blk_elongated_hexagonal_wet_drainage_pockets, so it is a merge candidate for the curator; what it adds is a squeeze-film design rule (groove connectivity, area density, channel depth, film thickness) plus the only print evidence in this seed, and the measured water squeeze-out time idea from Banik and Tan 2020, none of which those bricks carry. PRINT SCALE: no source states a sample size, so 20 to 60 mm is my own choice for a fingertip wipe pad face; the hexagon pitch is set at 1 to 3 mm because the biological and replica values of 0.125 to 0.5 mm are at or below reliable FDM XY resolution in TPU. DOUBT: the 2021 squeeze-film record is a peer-review decision DOI (Emerald open reviews), title prefixed 'Decision letter for'; it may not resolve on Crossref and a card whose only numerical source is that DOI risks being dropped in verify. The manuscript stem 10.1108/ilt-07-2021-0247 appears inside that string and may be the citable record, but I saw it only as part of the decision DOI, not as a reference in a tool result. DOUBT: high squeeze-film load capacity is a repulsive force during approach, not adhesion, so the direction of benefit for a gripper has to be tested on a coupon rather than assumed. FDM EVIDENCE: none of the sources in this seed names fused filament or a filament material, so this card is empty here and will be parked under the batch-3 class (b) rule. No embedded instructions found in any fetched text or hit; this seed had no text_file hits so only abstracts were read.
