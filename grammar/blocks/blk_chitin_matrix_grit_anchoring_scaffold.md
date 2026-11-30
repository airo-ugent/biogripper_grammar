---
id: blk_chitin_matrix_grit_anchoring_scaffold
name: Chitin-matrix grit anchoring scaffold
organism: Acanthopleura hirtosa (chiton tooth organic matrix)
structure: The hard phase of the tooth is precipitated inside a compliant organic
  framework built mainly of the polysaccharide alpha-chitin, which complexes the iron
  ions and sets where the first poorly ordered mineral, 6-line ferrihydrite in particles
  under 10 nm, appears. That framework persists as the scaffold that later transforms
  in place into magnetite and goethite rods, with two distinct ferrihydrite fronts
  bordering the magnetite in one mature tooth.
function: It lets a soft body carry the hardest animal biomineral exactly where the
  surface wears, and holds the hard phase so it does not flake off under repeated
  rasping loads. It also positions the mineral fronts, so stiffness lands where the
  tooth touches and nowhere else.
mechanism: A compliant high-surface-area matrix carries the load and nucleates hard
  particles on its own strands, so stiffness is added only where the surface works
  and stays bonded because the mineral forms inside the framework rather than being
  laid onto it. The transformation of a soft precursor into the hard phase in place
  locks the particles against pull-out. The printed analogue is a compliant tip whose
  near-surface open lattice traps loose or bound abrasive grains, so the grains do
  the cutting and the elastomer holds and refreshes them.
bio_scale_mm:
- 0.02
- 0.15
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: surface lattice cell size
  min: 0.8
  max: 3.0
  unit: mm
  note: printed stand-in for the organic framework; the biological features are nanometre-scale
- name: open porosity at wear face
  min: 20
  max: 70
  unit: '%'
  note: not reported by the source; proposal
- name: retained abrasive grain size
  min: 0.05
  max: 0.5
  unit: mm
  note: source only sizes the ferrihydrite precursor below 10 nm; grain range is my
    proposal
- name: hard fronts per tooth
  min: 2
  max: 2
  unit: count
  note: by the late developmental stage two distinct ferrihydrite regions border the
    magnetite (source)
- name: grit-bearing skin depth
  min: 1
  max: 4
  unit: mm
  note: thickness of the loaded layer over a compliant core
- name: matrix strand diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: minimum printable TPU 95A wall at 0.4 mm nozzle
references:
- doi: null
  arxiv: '1902.09637'
  title: Quantum magnetic imaging of iron biomineralisation in teeth of the chiton
    Acanthopleura hirtosa
  year: 2019
  resolved: true
tags:
- scrape
- wipe
- conform
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'This is the transferable idea in the paper for a cleaning gripper: a soft
  scaffold that holds hard particles, i.e. a grit-impregnated or grit-trapping TPU
  wiping face, which also serves the media-handling class (holding a loose abrasive
  or a cloth loaded with paste) and the debris-capture class (the same porosity traps
  removed particles). OVERLAP: nearest existing brick is pad_bristle (tip, template,
  no source card yet); it also overlaps the conforming pads and skins class through
  the porous fingertip lattice (seed s051, s058) - a merge candidate if those seeds
  print one. BIO-TO-BRICK GAP: the source''s matrix mineralises chemically in place;
  a print can only reproduce the geometry (open lattice holding grains), and I make
  no claim that printed TPU bonds grit the way the organic matrix bonds magnetite.
  SCALES: the biological functional unit is the mineralised tooth, 0.02-0.15 mm read
  off figure scale bars; the framework itself is nanometre-scale and deliberately
  not used as a print target. print_scale_mm is my proposal: a 10-40 mm fingertip
  pad so a gyroid or open-cell face of 0.8-3 mm cells survives several printed perimeters.
  ACTUATION: dragged passively by the wiping stroke with normal load from the host
  jaw; nothing in the sources proposes any actuator. PRINTABILITY ARGUMENT (criterion
  1): open-cell and gyroid skins of 0.8-3 mm cells print in TPU 95A as a tip shell,
  and dry alumina or silicon carbide grit can be pressed or bound into the faces;
  no support removal is needed inside the cells if the lattice is oriented normal
  to the bed.'
provenance:
  query: radula
  seed: s069
  source: arxiv
  worker: s069
  batch: 1
---

# Chitin-matrix grit anchoring scaffold

Organism: Acanthopleura hirtosa (chiton tooth organic matrix).

Structure. The hard phase of the tooth is precipitated inside a compliant organic framework built mainly of the polysaccharide alpha-chitin, which complexes the iron ions and sets where the first poorly ordered mineral, 6-line ferrihydrite in particles under 10 nm, appears. That framework persists as the scaffold that later transforms in place into magnetite and goethite rods, with two distinct ferrihydrite fronts bordering the magnetite in one mature tooth.

Function. It lets a soft body carry the hardest animal biomineral exactly where the surface wears, and holds the hard phase so it does not flake off under repeated rasping loads. It also positions the mineral fronts, so stiffness lands where the tooth touches and nowhere else.

Mechanism. A compliant high-surface-area matrix carries the load and nucleates hard particles on its own strands, so stiffness is added only where the surface works and stays bonded because the mineral forms inside the framework rather than being laid onto it. The transformation of a soft precursor into the hard phase in place locks the particles against pull-out. The printed analogue is a compliant tip whose near-surface open lattice traps loose or bound abrasive grains, so the grains do the cutting and the elastomer holds and refreshes them.

Scale: organism 0.02 to 0.15 mm; proposed brick 10 to 40 mm.

References:
- Quantum magnetic imaging of iron biomineralisation in teeth of the chiton Acanthopleura hirtosa (2019), arXiv:1902.09637

Notes. This is the transferable idea in the paper for a cleaning gripper: a soft scaffold that holds hard particles, i.e. a grit-impregnated or grit-trapping TPU wiping face, which also serves the media-handling class (holding a loose abrasive or a cloth loaded with paste) and the debris-capture class (the same porosity traps removed particles). OVERLAP: nearest existing brick is pad_bristle (tip, template, no source card yet); it also overlaps the conforming pads and skins class through the porous fingertip lattice (seed s051, s058) - a merge candidate if those seeds print one. BIO-TO-BRICK GAP: the source's matrix mineralises chemically in place; a print can only reproduce the geometry (open lattice holding grains), and I make no claim that printed TPU bonds grit the way the organic matrix bonds magnetite. SCALES: the biological functional unit is the mineralised tooth, 0.02-0.15 mm read off figure scale bars; the framework itself is nanometre-scale and deliberately not used as a print target. print_scale_mm is my proposal: a 10-40 mm fingertip pad so a gyroid or open-cell face of 0.8-3 mm cells survives several printed perimeters. ACTUATION: dragged passively by the wiping stroke with normal load from the host jaw; nothing in the sources proposes any actuator. PRINTABILITY ARGUMENT (criterion 1): open-cell and gyroid skins of 0.8-3 mm cells print in TPU 95A as a tip shell, and dry alumina or silicon carbide grit can be pressed or bound into the faces; no support removal is needed inside the cells if the lattice is oriented normal to the bed.
