---
id: blk_thermally_re_settable_printed_hook
name: Thermally re-settable printed hook
organism: No organism named beyond 'bio-inspired hook geometries' in the source; the
  archetype is a burdock-type burr hook
structure: 'A hook array printed as a two-polymer sandwich: stiff shape-memory polylactic
  acid outside, compliant thermoplastic polyurethane inside, so the load-carrying
  shell and the bendable core are separate layers. Two head designs were built, a
  single hook and a double hook with two catching arms.'
function: 'Fastens and re-fastens without the progressive loss of load-bearing capacity
  that ends polymer interlocks: hooks bent out of shape by cycling are straightened
  again by warming, so a snag pad is serviced in place rather than scrapped.'
mechanism: Programming the laminate near the glass transition of PLA sets a deformed
  hook shape, while activation near the cold-crystallisation regime gave high shape
  fixity and high recoverability for every architecture tested. Stiffness and recoverability
  are decoupled because TPU takes tension and compression while PLA takes bending,
  so each phase is chosen independently. In service the double-hook head spreads load
  over two arms, which suppressed the interfacial delamination that fatigue-killed
  single hooks and preserved both peak force and dissipated energy across repeated
  cycling with thermal recovery.
bio_scale_mm:
- 0.1
- 20.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Multi-material-additively-manufactured PLA (shape memory) and TPU laminate hook
  arrays in single-hook and double-hook geometries, Homssi 2026 - the abstract says
  '4D-printed' and 'fabricated via multi-material additive manufacturing' but never
  names fused filament or a printer, so the rule against inferring a process puts
  it here rather than in fdm_evidence
actuation:
- passive
- host_jaw
- other
parameters:
- name: activation temperature regime
  min: null
  max: null
  unit: null
  note: 'qualitative in the abstract: two regimes, near the glass transition (recovery
    stability depends on architecture) and near cold crystallisation (uniformly high
    fixity and recoverability)'
- name: laminate architecture
  min: null
  max: null
  unit: null
  note: spatially organised PLA/TPU sandwich; the stiff-to-compliant layer fraction
    is the free template knob, no value given
- name: catching arms per hook
  min: 1
  max: 2
  unit: count
  note: single vs double hook; the double head carried the cycles and cut delamination
- name: pad side length
  min: 30
  max: 60
  unit: mm
  note: 'proposal, not in the source: a fingertip pad large enough to print a two-arm
    hook in 0.4 mm beads'
- name: hook height
  min: 2
  max: 6
  unit: mm
  note: 'proposal, not in the source: scaled from the burdock-family cards'' element
    heights since no dimension is published in the abstract'
references:
- doi: 10.1088/1361-665x/ae65ea
  arxiv: null
  title: Thermally recoverable PLA/TPU hooks for durable 4D-printed mechanical interlocks
  year: 2026
  resolved: true
- doi: 10.3390/met11060909
  arxiv: null
  title: Strength of Superelastic NiTi Velcro-Like Fasteners
  year: 2021
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Thin card on purpose: abstract only, and it publishes no dimension, force,
  temperature or cycle count, so every parameter is either qualitative or my own proposal.
  Kept because it is the only source in this seed that prints a hook interlock in
  PLA and TPU and the only one that closes the reuse gap left open by the burdock,
  pestle-loop and mushroom-cap cards, which reach durability by moving where the strain
  sits rather than by recovering the shape. Overlaps those three cards on ''reversible
  snag that survives many cycles''; candidate merge with the density card, flagged
  not merged. Disclosure: bio_scale_mm is a proxy - Homssi 2026 names no organism
  and no size, so I reused the functional-unit span of the co-read Vokoun 2021 hook
  array (100 um wire to 20 mm array side) and listed that paper as a reference for
  the proxy, not as evidence for the laminate. print_scale_mm is my proposal. No full
  text in this seed, so the numeric envelope must be filled in by a follow-up read.'
provenance:
  query: hook and loop fastener engagement mechanics
  seed: o004
  source: openalex
  worker: o004
  batch: 2
---

# Thermally re-settable printed hook

Organism: No organism named beyond 'bio-inspired hook geometries' in the source; the archetype is a burdock-type burr hook.

Structure. A hook array printed as a two-polymer sandwich: stiff shape-memory polylactic acid outside, compliant thermoplastic polyurethane inside, so the load-carrying shell and the bendable core are separate layers. Two head designs were built, a single hook and a double hook with two catching arms.

Function. Fastens and re-fastens without the progressive loss of load-bearing capacity that ends polymer interlocks: hooks bent out of shape by cycling are straightened again by warming, so a snag pad is serviced in place rather than scrapped.

Mechanism. Programming the laminate near the glass transition of PLA sets a deformed hook shape, while activation near the cold-crystallisation regime gave high shape fixity and high recoverability for every architecture tested. Stiffness and recoverability are decoupled because TPU takes tension and compression while PLA takes bending, so each phase is chosen independently. In service the double-hook head spreads load over two arms, which suppressed the interfacial delamination that fatigue-killed single hooks and preserved both peak force and dissipated energy across repeated cycling with thermal recovery.

Scale: organism 0.1 to 20 mm; proposed brick 30 to 60 mm.

Other print evidence (not FDM):
- Multi-material-additively-manufactured PLA (shape memory) and TPU laminate hook arrays in single-hook and double-hook geometries, Homssi 2026 - the abstract says '4D-printed' and 'fabricated via multi-material additive manufacturing' but never names fused filament or a printer, so the rule against inferring a process puts it here rather than in fdm_evidence

References:
- Thermally recoverable PLA/TPU hooks for durable 4D-printed mechanical interlocks (2026), doi:10.1088/1361-665x/ae65ea
- Strength of Superelastic NiTi Velcro-Like Fasteners (2021), doi:10.3390/met11060909

Notes. Thin card on purpose: abstract only, and it publishes no dimension, force, temperature or cycle count, so every parameter is either qualitative or my own proposal. Kept because it is the only source in this seed that prints a hook interlock in PLA and TPU and the only one that closes the reuse gap left open by the burdock, pestle-loop and mushroom-cap cards, which reach durability by moving where the strain sits rather than by recovering the shape. Overlaps those three cards on 'reversible snag that survives many cycles'; candidate merge with the density card, flagged not merged. Disclosure: bio_scale_mm is a proxy - Homssi 2026 names no organism and no size, so I reused the functional-unit span of the co-read Vokoun 2021 hook array (100 um wire to 20 mm array side) and listed that paper as a reference for the proxy, not as evidence for the laminate. print_scale_mm is my proposal. No full text in this seed, so the numeric envelope must be filled in by a follow-up read.
