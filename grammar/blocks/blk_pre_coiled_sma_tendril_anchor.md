---
id: blk_pre_coiled_sma_tendril_anchor
name: Pre-coiled SMA tendril anchor
organism: Tendril-bearing climbers - Pisum sativum (leaflet tendrils), Lathyrus aphaca,
  Solanum jasminoides and Tropaeolum (petiole tendrils), Vitis (stem tendrils), Parthenocissus
  (adventitious roots) - mimicked as a robot tendril
structure: A slender tapered lateral organ (modified leaf, stem, petiole or root)
  that coils on itself, in the robot version a pre-coiled shape-memory-alloy wire
  mounted laterally on the backbone; the plant tendril is a hollow tapered tube with
  an incompressible pith core, symmetrically placed vascular bundles, a compressing
  cortex sheath and an elastic epidermis.
function: Reaches out from a very thin stem, finds a nearby support, and clamps it,
  so the plant can trade self-support for anchorage to the environment.
mechanism: Coiling stores strain energy, so the organ springs back around a support
  and grips it without continuous power. On a thin backbone a single environmental
  anchor decouples bending distal to it from the proximal part, which lets the tip
  reach a much higher curvature and view a target that an unconstrained stem physically
  cannot reach. Commonalities across unrelated tendril lineages are tapering in girth,
  stiffness increasing toward the base, and circumnutation of the searching tip; the
  same taper-plus-stiffness-gradient logic applies to a printed searcher arm.
bio_scale_mm:
- 30.0
- 250.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- passive
- tendon
parameters:
- name: coil free diameter
  min: null
  max: null
  unit: mm
  note: sets the support size the tendril clamps; not stated in the text read
- name: number of engaged coils
  min: null
  max: null
  unit: count
  note: governs grip wrap and recovery force
- name: tendril length
  min: 30
  max: 150
  unit: mm
  note: design proposal for a brick-mounted searcher arm
- name: base-to-tip taper ratio
  min: null
  max: null
  unit: null
  note: reported as a universal tendril commonality, no number given
- name: standoff from backbone
  min: null
  max: null
  unit: mm
  note: mounting geometry that sets reach of the anchor
- name: pre-coil wire diameter
  min: null
  max: null
  unit: mm
  note: SMA pre-coil actuator, gauge not stated in the text read
- name: backbone length to diameter ratio
  min: 100
  max: null
  unit: null
  note: 'Gallentine et al.: thin continuum stems over 1 m long with L/D of 100 or
    more'
- name: anchor pull-out force
  min: null
  max: null
  unit: N
  note: not quantified in the text read
references:
- doi: 10.3389/frobt.2020.00118
  arxiv: null
  title: 'Searching and Intertwining: Climbing Plants and GrowBots'
  year: 2020
  resolved: true
- doi: 10.1088/1748-3190/ab7416
  arxiv: null
  title: 'Taking inspiration from climbing plants: methodologies and benchmarks -
    a review'
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- lock
- adhere
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: heavy - blk_pre_stretched_bilayer_self_coiling_tendril, blk_printed_pre_coiled_bilayer_strip,
  blk_passion_flower_tendril_thigmotropic_coil and blk_tendril_coil_spring_with_perversion
  already cover a self-coiling tendril. Its distinct value is the FUNCTION: an anchor
  that stabilises a long thin compliant member so the distal end can bend harder,
  which is exactly the argument for a tendril brick on a cobot finger that hangs off
  a rail. Actuator is SMA wire (an insert, not printed), hence confidence 0.45; a
  printed pre-coiled TPU strip is the FDM-routable substitute and is already in the
  library. Gallentine et al. name Vidoni et al. 2013 and 2015 as the first SMA robotic
  searcher tendrils - not citable here because I did not see those abstracts, but
  a follow-up seed should. The same paper also reports that intertwining several thin
  stems into a braid lets them bridge gaps no single stem could cross (bending stiffness
  rises with the second moment of area of the bundled stems and their contact spacing);
  I did not make it a card because it collides with the layer-jamming and beaded-string
  bricks, but it is a real stiffness-switching lead. Full text read, cut at 20k characters
  before the hardware section, so all robot dimensions are missing.'
provenance:
  query: climbing plant hooks attachment mechanics
  seed: r122
  source: openalex
  worker: r122
  batch: 2
---

# Pre-coiled SMA tendril anchor

Organism: Tendril-bearing climbers - Pisum sativum (leaflet tendrils), Lathyrus aphaca, Solanum jasminoides and Tropaeolum (petiole tendrils), Vitis (stem tendrils), Parthenocissus (adventitious roots) - mimicked as a robot tendril.

Structure. A slender tapered lateral organ (modified leaf, stem, petiole or root) that coils on itself, in the robot version a pre-coiled shape-memory-alloy wire mounted laterally on the backbone; the plant tendril is a hollow tapered tube with an incompressible pith core, symmetrically placed vascular bundles, a compressing cortex sheath and an elastic epidermis.

Function. Reaches out from a very thin stem, finds a nearby support, and clamps it, so the plant can trade self-support for anchorage to the environment.

Mechanism. Coiling stores strain energy, so the organ springs back around a support and grips it without continuous power. On a thin backbone a single environmental anchor decouples bending distal to it from the proximal part, which lets the tip reach a much higher curvature and view a target that an unconstrained stem physically cannot reach. Commonalities across unrelated tendril lineages are tapering in girth, stiffness increasing toward the base, and circumnutation of the searching tip; the same taper-plus-stiffness-gradient logic applies to a printed searcher arm.

Scale: organism 30 to 250 mm; proposed brick 40 to 120 mm.

References:
- Searching and Intertwining: Climbing Plants and GrowBots (2020), doi:10.3389/frobt.2020.00118
- Taking inspiration from climbing plants: methodologies and benchmarks - a review (2020), doi:10.1088/1748-3190/ab7416

Notes. Overlap: heavy - blk_pre_stretched_bilayer_self_coiling_tendril, blk_printed_pre_coiled_bilayer_strip, blk_passion_flower_tendril_thigmotropic_coil and blk_tendril_coil_spring_with_perversion already cover a self-coiling tendril. Its distinct value is the FUNCTION: an anchor that stabilises a long thin compliant member so the distal end can bend harder, which is exactly the argument for a tendril brick on a cobot finger that hangs off a rail. Actuator is SMA wire (an insert, not printed), hence confidence 0.45; a printed pre-coiled TPU strip is the FDM-routable substitute and is already in the library. Gallentine et al. name Vidoni et al. 2013 and 2015 as the first SMA robotic searcher tendrils - not citable here because I did not see those abstracts, but a follow-up seed should. The same paper also reports that intertwining several thin stems into a braid lets them bridge gaps no single stem could cross (bending stiffness rises with the second moment of area of the bundled stems and their contact spacing); I did not make it a card because it collides with the layer-jamming and beaded-string bricks, but it is a real stiffness-switching lead. Full text read, cut at 20k characters before the hardware section, so all robot dimensions are missing.
