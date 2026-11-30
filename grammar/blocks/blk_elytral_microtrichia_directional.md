---
id: blk_elytral_microtrichia_directional
name: Elytral microtrichia directional-friction interlock
organism: Harmonia axyridis (Asian ladybeetle)
structure: On the ventral face of the elytra the microtrichia change form continuously
  from the lateral to the medial edge, the folded zones of the hindwing carry fields
  on both faces, and the abdominal tergites alternate sparse and dense bands of angled
  hairs between segments.
function: It keeps the tightly folded hindwing stowed under the closed elytra at rest
  and anchors the fold against the abdomen, while still releasing almost instantly
  when the beetle flies.
mechanism: 'All hairs in a field lean the same way, so two such faces shear apart
  easily when slid one way and jam when slid the other: direction-dependent, self-locking
  friction. Opposing fields on elytron, wing and abdomen interdigitate like a fastener
  whose loops are tilted, giving holding force with no muscle activity and no separate
  catch. Density ramps and reversed bands let the abdomen flex while fixing which
  direction each part may move.'
bio_scale_mm:
- 5.0
- 8.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: setal pitch on elytral surface
  min: 30
  max: 30
  unit: mm
  note: 'Actually 30 µm (C. septempunctata, Du & Hao 2018); recorded here in um-compatible
    scale as 0.03 mm is below print resolution - use the printed pitch below. Correct
    unit is µm: value 30.'
- name: setal pitch (bio)
  min: 30
  max: 30
  unit: um
  note: Distance between adjacent setae on the elytral surface, C. septempunctata,
    Du & Hao 2018 (not measured on Harmonia)
- name: microtrichia tilt angle
  min: null
  max: null
  unit: deg
  note: Sun 2018 reports that different tilt directions cause the self-locking friction
    but gives no angle; sweep 20-70 deg in the template
- name: printed ridge pitch
  min: 0.4
  max: 1.6
  unit: mm
  note: 'Proposal: finest pitch a 0.4 mm FDM nozzle resolves reliably, i.e. 13-50x
    the bio pitch'
- name: density ramp across contact field
  min: null
  max: null
  unit: per mm
  note: Sparse-to-dense transition from the lateral to the medial elytral edge; source
    is qualitative, parameterise as a pitch ramp
- name: band period on abdomen
  min: null
  max: null
  unit: mm
  note: Cyclical sparse-to-dense change per segment in mid-abdomen; no number in the
    abstract
- name: holding contact length
  min: 3
  max: 8
  unit: mm
  note: Elytron/hindwing fold contact zone, estimated from elytron size, not reported
    by the source
references:
- doi: 10.3762/bjnano.9.75
  arxiv: null
  title: 'Effect of microtrichia on the interlocking mechanism in the Asian ladybeetle,
    Harmonia axyridis (Coleoptera: Coccinellidae)'
  year: 2018
  resolved: true
- doi: 10.3390/nano8090667
  arxiv: null
  title: Investigation on Microstructure of Beetle Elytra and Energy Absorption Properties
    of Bio-Inspired Honeycomb Thin-Walled Structure under Axial Dynamic Crushing
  year: 2018
  resolved: true
- doi: 10.1098/rsbl.2022.0559
  arxiv: null
  title: 'Beetle elytra: evolution, modifications and biological functions'
  year: 2023
  resolved: true
tags:
- lock
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: same physics as blk_snake_scale / pad_scales (anisotropic friction),
  but this is a stow-and-hold lock inside a cover rather than a locomotion sole, and
  it adds an arthropod reference for tilted-hair interlocking with a density gradient.
  No source printed this. bio_scale_mm [5, 8] mm is an estimate for a ladybeetle elytron
  - neither Sun 2018 nor Du & Hao 2018 report appendage size. print_scale_mm chosen
  as a stow/clasp plate or pad insert on a fingertip. Main doubt: FDM cannot reach
  30 µm hairs, so the brick reproduces the directional-holding effect at 13-50x scale,
  not the geometry.'
provenance:
  query: beetle elytra locking microstructure
  seed: s021
  source: openalex
  worker: s021
  batch: 1
---

# Elytral microtrichia directional-friction interlock

Organism: Harmonia axyridis (Asian ladybeetle).

Structure. On the ventral face of the elytra the microtrichia change form continuously from the lateral to the medial edge, the folded zones of the hindwing carry fields on both faces, and the abdominal tergites alternate sparse and dense bands of angled hairs between segments.

Function. It keeps the tightly folded hindwing stowed under the closed elytra at rest and anchors the fold against the abdomen, while still releasing almost instantly when the beetle flies.

Mechanism. All hairs in a field lean the same way, so two such faces shear apart easily when slid one way and jam when slid the other: direction-dependent, self-locking friction. Opposing fields on elytron, wing and abdomen interdigitate like a fastener whose loops are tilted, giving holding force with no muscle activity and no separate catch. Density ramps and reversed bands let the abdomen flex while fixing which direction each part may move.

Scale: organism 5 to 8 mm; proposed brick 20 to 50 mm.

References:
- Effect of microtrichia on the interlocking mechanism in the Asian ladybeetle, Harmonia axyridis (Coleoptera: Coccinellidae) (2018), doi:10.3762/bjnano.9.75
- Investigation on Microstructure of Beetle Elytra and Energy Absorption Properties of Bio-Inspired Honeycomb Thin-Walled Structure under Axial Dynamic Crushing (2018), doi:10.3390/nano8090667
- Beetle elytra: evolution, modifications and biological functions (2023), doi:10.1098/rsbl.2022.0559

Notes. Overlap: same physics as blk_snake_scale / pad_scales (anisotropic friction), but this is a stow-and-hold lock inside a cover rather than a locomotion sole, and it adds an arthropod reference for tilted-hair interlocking with a density gradient. No source printed this. bio_scale_mm [5, 8] mm is an estimate for a ladybeetle elytron - neither Sun 2018 nor Du & Hao 2018 report appendage size. print_scale_mm chosen as a stow/clasp plate or pad insert on a fingertip. Main doubt: FDM cannot reach 30 µm hairs, so the brick reproduces the directional-holding effect at 13-50x scale, not the geometry.
