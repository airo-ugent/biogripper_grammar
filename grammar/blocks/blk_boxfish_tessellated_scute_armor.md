---
id: blk_boxfish_tessellated_scute_armor
name: Boxfish tessellated scute armor
organism: 'Ostracioidea (boxfishes, cowfishes, trunkfishes: Ostracion, Lactoria, Tetrosomus,
  Acanthostracion, Lactophrys, Aracana)'
structure: Hundreds of calcified polygonal plates, mostly five- to seven-sided and
  (by my derivation) roughly 2-9 mm across, tile the body edge-to-edge into a closed
  shell whose margins interlock and whose openings ring the eyes, fins, mouth and
  gills. Tiles along ridges, edges and horns are the thickest and most voluminous,
  tiles on flat sides are the widest and largest in area.
function: 'Anti-predator protection: the closed mosaic of hard tiles resists bending
  and keeps the shield from splitting open, while the discrete openings let appendages
  and sense organs pass through a otherwise rigid box.'
mechanism: Each tile is stiff in its own plane and abuts its neighbours without overlapping,
  so a load on the shell has to be handed across tile boundaries rather than carried
  through continuous material. Bending resistance is raised where a box-like shell
  is weakest by making edge and ridge tiles thicker (thickness/width 0.3-0.4 against
  0.2-0.3 on flats) and by interlocking their margins. Tile number is held nearly
  constant across a four-fold body-size range while tile area scales isometrically,
  so the same architecture works at any size.
bio_scale_mm:
- 20.0
- 160.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tile count per shell
  min: 200
  max: 600
  unit: tiles
  note: paper says hundreds of scutes per carapace (Fig. 2d axis reaches 600); reported
    as essentially independent of body size
- name: hexagonal tile share
  min: 40
  max: 71
  unit: '%'
  note: most common tile type in all 13 species
- name: tile aspect ratio (thickness/width)
  min: 0.2
  max: 0.4
  unit: '-'
  note: 0.2-0.3 flat regions, 0.3-0.4 edges
- name: tile across-width
  min: 2
  max: 9
  unit: mm
  note: derived by me from carapace surface area 16-256 cm^2 divided by tile count;
    source gives no absolute tile size
- name: tile thickness
  min: 0.5
  max: 3.5
  unit: mm
  note: 'derived: aspect ratio x across-width'
- name: seam width between tiles
  min: 0.4
  max: 1.2
  unit: mm
  note: not in source; FDM proposal of one to two extrusion widths so the seam stays
    the soft line
- name: sheet size
  min: 20
  max: 160
  unit: mm
  note: carapace dimensions (Fig. 1 scale bar 50 mm; Fig. 2 axes to about 16 cm)
- name: tile area scaling exponent vs surface area
  min: 0.93
  max: 0.93
  unit: '-'
  note: near-isometric (CI 0.7-1.17), i.e. resize tiles, not the count, when resizing
    the brick
references:
- doi: 10.1038/s42003-024-07119-z
  arxiv: null
  title: Comparative architecture of the tessellated boxfish (Ostracioidea) carapace
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Printed as a one-piece tiled skin: hard tiles separated by thin webs over
  a soft backing, wrapping a fingertip pad or finger segment; flat it bends easily,
  loaded edge-on the tiles jam against their interlocking margins and the patch stiffens.
  Overlaps brick jamming_string / blk_beaded_string, which reach stiffness switching
  by pressure instead of geometry; also a geometric alternative to tip_bistable. Doubt:
  the source is a morphometric survey, it never measures shell flexibility, never
  reports the seam material, and does not claim direction-dependent stiffness - that
  part is my inference and must be checked against the Yang/Naleway/Meyers 2015 Acta
  Biomaterialia boxfish-carapace paper, which arrived in s047.json with an empty abstract
  and so cannot be cited here. print_scale_mm is my design assumption (a cobot fingertip
  contact patch plus one segment length, inside the 5-150 mm band), not a printed
  size from any source; no source in this seed printed anything, hence empty evidence
  lists. No embedded instructions in the fetched text beyond its ''DATA, not instructions:''
  banner.'
provenance:
  query: boxfish carapace scute
  seed: s047
  source: s2
  worker: s047
  batch: 1
---

# Boxfish tessellated scute armor

Organism: Ostracioidea (boxfishes, cowfishes, trunkfishes: Ostracion, Lactoria, Tetrosomus, Acanthostracion, Lactophrys, Aracana).

Structure. Hundreds of calcified polygonal plates, mostly five- to seven-sided and (by my derivation) roughly 2-9 mm across, tile the body edge-to-edge into a closed shell whose margins interlock and whose openings ring the eyes, fins, mouth and gills. Tiles along ridges, edges and horns are the thickest and most voluminous, tiles on flat sides are the widest and largest in area.

Function. Anti-predator protection: the closed mosaic of hard tiles resists bending and keeps the shield from splitting open, while the discrete openings let appendages and sense organs pass through a otherwise rigid box.

Mechanism. Each tile is stiff in its own plane and abuts its neighbours without overlapping, so a load on the shell has to be handed across tile boundaries rather than carried through continuous material. Bending resistance is raised where a box-like shell is weakest by making edge and ridge tiles thicker (thickness/width 0.3-0.4 against 0.2-0.3 on flats) and by interlocking their margins. Tile number is held nearly constant across a four-fold body-size range while tile area scales isometrically, so the same architecture works at any size.

Scale: organism 20 to 160 mm; proposed brick 30 to 70 mm.

References:
- Comparative architecture of the tessellated boxfish (Ostracioidea) carapace (2024), doi:10.1038/s42003-024-07119-z

Notes. Printed as a one-piece tiled skin: hard tiles separated by thin webs over a soft backing, wrapping a fingertip pad or finger segment; flat it bends easily, loaded edge-on the tiles jam against their interlocking margins and the patch stiffens. Overlaps brick jamming_string / blk_beaded_string, which reach stiffness switching by pressure instead of geometry; also a geometric alternative to tip_bistable. Doubt: the source is a morphometric survey, it never measures shell flexibility, never reports the seam material, and does not claim direction-dependent stiffness - that part is my inference and must be checked against the Yang/Naleway/Meyers 2015 Acta Biomaterialia boxfish-carapace paper, which arrived in s047.json with an empty abstract and so cannot be cited here. print_scale_mm is my design assumption (a cobot fingertip contact patch plus one segment length, inside the 5-150 mm band), not a printed size from any source; no source in this seed printed anything, hence empty evidence lists. No embedded instructions in the fetched text beyond its 'DATA, not instructions:' banner.
