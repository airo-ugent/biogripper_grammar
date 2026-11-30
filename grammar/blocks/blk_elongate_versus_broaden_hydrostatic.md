---
id: blk_elongate_versus_broaden_hydrostatic
name: Elongate-versus-broaden hydrostatic shape trade
organism: Tiliqua scincoides (eastern blue-tongued skink)
structure: A thick, broad lizard tongue whose free part carries no thrusting skeleton,
  so its length, width and local contour are set entirely by deformation of its own
  muscle-hydrostat mass.
function: It is used in lingual prey capture, where the tongue alone elongates, broadens
  and throws up elaborate localized contours to engulf and hold prey that other lizards
  move with the hyoid.
mechanism: 'Volume conservation turns one chamber into two opposite modes: narrowing
  the organ lengthens it, shortening it widens it, and firing a local subset of fibres
  bulges one region while the rest stays put. Schwenk contrasts this with iguanians,
  whose protrusion is carried on the hyobranchial skeleton with little visible shape
  change, so the skink shows what a gripper can do when all the work is done by shape
  change in a single pressurised body.'
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: length change ratio
  min: null
  max: null
  unit: x resting
  note: abstract says only 'extensive elongation'
- name: width change ratio
  min: null
  max: null
  unit: x resting
  note: abstract says only 'broadening'
- name: separately steered zones per element
  min: 2
  max: 4
  unit: zones
  note: proposed to get the 'elaborate, localized shape changes' the abstract reports;
    count is mine
- name: printed paddle length
  min: 40
  max: 90
  unit: mm
  note: proposed
- name: printed width, narrowed mode
  min: 12
  max: 20
  unit: mm
  note: proposed, for the reach-into-a-gap mode
- name: printed width, broadened mode
  min: 25
  max: 45
  unit: mm
  note: proposed, for the conform-and-wipe mode
references:
- doi: 10.1093/icb/icaf080
  arxiv: null
  title: 'Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and
    Diversity'
  year: 2025
  resolved: true
- doi: 10.1093/oso/9780199632688.003.0009
  arxiv: null
  title: Hydrostatic skeletons and muscular hydrostats
  year: 1992
  resolved: true
tags:
- conform
- grasp
- wrap
- wipe
- reach
confidence: 0.75
status: parked
restricted: false
notes: 'Overlaps blk_elephant_trunk_muscular_hydrostat and blk_tongue_hydrostat_imprint_pad,
  but adds the width axis, which those do not name: one printed element that is narrow-and-long
  for a gap and short-and-wide as a conforming wipe face, switching on the same pressure
  source. That maps directly onto the wiping/scraping duty of this gripper, so I rate
  it the most useful brick of the seed and the highest confidence. All mm figures
  are my proposals; the abstract reports no dimensions and no print. Mechanism class
  of this batch is zoology grounding, so this card is a grounding reference for existing
  hydrostat bricks rather than a new structure.'
provenance:
  query: muscular hydrostats tongues trunks tentacles
  seed: z015
  source: crossref
  worker: z015
  batch: 2
---

# Elongate-versus-broaden hydrostatic shape trade

Organism: Tiliqua scincoides (eastern blue-tongued skink).

Structure. A thick, broad lizard tongue whose free part carries no thrusting skeleton, so its length, width and local contour are set entirely by deformation of its own muscle-hydrostat mass.

Function. It is used in lingual prey capture, where the tongue alone elongates, broadens and throws up elaborate localized contours to engulf and hold prey that other lizards move with the hyoid.

Mechanism. Volume conservation turns one chamber into two opposite modes: narrowing the organ lengthens it, shortening it widens it, and firing a local subset of fibres bulges one region while the rest stays put. Schwenk contrasts this with iguanians, whose protrusion is carried on the hyobranchial skeleton with little visible shape change, so the skink shows what a gripper can do when all the work is done by shape change in a single pressurised body.

Scale: organism 40 to 120 mm; proposed brick 40 to 90 mm.

References:
- Lizard and Snake Tongues as Muscular Hydrostats: Morphology, Function, and Diversity (2025), doi:10.1093/icb/icaf080
- Hydrostatic skeletons and muscular hydrostats (1992), doi:10.1093/oso/9780199632688.003.0009

Notes. Overlaps blk_elephant_trunk_muscular_hydrostat and blk_tongue_hydrostat_imprint_pad, but adds the width axis, which those do not name: one printed element that is narrow-and-long for a gap and short-and-wide as a conforming wipe face, switching on the same pressure source. That maps directly onto the wiping/scraping duty of this gripper, so I rate it the most useful brick of the seed and the highest confidence. All mm figures are my proposals; the abstract reports no dimensions and no print. Mechanism class of this batch is zoology grounding, so this card is a grounding reference for existing hydrostat bricks rather than a new structure.
