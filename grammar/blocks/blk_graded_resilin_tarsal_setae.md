---
id: blk_graded_resilin_tarsal_setae
name: Graded resilin tarsal setae
organism: Coccinella septempunctata (seven-spot ladybird)
structure: 'The hairy tarsal adhesive pad carries two setal types, spatula-tipped
  distally and pointed elsewhere, 50-80 um long with tips about 2.0-2.2 um wide. Each
  seta is a composite shaft: the distal 0-15.5 um is resilin-dominated and soft, a
  transition zone runs to 26.5 um, and the base is stiff sclerotized cuticle, with
  a second dorso-ventral gradient putting more resilin on the substrate-facing side.'
function: The array makes intimate contact with rough substrate so the beetle can
  attach on smooth, rough and wet surfaces, and it must survive many attachment cycles
  without wearing.
mechanism: 'Compliance is graded along the shaft instead of uniform: the soft tip
  flattens and wets into surface asperities to grow real contact area, while the stiff
  middle and base carry the load and stop neighbouring setae from buckling and clumping.
  Detachment stress is spread along the stiff shanks, and the resilient tips resist
  abrasion.'
bio_scale_mm:
- 0.05
- 0.08
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: setal_length
  min: 0.05
  max: 0.08
  unit: mm
  note: 'source: about 50 um proximally in the pad rising to about 80 um distally;
    printed brick scales this up 30-100x'
- name: setal_tip_diameter
  min: 0.002
  max: 0.0022
  unit: mm
  note: fresh 2.2 +/- 0.3 um, dried 2.0 +/- 0.1 um, measured 5 um from tip; below
    FDM resolution, printed as a flared tip of comparable relative width
- name: soft_tip_zone_from_tip
  min: 0.0
  max: 0.0155
  unit: mm
  note: region where median Young's modulus is 1.2 +/- 0.3 MPa (resilin-dominated)
- name: transition_zone_from_tip
  min: 0.0155
  max: 0.0265
  unit: mm
  note: median modulus 2.43 +/- 1.9 GPa
- name: stiff_base_modulus
  min: 6.8
  max: 6.8
  unit: GPa
  note: fresh basal material, +/- 1.2 GPa; modulus ratio tip-to-base about 5700
- name: printed_fibril_height
  min: 1.5
  max: 6.0
  unit: mm
  note: 'proposal only, not from source: tallest stable free-standing TPU fibril on
    a 0.4 mm nozzle'
- name: printed_fibril_base_diameter
  min: 0.6
  max: 2.0
  unit: mm
  note: proposal only, not from source
- name: fibril_pitch
  min: 1.5
  max: 4.0
  unit: mm
  note: proposal only; must stay sparse enough that fibrils do not fuse in the print
references:
- doi: 10.1038/ncomms2576
  arxiv: null
  title: Evidence for a material gradient in the adhesive tarsal setae of the ladybird
    beetle Coccinella septempunctata
  year: 2013
  resolved: true
tags:
- conform
- adhere
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: fills the empty pad_bristle tip brick (family tip, status template,
  no source card per brief-01.md) and sits next to pad_scales for anisotropic-friction
  texture; it is NOT the snake-scale mechanism (this one is about a stiffness gradient
  along a fibril, not directional overlap). The 3000-plus-fold modulus ratio cannot
  be reproduced in one filament, so the printable idea is the geometry only: a flared/mushroom-tipped
  fibril array with a thin-walled soft tip zone, or a two-density lattice (solid core
  proximally, thin shell distally) if the template can vary wall thickness along the
  fibril. bio_scale_mm is the setal length because the source reports the pad only
  through 25 um image scale bars, never a pad length in mm. print_scale_mm [10,30]
  chosen as a fingertip pad patch carrying several mm-tall fibrils. IMPORTANT unit
  artifact: in the fetched full text the micro prefix was dropped in extraction, so
  every microscopic length printed there as ''mm'' (50 mm setae, 2.0 mm diameters,
  25 mm scale bars, 35 mm from tip, 1 mm indentation spacing) is micrometres; I converted
  to mm accordingly. No source in this seed printed this structure, so both evidence
  lists are empty.'
provenance:
  query: conformable gripper pad uneven surfaces
  seed: s060
  source: s2
  worker: s060
  batch: 1
---

# Graded resilin tarsal setae

Organism: Coccinella septempunctata (seven-spot ladybird).

Structure. The hairy tarsal adhesive pad carries two setal types, spatula-tipped distally and pointed elsewhere, 50-80 um long with tips about 2.0-2.2 um wide. Each seta is a composite shaft: the distal 0-15.5 um is resilin-dominated and soft, a transition zone runs to 26.5 um, and the base is stiff sclerotized cuticle, with a second dorso-ventral gradient putting more resilin on the substrate-facing side.

Function. The array makes intimate contact with rough substrate so the beetle can attach on smooth, rough and wet surfaces, and it must survive many attachment cycles without wearing.

Mechanism. Compliance is graded along the shaft instead of uniform: the soft tip flattens and wets into surface asperities to grow real contact area, while the stiff middle and base carry the load and stop neighbouring setae from buckling and clumping. Detachment stress is spread along the stiff shanks, and the resilient tips resist abrasion.

Scale: organism 0.05 to 0.08 mm; proposed brick 10 to 30 mm.

References:
- Evidence for a material gradient in the adhesive tarsal setae of the ladybird beetle Coccinella septempunctata (2013), doi:10.1038/ncomms2576

Notes. Overlap: fills the empty pad_bristle tip brick (family tip, status template, no source card per brief-01.md) and sits next to pad_scales for anisotropic-friction texture; it is NOT the snake-scale mechanism (this one is about a stiffness gradient along a fibril, not directional overlap). The 3000-plus-fold modulus ratio cannot be reproduced in one filament, so the printable idea is the geometry only: a flared/mushroom-tipped fibril array with a thin-walled soft tip zone, or a two-density lattice (solid core proximally, thin shell distally) if the template can vary wall thickness along the fibril. bio_scale_mm is the setal length because the source reports the pad only through 25 um image scale bars, never a pad length in mm. print_scale_mm [10,30] chosen as a fingertip pad patch carrying several mm-tall fibrils. IMPORTANT unit artifact: in the fetched full text the micro prefix was dropped in extraction, so every microscopic length printed there as 'mm' (50 mm setae, 2.0 mm diameters, 25 mm scale bars, 35 mm from tip, 1 mm indentation spacing) is micrometres; I converted to mm accordingly. No source in this seed printed this structure, so both evidence lists are empty.
