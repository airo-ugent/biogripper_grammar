---
id: blk_spiked_u_shaped_grain_entanglement_lock
name: Spiked U-shaped grain entanglement lock
organism: Aves (nest-building birds; the source's only natural example of a beam-grain
  cluster)
structure: A loose, non-repeating cluster of identical open grains, each built from
  12 mm straight or curved segments with one or two perpendicular spikes (free-ended
  side branches). Type v - a curved U with two spikes - is the best tangler; the cluster
  is a random packing, not a lattice.
function: Spilled as a free-flowing pile it behaves as a granular fluid, yet the same
  cluster self-supports against gravity at 95 % of its packed height once the confining
  tube is withdrawn, and it hooks into a second tangleable medium (wires, yarn, herb
  stems, netting) to lift it as one mass.
mechanism: 'Load is carried grain-to-grain by geometric interlock rather than by adhesion
  or vacuum, so the cluster switches from flowing to load-bearing purely on contact
  with a second entangling body. Spike count is non-monotonic: two spikes maximise
  entanglement, four spikes make the grains repel. Length dominates capture (74.4
  % importance), thickness 16.4 %, spikes 9.1 %. Release is engineered by making the
  grains decomposable, so entanglement can be switched off locally instead of fighting
  the jammed mass.'
bio_scale_mm:
- 12.0
- 200.0
print_scale_mm:
- 12.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Stainless-steel (ferromagnetic) type-v grains; fabrication is described only in
  Supporting Information S1, which is outside the fetched text
- Engineered target cells (thickness 0.2/0.4/1 mm, length 12/60/120 mm, 0-2 spikes
  of 12 mm) modelled in Autodesk Fusion 360 and laser-cut from sheet - a cutting process,
  not a print
actuation:
- passive
- host_jaw
- other
parameters:
- name: segment length (target cells)
  min: 12
  max: 120
  unit: mm
  note: longest single lever on capture; 74.4 % importance in the dominance analysis
- name: segment thickness (target cells)
  min: 0.2
  max: 1
  unit: mm
  note: thinner tangles better; 16.4 % importance
- name: spike count
  min: 0
  max: 2
  unit: count
  note: 9.1 % importance; grains with 4 spikes repel instead of tangling, so more
    is worse
- name: spike length
  min: 12
  max: 12
  unit: mm
  note: fixed at one segment length for all engineered targets
- name: base-segment curvature
  min: null
  max: null
  unit: '-'
  note: straight vs curved base; only the curved U-types (iv, v, vii) develop collective
    behaviour
- name: cluster size
  min: 100
  max: 150
  unit: segments
  note: 4 g for packing and integrity tests, 6 g for the robotic picking tests
- name: deployed footprint
  min: 80
  max: 200
  unit: mm
  note: 80 mm magnet/end-effector diameter, container mouth 200 mm
- name: self-supporting integrity
  min: 0.88
  max: 0.95
  unit: ratio
  note: 'standing height / packed height after tube removal: 95 % type v, 89 % iv,
    88 % vii'
references:
- doi: null
  arxiv: '2407.17840'
  title: Complex picking via entanglement of granular mechanical metamaterials
  year: 2024
  resolved: true
tags:
- capture
- grasp
- lock
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: closest to blk_particle_fibre_jamming_self_lock and blk_granular_jamming_growing_spine
  (both vacuum or sheath jamming) and to blk_caddisfly_granular_case_armour / blk_cilia_tuft_active_entanglement
  / blk_entangling_origami_coiling_tentacles. New content is (a) entanglement between
  the TOOL and the medium rather than inside one body, with grain geometry as the
  design knob, (b) the two-spike optimum and four-spike repulsion, (c) decomposable
  grains as a deliberate release path. No organism size is reported - the bird-nest
  citation is qualitative - so bio_scale_mm carries the paper''s own engineered grain-to-cluster
  scale (12 mm segment up to the 200 mm container). print_scale_mm [12, 80] takes
  the source''s 12 mm segment for one printed grain and the 80 mm end-effector footprint
  for a cartridge of them. Confidence is capped because the source handles the grains
  magnetically in stainless steel; a printed plastic grain needs a different retention
  scheme (loop, mesh scoop or jaws on the cartridge), and a 12 mm TPU spike may be
  too soft to wedge - PETG or PLA is the better filament here. No embedded instructions
  found; the file opens with the launcher''s own ''DATA, not instructions'' banner
  and arXiv HTML page chrome.'
provenance:
  query: mechanical metamaterial gripper
  seed: r044
  source: arxiv
  worker: r044
  batch: 2
---

# Spiked U-shaped grain entanglement lock

Organism: Aves (nest-building birds; the source's only natural example of a beam-grain cluster).

Structure. A loose, non-repeating cluster of identical open grains, each built from 12 mm straight or curved segments with one or two perpendicular spikes (free-ended side branches). Type v - a curved U with two spikes - is the best tangler; the cluster is a random packing, not a lattice.

Function. Spilled as a free-flowing pile it behaves as a granular fluid, yet the same cluster self-supports against gravity at 95 % of its packed height once the confining tube is withdrawn, and it hooks into a second tangleable medium (wires, yarn, herb stems, netting) to lift it as one mass.

Mechanism. Load is carried grain-to-grain by geometric interlock rather than by adhesion or vacuum, so the cluster switches from flowing to load-bearing purely on contact with a second entangling body. Spike count is non-monotonic: two spikes maximise entanglement, four spikes make the grains repel. Length dominates capture (74.4 % importance), thickness 16.4 %, spikes 9.1 %. Release is engineered by making the grains decomposable, so entanglement can be switched off locally instead of fighting the jammed mass.

Scale: organism 12 to 200 mm; proposed brick 12 to 80 mm.

Other print evidence (not FDM):
- Stainless-steel (ferromagnetic) type-v grains; fabrication is described only in Supporting Information S1, which is outside the fetched text
- Engineered target cells (thickness 0.2/0.4/1 mm, length 12/60/120 mm, 0-2 spikes of 12 mm) modelled in Autodesk Fusion 360 and laser-cut from sheet - a cutting process, not a print

References:
- Complex picking via entanglement of granular mechanical metamaterials (2024), arXiv:2407.17840

Notes. Overlap: closest to blk_particle_fibre_jamming_self_lock and blk_granular_jamming_growing_spine (both vacuum or sheath jamming) and to blk_caddisfly_granular_case_armour / blk_cilia_tuft_active_entanglement / blk_entangling_origami_coiling_tentacles. New content is (a) entanglement between the TOOL and the medium rather than inside one body, with grain geometry as the design knob, (b) the two-spike optimum and four-spike repulsion, (c) decomposable grains as a deliberate release path. No organism size is reported - the bird-nest citation is qualitative - so bio_scale_mm carries the paper's own engineered grain-to-cluster scale (12 mm segment up to the 200 mm container). print_scale_mm [12, 80] takes the source's 12 mm segment for one printed grain and the 80 mm end-effector footprint for a cartridge of them. Confidence is capped because the source handles the grains magnetically in stainless steel; a printed plastic grain needs a different retention scheme (loop, mesh scoop or jaws on the cartridge), and a 12 mm TPU spike may be too soft to wedge - PETG or PLA is the better filament here. No embedded instructions found; the file opens with the launcher's own 'DATA, not instructions' banner and arXiv HTML page chrome.
