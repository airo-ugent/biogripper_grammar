---
id: blk_branched_setae_double_peel_release
name: Branched setae double-peel release
organism: Crioceris asparagi and Lilioceris lilii (asparagus and lily leaf beetles,
  Criocerinae)
structure: Bifid adhesive setae with spatulate and lanceolate tips on the bilobed
  tarsomeres, each tip carrying internal terminal nanofibres, alongside non-branched
  climbing setae and male-specific discoid-tipped setae; the setae point disto-laterally.
function: Balances strong attachment with effective locomotion on the difficult waxy,
  curved surfaces of host plants, where the two branches leave separate double footprints.
mechanism: 'Four structural levels (branch, tip, terminal nanofibre, contact plate)
  act in concert so that the contact is dynamically sheared and then peeled in two
  stages: release initiates at a very small nanofibre edge, so the peel front propagates
  progressively instead of all at once. That keeps the sheared contact strong while
  making detachment cheap. A printable brick keeps only the first two levels: a main
  bristle splitting into two smaller tips, each with its own thin peel lip, so pulling
  one way shears and holding while pulling the other starts a two-stage peel.'
bio_scale_mm:
- 0.2
- 1.5
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: primary bristle length
  min: 4.0
  max: 12.0
  unit: mm
  note: print proposal; no mm values in the abstract
- name: branch count
  min: 2
  max: 2
  unit: count
  note: bifid setae in both species
- name: branch split angle
  min: 15.0
  max: 60.0
  unit: deg
  note: print proposal
- name: secondary peel-lip thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: printable stand-in for the terminal nanofibre level
- name: tip width
  min: 0.8
  max: 2.5
  unit: mm
  note: spatulate and lanceolate tips at print scale
- name: setal inclination from pad normal
  min: 15.0
  max: 45.0
  unit: deg
  note: disto-lateral inclination reported
- name: bristle pitch
  min: 3.0
  max: 8.0
  unit: mm
  note: print proposal
references:
- doi: 10.1007/s00435-025-00730-6
  arxiv: null
  title: Four hierarchical levels of peeling control in the branching adhesive setae
    in two Criocerinae leaf beetle species (Coleoptera, Chrysomelidae)
  year: 2025
  resolved: true
tags:
- adhere
- conform
- capture
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: blk_gecko_toe_pad_self_peeling_release (peel-controlled release)
  and the pad_bristle template; a hierarchical variant rather than a duplicate. Abstract
  only - no full text was supplied for this hit, so every dimension in this card is
  my print proposal and the biological scale is an estimate; the source reports morphology,
  ultrastructure and footprint distribution, and adhesive fluid in footprints, but
  no force or size numbers I could quote. Lowest confidence of the batch: the release
  mechanism depends on sub-micron terminal fibres that FDM cannot reproduce, so a
  coupon can demonstrate only two-level branching and its direction-dependent peel,
  not the same physics. Worth a curator merge decision against the gecko peeling card.'
provenance:
  query: beetle claw attachment rough fibrous substrate
  seed: o018
  source: openalex
  worker: o018
  batch: 2
---

# Branched setae double-peel release

Organism: Crioceris asparagi and Lilioceris lilii (asparagus and lily leaf beetles, Criocerinae).

Structure. Bifid adhesive setae with spatulate and lanceolate tips on the bilobed tarsomeres, each tip carrying internal terminal nanofibres, alongside non-branched climbing setae and male-specific discoid-tipped setae; the setae point disto-laterally.

Function. Balances strong attachment with effective locomotion on the difficult waxy, curved surfaces of host plants, where the two branches leave separate double footprints.

Mechanism. Four structural levels (branch, tip, terminal nanofibre, contact plate) act in concert so that the contact is dynamically sheared and then peeled in two stages: release initiates at a very small nanofibre edge, so the peel front propagates progressively instead of all at once. That keeps the sheared contact strong while making detachment cheap. A printable brick keeps only the first two levels: a main bristle splitting into two smaller tips, each with its own thin peel lip, so pulling one way shears and holding while pulling the other starts a two-stage peel.

Scale: organism 0.2 to 1.5 mm; proposed brick 30 to 80 mm.

References:
- Four hierarchical levels of peeling control in the branching adhesive setae in two Criocerinae leaf beetle species (Coleoptera, Chrysomelidae) (2025), doi:10.1007/s00435-025-00730-6

Notes. Overlap: blk_gecko_toe_pad_self_peeling_release (peel-controlled release) and the pad_bristle template; a hierarchical variant rather than a duplicate. Abstract only - no full text was supplied for this hit, so every dimension in this card is my print proposal and the biological scale is an estimate; the source reports morphology, ultrastructure and footprint distribution, and adhesive fluid in footprints, but no force or size numbers I could quote. Lowest confidence of the batch: the release mechanism depends on sub-micron terminal fibres that FDM cannot reproduce, so a coupon can demonstrate only two-level branching and its direction-dependent peel, not the same physics. Worth a curator merge decision against the gecko peeling card.
