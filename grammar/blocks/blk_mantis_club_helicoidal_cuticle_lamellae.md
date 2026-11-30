---
id: blk_mantis_club_helicoidal_cuticle_lamellae
name: Mantis club helicoidal cuticle lamellae
organism: mantis shrimp (Stomatopoda), shell of the dactyl club (its mineralised protein-fibre
  cuticle)
structure: The club's shell is built from protein fibres whose direction rotates from
  layer to layer, a three-dimensional helicoidal (Bouligand-type) stack, instead of
  plies all running one way.
function: It gives the club the strength and toughness to absorb the high impact energy
  of repeated strikes on hard prey and substrate without the shell failing.
mechanism: 'Because each successive lamella is turned against the one below, a crack
  running along the fibres is forced to twist, branch and arrest when it reaches the
  next ply, so impact energy is spread through many layers. The printed analogue only
  works if the plies actually bond: the authors grafted carboxyl and free amino (NH2)
  groups onto the fibre surfaces between layers, and that interlayer adhesion is what
  produced the toughness gain.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- three-dimensional helicoidal polycaprolactone (PCL) fibrous stacks, plus unidirectional
  controls, made by melt electrospinning additive manufacturing with carboxyl/amino
  surface treatment between plies, Agarwal 2018
actuation:
- passive
parameters:
- name: rotation per ply
  min: 5
  max: 90
  unit: deg
  note: helicoidal step angle; source states the architecture, not the angle, so this
    is my proposed FDM raster-rotation span
- name: ply count
  min: 4
  max: 24
  unit: count
  note: proposed; more plies buy more crack twisting per wall thickness
- name: wall thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed for a fingertip or scraper shell
- name: filament/strand diameter
  min: 0.2
  max: 0.6
  unit: mm
  note: FDM bead scale; the biological fibres and the melt-electrospun PCL fibres
    are orders of magnitude finer, so only the layup scales, not the fibre
- name: surface treatment
  min: null
  max: null
  unit: none
  note: carboxyl and amino (NH2) grafting between plies in the source; no printed
    analogue proposed, interlayer bonding in FDM comes from print temperature and
    flow instead
- name: brick footprint
  min: 20
  max: 80
  unit: mm
  note: proposed for a tough scraping/wiping fingertip shell
references:
- doi: 10.1155/2018/8460751
  arxiv: null
  title: Additive Manufacturing Enabled by Electrospinning for Tougher Bio-Inspired
    Materials
  year: 2018
  resolved: true
tags:
- scrape
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Measured, from the abstract: toughness of the surface-treated helicoidal sample
  was 2x the surface-treated unidirectional sample and 5x the helicoidal sample without
  surface treatment; free NH2 groups were introduced to increase adhesion between
  membranes. NOT FDM: melt electrospinning of PCL is an extrusion-additive process
  but not a fused-filament printer, and the paper never names a filament printer,
  so it goes in other_print_evidence and fdm_evidence stays empty. Confidence 0.6
  reflects that a 20-80 mm brick can reproduce the rotated-raster layup on a normal
  FDM machine but not the sub-micrometre fibres or the mineral gradient of the real
  club. Use for a cleaning gripper is a wear- and impact-resistant shell over a compliant
  tip, which is why the tags are scrape/grasp rather than a moving mechanism. No overlap
  with an existing brick: pad_core and pad_tread cover surface structure and pad fill,
  nothing in the library covers laminate layup. bio_scale_mm [5, 20] is my estimate
  for a dactyl club, the source gives no size; print_scale_mm is my proposal.'
provenance:
  query: mantis inspired gripper
  seed: c023
  source: openalex
  worker: c023
  batch: 4
---

# Mantis club helicoidal cuticle lamellae

Organism: mantis shrimp (Stomatopoda), shell of the dactyl club (its mineralised protein-fibre cuticle).

Structure. The club's shell is built from protein fibres whose direction rotates from layer to layer, a three-dimensional helicoidal (Bouligand-type) stack, instead of plies all running one way.

Function. It gives the club the strength and toughness to absorb the high impact energy of repeated strikes on hard prey and substrate without the shell failing.

Mechanism. Because each successive lamella is turned against the one below, a crack running along the fibres is forced to twist, branch and arrest when it reaches the next ply, so impact energy is spread through many layers. The printed analogue only works if the plies actually bond: the authors grafted carboxyl and free amino (NH2) groups onto the fibre surfaces between layers, and that interlayer adhesion is what produced the toughness gain.

Scale: organism 5 to 20 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- three-dimensional helicoidal polycaprolactone (PCL) fibrous stacks, plus unidirectional controls, made by melt electrospinning additive manufacturing with carboxyl/amino surface treatment between plies, Agarwal 2018

References:
- Additive Manufacturing Enabled by Electrospinning for Tougher Bio-Inspired Materials (2018), doi:10.1155/2018/8460751

Notes. Measured, from the abstract: toughness of the surface-treated helicoidal sample was 2x the surface-treated unidirectional sample and 5x the helicoidal sample without surface treatment; free NH2 groups were introduced to increase adhesion between membranes. NOT FDM: melt electrospinning of PCL is an extrusion-additive process but not a fused-filament printer, and the paper never names a filament printer, so it goes in other_print_evidence and fdm_evidence stays empty. Confidence 0.6 reflects that a 20-80 mm brick can reproduce the rotated-raster layup on a normal FDM machine but not the sub-micrometre fibres or the mineral gradient of the real club. Use for a cleaning gripper is a wear- and impact-resistant shell over a compliant tip, which is why the tags are scrape/grasp rather than a moving mechanism. No overlap with an existing brick: pad_core and pad_tread cover surface structure and pad fill, nothing in the library covers laminate layup. bio_scale_mm [5, 20] is my estimate for a dactyl club, the source gives no size; print_scale_mm is my proposal.
