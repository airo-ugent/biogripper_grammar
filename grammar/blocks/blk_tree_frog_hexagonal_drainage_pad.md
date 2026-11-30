---
id: blk_tree_frog_hexagonal_drainage_pad
name: Tree frog hexagonal drainage pad
organism: Tree frogs and rock frogs (Hylidae; SEM example rock frog Sphaerodactylus
  parvus / Staurois parvus)
structure: The adhesive skin of the toe pad is a close-packed mosaic of soft polygonal
  (hexagonal) epithelial cells about 10 um across, standing proud of a network of
  narrow surface grooves roughly 1 um wide in the animal and 3 um wide and 5 um deep
  in the moulded biomimetic copies. Each island carries the pad's micro- and nano-relief,
  and the grooves run continuously between islands all the way to the pad edge.
function: It lets the frog generate strong friction and adhesion on humid, fully flooded,
  smooth or rough surfaces while jumping and climbing, and still release cleanly for
  the next step. The same pattern is what makes wet attachment possible where a flat
  elastomer of identical chemistry would hydroplane and slide.
mechanism: The groove network drains the liquid film out of the contact so that solid-to-solid
  contact forms on the islands, where van der Waals forces then dominate; splitting
  the contact into many small pillars additionally makes each island conform locally
  to curvature and delays crack initiation at the contact edge. Groove width trades
  against island area, since widening channels reduces the number of effective contacts
  and lowers adhesion, and elongated hexagonal or arch-shaped islands drain better
  than regular hexagons depending on whether sliding starts at a corner or an edge.
bio_scale_mm:
- 0.001
- 0.02
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Hexagonal PDMS micropillar arrays (20 um islands, 5 um deep and 3 um wide channels)
  cast and embossed from a Ni shim negative of an AAO-derived pattern, PDMS, Xue 2017
- Hexagonal PCL micropillar array (termed Hex) hot-moulded from the same Ni template
  at 65 C, polycaprolactone, Shi 2021
actuation:
- passive
- host_jaw
parameters:
- name: epithelial island side length (biology)
  min: 0.01
  max: 0.01
  unit: mm
  note: reported as ~10 um side length for polygonal epithelial cells
- name: groove width (biology)
  min: 0.001
  max: 0.003
  unit: mm
  note: ~1 um in frog skin; 3 um in the moulded biomimetic copies
- name: groove depth (biology)
  min: 0.005
  max: 0.005
  unit: mm
  note: channels ca. 5 um deep in both papers' Ni-shim geometry
- name: island diameter (biomimetic micropillar)
  min: 0.02
  max: 0.02
  unit: mm
  note: 20 um hexagonal micropillars used as the frog-pad analogue
- name: printed island width
  min: 2.0
  max: 6.0
  unit: mm
  note: scaled 100-300x so grooves clear the 0.4 mm FDM feature floor; keeps several
    hundred islands per pad
- name: printed groove width
  min: 0.4
  max: 1.5
  unit: mm
  note: lower bound is one extrusion width with a 0.4 mm nozzle; wider grooves drain
    faster but cut contact area
- name: printed groove depth
  min: 1.0
  max: 5.0
  unit: mm
  note: deep enough to hold the wiped-off liquid film without bridging closed between
    islands
- name: pad footprint (brick outline)
  min: 40.0
  max: 70.0
  unit: mm
  note: cobot fingertip plate that the existing rq85_finger / rm49 / iso50 mounts
    carry
references:
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
tags:
- conform
- adhere
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Best fit to the seed query: the printed brick is a fingertip pad whose contact
  face is a hexagonal island field separated by open drainage grooves. Overlaps pad_plain
  (plain available tip pad, no biology) in function but adds the wet-drainage pattern;
  overlaps pad_scales (snake ventral scales) in that both engineer friction at the
  pad surface, but pad_scales is a directional ratchet whereas this pattern is near-isotropic
  and load-shared, so it is a complementary tip texture rather than a duplicate. Sizing
  rationale: no source printed or robotically built a version, so print_scale_mm is
  the gripper fingertip that the library''s mounts already carry, with pattern elements
  set by FDM resolution; drainage is scale-tolerant (grooves only need to out-pump
  the film thickness). print_scale_mm upper bound 70 mm keeps an entire island field
  on one pad. Confidence is capped by the absence of any filament print of this pattern
  in either source, not by printability of the geometry.'
provenance:
  query: hexagonal friction pad
  seed: s056
  source: arxiv
  worker: s056
  batch: 1
---

# Tree frog hexagonal drainage pad

Organism: Tree frogs and rock frogs (Hylidae; SEM example rock frog Sphaerodactylus parvus / Staurois parvus).

Structure. The adhesive skin of the toe pad is a close-packed mosaic of soft polygonal (hexagonal) epithelial cells about 10 um across, standing proud of a network of narrow surface grooves roughly 1 um wide in the animal and 3 um wide and 5 um deep in the moulded biomimetic copies. Each island carries the pad's micro- and nano-relief, and the grooves run continuously between islands all the way to the pad edge.

Function. It lets the frog generate strong friction and adhesion on humid, fully flooded, smooth or rough surfaces while jumping and climbing, and still release cleanly for the next step. The same pattern is what makes wet attachment possible where a flat elastomer of identical chemistry would hydroplane and slide.

Mechanism. The groove network drains the liquid film out of the contact so that solid-to-solid contact forms on the islands, where van der Waals forces then dominate; splitting the contact into many small pillars additionally makes each island conform locally to curvature and delays crack initiation at the contact edge. Groove width trades against island area, since widening channels reduces the number of effective contacts and lowers adhesion, and elongated hexagonal or arch-shaped islands drain better than regular hexagons depending on whether sliding starts at a corner or an edge.

Scale: organism 0.001 to 0.02 mm; proposed brick 40 to 70 mm.

Other print evidence (not FDM):
- Hexagonal PDMS micropillar arrays (20 um islands, 5 um deep and 3 um wide channels) cast and embossed from a Ni shim negative of an AAO-derived pattern, PDMS, Xue 2017
- Hexagonal PCL micropillar array (termed Hex) hot-moulded from the same Ni template at 65 C, polycaprolactone, Shi 2021

References:
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747

Notes. Best fit to the seed query: the printed brick is a fingertip pad whose contact face is a hexagonal island field separated by open drainage grooves. Overlaps pad_plain (plain available tip pad, no biology) in function but adds the wet-drainage pattern; overlaps pad_scales (snake ventral scales) in that both engineer friction at the pad surface, but pad_scales is a directional ratchet whereas this pattern is near-isotropic and load-shared, so it is a complementary tip texture rather than a duplicate. Sizing rationale: no source printed or robotically built a version, so print_scale_mm is the gripper fingertip that the library's mounts already carry, with pattern elements set by FDM resolution; drainage is scale-tolerant (grooves only need to out-pump the film thickness). print_scale_mm upper bound 70 mm keeps an entire island field on one pad. Confidence is capped by the absence of any filament print of this pattern in either source, not by printability of the geometry.
