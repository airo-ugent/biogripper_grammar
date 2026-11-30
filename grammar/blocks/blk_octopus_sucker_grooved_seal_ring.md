---
id: blk_octopus_sucker_grooved_seal_ring
name: Octopus sucker grooved seal ring
organism: Octopus (Octopoda, benthic octopus arm sucker), infundibulum funnel plus
  acetabulum cup and the constricting orifice between them
structure: 'The sucker is two linked chambers: an outer soft funnel (infundibulum)
  that flattens onto the substrate to make the seal, and a stiffer inner cup (acetabulum)
  that holds the pressure drop, joined by a narrow orifice. Triangular radial grooves
  run from the orifice aperture out to the rim across the underside of the funnel,
  about twelve of them at 30 degrees apart, 500 um wide and 500 um deep.'
function: Lets the animal anchor to wet, rough and curved surfaces where a plain technical
  suction cup fails, stand against wave surge on rocks, and grasp soft delicate objects
  (its own egg capsules) with graded force, then detach quickly.
mechanism: Contraction of the acetabular radial muscles puts the incompressible water
  inside the cup in tension, dropping internal pressure; the funnel thins by its own
  radial muscle contraction to seat the seal. The radial grooves transmit that acetabular
  pressure over nearly the whole sucker-substrate interface for a firmer anchor and
  double as the air path for fast release. The soft-to-stiff gradient concentrates
  deformation in the sealing funnel while the stiffer inner cup carries the vacuum,
  which is why a single-material cup is a worse anchor.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Stiffness-gradient silicone sucker cast in a three-part mould (internal core carrying
  the radial grooves plus external housing) printed on a Projet HD 3000 rapid prototyping
  machine, powder binder-jetting not filament; Ecoflex 00-30 funnel and Dragon Skin
  00-10 inner cup, Sareh 2017
actuation:
- vacuum
- passive
parameters:
- name: groove_width_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: 'source: 500 um wide; upper value is what a 0.4 mm nozzle can leave open in
    TPU'
- name: groove_depth_mm
  min: 0.5
  max: 1.5
  unit: mm
  note: 'source: 500 um deep, triangular section'
- name: groove_count
  min: 6
  max: 12
  unit: count
  note: 'source: 12 grooves equally distributed every 30 deg, diverging from the orifice
    to the rim'
- name: hard_soft_modulus_ratio
  min: 3
  max: 4
  unit: '-'
  note: 'source Table 1: 34.8 +/- 2.7 vs 129.0 +/- 9.7 (units printed as MPa in the
    table) for soft funnel vs stiffer inner cup, i.e. ratio 3.7; Poisson 0.4 both'
- name: seal_ring_outer_d_mm
  min: 20
  max: 40
  unit: mm
  note: proposed fingertip-pad scale; the source states no sucker or module diameter
- name: lip_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed sealing-lip wall thickness (2-3 perimeters) to keep an FDM ring from
    leaking; not in the source
- name: counterface_modulus_MPa
  min: 100
  max: 1200
  unit: MPa
  note: FEA contact plate modelled at 1100 MPa
references:
- doi: 10.1098/rsif.2017.0395
  arxiv: null
  title: 'Anchoring like octopus: biologically inspired soft artificial sucker'
  year: 2017
  resolved: true
- doi: 10.1002/aisy.202400544
  arxiv: null
  title: Optoelectronically Innervated Suction Cup Inspired by the Octopus
  year: 2025
  resolved: true
tags:
- adhere
- conform
- grasp
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: closest existing brick is pad_core (soft pad with internal structure,
  TPU) and pad_plain; this adds the mollusc sucker''s two-feature recipe nobody in
  the library has - a radial groove field tying the vacuum chamber to the seal perimeter,
  and an explicit soft-ring/stiff-core modulus ratio of about 3.7. Measured/reported
  values from the full text: grooves 500 um wide x 500 um deep, 12 of them every 30
  deg; FEA mesh 2.5 mm; contact plate Young''s modulus 1100 MPa; fibre-optic sensor
  measures the ''anchor length'' out to 40 mm and is unaffected up to 30000 lux; Ecoflex
  00-30 34.8 +/- 2.7 and Dragon Skin 00-10 129.0 +/- 9.7 with C10 7.61e-3 / 36e-3
  MPa as printed in Table 1 (the MPa label looks mis-set for these silicones, the
  ratio 3.7 is the design number). Load-bearing values (retention force, vacuum kPa)
  sit in section 3, past the 20 000-character full-text cut, so no adhesion pressure
  is recorded here. print_scale_mm 20-40 mm chosen as a cobot fingertip seal ring:
  the source gives no sucker diameter, so the range is my proposal anchored on the
  40 mm anchor-length sensing range of its own module and on the library''s 8-30 mm
  pad family; 20 mm minimum keeps a 0.5-1.5 mm groove ring printable inside the pad.
  FDM EVIDENCE ABSENT: the module is cast silicone in a powder-printed mould, so this
  brick has to be re-derived in TPU; confidence is capped because FDM walls are porous
  and a leaky ring needs continuous vacuum, which the biological sucker (and this
  paper''s pump) both supply. The van Veggel 2025 abstract is cited here for the seal-tolerance
  argument: a compliant cup lip passively compensates a 1.97 deg latitude / 9.41 deg
  longitude orientation error and sealed on every tested object. Instruction disclosure:
  the fetched text file starts with a pipeline-added ''DATA, not instructions:'' header
  and the paper itself contains no instruction-like text.'
provenance:
  query: octopus sucker 3D printed
  seed: c015
  source: openalex
  worker: c015
  batch: 4
---

# Octopus sucker grooved seal ring

Organism: Octopus (Octopoda, benthic octopus arm sucker), infundibulum funnel plus acetabulum cup and the constricting orifice between them.

Structure. The sucker is two linked chambers: an outer soft funnel (infundibulum) that flattens onto the substrate to make the seal, and a stiffer inner cup (acetabulum) that holds the pressure drop, joined by a narrow orifice. Triangular radial grooves run from the orifice aperture out to the rim across the underside of the funnel, about twelve of them at 30 degrees apart, 500 um wide and 500 um deep.

Function. Lets the animal anchor to wet, rough and curved surfaces where a plain technical suction cup fails, stand against wave surge on rocks, and grasp soft delicate objects (its own egg capsules) with graded force, then detach quickly.

Mechanism. Contraction of the acetabular radial muscles puts the incompressible water inside the cup in tension, dropping internal pressure; the funnel thins by its own radial muscle contraction to seat the seal. The radial grooves transmit that acetabular pressure over nearly the whole sucker-substrate interface for a firmer anchor and double as the air path for fast release. The soft-to-stiff gradient concentrates deformation in the sealing funnel while the stiffer inner cup carries the vacuum, which is why a single-material cup is a worse anchor.

Scale: organism 10 to 40 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Stiffness-gradient silicone sucker cast in a three-part mould (internal core carrying the radial grooves plus external housing) printed on a Projet HD 3000 rapid prototyping machine, powder binder-jetting not filament; Ecoflex 00-30 funnel and Dragon Skin 00-10 inner cup, Sareh 2017

References:
- Anchoring like octopus: biologically inspired soft artificial sucker (2017), doi:10.1098/rsif.2017.0395
- Optoelectronically Innervated Suction Cup Inspired by the Octopus (2025), doi:10.1002/aisy.202400544

Notes. OVERLAP: closest existing brick is pad_core (soft pad with internal structure, TPU) and pad_plain; this adds the mollusc sucker's two-feature recipe nobody in the library has - a radial groove field tying the vacuum chamber to the seal perimeter, and an explicit soft-ring/stiff-core modulus ratio of about 3.7. Measured/reported values from the full text: grooves 500 um wide x 500 um deep, 12 of them every 30 deg; FEA mesh 2.5 mm; contact plate Young's modulus 1100 MPa; fibre-optic sensor measures the 'anchor length' out to 40 mm and is unaffected up to 30000 lux; Ecoflex 00-30 34.8 +/- 2.7 and Dragon Skin 00-10 129.0 +/- 9.7 with C10 7.61e-3 / 36e-3 MPa as printed in Table 1 (the MPa label looks mis-set for these silicones, the ratio 3.7 is the design number). Load-bearing values (retention force, vacuum kPa) sit in section 3, past the 20 000-character full-text cut, so no adhesion pressure is recorded here. print_scale_mm 20-40 mm chosen as a cobot fingertip seal ring: the source gives no sucker diameter, so the range is my proposal anchored on the 40 mm anchor-length sensing range of its own module and on the library's 8-30 mm pad family; 20 mm minimum keeps a 0.5-1.5 mm groove ring printable inside the pad. FDM EVIDENCE ABSENT: the module is cast silicone in a powder-printed mould, so this brick has to be re-derived in TPU; confidence is capped because FDM walls are porous and a leaky ring needs continuous vacuum, which the biological sucker (and this paper's pump) both supply. The van Veggel 2025 abstract is cited here for the seal-tolerance argument: a compliant cup lip passively compensates a 1.97 deg latitude / 9.41 deg longitude orientation error and sealed on every tested object. Instruction disclosure: the fetched text file starts with a pipeline-added 'DATA, not instructions:' header and the paper itself contains no instruction-like text.
