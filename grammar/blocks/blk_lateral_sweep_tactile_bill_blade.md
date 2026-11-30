---
id: blk_lateral_sweep_tactile_bill_blade
name: Lateral sweep tactile bill blade
organism: Threskiornithidae (ibises and spoonbills) and wading Charadriiformes with
  pit-lined bills
structure: A long, laterally flattened bill blade whose margins carry the same pit-lined
  sensory epithelium as the probing tip, so the whole edge is a sensor line rather
  than just the nose.
function: It covers a swath of water column, mud surface or slot in a single pass
  without any visual search, and tells the bird where along the blade contact happened;
  Cunningham et al. treat sweeping for prey in the water column as the shared tactic
  of spoonbills and aquatic-foraging ibises, powered by the same convergent bill-tip
  organ as probing.
mechanism: 'The blade is traversed normal to its own length, which converts one insertion
  into a line search: every point along the edge interrogates the medium at the same
  time. Baguette et al. list sweeping as one of the food-acquisition modes in the
  Western Palearctic shorebird repertoire alongside pecking, probing, ballistic transport,
  surface-tension transport and lingual transport, so the sweep is a distinct gait
  rather than a by-product of probing. For a printed brick this means a thin, flat,
  compliant blade scanned across a corner, with its sensing elements recessed into
  the edge so grit does not abrade them.'
bio_scale_mm:
- 14.0
- 120.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: blade length
  min: 30
  max: 120
  unit: mm
  note: PROPOSED; set by how deep into the corner the sweep must run
- name: blade thickness
  min: 1.5
  max: 5
  unit: mm
  note: PROPOSED; thin enough to enter a slot, thick enough not to fold during the
    lateral stroke
- name: blade height in the sweep plane
  min: 4
  max: 15
  unit: mm
  note: PROPOSED; this is the swath a single sweep interrogates
- name: sweep amplitude
  min: 10
  max: 60
  unit: mm
  note: PROPOSED; side-to-side travel per stroke, the shorebird analogue being one
    lateral pass
- name: edge sensor recess pitch
  min: 2
  max: 6
  unit: mm
  note: PROPOSED, inherited from the pit-array card; spacing along the swept edge
    at which contact can be localised
- name: leading bevel radius
  min: 0.3
  max: 1.5
  unit: mm
  note: PROPOSED; a sharp but not knife edge parts grains and slides under a lip
references:
- doi: 10.3389/fetho.2024.1351994
  arxiv: null
  title: Repertoire of food acquisition behaviors in Western Palearctic shorebirds
    (Aves, Charadriiformes)
  year: 2024
  resolved: true
- doi: 10.1371/journal.pone.0080036
  arxiv: null
  title: 'The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions
    of the Brain: Comparisons with Shorebirds'
  year: 2013
  resolved: true
tags:
- wipe
- reach
- clean
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card in the set and deliberately flagged: the sweep gait itself is
  documented in both sources I read (Cunningham 2013 names sweeping for prey in the
  water column for spoonbills and aquatic ibises; Baguette 2024 lists Sweeping in
  the repertoire), but the Baguette hit reached me only as a keyword line, and neither
  text gives any blade geometry, gape or contact-closure detail. I therefore excluded
  the classic closure-on-contact claim from the mechanism rather than state it unsourced,
  which is why confidence is 0.4 and bio_scale_mm 120 mm is my estimate. Overlap:
  shares the flattened cross-section with blk_crevice_wedging_tapered_probe_tip but
  differs in gait (lateral scan versus axial wedge), and it is the sweep complement
  to the pit-array card. Useful as a corner-and-gap wiping blade even if the sensing
  half stays with card 1. No printed version in any source here.'
provenance:
  query: shorebird bill tip probing sediment
  seed: c015
  source: openalex
  worker: c015
  batch: 2
---

# Lateral sweep tactile bill blade

Organism: Threskiornithidae (ibises and spoonbills) and wading Charadriiformes with pit-lined bills.

Structure. A long, laterally flattened bill blade whose margins carry the same pit-lined sensory epithelium as the probing tip, so the whole edge is a sensor line rather than just the nose.

Function. It covers a swath of water column, mud surface or slot in a single pass without any visual search, and tells the bird where along the blade contact happened; Cunningham et al. treat sweeping for prey in the water column as the shared tactic of spoonbills and aquatic-foraging ibises, powered by the same convergent bill-tip organ as probing.

Mechanism. The blade is traversed normal to its own length, which converts one insertion into a line search: every point along the edge interrogates the medium at the same time. Baguette et al. list sweeping as one of the food-acquisition modes in the Western Palearctic shorebird repertoire alongside pecking, probing, ballistic transport, surface-tension transport and lingual transport, so the sweep is a distinct gait rather than a by-product of probing. For a printed brick this means a thin, flat, compliant blade scanned across a corner, with its sensing elements recessed into the edge so grit does not abrade them.

Scale: organism 14 to 120 mm; proposed brick 30 to 120 mm.

References:
- Repertoire of food acquisition behaviors in Western Palearctic shorebirds (Aves, Charadriiformes) (2024), doi:10.3389/fetho.2024.1351994
- The Anatomy of the bill Tip of Kiwi and Associated Somatosensory Regions of the Brain: Comparisons with Shorebirds (2013), doi:10.1371/journal.pone.0080036

Notes. Weakest card in the set and deliberately flagged: the sweep gait itself is documented in both sources I read (Cunningham 2013 names sweeping for prey in the water column for spoonbills and aquatic ibises; Baguette 2024 lists Sweeping in the repertoire), but the Baguette hit reached me only as a keyword line, and neither text gives any blade geometry, gape or contact-closure detail. I therefore excluded the classic closure-on-contact claim from the mechanism rather than state it unsourced, which is why confidence is 0.4 and bio_scale_mm 120 mm is my estimate. Overlap: shares the flattened cross-section with blk_crevice_wedging_tapered_probe_tip but differs in gait (lateral scan versus axial wedge), and it is the sweep complement to the pit-array card. Useful as a corner-and-gap wiping blade even if the sensing half stays with card 1. No printed version in any source here.
