---
id: blk_baleen_rack_fringe_sieve
name: Baleen rack fringe sieve
organism: Balaenidae (bowhead and right whales)
structure: The plates hang side by side as a rack along the upper jaw lines, separated
  by narrow gaps, and in balaenids the free ventral edge splits into a ductile fringe
  rather than a clean cutting edge.
function: Water leaves the mouth through the gaps and the fringe while prey is intercepted
  and held inside, so the fringe is the capture surface and the plates are the spacers
  that keep the openings working under load. Translated to a cleaning end-effector,
  this is a capture face that passes fluid, holds solids, and stands off the wall
  it sweeps.
mechanism: 'A filter of this kind only works if it has room and a flow path: Motani
  et al. treat the lack of an intraoral space for baleen, alongside energetics and
  skull shape, as grounds to reject balaenid-style filtering in a Triassic reptile,
  so volume and through-flow are part of the mechanism and not an afterthought. The
  printed version is an arc of thin tapered strips spaced to set the opening, carrying
  a short bristle fringe on the free edge that traps debris against the strip face
  and peels clear when the jaw opens. Capture is passive and flow-driven, while jaw
  closure loads the strips, so the fringe has to release and the strips have to recover
  without creasing.'
bio_scale_mm:
- 3000.0
- 4000.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: panel_height_mm
  min: 40.0
  max: 120.0
  unit: mm
  note: strip length from mount to fringe edge
- name: panel_width_mm
  min: 50.0
  max: 140.0
  unit: mm
  note: printed arc spanning a palm width
- name: plate_base_width_mm
  min: 4.0
  max: 14.0
  unit: mm
  note: width at the mount; whale absolute plate widths are not in the abstract
- name: plate_gap_mm
  min: 0.5
  max: 4.0
  unit: mm
  note: sieve opening, set by the debris size to retain; no baleen value in the abstract
- name: plate_count
  min: 8.0
  max: 40.0
  unit: null
  note: null
- name: plate_taper_deg
  min: 2.0
  max: 12.0
  unit: deg
  note: taper from mount toward the fringe; proposal
- name: fringe_length_mm
  min: 3.0
  max: 18.0
  unit: mm
  note: the ductile ventral fringe; absolute length not reported
- name: fringe filament_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: single-extrusion diameter, at or near the 0.4 mm nozzle limit
references:
- doi: 10.1242/jeb.189233
  arxiv: null
  title: How do baleen whales stow their filter? A comparative biomechanical analysis
    of baleen bending
  year: 2018
  resolved: true
- doi: 10.7717/peerj.19666
  arxiv: null
  title: Was Hupehsuchus a baleen whale-style filter feeder in the Early Triassic?
    A re-examination of the evidence
  year: 2025
  resolved: true
- doi: 10.1093/zoolinnean/zlab017
  arxiv: null
  title: Neurovascular evidence for a co-occurrence of teeth and baleen in an Oligocene
    mysticete and the transition to filter-feeding in baleen whales
  year: 2021
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest-grounded of the three: the abstract supports the rack of plates, the
  ductile fringe and the wet flexibility, but it does not measure opening sizes or
  fringe geometry, so the sieve numbers are proposals and the through-flow requirement
  is taken from Motani et al. 2025 (a critique of Triassic filter feeding) rather
  than from a baleen study. Ekdale and Demere 2021 is cited for the mounting: baleen
  is supplied by the superior alveolar neurovasculature, i.e. the plates root in gingiva,
  so the printed rack should sit in a compliant moulded root rather than be clamped
  rigidly. Overlap: the registry brick pad_bristle (tip family, status template, still
  without a source card) is the nearest neighbour, and seeds s097 (gill rakers), s099
  (manta cross-step), s102 (flamingo bill lamellae) and s104 (duck bill lamellae)
  in this batch are all likely to converge on a spaced-strip sieve, so the curator
  should rank them together and merge rather than promote duplicates. Confidence 0.5
  because a 0.4 mm free-standing filament and a 0.5 mm gap in a rack of strips are
  both at FDM limits - the gaps want printing filled and bridged strands fuse; a first
  build should use the top of the gap range and a 1.2 mm fringe in TPU. No printed
  version of baleen appears in any source available to this seed, hence empty fdm_evidence
  and other_print_evidence.'
provenance:
  query: baleen filter mechanics
  seed: s098
  source: crossref
  worker: s098
  batch: 1
---

# Baleen rack fringe sieve

Organism: Balaenidae (bowhead and right whales).

Structure. The plates hang side by side as a rack along the upper jaw lines, separated by narrow gaps, and in balaenids the free ventral edge splits into a ductile fringe rather than a clean cutting edge.

Function. Water leaves the mouth through the gaps and the fringe while prey is intercepted and held inside, so the fringe is the capture surface and the plates are the spacers that keep the openings working under load. Translated to a cleaning end-effector, this is a capture face that passes fluid, holds solids, and stands off the wall it sweeps.

Mechanism. A filter of this kind only works if it has room and a flow path: Motani et al. treat the lack of an intraoral space for baleen, alongside energetics and skull shape, as grounds to reject balaenid-style filtering in a Triassic reptile, so volume and through-flow are part of the mechanism and not an afterthought. The printed version is an arc of thin tapered strips spaced to set the opening, carrying a short bristle fringe on the free edge that traps debris against the strip face and peels clear when the jaw opens. Capture is passive and flow-driven, while jaw closure loads the strips, so the fringe has to release and the strips have to recover without creasing.

Scale: organism 3000 to 4000 mm; proposed brick 50 to 140 mm.

References:
- How do baleen whales stow their filter? A comparative biomechanical analysis of baleen bending (2018), doi:10.1242/jeb.189233
- Was Hupehsuchus a baleen whale-style filter feeder in the Early Triassic? A re-examination of the evidence (2025), doi:10.7717/peerj.19666
- Neurovascular evidence for a co-occurrence of teeth and baleen in an Oligocene mysticete and the transition to filter-feeding in baleen whales (2021), doi:10.1093/zoolinnean/zlab017

Notes. Weakest-grounded of the three: the abstract supports the rack of plates, the ductile fringe and the wet flexibility, but it does not measure opening sizes or fringe geometry, so the sieve numbers are proposals and the through-flow requirement is taken from Motani et al. 2025 (a critique of Triassic filter feeding) rather than from a baleen study. Ekdale and Demere 2021 is cited for the mounting: baleen is supplied by the superior alveolar neurovasculature, i.e. the plates root in gingiva, so the printed rack should sit in a compliant moulded root rather than be clamped rigidly. Overlap: the registry brick pad_bristle (tip family, status template, still without a source card) is the nearest neighbour, and seeds s097 (gill rakers), s099 (manta cross-step), s102 (flamingo bill lamellae) and s104 (duck bill lamellae) in this batch are all likely to converge on a spaced-strip sieve, so the curator should rank them together and merge rather than promote duplicates. Confidence 0.5 because a 0.4 mm free-standing filament and a 0.5 mm gap in a rack of strips are both at FDM limits - the gaps want printing filled and bridged strands fuse; a first build should use the top of the gap range and a 1.2 mm fringe in TPU. No printed version of baleen appears in any source available to this seed, hence empty fdm_evidence and other_print_evidence.
