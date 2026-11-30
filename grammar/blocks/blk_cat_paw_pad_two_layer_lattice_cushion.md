---
id: blk_cat_paw_pad_two_layer_lattice_cushion
name: Cat paw pad two-layer lattice cushion
organism: Felis catus (domestic cat), copied in a printed boot insole
structure: 'A two-layer pad: a dermal layer encompassing a subcutaneous layer of adipose
  tissue with viscoelastic behaviour, copied as a solid outer shell over a midsole
  filled with a triply periodic minimal surface lattice (Gyroid and Diamond topologies
  chosen after uniaxial compression tests on four cubic TPMS types), the lattice pores
  filled with shear thickening fluid.'
function: In the animal it attenuates ground impact and dissipates energy under the
  paw; in the printed copy it lowers the peak ground reaction force of a paratrooper
  landing, by 15.5% against standard issue boots at an 80 cm drop.
mechanism: The tougher skin carries and spreads the load laterally and stops the compliant
  core from bulging away, so the core stays in near-plane-strain compression and dissipates
  by viscoelastic flow. The lattice sets the compliance and the volume that can deform;
  the shear-thickening infill adds rate-dependent stiffening, so the pad is soft under
  slow placement and firm under impact from one passive geometry.
bio_scale_mm:
- 15.0
- 50.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Bionic cushion sole with cat-paw-pad skin over Gyroid/Diamond TPMS midsole with
  shear thickening fluid filling, fabricated by additive manufacturing (specific filament/resin
  process not stated in the abstract), Xiao 2022
actuation:
- passive
parameters:
- name: lattice layer thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: the best-performing configuration in the abstract is a 1.5 mm thick Gyroid;
    the 1.5 mm figure is quoted as reported and its exact reading (layer vs feature
    size) is ambiguous in the abstract
- name: TPMS topology
  min: null
  max: null
  unit: discrete
  note: Gyroid and Diamond selected over two other cubic topologies by uniaxial compression
    testing
- name: outer skin thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: design range for the dermis analogue; not reported
- name: pad footprint
  min: 20
  max: 60
  unit: mm
  note: brick scale, not the insole scale of the printed part
- name: infill fill fraction
  min: null
  max: null
  unit: percent
  note: not stated in the abstract
- name: test drop height
  min: 400
  max: 800
  unit: mm
  note: the two impact heights used to rank five sole designs
- name: core durometer
  min: null
  max: null
  unit: Shore A
  note: not reported; TPU 95A is the project default and would be stiffer than adipose
    tissue
references:
- doi: 10.3390/polym14163270
  arxiv: null
  title: A 3D-Printed Sole Design Bioinspired by Cat Paw Pad and Triply Periodic Minimal
    Surface for Improving Paratrooper Landing Protection
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- wipe
- grasp
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: same construction family as the interlacing-lattice card from this
  seed (that one is damping, this one is rate-dependent cushioning), and an internal-structure
  upgrade of pad_plain. The abstract says only ''additive manufacturing'', so I put
  the print in other_print_evidence rather than infer FDM. Shear thickening fluid
  is a non-mechanical additive that the curator may reject under promotion criterion
  2; the shell-over-lattice works dry and is the part worth templating. bio_scale_mm
  [15,50] is an estimate for the whole pad - the paper reports no cat dimensions.
  print_scale_mm chosen as a fingertip patch: the printed part was insole-scale, so
  only the layer thickness, the topology choice and the skin-over-core stacking transfer
  to a 5-150 mm brick.'
provenance:
  query: cat paw pad mechanics
  seed: s054
  source: crossref
  worker: s054
  batch: 1
---

# Cat paw pad two-layer lattice cushion

Organism: Felis catus (domestic cat), copied in a printed boot insole.

Structure. A two-layer pad: a dermal layer encompassing a subcutaneous layer of adipose tissue with viscoelastic behaviour, copied as a solid outer shell over a midsole filled with a triply periodic minimal surface lattice (Gyroid and Diamond topologies chosen after uniaxial compression tests on four cubic TPMS types), the lattice pores filled with shear thickening fluid.

Function. In the animal it attenuates ground impact and dissipates energy under the paw; in the printed copy it lowers the peak ground reaction force of a paratrooper landing, by 15.5% against standard issue boots at an 80 cm drop.

Mechanism. The tougher skin carries and spreads the load laterally and stops the compliant core from bulging away, so the core stays in near-plane-strain compression and dissipates by viscoelastic flow. The lattice sets the compliance and the volume that can deform; the shear-thickening infill adds rate-dependent stiffening, so the pad is soft under slow placement and firm under impact from one passive geometry.

Scale: organism 15 to 50 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Bionic cushion sole with cat-paw-pad skin over Gyroid/Diamond TPMS midsole with shear thickening fluid filling, fabricated by additive manufacturing (specific filament/resin process not stated in the abstract), Xiao 2022

References:
- A 3D-Printed Sole Design Bioinspired by Cat Paw Pad and Triply Periodic Minimal Surface for Improving Paratrooper Landing Protection (2022), doi:10.3390/polym14163270

Notes. Overlap: same construction family as the interlacing-lattice card from this seed (that one is damping, this one is rate-dependent cushioning), and an internal-structure upgrade of pad_plain. The abstract says only 'additive manufacturing', so I put the print in other_print_evidence rather than infer FDM. Shear thickening fluid is a non-mechanical additive that the curator may reject under promotion criterion 2; the shell-over-lattice works dry and is the part worth templating. bio_scale_mm [15,50] is an estimate for the whole pad - the paper reports no cat dimensions. print_scale_mm chosen as a fingertip patch: the printed part was insole-scale, so only the layer thickness, the topology choice and the skin-over-core stacking transfer to a 5-150 mm brick.
