---
id: blk_antennal_scrobe_retention_channel
name: Antennal scrobe retention channel
organism: 'Procryptocerus (turtleback ants, Formicidae: Myrmicinae: Cephalotini)'
structure: 'Workers fold the antenna back over the eye into an antennal scrobe: a
  longitudinal trough on the dorsal head bounded by the protruding, broad clypeal
  plate (nasus) and the deflexed vertex, with the toruli sitting directly behind the
  flanks of the nasus so the scape runs straight into the groove.'
function: The scrobe stows the antenna flat against the head while the ant works in
  narrow crevices, and its overhanging margins pass over the eye, shielding the surface
  underneath. It is a defining character of the genus, present across the species
  groups reviewed.
mechanism: 'Retention is form-closure: an arched slot whose lips overhang a channel
  a little wider than the scape, so a slender curved member snapped in laterally cannot
  lift out without bending. The arched roof carries the load into the surrounding
  capsule and the flared mouth guides the member in, so holding needs geometry rather
  than adhesion, clamp force or an actuator.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: channel width
  min: 4.0
  max: 20.0
  unit: mm
  note: set to the member stowed, plus clearance
- name: slot mouth opening
  min: 1.5
  max: 8.0
  unit: mm
  note: narrower than the channel body - the retention feature
- name: lip overhang
  min: 0.5
  max: 3.0
  unit: mm
  note: how far the roof projects past the channel wall; controls pull-out force
- name: channel arc radius
  min: 6.0
  max: 40.0
  unit: mm
  note: match the curvature of the member and of the surface being shielded
- name: channel length
  min: 15.0
  max: 70.0
  unit: mm
  note: bio scrobe spans most of the head dorsum
- name: entrance flare angle
  min: 20
  max: 60
  unit: deg
  note: guides the member in without visual alignment
- name: wall thickness
  min: 1.2
  max: 3.5
  unit: mm
  note: thin enough to flex during snap-in, stiff enough to spring the lip back
references:
- doi: 10.1673/031.010.11101
  arxiv: null
  title: 'A Descriptive Morphology of the Ant GenusProcryptocerus(Hymenoptera: Formicidae)'
  year: 2010
  resolved: true
tags:
- lock
- reach
- conform
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Out of the assigned mechanism class: this is a channel, not a bristle or comb
  array, and it is offered because the seed''s taxonomic hits describe a very clean
  passive form-closure slot that could stow or guide a slender instrument, or shield
  a fingertip sensor while routing a probe over it. Overlaps the route (tendon) brick
  and the pad_pocket sensor pocket more than pad_bristle. Sources are purely descriptive
  morphology (abstract only; no mechanics and no measurements quoted, no print evidence),
  so bio_scale_mm is estimated from genus head width and the parameters are ordinary
  snap-fit slot design values, not source data. The 2009 UTEP revision of the same
  genus duplicates this abstract but carries no DOI or arXiv id, so it cannot be cited
  under the reference rules.'
provenance:
  query: ant antenna cleaner strigil
  seed: s082
  source: openalex
  worker: s082
  batch: 1
---

# Antennal scrobe retention channel

Organism: Procryptocerus (turtleback ants, Formicidae: Myrmicinae: Cephalotini).

Structure. Workers fold the antenna back over the eye into an antennal scrobe: a longitudinal trough on the dorsal head bounded by the protruding, broad clypeal plate (nasus) and the deflexed vertex, with the toruli sitting directly behind the flanks of the nasus so the scape runs straight into the groove.

Function. The scrobe stows the antenna flat against the head while the ant works in narrow crevices, and its overhanging margins pass over the eye, shielding the surface underneath. It is a defining character of the genus, present across the species groups reviewed.

Mechanism. Retention is form-closure: an arched slot whose lips overhang a channel a little wider than the scape, so a slender curved member snapped in laterally cannot lift out without bending. The arched roof carries the load into the surrounding capsule and the flared mouth guides the member in, so holding needs geometry rather than adhesion, clamp force or an actuator.

Scale: organism 1 to 3 mm; proposed brick 25 to 90 mm.

References:
- A Descriptive Morphology of the Ant GenusProcryptocerus(Hymenoptera: Formicidae) (2010), doi:10.1673/031.010.11101

Notes. Out of the assigned mechanism class: this is a channel, not a bristle or comb array, and it is offered because the seed's taxonomic hits describe a very clean passive form-closure slot that could stow or guide a slender instrument, or shield a fingertip sensor while routing a probe over it. Overlaps the route (tendon) brick and the pad_pocket sensor pocket more than pad_bristle. Sources are purely descriptive morphology (abstract only; no mechanics and no measurements quoted, no print evidence), so bio_scale_mm is estimated from genus head width and the parameters are ordinary snap-fit slot design values, not source data. The 2009 UTEP revision of the same genus duplicates this abstract but carries no DOI or arXiv id, so it cannot be cited under the reference rules.
