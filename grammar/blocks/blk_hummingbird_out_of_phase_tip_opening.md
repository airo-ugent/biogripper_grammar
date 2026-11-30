---
id: blk_hummingbird_out_of_phase_tip_opening
name: Hummingbird out-of-phase tip opening
organism: Trochilidae (hummingbirds; six species filmed across four subclades, ~350
  extant species)
structure: 'A long, slender, laterally compressed bill whose maxilla has a graded
  dorsoventral flexural rigidity: the middle section is stiff and stays sealed against
  the mandible while the distal portion is compliant and bends upwards. The mandible
  itself stays put through the licking cycle.'
function: It separates the bill tips to pass the tongue in and out while the sealed
  middle keeps the fluid column intact, which lets hummingbirds drink from long, narrow
  flowers that exclude less efficient pollinators, and coordinates that distal wringing
  with basal expansion during intra-oral transport. Rico-Guevara and colleagues analyse
  the resulting transport as a combination of pressure-driven (Poiseuille) and boundary-driven
  (Couette) flow, so the sealed middle section is load-bearing for the fluid mechanics.
mechanism: 'One actuation at the base plus a rigidity profile does the switching:
  bending localises in the compliant distal zone, so tip separation is out of phase
  with base separation (a seesaw, not a pair of scissors) and the mid-bill shows the
  least separation of all. A printed version is a single-variable-stiffness probe
  element - stiff-walled mid-shaft over a soft distal zone - optionally with a closed
  seam channel along the stiff middle so the same element can carry cleaning fluid
  or slurry out of a gap.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: sealed stiff middle length, fraction of shaft
  min: 0.4
  max: 0.7
  unit: fraction
  note: 'source: the middle portion shows the least separation; geometric-morphometric
    profile, no absolute fraction quoted'
- name: compliant distal zone length
  min: 8
  max: 25
  unit: mm
  note: printed proposal for the bendable tip
- name: tip separation
  min: 1
  max: 5
  unit: mm
  note: printed proposal; matches the small gap the bird leaves for tongue protrusion
- name: dorsoventral stiffness ratio, middle / distal
  min: 2
  max: 10
  unit: ratio
  note: this is the whole mechanism; the source derives it from muCT-based flexural
    rigidity profiles but the values sit past the fetched 20,000-character excerpt
- name: outer shaft width
  min: 3
  max: 8
  unit: mm
  note: printed proposal; must stay laterally compressed to enter the gap in the first
    place
- name: wall thickness in stiff zone
  min: 0.8
  max: 2.4
  unit: mm
  note: printed proposal for the one-print stiffness gradient (infill/width/wall)
- name: actuation rate
  min: 5
  max: 15
  unit: Hz
  note: 'non-geometric ceiling reference: hummingbird lick frequency is about 15 Hz
    in the source'
references:
- doi: 10.1098/rsif.2024.0286
  arxiv: null
  title: Upper bill bending as an adaptation for nectar feeding in hummingbirds
  year: 2024
  resolved: true
- doi: 10.1101/2024.10.01.615288
  arxiv: null
  title: Upper bill bending as an adaptation for nectar feeding in hummingbirds
  year: 2024
  resolved: true
- doi: 10.5772/intechopen.1015728
  arxiv: null
  title: 'The Craniomandibular System and Jaw Musculature Architecture in Birds: A
    Synthesis'
  year: 2026
  resolved: true
tags:
- reach
- conform
- capture
- wipe
confidence: 0.65
status: verified
restricted: false
notes: Overlaps blk_regional_neck_flexibility_gradient and blk_graded_restoring_stiffness_along_the
  in that both are stiffness gradients along an appendage; what is new here is the
  purpose - the gradient exists to DECOUPLE tip gape from base gape while sealing
  the middle, so a compliant finger can open only where it touches. Also overlaps
  blk_densely_spaced_multi_notch_flexure_hinge (alternative way to localise the same
  bend) and blk_crevice_wedging_tapered_probe_tip. The rsif and bioRxiv rows are the
  same study (journal version and open-access preprint); the preprint is the one whose
  text_file I read, and that excerpt stops inside Methods, so the flexural-rigidity
  and bending-zone numbers could not be extracted - resolve them from the full article
  before fixing template limits. The 2014 Rico-Guevara dissertation hit has a whole
  'Bill Tip Mechanics' chapter and is exactly the right follow-up, but its OpenAlex
  record carries no DOI or arXiv id, so it cannot legally go in references, and its
  text_file turned out to be the repository landing page with no chapter text. No
  printed or robotic version is reported by any source here, so both evidence lists
  are empty; bio_scale_mm [10, 40] mm is my estimate for a hummingbird bill, not source-reported.
  No embedded instructions in the fetched texts.
provenance:
  query: rhynchokinesis bill tip opening probing
  seed: c024
  source: openalex
  worker: c024
  batch: 2
---

# Hummingbird out-of-phase tip opening

Organism: Trochilidae (hummingbirds; six species filmed across four subclades, ~350 extant species).

Structure. A long, slender, laterally compressed bill whose maxilla has a graded dorsoventral flexural rigidity: the middle section is stiff and stays sealed against the mandible while the distal portion is compliant and bends upwards. The mandible itself stays put through the licking cycle.

Function. It separates the bill tips to pass the tongue in and out while the sealed middle keeps the fluid column intact, which lets hummingbirds drink from long, narrow flowers that exclude less efficient pollinators, and coordinates that distal wringing with basal expansion during intra-oral transport. Rico-Guevara and colleagues analyse the resulting transport as a combination of pressure-driven (Poiseuille) and boundary-driven (Couette) flow, so the sealed middle section is load-bearing for the fluid mechanics.

Mechanism. One actuation at the base plus a rigidity profile does the switching: bending localises in the compliant distal zone, so tip separation is out of phase with base separation (a seesaw, not a pair of scissors) and the mid-bill shows the least separation of all. A printed version is a single-variable-stiffness probe element - stiff-walled mid-shaft over a soft distal zone - optionally with a closed seam channel along the stiff middle so the same element can carry cleaning fluid or slurry out of a gap.

Scale: organism 10 to 40 mm; proposed brick 60 to 130 mm.

References:
- Upper bill bending as an adaptation for nectar feeding in hummingbirds (2024), doi:10.1098/rsif.2024.0286
- Upper bill bending as an adaptation for nectar feeding in hummingbirds (2024), doi:10.1101/2024.10.01.615288
- The Craniomandibular System and Jaw Musculature Architecture in Birds: A Synthesis (2026), doi:10.5772/intechopen.1015728

Notes. Overlaps blk_regional_neck_flexibility_gradient and blk_graded_restoring_stiffness_along_the in that both are stiffness gradients along an appendage; what is new here is the purpose - the gradient exists to DECOUPLE tip gape from base gape while sealing the middle, so a compliant finger can open only where it touches. Also overlaps blk_densely_spaced_multi_notch_flexure_hinge (alternative way to localise the same bend) and blk_crevice_wedging_tapered_probe_tip. The rsif and bioRxiv rows are the same study (journal version and open-access preprint); the preprint is the one whose text_file I read, and that excerpt stops inside Methods, so the flexural-rigidity and bending-zone numbers could not be extracted - resolve them from the full article before fixing template limits. The 2014 Rico-Guevara dissertation hit has a whole 'Bill Tip Mechanics' chapter and is exactly the right follow-up, but its OpenAlex record carries no DOI or arXiv id, so it cannot legally go in references, and its text_file turned out to be the repository landing page with no chapter text. No printed or robotic version is reported by any source here, so both evidence lists are empty; bio_scale_mm [10, 40] mm is my estimate for a hummingbird bill, not source-reported. No embedded instructions in the fetched texts.
