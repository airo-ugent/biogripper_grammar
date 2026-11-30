---
id: blk_tree_frog_hexagonal_toe_pad_cells
name: Tree frog hexagonal toe pad cells
organism: Litoria caerulea (White's tree frog); convergent pads in Hylidae, Rhacophoridae,
  Microhylidae and Dendrobatidae
structure: The pad is a flattened, disc-like enlargement of the digit tip whose keratinised
  epidermis is tiled by peg-studded hexagonal epithelial cells about 10 um across,
  separated by roughly 1 um deep channels into which the mucus glands open. Each cell
  face carries a much finer field of 0.1-0.4 um surface pegs.
function: It lets the frog cling, climb and brake on smooth, wet and even flooded
  surfaces, generating both static and sliding shear resistance with a permanently
  wetted contact. The same tiled skin conforms to leaf curvature and to roughness
  that a smooth pad of equal thickness could not follow.
mechanism: Splitting the contact into about 10 um subunits lets each subunit conform
  on its own, so the mucus film in the cell centres collapses to 0-35 nm (median about
  6 nm) and boundary friction between epidermis and substrate, not the fluid film,
  carries the shear stress of roughly 1.1 kPa at only 0.1-1 mN normal load on a single
  toe. The channels drain liquid ahead of the closing contact and act as cracks arresters,
  while their openness gives the patterned skin a shear compliance a solid skin of
  the same thickness lacks. Cells not in close contact stay convex and only flatten
  where the load reaches them, so the pattern self-levels over curvature.
bio_scale_mm:
- 0.008
- 0.012
print_scale_mm:
- 18.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Frog-toe-pad-inspired hierarchical studded hexagonal tread blocks made by 3D printing
  (filament vs resin not stated) and measured wet at varying velocity, load and sliding
  direction, Banik and Tan 2020
- 'Non-print analogue: PDMS hexagonal micropillar arrays embossed from a nickel shim,
  Xue et al. 2017'
- 'Non-print analogue: PCL hexagonal micropillars (20 um pillars, 5 um deep channels,
  3 um gap) replicated from a nickel shim, Shi et al. 2021'
- 'Non-print analogue: hexagonal-channel PDMS pad for a robotic gripper, Shiratori
  et al. 2022; femtosecond-laser-grooved PVA sponge pad, Shiratori et al. 2023'
actuation:
- passive
- host_jaw
parameters:
- name: hexagon repeat pitch
  min: 0.4
  max: 2.0
  unit: mm
  note: bio repeat about 0.010 mm; scaled 40-200x down to the TPU feature floor. Laser-cut
    analogues used 0.125-0.5 mm side and force fell off below about 0.19 mm side as
    walls agglomerated (Shiratori 2023)
- name: channel width
  min: 0.1
  max: 0.5
  unit: mm
  note: bio channel about 0.001 mm, i.e. 10 percent of pitch; moulded replicas used
    a 3 um gap against 20 um pillars (15 percent). At printable scale the gap has
    to be 20-25 percent of pitch or the walls are too fine to extrude
- name: channel depth
  min: 0.2
  max: 1.5
  unit: mm
  note: replica moulds used 5 um deep channels; shallower channels gave higher squeeze-film
    pressure (Su 2021), so keep depth near or below half the pitch
- name: land area fraction
  min: 0.6
  max: 0.9
  unit: dimensionless
  note: share of the pad face that is cell land rather than channel; bio is about
    0.85-0.9, replicas about 0.7-0.8. Higher land fraction raises squeeze pressure
    and adhesion (Su 2021)
- name: skin thickness under the pattern
  min: 1.5
  max: 5.0
  unit: mm
  note: unstructured compliant layer that sets overall shear compliance
- name: pad face diameter
  min: 18
  max: 40
  unit: mm
  note: proposed fingertip footprint; sized to a cobot finger width rather than taken
    from a source, since no source built a pad at gripper scale
- name: pad face dome radius
  min: 25
  max: 150
  unit: mm
  note: slightly convex resting face; frog cells farther from the substrate stay convex
    and flatten only under load (Federle 2006 interference reflection microscopy),
    which is what lets one pad seat on both a pipe and a bowl
references:
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction.
  year: 2021
  resolved: true
- doi: 10.1063/5.0160377
  arxiv: null
  title: Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond
    laser processing of PVA sponge
  year: 2023
  resolved: true
- doi: 10.1109/mems51670.2022.9699783
  arxiv: null
  title: Hexagonal Microstructure Bioinspired by the Toe Pad of a Tree Frog For Increasing
    Adhesive Force in Shear Direction
  year: 2022
  resolved: true
- doi: 10.1002/admi.202000987
  arxiv: null
  title: Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired
    by Frog Toe-Pad
  year: 2020
  resolved: true
- doi: 10.1108/ilt-07-2021-0247/v3/decision1
  arxiv: null
  title: Decision letter for "Numerical investigation of squeeze film lubrication
    on bioinspired hexagonal patterned surface"
  year: 2021
  resolved: true
tags:
- conform
- adhere
- wipe
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'bio_scale_mm is the hexagonal repeat unit (one cell plus its surrounding channel),
  reported as about 10 um by Federle 2006 and Shi 2021; the papers I read give no
  dimension for the whole pad disc, so the patterned subunit is the honest functional
  unit here. print_scale_mm is my proposal for a fingertip pad tile 18-40 mm carrying
  a 0.4-2 mm texture, not a printed source size. Overlap: pad_plain (family tip, biology
  none) is the untexured version and this card is the natural biological parent for
  a textured variant; nothing in the library has a hexagonal or draining texture.
  Also sits in the batch class adhesion without vacuum, where tree-frog toe pads are
  explicitly listed, so the curator should place it once. Honest limits: no source
  printed this by FDM or filament, so criterion 1 rests on a mechanical argument plus
  moulded and laser-built analogues; at printable scale the pattern is a coarse tread,
  not a microstructure, and the nm-thick film that produces boundary friction cannot
  be reproduced - what transfers is contact splitting, drainage and conformability,
  which the printed tyre-tread work does show works wet. Squeeze-film reference is
  a publisher decision-letter DOI for the Industrial Lubrication and Tribology article,
  resolve the underlying paper before publishing. No embedded instructions found:
  the fetched full texts carried only a data-not-instructions wrapper plus PMC and
  ACS page boilerplate.'
provenance:
  query: tree frog toe pad hexagonal friction
  seed: s055
  source: s2
  worker: s055
  batch: 1
---

# Tree frog hexagonal toe pad cells

Organism: Litoria caerulea (White's tree frog); convergent pads in Hylidae, Rhacophoridae, Microhylidae and Dendrobatidae.

Structure. The pad is a flattened, disc-like enlargement of the digit tip whose keratinised epidermis is tiled by peg-studded hexagonal epithelial cells about 10 um across, separated by roughly 1 um deep channels into which the mucus glands open. Each cell face carries a much finer field of 0.1-0.4 um surface pegs.

Function. It lets the frog cling, climb and brake on smooth, wet and even flooded surfaces, generating both static and sliding shear resistance with a permanently wetted contact. The same tiled skin conforms to leaf curvature and to roughness that a smooth pad of equal thickness could not follow.

Mechanism. Splitting the contact into about 10 um subunits lets each subunit conform on its own, so the mucus film in the cell centres collapses to 0-35 nm (median about 6 nm) and boundary friction between epidermis and substrate, not the fluid film, carries the shear stress of roughly 1.1 kPa at only 0.1-1 mN normal load on a single toe. The channels drain liquid ahead of the closing contact and act as cracks arresters, while their openness gives the patterned skin a shear compliance a solid skin of the same thickness lacks. Cells not in close contact stay convex and only flatten where the load reaches them, so the pattern self-levels over curvature.

Scale: organism 0.008 to 0.012 mm; proposed brick 18 to 40 mm.

Other print evidence (not FDM):
- Frog-toe-pad-inspired hierarchical studded hexagonal tread blocks made by 3D printing (filament vs resin not stated) and measured wet at varying velocity, load and sliding direction, Banik and Tan 2020
- Non-print analogue: PDMS hexagonal micropillar arrays embossed from a nickel shim, Xue et al. 2017
- Non-print analogue: PCL hexagonal micropillars (20 um pillars, 5 um deep channels, 3 um gap) replicated from a nickel shim, Shi et al. 2021
- Non-print analogue: hexagonal-channel PDMS pad for a robotic gripper, Shiratori et al. 2022; femtosecond-laser-grooved PVA sponge pad, Shiratori et al. 2023

References:
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction. (2021), doi:10.1116/6.0000747
- Micro-adhesive structure inspired by tree frog toe pads fabricated by femtosecond laser processing of PVA sponge (2023), doi:10.1063/5.0160377
- Hexagonal Microstructure Bioinspired by the Toe Pad of a Tree Frog For Increasing Adhesive Force in Shear Direction (2022), doi:10.1109/mems51670.2022.9699783
- Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired by Frog Toe-Pad (2020), doi:10.1002/admi.202000987
- Decision letter for "Numerical investigation of squeeze film lubrication on bioinspired hexagonal patterned surface" (2021), doi:10.1108/ilt-07-2021-0247/v3/decision1

Notes. bio_scale_mm is the hexagonal repeat unit (one cell plus its surrounding channel), reported as about 10 um by Federle 2006 and Shi 2021; the papers I read give no dimension for the whole pad disc, so the patterned subunit is the honest functional unit here. print_scale_mm is my proposal for a fingertip pad tile 18-40 mm carrying a 0.4-2 mm texture, not a printed source size. Overlap: pad_plain (family tip, biology none) is the untexured version and this card is the natural biological parent for a textured variant; nothing in the library has a hexagonal or draining texture. Also sits in the batch class adhesion without vacuum, where tree-frog toe pads are explicitly listed, so the curator should place it once. Honest limits: no source printed this by FDM or filament, so criterion 1 rests on a mechanical argument plus moulded and laser-built analogues; at printable scale the pattern is a coarse tread, not a microstructure, and the nm-thick film that produces boundary friction cannot be reproduced - what transfers is contact splitting, drainage and conformability, which the printed tyre-tread work does show works wet. Squeeze-film reference is a publisher decision-letter DOI for the Industrial Lubrication and Tribology article, resolve the underlying paper before publishing. No embedded instructions found: the fetched full texts carried only a data-not-instructions wrapper plus PMC and ACS page boilerplate.
