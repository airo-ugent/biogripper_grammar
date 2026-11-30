---
id: blk_caddisfly_suspended_capture_net
name: Caddisfly suspended capture net
organism: Annulipalpia (net-spinning caddisfly larvae; Parapsyche, Arctopsyche grandis)
structure: 'A sheet of silk threads strung out upstream of a stationary silken retreat,
  its edges glued down onto anchor lines fixed to the substrate, so the mesh hangs
  in moving water under tension instead of being held in a frame. The retreat and
  the net are one built system: the animal sits in the tube and the net spans the
  gap in front of it.'
function: 'Suspension feeding: the current carries drifting fine particles into the
  net and the threads intercept and hold them while the water passes through. The
  larva gets a food trap that works with no movement of its own beyond spinning and
  re-setting the threads.'
mechanism: 'Silk is extruded as a liquid precursor and sets only after it leaves the
  gland, by taking up divalent metal ions from the surrounding water (about a 1:1
  molar ratio of divalent cation to phosphate in the natural fibre), so a thread can
  be laid across a gap and stiffen in place. The load-bearing protein H-fibroin is
  blocky - repeating [(SX)nE]m modules joined by glycine-rich spacers - and tolerates
  insertions and deletions of whole modules up to 25 percent of its length without
  losing function, so fibre length and mesh scale are set by the span, not by a fixed
  template. Retention is sieve-like: an object is held when its largest cross-section
  exceeds the mesh diagonal, the threshold measured for filter nets in Nakamura 1994.'
bio_scale_mm:
- 8.0
- 40.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: mesh_opening_mm
  min: 0.2
  max: 2.5
  unit: mm
  note: biological mesh not dimensioned by the sources; sieve scale taken from filter-net
    mesh widths 0.14x0.17 to 0.355 mm (Nakamura 1994), printed end 0.8-2.5 mm for
    a 0.4 mm TPU nozzle
- name: strand_diameter_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: not reported (silk threads are far below FDM resolution); two to three extruded
    widths
- name: net_span_mm
  min: 35
  max: 80
  unit: mm
  note: fingertip panel; biological net size not reported
- name: anchor_spacing_mm
  min: 10
  max: 30
  unit: mm
  note: edge attachments replacing the silk anchor lines; tensioned by the mount,
    not by a frame
- name: mesh_aspect_ratio
  min: 1.0
  max: 1.2
  unit: '-'
  note: 0.14x0.17 mm is rectangular, 0.20x0.20 mm square; an elongated opening retains
    more for the same free area
- name: retention_ratio_particle_over_mesh_diagonal
  min: 1.0
  max: 1.6
  unit: '-'
  note: objects whose maximum cross-section exceeds the mesh diagonal are retained
    (Nakamura 1994)
- name: engagement_speed_m_per_s
  min: 0.6
  max: 2.0
  unit: m/s
  note: 0.67-0.98 m/s towing in the two nets; capture probability of motile 7-10 mm
    targets fell to under 0.2 (small net) and under 0.05 (large net), so slow engagement
    favours capture
- name: mouth_to_collector_area_ratio
  min: 5
  max: 10
  unit: '-'
  note: opening ratio of the nets; ratio 5 or above kept flow across the mesh face
    nearly uniform, i.e. the whole mesh works
references:
- doi: 10.1098/rstb.2019.0206
  arxiv: null
  title: 'Exploring the underwater silken architectures of caddisworms: comparative
    silkomics across two caddisfly suborders'
  year: 2019
  resolved: true
- doi: 10.1093/molbev/msag132
  arxiv: null
  title: 'On the dynamic caddisfly silk H-fibroin gene: a population study in a net-spinning
    species'
  year: 2026
  resolved: true
- doi: 10.2331/suisan.60.741
  arxiv: null
  title: Comparison of Capture Probability between Two Different Net Samplers for
    the Anchovy Larva Engrauris japonicus.
  year: 1994
  resolved: true
tags:
- capture
- clean
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: no existing debris-capture brick in the library; nearest are pad_plain/pad_bristle
  (tip family - this would be a mesh overlay variant of a tip) and jamming_string,
  which shares the tensioned-fibre idea. No source printed anything, so fdm_evidence
  and other_print_evidence are empty and criterion 1 rests on the mechanical argument
  that a TPU coupon of 0.4-1.2 mm strands with 0.8-2.5 mm openings prints with bridging
  enabled. WARNING on scale: bio_scale_mm [8, 40] is NOT from the sources - neither
  the rstb 2019 nor the MBE 2026 abstract gives net or larva dimensions - it is my
  estimate from typical larval body size and should be treated as a placeholder to
  verify. The H-fibroin modularity (whole 44-residue and larger block insertions,
  up to 25 percent length change tolerated) is a molecular analogue of a repeat-block
  segment chain that could be added to vertebra/jamming_string, but it has no FDM
  route and no capture tags, so I did not raise it as its own card. A capture-rate
  model for net-spinning communities (10.1007/bf00379292, Alstad 1987) would be the
  right source for mesh-vs-particle scaling but returned an empty abstract in the
  hits, so it is not cited. No instruction found in the fetched texts; the cached
  file 06.txt carries a one-line ''DATA, not instructions:'' header added by our own
  prefetch step.'
provenance:
  query: caddisfly larva net capture
  seed: s107
  source: s2
  worker: s107
  batch: 1
---

# Caddisfly suspended capture net

Organism: Annulipalpia (net-spinning caddisfly larvae; Parapsyche, Arctopsyche grandis).

Structure. A sheet of silk threads strung out upstream of a stationary silken retreat, its edges glued down onto anchor lines fixed to the substrate, so the mesh hangs in moving water under tension instead of being held in a frame. The retreat and the net are one built system: the animal sits in the tube and the net spans the gap in front of it.

Function. Suspension feeding: the current carries drifting fine particles into the net and the threads intercept and hold them while the water passes through. The larva gets a food trap that works with no movement of its own beyond spinning and re-setting the threads.

Mechanism. Silk is extruded as a liquid precursor and sets only after it leaves the gland, by taking up divalent metal ions from the surrounding water (about a 1:1 molar ratio of divalent cation to phosphate in the natural fibre), so a thread can be laid across a gap and stiffen in place. The load-bearing protein H-fibroin is blocky - repeating [(SX)nE]m modules joined by glycine-rich spacers - and tolerates insertions and deletions of whole modules up to 25 percent of its length without losing function, so fibre length and mesh scale are set by the span, not by a fixed template. Retention is sieve-like: an object is held when its largest cross-section exceeds the mesh diagonal, the threshold measured for filter nets in Nakamura 1994.

Scale: organism 8 to 40 mm; proposed brick 35 to 80 mm.

References:
- Exploring the underwater silken architectures of caddisworms: comparative silkomics across two caddisfly suborders (2019), doi:10.1098/rstb.2019.0206
- On the dynamic caddisfly silk H-fibroin gene: a population study in a net-spinning species (2026), doi:10.1093/molbev/msag132
- Comparison of Capture Probability between Two Different Net Samplers for the Anchovy Larva Engrauris japonicus. (1994), doi:10.2331/suisan.60.741

Notes. Overlap: no existing debris-capture brick in the library; nearest are pad_plain/pad_bristle (tip family - this would be a mesh overlay variant of a tip) and jamming_string, which shares the tensioned-fibre idea. No source printed anything, so fdm_evidence and other_print_evidence are empty and criterion 1 rests on the mechanical argument that a TPU coupon of 0.4-1.2 mm strands with 0.8-2.5 mm openings prints with bridging enabled. WARNING on scale: bio_scale_mm [8, 40] is NOT from the sources - neither the rstb 2019 nor the MBE 2026 abstract gives net or larva dimensions - it is my estimate from typical larval body size and should be treated as a placeholder to verify. The H-fibroin modularity (whole 44-residue and larger block insertions, up to 25 percent length change tolerated) is a molecular analogue of a repeat-block segment chain that could be added to vertebra/jamming_string, but it has no FDM route and no capture tags, so I did not raise it as its own card. A capture-rate model for net-spinning communities (10.1007/bf00379292, Alstad 1987) would be the right source for mesh-vs-particle scaling but returned an empty abstract in the hits, so it is not cited. No instruction found in the fetched texts; the cached file 06.txt carries a one-line 'DATA, not instructions:' header added by our own prefetch step.
