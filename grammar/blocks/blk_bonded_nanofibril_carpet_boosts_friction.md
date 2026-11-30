---
id: blk_bonded_nanofibril_carpet_boosts_friction
name: Bonded nanofibril carpet boosts friction
organism: Tree frogs (Hylidae, Rhacophoridae); densely packed keratin nanopillars
  described on Staurois parvus toe pads
structure: Every epithelial cell is carpeted with closely packed keratin nanopillars
  300-400 nm across on a 500 nm pitch, about 5 um tall, and in the animal these fibrils
  are not independent - they show connections to their neighbours. The replica is
  a polycaprolactone nanorod array, with neighbouring rods deliberately glued together
  by a polydopamine coating and optionally embossed into a hexagonal pattern.
function: It keeps the pad grippy in the sliding direction while the softer cell array
  underneath still conforms and drains, and it protects the surface from wear during
  climbing and jumping.
mechanism: 'Bonding the fibrils into bundles raises the effective modulus of the carpet:
  fewer independent fibrils reach the surface, indentation is shallower under the
  same load, and adhesion falls, while lateral friction rises. The unbonded, sparser
  carpet has a lower effective modulus, sinks deeper, makes more contact points and
  sticks better. So the inter-fibril bond state is a dial between normal stickiness
  and tangential grip rather than a way of getting more of both.'
bio_scale_mm:
- 0.01
- 0.02
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Polycaprolactone nanorod arrays (500 nm period, 330 nm diameter, 5 um tall) replicated
  from an anodic-aluminium-oxide template, then hot-embossed with a nickel shim and
  bonded with polydopamine; moulding and chemical modification, no filament process
  stated, Shi 2021
actuation:
- passive
- host_jaw
parameters:
- name: post diameter
  min: 0.00033
  max: 0.002
  unit: mm
  note: 330 nm replicated; 2 mm is about the finest FDM post that stands up in TPU
- name: post pitch
  min: 0.0005
  max: 4.0
  unit: mm
  note: 500 nm bio-replica pitch; 2-4 mm printable, keep pitch/diameter near 1.5-2
- name: post height
  min: 0.005
  max: 8.0
  unit: mm
  note: 5 um in the replica; FDM wants 3-8 mm for a compliant carpet
- name: post aspect ratio
  min: 2.5
  max: 4.0
  unit: '-'
  note: from the replica height over diameter; the same ratio is what makes a printed
    brush bend rather than crush
- name: inter-post bond state
  min: null
  max: null
  unit: '-'
  note: 'the decisive variable: bonded = friction-dominant, loose = adhesion-dominant'
- name: fibril material modulus
  min: 220
  max: 220
  unit: MPa
  note: PCL chosen because softer PDMS collapses at this scale and harder PS would
    not conform
- name: water contact angle
  min: 60.7
  max: 66.7
  unit: deg
  note: dopamine-bonded vs bare array; wettability barely moved, so the effect measured
    is mechanical
- name: loading force
  min: 1
  max: 5
  unit: mN
  note: adhesion of the loose array rose from 0.07 to 0.16 mN across this range
references:
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction
  year: 2021
  resolved: true
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
tags:
- adhere
- wipe
- grasp
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: blk_dense_nanopillar_carpet_on_frog_pad is the same biological structure.
  Value added: the source actually quantifies the bonded-vs-loose trade (bonding raises
  modulus, gives friction not adhesion) and gives the fibril dimensions 330 nm / 500
  nm / 5 um plus a route to bonding posts after printing, which the existing brick
  does not carry. FDM route I propose: printed TPU post carpet, then bond selected
  neighbours with a post-print adhesive wash, heat-set, or bridging top infill, so
  one geometry gives two friction/adhesion states. Confidence is capped because the
  source geometry is nanometre scale and irreproducible on FDM - only the aspect ratio
  and the bonded/loose dichotomy transfer, and no filament print of any fibrillar
  frog pad appears in these sources.'
provenance:
  query: tree frog adhesion
  seed: g004
  source: arxiv
  worker: g004
  batch: 3
---

# Bonded nanofibril carpet boosts friction

Organism: Tree frogs (Hylidae, Rhacophoridae); densely packed keratin nanopillars described on Staurois parvus toe pads.

Structure. Every epithelial cell is carpeted with closely packed keratin nanopillars 300-400 nm across on a 500 nm pitch, about 5 um tall, and in the animal these fibrils are not independent - they show connections to their neighbours. The replica is a polycaprolactone nanorod array, with neighbouring rods deliberately glued together by a polydopamine coating and optionally embossed into a hexagonal pattern.

Function. It keeps the pad grippy in the sliding direction while the softer cell array underneath still conforms and drains, and it protects the surface from wear during climbing and jumping.

Mechanism. Bonding the fibrils into bundles raises the effective modulus of the carpet: fewer independent fibrils reach the surface, indentation is shallower under the same load, and adhesion falls, while lateral friction rises. The unbonded, sparser carpet has a lower effective modulus, sinks deeper, makes more contact points and sticks better. So the inter-fibril bond state is a dial between normal stickiness and tangential grip rather than a way of getting more of both.

Scale: organism 0.01 to 0.02 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Polycaprolactone nanorod arrays (500 nm period, 330 nm diameter, 5 um tall) replicated from an anodic-aluminium-oxide template, then hot-embossed with a nickel shim and bonded with polydopamine; moulding and chemical modification, no filament process stated, Shi 2021

References:
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction (2021), doi:10.1116/6.0000747
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994

Notes. OVERLAP: blk_dense_nanopillar_carpet_on_frog_pad is the same biological structure. Value added: the source actually quantifies the bonded-vs-loose trade (bonding raises modulus, gives friction not adhesion) and gives the fibril dimensions 330 nm / 500 nm / 5 um plus a route to bonding posts after printing, which the existing brick does not carry. FDM route I propose: printed TPU post carpet, then bond selected neighbours with a post-print adhesive wash, heat-set, or bridging top infill, so one geometry gives two friction/adhesion states. Confidence is capped because the source geometry is nanometre scale and irreproducible on FDM - only the aspect ratio and the bonded/loose dichotomy transfer, and no filament print of any fibrillar frog pad appears in these sources.
