---
id: blk_dermal_microfibril_tether_network
name: Dermal microfibril tether network
organism: Cucumaria frondosa (frondose sea cucumber)
structure: A continuous, separately extractable network of 10 to 14 nm fibrillin-like
  microfibrils that encircles and penetrates the collagen bundles of the dermis.
function: Keeps the stiff fibrils in place and correctly oriented while the body wall
  stretches, and returns the wall to its original shape afterwards.
mechanism: It acts as a viscoelastic solid, a long-range elastic element alongside
  a time-dependent viscous one, and stretches reversibly to about three times its
  rest length. Strength comes from non-reducible links while compliance comes from
  disulfide links, so removing the latter makes it far softer until, near the breaking
  strain, resistance climbs sharply again.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: reversible_extension_pct
  min: 100
  max: 300
  unit: '%'
  note: Thurmond and Trotter 1996 report reversible extension to about 300 percent
    of initial length in artificial sea water
- name: strain_stiffening_onset_pct
  min: 150
  max: 300
  unit: '%'
  note: source says resistance rises rapidly near the breaking strain; onset window
    is proposed
- name: tether_strand_diameter_mm
  min: 0.8
  max: 3.0
  note: up-scaled from 10 to 14 nm fibrils, only the topology transfers
- name: tether_areal_density
  min: 2
  max: 20
  unit: strands per cm
  note: proposed, sets how soon the network takes up load
- name: reversible_link_share_pct
  min: 20
  max: 80
  unit: '%'
  note: proposed analogue of the disulfide versus non-reducible split, no source ratio
- name: network_thickness_mm
  min: 1
  max: 6
  note: proposed skin or sleeve thickness
references:
- doi: 10.1242/jeb.199.8.1817
  arxiv: null
  title: Morphology and Biomechanics of the Microfibrillar Network of Sea Cucumber
    Dermis
  year: 1996
  resolved: true
tags:
- conform
- wrap
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Most printable mechanism of the seed because its function is architecture,
  not chemistry: a soft TPU sheet with bridged load-aligning strands stays compliant
  at small strain, restrains the stiff phase from rotating out of place, and strains
  up near full extension. Candidate brick is a conforming fingertip sleeve that stretches
  over a convex pipe and pulls back on release. Single-material route (variable infill
  density and strand routing in TPU 95A) avoids multi-material printing; embedding
  PETG strands needs print-then-insert and is the harder variant. The source also
  notes swelling in deionized water softens the network, a chemical route left out
  of actuation. bio_scale_mm inferred for a network fragment spanning a few bundles.
  No print evidence in the abstract. Fits the conforming pads family, no overlap with
  a promoted brick.'
provenance:
  query: sea cucumber dermis stiffness change
  seed: s041
  source: crossref
  worker: s041
  batch: 1
---

# Dermal microfibril tether network

Organism: Cucumaria frondosa (frondose sea cucumber).

Structure. A continuous, separately extractable network of 10 to 14 nm fibrillin-like microfibrils that encircles and penetrates the collagen bundles of the dermis.

Function. Keeps the stiff fibrils in place and correctly oriented while the body wall stretches, and returns the wall to its original shape afterwards.

Mechanism. It acts as a viscoelastic solid, a long-range elastic element alongside a time-dependent viscous one, and stretches reversibly to about three times its rest length. Strength comes from non-reducible links while compliance comes from disulfide links, so removing the latter makes it far softer until, near the breaking strain, resistance climbs sharply again.

Scale: organism 1 to 20 mm; proposed brick 30 to 90 mm.

References:
- Morphology and Biomechanics of the Microfibrillar Network of Sea Cucumber Dermis (1996), doi:10.1242/jeb.199.8.1817

Notes. Most printable mechanism of the seed because its function is architecture, not chemistry: a soft TPU sheet with bridged load-aligning strands stays compliant at small strain, restrains the stiff phase from rotating out of place, and strains up near full extension. Candidate brick is a conforming fingertip sleeve that stretches over a convex pipe and pulls back on release. Single-material route (variable infill density and strand routing in TPU 95A) avoids multi-material printing; embedding PETG strands needs print-then-insert and is the harder variant. The source also notes swelling in deionized water softens the network, a chemical route left out of actuation. bio_scale_mm inferred for a network fragment spanning a few bundles. No print evidence in the abstract. Fits the conforming pads family, no overlap with a promoted brick.
