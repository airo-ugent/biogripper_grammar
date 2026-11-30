---
id: blk_hairy_acetabular_protuberance_wet_seal
name: Hairy acetabular protuberance wet seal
organism: Octopus vulgaris (common octopus), surface of the acetabular roof protuberance
structure: The face of the internal protuberance is carpeted with brush-like hairs
  about 50 um long and 2 um wide, each branching apically into filaments about 5 um
  long and 0.3 um in diameter, in a dense interconnected network. These hairs sit
  on the sealing valve surface only and are completely absent from the outer infundibulum.
function: They make the internal valve watertight and add their own adhesion so the
  orifice stays shut for a long time with no muscular effort, in water, where dry-contact
  attachment pads do not work.
mechanism: With mucus and water trapped between filaments and substrate, the brush
  resists shear by raising the effective viscosity at the interface and resists tensile
  detachment through the bulk modulus of the water it holds. Peeling analysis of a
  simple tape and of an axisymmetrical membrane shows adhesive energy rising with
  each added hierarchical level, so a two-level brush beats a smooth punch of the
  same footprint; the hairs lack spatulate tips, so the contribution is capillary
  and viscous, not van der Waals.
bio_scale_mm:
- 1.0
- 25.0
print_scale_mm:
- 20.0
- 35.0
fdm_evidence: []
other_print_evidence:
- Adhesive patch of micropillars with unfoldable 3D microtips inspired by the sucker
  rim and infundibulum, made by meniscus-controlled moulding of a liquid precursor
  without hierarchical assembly or surface treatment, Baik 2018
- Peeling-theory model of a two-level hierarchical acetabular membrane, no physical
  device built, Greco 2020
actuation:
- passive
- vacuum
parameters:
- name: hair length
  min: 0.032
  max: 0.068
  unit: mm
  note: 50 +/- 18 um, n = 25 (Tramacere 2014)
- name: hair diameter
  min: 0.0011
  max: 0.0029
  unit: mm
  note: 2 +/- 0.9 um, n = 25
- name: apical filament length
  min: 0.0022
  max: 0.0078
  unit: mm
  note: 5 +/- 2.8 um, n = 18
- name: apical filament diameter
  min: 0.0001
  max: 0.0005
  unit: mm
  note: 0.3 +/- 0.2 um, n = 25
- name: hierarchical levels
  min: 2
  max: 2
  unit: count
  note: hair plus apical tuft; more levels raise adhesive energy (Greco 2020)
- name: coarse printed bristle analogue
  min: 0.4
  max: 1.0
  unit: mm
  note: 'proposed: filament diameter a 0.4 mm FDM nozzle can bridge, two orders coarser
    than the biology'
- name: hairy patch extent on valve face
  min: null
  max: null
  unit: mm
  note: described as the entire protuberance surface; not measured
references:
- doi: 10.3762/bjnano.5.66
  arxiv: null
  title: 'Hairy suckers: the surface microstructure and its possible functional significance
    in the Octopus vulgaris sucker'
  year: 2014
  resolved: true
- doi: 10.1088/1748-3190/ab72da
  arxiv: null
  title: 'The role of hairs in the adhesion of octopus suckers: a hierarchical peeling
    approach'
  year: 2020
  resolved: true
- doi: 10.1002/advs.201800100
  arxiv: null
  title: Highly Adaptable and Biocompatible Octopus-Like Adhesive Patches with Meniscus-Controlled
    Unfoldable 3D Microtips for Underwater Surface and Hairy Skin
  year: 2018
  resolved: true
tags:
- adhere
- lock
- conform
- capture
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: the bristle geometry itself is already carried by blk_tapered_rooted_hair_bristle_array
  and the pad_bristle family, and the closest library analogue for wet fibrils is
  blk_air_entrapping_underwater_mushroom_array; the genuinely new part is that here
  the hairs seal an internal valve rather than grip a substrate, which is a different
  placement rule for a brick (brush on the underside of a rigid boss, not on the touch
  face). Confidence is low because 2 um hairs cannot be FDM printed; only the hierarchical
  principle and the underwater gain numbers transfer, and the supporting figures quoted
  by Tramacere 2014 (structured surfaces +25% pull-off immersed, 20x better than flat
  underwater) come from other authors'' moulded elastomer work, not from octopus tissue.
  A testable printed surrogate is a short-pitch TPU brush, 0.4-0.8 mm filaments, on
  a sealing face.'
provenance:
  query: octopus sucker infundibulum structure
  seed: b033
  source: openalex
  worker: b033
  batch: 3
---

# Hairy acetabular protuberance wet seal

Organism: Octopus vulgaris (common octopus), surface of the acetabular roof protuberance.

Structure. The face of the internal protuberance is carpeted with brush-like hairs about 50 um long and 2 um wide, each branching apically into filaments about 5 um long and 0.3 um in diameter, in a dense interconnected network. These hairs sit on the sealing valve surface only and are completely absent from the outer infundibulum.

Function. They make the internal valve watertight and add their own adhesion so the orifice stays shut for a long time with no muscular effort, in water, where dry-contact attachment pads do not work.

Mechanism. With mucus and water trapped between filaments and substrate, the brush resists shear by raising the effective viscosity at the interface and resists tensile detachment through the bulk modulus of the water it holds. Peeling analysis of a simple tape and of an axisymmetrical membrane shows adhesive energy rising with each added hierarchical level, so a two-level brush beats a smooth punch of the same footprint; the hairs lack spatulate tips, so the contribution is capillary and viscous, not van der Waals.

Scale: organism 1 to 25 mm; proposed brick 20 to 35 mm.

Other print evidence (not FDM):
- Adhesive patch of micropillars with unfoldable 3D microtips inspired by the sucker rim and infundibulum, made by meniscus-controlled moulding of a liquid precursor without hierarchical assembly or surface treatment, Baik 2018
- Peeling-theory model of a two-level hierarchical acetabular membrane, no physical device built, Greco 2020

References:
- Hairy suckers: the surface microstructure and its possible functional significance in the Octopus vulgaris sucker (2014), doi:10.3762/bjnano.5.66
- The role of hairs in the adhesion of octopus suckers: a hierarchical peeling approach (2020), doi:10.1088/1748-3190/ab72da
- Highly Adaptable and Biocompatible Octopus-Like Adhesive Patches with Meniscus-Controlled Unfoldable 3D Microtips for Underwater Surface and Hairy Skin (2018), doi:10.1002/advs.201800100

Notes. Overlap: the bristle geometry itself is already carried by blk_tapered_rooted_hair_bristle_array and the pad_bristle family, and the closest library analogue for wet fibrils is blk_air_entrapping_underwater_mushroom_array; the genuinely new part is that here the hairs seal an internal valve rather than grip a substrate, which is a different placement rule for a brick (brush on the underside of a rigid boss, not on the touch face). Confidence is low because 2 um hairs cannot be FDM printed; only the hierarchical principle and the underwater gain numbers transfer, and the supporting figures quoted by Tramacere 2014 (structured surfaces +25% pull-off immersed, 20x better than flat underwater) come from other authors' moulded elastomer work, not from octopus tissue. A testable printed surrogate is a short-pitch TPU brush, 0.4-0.8 mm filaments, on a sealing face.
