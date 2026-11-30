---
id: blk_bivalve_laterofrontal_cirri_paddle
name: Bivalve laterofrontal cirri paddle screen
organism: Mytilus edulis and other mytilid bivalves (with comparison to pectinid scallops
  lacking cirri)
structure: A row of compound, paddle-like laterofrontal cirri stands at the mouth
  of each interfilament canal, just upstream of a band of water-pumping lateral cilia.
  Alternate cirri beat half a cycle out of phase, so they alternately span and clear
  the canal; scallop-type gills have only a single row of much shorter pro-laterofrontal
  cilia on folded filaments.
function: Picks suspended food out of a through-flow without sieving it, transferring
  particles onto the frontal face of the filament where mucociliary currents carry
  them to the marginal food groove, and rejecting the remainder downstream. Retention
  of particles above about 4 um is near complete in the cirri type and worse without
  them.
mechanism: The paddles beat against the incoming current through roughly 90 degrees,
  so most of the water is turned around them and only a little leaks through their
  branching tips; the resulting flow field, not contact with a mesh, stops the particle
  at the canal entrance, reverses its path 180 degrees and lays it on the frontal
  surface. A low particle approach angle raises encounters with the frontal collecting
  cilia and the beat sets up vortical flow that reduces or blocks flow through the
  interfilament spaces and redirects it toward the frontal face, which is why such
  widely spaced, low-solidity elements catch far finer particles than a sieve with
  the same gap. Replacing the compound paddles with simple short cilia (scallops)
  measurably lowers retention, so the element shape and its phase-staggered beat,
  not the spacing alone, do the work.
bio_scale_mm:
- 6.0e-05
- 0.015
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: pitch_over_element_size
  min: 20
  max: 40
  unit: '-'
  note: 'derived: a cirral screen modelled as 0.06 um cylinders at 1.3 um pitch gives
    about 22; pro-laterofrontal cilia 12-15 um long at 0.3-0.4 um spacing give 30-40.
    Low solidity is the whole trick'
- name: element_length
  min: 0.012
  max: 0.015
  unit: mm
  note: pro-laterofrontal cilia of Chlamys varia; the compound cirri are longer but
    no value is given
- name: element_spacing
  min: 0.0003
  max: 0.0013
  unit: mm
  note: cilia spacing 0.3-0.4 um, modelled cirral spacing 1.3 um
- name: beat_turn_angle
  min: 90
  max: 90
  unit: deg
  note: cirri beat against the through-current through an angle of 90 degrees
- name: beat_phase_offset
  min: 0.5
  max: 0.5
  unit: fraction of a beat cycle
  note: 'alternate cirri out of phase by half a beat: a staggered, not simultaneous,
    array'
- name: retained_particle
  min: 4
  max: 6
  unit: um
  note: about 100 percent above 4 um with compound cirri; about 6 um threshold reported
    for scallop-type gills
- name: printed_paddle_pitch
  min: 8
  max: 25
  unit: mm
  note: 'proposed: holds the 20-40 pitch-to-width ratio with a printable 0.4-1.2 mm
    compliant paddle in TPU'
- name: collector_groove_below_paddles
  min: null
  max: null
  unit: mm
  note: paddles must sit upstream of a collecting surface and a groove that carries
    captured matter away; dimensions not reported, propose 2-6 mm wide channel
references:
- doi: 10.3354/meps08755
  arxiv: null
  title: Particle capture mechanisms in suspension-feeding invertebrates
  year: 2010
  resolved: true
- doi: 10.4319/lo.1998.43.5.0741
  arxiv: null
  title: A new explanation of particle capture in suspension-feeding bivalve molluscs
  year: 1998
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'bio_scale_mm is the reported element scale only (0.06 um modelled cylinder
  diameter to 15 um cilium length); the review gives no cirrus length or filament
  size, so this card is a scale-up by solid fraction rather than by copy, which is
  also why confidence is the lowest of the batch. No print evidence exists. Fills
  the missing pad_bristle source card from a different angle: bristles that work by
  redirecting flow rather than by touching, i.e. a candidate for lifting debris out
  of a gap without dragging it in. The same review also reports the sponge choanocyte
  collar (0.1 um microvilli at 0.3-0.4 um spacing, retaining down to 0.1 um) and mucus-net
  sieving - both far below any FDM reach and deliberately not made into cards. Actuation
  lists tendon because the biological elements beat actively and a printed paddle
  would need a sweeper; no source proposes a robotic driver, so treat it as my extrapolation.'
provenance:
  query: gill rakers filter feeding particle capture
  seed: s097
  source: openalex
  worker: s097
  batch: 1
---

# Bivalve laterofrontal cirri paddle screen

Organism: Mytilus edulis and other mytilid bivalves (with comparison to pectinid scallops lacking cirri).

Structure. A row of compound, paddle-like laterofrontal cirri stands at the mouth of each interfilament canal, just upstream of a band of water-pumping lateral cilia. Alternate cirri beat half a cycle out of phase, so they alternately span and clear the canal; scallop-type gills have only a single row of much shorter pro-laterofrontal cilia on folded filaments.

Function. Picks suspended food out of a through-flow without sieving it, transferring particles onto the frontal face of the filament where mucociliary currents carry them to the marginal food groove, and rejecting the remainder downstream. Retention of particles above about 4 um is near complete in the cirri type and worse without them.

Mechanism. The paddles beat against the incoming current through roughly 90 degrees, so most of the water is turned around them and only a little leaks through their branching tips; the resulting flow field, not contact with a mesh, stops the particle at the canal entrance, reverses its path 180 degrees and lays it on the frontal surface. A low particle approach angle raises encounters with the frontal collecting cilia and the beat sets up vortical flow that reduces or blocks flow through the interfilament spaces and redirects it toward the frontal face, which is why such widely spaced, low-solidity elements catch far finer particles than a sieve with the same gap. Replacing the compound paddles with simple short cilia (scallops) measurably lowers retention, so the element shape and its phase-staggered beat, not the spacing alone, do the work.

Scale: organism 6e-05 to 0.015 mm; proposed brick 50 to 110 mm.

References:
- Particle capture mechanisms in suspension-feeding invertebrates (2010), doi:10.3354/meps08755
- A new explanation of particle capture in suspension-feeding bivalve molluscs (1998), doi:10.4319/lo.1998.43.5.0741

Notes. bio_scale_mm is the reported element scale only (0.06 um modelled cylinder diameter to 15 um cilium length); the review gives no cirrus length or filament size, so this card is a scale-up by solid fraction rather than by copy, which is also why confidence is the lowest of the batch. No print evidence exists. Fills the missing pad_bristle source card from a different angle: bristles that work by redirecting flow rather than by touching, i.e. a candidate for lifting debris out of a gap without dragging it in. The same review also reports the sponge choanocyte collar (0.1 um microvilli at 0.3-0.4 um spacing, retaining down to 0.1 um) and mucus-net sieving - both far below any FDM reach and deliberately not made into cards. Actuation lists tendon because the biological elements beat actively and a printed paddle would need a sweeper; no source proposes a robotic driver, so treat it as my extrapolation.
