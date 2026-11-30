---
id: blk_tree_frog_squeeze_out_drainage_channel
name: Tree frog squeeze-out drainage channel network
organism: Tree frogs and rock frogs (Hylidae, Rhacophoridae; SEM examples named Staurois
  parvus / Sphaerodactylus parvus in the fetched texts)
structure: The pad surface is split into polygonal epithelial-cell facets about 10
  um across, separated by about 1 um wide channels that interconnect across the whole
  pad. Moulded replicas use hexagonal pillars about 20 um in diameter with 5 um deep,
  3 um wide channels between them.
function: It lets the animal squeeze the liquid out of the contact so solid-to-solid
  contact forms on wet and even submerged surfaces, and lets it step off again without
  any vacuum seal to break.
mechanism: 'Open channels give the interfacial fluid an escape path, which cuts the
  hydrodynamic drainage force during approach; the same network caps the viscous force
  during separation, so the measured work of separation of a structured surface is
  always less than or equal to that of a flat one when the contribution is purely
  viscous. Adhesion is therefore set by pull-off speed and fluid viscosity, not by
  suction: in 48 cSt oil the viscous adhesion between smooth surfaces rose from about
  0.3 to about 30 mN/m as drive speed went from 0.6 to 700 nm/s. Separation of a structured
  surface falls into three regimes that depend on the fluid film thickness present
  before pull-out.'
bio_scale_mm:
- 0.01
- 0.02
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Hexagonal polycaprolactone micropillar arrays with 5 um deep, 3 um wide channels,
  hot-embossed from a nickel shim (moulding; no filament process stated), Shi 2021
- PDMS hexagonal micropillar arrays with the same channel geometry embossed from a
  nickel mold insert (no filament process stated), Xue 2017
- Rigid arrays of cylindrical posts used as the structured surfaces in the peeling
  study (fabrication process not stated), Dhong 2015
actuation:
- passive
- host_jaw
parameters:
- name: channel width
  min: 0.001
  max: 0.003
  unit: mm
  note: bio 1 um, moulded replica 3 um; an FDM brick has to start near 0.4-0.6 mm,
    i.e. three orders coarser
- name: channel depth
  min: 0.005
  max: 0.005
  unit: mm
  note: equals the pillar height in both replicas; keep depth/width near 1.5-2
- name: facet pitch
  min: 0.01
  max: 0.02
  unit: mm
  note: cell side length in the animal, pillar diameter in the replica
- name: pad elastic modulus
  min: 2
  max: 220
  unit: MPa
  note: PDMS matrix 2 MPa to PCL 220 MPa in the two replica families
- name: interfacial fluid viscosity
  min: 48
  max: 48
  unit: cSt
  note: silicone oil in the surface-forces-apparatus measurements
- name: pull-off speed (not geometric)
  min: 6.0e-07
  max: 7.0e-07
  unit: m/s
  note: the span that moved viscous adhesion by 100x; the real control knob for a
    wet wiping pad
- name: fluid film thickness before pull-out (not geometric)
  min: null
  max: null
  unit: mm
  note: sets which of the three separation regimes the pad sits in; values not given
    in the abstract
- name: land area fraction
  min: null
  max: null
  unit: '-'
  note: pillar fraction of the pattern; not reported, and it is what trades drainage
    speed against contact area
references:
- doi: null
  arxiv: '2204.12491'
  title: Role of Hydrodynamic Drainage in Adhesion to Wet Surfaces
  year: 2022
  resolved: true
- doi: 10.1039/c4sm02616k
  arxiv: '1502.02152'
  title: Coupled effects of applied load and surface structure on the viscous forces
    during peeling
  year: 2015
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells,
  blk_elongated_hexagonal_wet_drainage_pockets and blk_torrent_frog_toe_pad_drainage_channels
  already own the hexagonal-cell idea. What this card adds is the rate/regime reading
  from the two Frechette papers: channels lower both the squeeze-out force on approach
  and the viscous adhesion on pull-off, and separation work depends on film thickness
  in three regimes - i.e. the channel network is a speed switch for attaching and
  releasing a wet pad, not just a texture. FDM EVIDENCE MISSING: none of these sources
  printed anything on a filament machine (AAO template, nickel-shim embossing, PDMS
  casting), so fdm_evidence is empty and this card does not satisfy the batch class
  requirement as written. SCALE CAVEAT: bio_scale_mm is the epithelial-cell facet,
  not the whole toe pad - the fetched texts report only cell and channel dimensions
  (plus a 5 mm spherical probe for the replicas) and never give a pad size, so the
  ''whole functional unit'' rule is deliberately deviated from and flagged. print_scale_mm
  chosen as a cobot fingertip pad footprint; no printed robotic version exists in
  these sources. 2204.12491 is a conference-poster-style short text with only preliminary
  smooth-surface numbers - the channelled-surface measurements are described as still
  to come, so treat the channel claims there as hypothesis plus the 2015 peeling paper.'
provenance:
  query: tree frog adhesion
  seed: g004
  source: arxiv
  worker: g004
  batch: 3
---

# Tree frog squeeze-out drainage channel network

Organism: Tree frogs and rock frogs (Hylidae, Rhacophoridae; SEM examples named Staurois parvus / Sphaerodactylus parvus in the fetched texts).

Structure. The pad surface is split into polygonal epithelial-cell facets about 10 um across, separated by about 1 um wide channels that interconnect across the whole pad. Moulded replicas use hexagonal pillars about 20 um in diameter with 5 um deep, 3 um wide channels between them.

Function. It lets the animal squeeze the liquid out of the contact so solid-to-solid contact forms on wet and even submerged surfaces, and lets it step off again without any vacuum seal to break.

Mechanism. Open channels give the interfacial fluid an escape path, which cuts the hydrodynamic drainage force during approach; the same network caps the viscous force during separation, so the measured work of separation of a structured surface is always less than or equal to that of a flat one when the contribution is purely viscous. Adhesion is therefore set by pull-off speed and fluid viscosity, not by suction: in 48 cSt oil the viscous adhesion between smooth surfaces rose from about 0.3 to about 30 mN/m as drive speed went from 0.6 to 700 nm/s. Separation of a structured surface falls into three regimes that depend on the fluid film thickness present before pull-out.

Scale: organism 0.01 to 0.02 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Hexagonal polycaprolactone micropillar arrays with 5 um deep, 3 um wide channels, hot-embossed from a nickel shim (moulding; no filament process stated), Shi 2021
- PDMS hexagonal micropillar arrays with the same channel geometry embossed from a nickel mold insert (no filament process stated), Xue 2017
- Rigid arrays of cylindrical posts used as the structured surfaces in the peeling study (fabrication process not stated), Dhong 2015

References:
- Role of Hydrodynamic Drainage in Adhesion to Wet Surfaces (2022), arXiv:2204.12491
- Coupled effects of applied load and surface structure on the viscous forces during peeling (2015), doi:10.1039/c4sm02616k
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994

Notes. OVERLAP: blk_tree_frog_hexagonal_drainage_pad, blk_tree_frog_hexagonal_toe_pad_cells, blk_elongated_hexagonal_wet_drainage_pockets and blk_torrent_frog_toe_pad_drainage_channels already own the hexagonal-cell idea. What this card adds is the rate/regime reading from the two Frechette papers: channels lower both the squeeze-out force on approach and the viscous adhesion on pull-off, and separation work depends on film thickness in three regimes - i.e. the channel network is a speed switch for attaching and releasing a wet pad, not just a texture. FDM EVIDENCE MISSING: none of these sources printed anything on a filament machine (AAO template, nickel-shim embossing, PDMS casting), so fdm_evidence is empty and this card does not satisfy the batch class requirement as written. SCALE CAVEAT: bio_scale_mm is the epithelial-cell facet, not the whole toe pad - the fetched texts report only cell and channel dimensions (plus a 5 mm spherical probe for the replicas) and never give a pad size, so the 'whole functional unit' rule is deliberately deviated from and flagged. print_scale_mm chosen as a cobot fingertip pad footprint; no printed robotic version exists in these sources. 2204.12491 is a conference-poster-style short text with only preliminary smooth-surface numbers - the channelled-surface measurements are described as still to come, so treat the channel claims there as hypothesis plus the 2015 peeling paper.
