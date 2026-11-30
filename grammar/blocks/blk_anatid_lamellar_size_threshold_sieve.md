---
id: blk_anatid_lamellar_size_threshold_sieve
name: Anatid lamellar size-threshold sieve
organism: 'Specialist anatid filter-feeders: pink-eared duck (Malacorhynchus), Australasian
  shoveler, freckled duck (Stictonetta naevosa); grey teal and mallard as the generalist
  comparator'
structure: A row of fine, closely spaced lamellae set along the cutting edge of a
  broad, flattened bill, standing in from the margin into the mouth chamber. In the
  plankton specialists this row is densely packed and variously elaborated compared
  with the sparse edge of a generalist dabbling duck.
function: Strains particulate matter out of water the bird takes in, passing the fluid
  back out through the bristle wall while the captured load is kept inside and moved
  towards the oesophagus. Each species holds a different smallest retained particle
  size.
mechanism: 'Retention is a threshold curve, not a mesh cut-off: below roughly 60 um
  essentially nothing is captured, above a species-specific size essentially everything
  is captured, and between those limits the captured fraction rises smoothly with
  particle size. The comb is a deflectable porous wall, so flow through the gap and
  filament compliance both set performance - the ranking of measured filtering ability
  across four species did not match the ranking predicted from lamellar anatomy alone.
  A printed version therefore has to be tuned with fluid flow present, not sized from
  static geometry.'
bio_scale_mm:
- 35.0
- 90.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: retention transition band, lower floor
  min: 60
  max: 60
  unit: um
  note: Only size at which the source model is anchored (Crome 1985); three orders
    below FDM resolution, so a printed brick reproduces the curve shape, not this
    absolute size
- name: complete-retention threshold P
  min: null
  max: null
  unit: um
  note: Species-specific and significantly different between the three specialists,
    but the abstract states the model without publishing the fitted values; treat
    as the template's free variable
- name: lamellar spacing along the margin
  min: 0.5
  max: 3.0
  unit: mm
  note: Proposed template range, no source value; lower bound set by a 0.4 mm FDM
    nozzle and TPU sag
- name: lamellar height (projection into the chamber)
  min: 2
  max: 8
  unit: mm
  note: Proposed; scales with the comb length of the brick
- name: comb length along the bill margin
  min: 35
  max: 90
  unit: mm
  note: My estimate for the span of a small dabbling duck to a shoveler-type margin;
    no hit gives absolute bill dimensions
- name: bill breadth index (broad sieving margin to narrow grazer margin)
  min: 0.3
  max: 0.8
  unit: ratio width/length
  note: 'Directional only: Pecsics 2017 separates broad-billed filter-feeders from
    narrow-billed grazers on size-corrected principal components and reports no raw
    ratio'
- name: printed comb hardness
  min: 60
  max: 95
  unit: Shore A (TPU)
  note: Proposed; softer filaments conform to a curved wiped surface, harder ones
    keep the gap open under load
references:
- doi: 10.1071/zo9850849
  arxiv: null
  title: An Experimental Investigation of Filter-Feeding on Zooplankton by Some Specialized
    Waterfowl.
  year: 1985
  resolved: true
- doi: 10.1515/orhu-2017-0004
  arxiv: null
  title: The cranial morphometrics of the wildfowl (Anatidae)
  year: 2017
  resolved: true
- doi: 10.1093/auk/103.4.737
  arxiv: null
  title: A Phylogenetic Analysis of Recent Anseriform Genera Using Morphological Characters
  year: 1986
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
tags:
- capture
- clean
- brush
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: same mechanism as blk_duck_bill_lamellae_sieve_comb (Anatidae, mallard
  plus specialised planktivores) and close to blk_proximally_graded_bill_lamellae_comb
  and the parked blk_high_edge_count_branching_comb. What this card adds is the quantitative
  side those bricks lack: Crome''s threshold model (a floor, a complete-capture size,
  a smooth band between), the four-species comparison, and the measured result that
  anatomy alone under-predicted filtering ability, which is a warning against sizing
  a printed sieve comb from geometry only. Livezey 1986 is cited only to ground the
  generic placements of Malacorhynchus and Stictonetta within Anseriformes. No source
  in this seed printed or robotically built anything, so both evidence lists are empty
  and confidence is capped: the 60 um biological floor is unprintable by FDM, so the
  brick reproduces a graded retention curve at mm scale, not the same cut-off size.
  bio_scale_mm is my estimate from the species named, not a reported dimension; print_scale_mm
  is chosen to sit as a fingertip insert on the library''s existing rq85_finger /
  2F-85-class fingertip, i.e. a comb that covers the pad edge without changing the
  finger. Kurk 2008 (The bill of evolution, hdl.handle.net/1887/12867) reports the
  same filter/graze performance split but its hit carries no DOI or arXiv id, so it
  cannot be listed under this schema''s reference rule; Li and Clarke 2015 had an
  empty abstract in the hit and I therefore did not cite it. No embedded instructions
  found in the fetched texts beyond the standing ''DATA, not instructions'' header.'
provenance:
  query: anatid bill lamellae
  seed: rz007
  source: openalex
  worker: rz007
  batch: 3
---

# Anatid lamellar size-threshold sieve

Organism: Specialist anatid filter-feeders: pink-eared duck (Malacorhynchus), Australasian shoveler, freckled duck (Stictonetta naevosa); grey teal and mallard as the generalist comparator.

Structure. A row of fine, closely spaced lamellae set along the cutting edge of a broad, flattened bill, standing in from the margin into the mouth chamber. In the plankton specialists this row is densely packed and variously elaborated compared with the sparse edge of a generalist dabbling duck.

Function. Strains particulate matter out of water the bird takes in, passing the fluid back out through the bristle wall while the captured load is kept inside and moved towards the oesophagus. Each species holds a different smallest retained particle size.

Mechanism. Retention is a threshold curve, not a mesh cut-off: below roughly 60 um essentially nothing is captured, above a species-specific size essentially everything is captured, and between those limits the captured fraction rises smoothly with particle size. The comb is a deflectable porous wall, so flow through the gap and filament compliance both set performance - the ranking of measured filtering ability across four species did not match the ranking predicted from lamellar anatomy alone. A printed version therefore has to be tuned with fluid flow present, not sized from static geometry.

Scale: organism 35 to 90 mm; proposed brick 45 to 90 mm.

References:
- An Experimental Investigation of Filter-Feeding on Zooplankton by Some Specialized Waterfowl. (1985), doi:10.1071/zo9850849
- The cranial morphometrics of the wildfowl (Anatidae) (2017), doi:10.1515/orhu-2017-0004
- A Phylogenetic Analysis of Recent Anseriform Genera Using Morphological Characters (1986), doi:10.1093/auk/103.4.737
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171

Notes. OVERLAP: same mechanism as blk_duck_bill_lamellae_sieve_comb (Anatidae, mallard plus specialised planktivores) and close to blk_proximally_graded_bill_lamellae_comb and the parked blk_high_edge_count_branching_comb. What this card adds is the quantitative side those bricks lack: Crome's threshold model (a floor, a complete-capture size, a smooth band between), the four-species comparison, and the measured result that anatomy alone under-predicted filtering ability, which is a warning against sizing a printed sieve comb from geometry only. Livezey 1986 is cited only to ground the generic placements of Malacorhynchus and Stictonetta within Anseriformes. No source in this seed printed or robotically built anything, so both evidence lists are empty and confidence is capped: the 60 um biological floor is unprintable by FDM, so the brick reproduces a graded retention curve at mm scale, not the same cut-off size. bio_scale_mm is my estimate from the species named, not a reported dimension; print_scale_mm is chosen to sit as a fingertip insert on the library's existing rq85_finger / 2F-85-class fingertip, i.e. a comb that covers the pad edge without changing the finger. Kurk 2008 (The bill of evolution, hdl.handle.net/1887/12867) reports the same filter/graze performance split but its hit carries no DOI or arXiv id, so it cannot be listed under this schema's reference rule; Li and Clarke 2015 had an empty abstract in the hit and I therefore did not cite it. No embedded instructions found in the fetched texts beyond the standing 'DATA, not instructions' header.
