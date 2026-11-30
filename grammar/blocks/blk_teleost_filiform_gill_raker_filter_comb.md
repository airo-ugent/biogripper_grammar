---
id: blk_teleost_filiform_gill_raker_filter_comb
name: Teleost filiform gill-raker filter comb
organism: Parapimelodus valenciennis, P. nigribarbis (planktivorous catfish), Hypostomus
  commersonii (detritivorous loricariid), Iheringichthys labrosus (benthophagous catfish)
structure: A row of slender, tapering cartilaginous or bony rakers projecting inward
  from the anterior face of a curved branchial arch, each carrying a field of smaller
  spines, with the gill filaments behind them. Planktivores and detritivores have
  long filiform rakers nearly touching; the benthophage has short laminar, widely
  spaced ones.
function: Strains particles out of water taken in the mouth and expelled through the
  arches, retaining plankton and fine detritus while letting sand and inorganic matter
  pass. It also shields the delicate filaments behind it from abrasion by solid particles.
mechanism: Sieving at the gap between rakers, with direct interception and inertial
  impaction on the raker shafts; the cut-off is set by gap width and shaft diameter.
  In planktivores and detritivores most of the flow runs tangentially along the row
  (crossflow), so retained particles aggregate into clumps far larger than the apparent
  pore and are swept toward the oesophagus instead of blinding the screen. Gap, raker
  length and spine count grow with the fish, so one animal's screen changes its cut-off
  as it matures.
bio_scale_mm:
- 1.4
- 36.5
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: rakers_per_arch
  min: 5.1
  max: 117.8
  unit: count
  note: 'Almeida 2013 Table 1 column n, arches 1-4: 5.1 (Hoplias, piscivore) to 117.8
    (Hypostomus fourth arch, detritivore)'
- name: raker_length
  min: 1.4
  max: 36.5
  unit: mm
  note: reported intercepts of length-vs-fish-length regressions (fish 9.2-27.5 cm);
    first arch longest, longest rows in Parapimelodus
- name: inter_raker_gap
  min: 0.09
  max: 8.72
  unit: mm
  note: closest in Hypostomus (0.09-0.32) and Parapimelodus (0.7-1.3), widest in Iheringichthys
    (5.4) and Hoplias (8.7)
- name: gap_over_retained_particle
  min: null
  max: null
  unit: '-'
  note: silver carp holds 4-85 um particles behind raker gaps of the same order as
    the coarse species here, so clumping in crossflow, not the gap alone, sets the
    cut-off; neither paper states the ratio
- name: raker_cross_section
  min: null
  max: null
  unit: form
  note: filiform/lanceolate (planktivores), tuberous (Oreochromis), short triangular
    (Serrasalmus), laminar (Iheringichthys), cylindrical (Clarias)
- name: insertion_angle
  min: null
  max: null
  unit: deg
  note: rakers arise at acute angles to the arch (Clarias, Elsheikh 2013); no numeric
    value reported
- name: printed_peg_gap
  min: 2.0
  max: 6.0
  unit: mm
  note: 'proposed: 10-20x the finest biological gap so FDM walls stay printable; set
    just above the debris you want to keep'
- name: printed_comb_arc_span
  min: 45
  max: 90
  unit: mm
  note: 'proposed: one monolithic finger-tip sector carrying 8-30 pegs'
references:
- doi: 10.1590/s0103-84782013005000142
  arxiv: null
  title: 'Gill rakers in six teleost species: influence of feeding habit and body
    size'
  year: 2013
  resolved: true
- doi: 10.1016/j.jobaz.2013.07.005
  arxiv: null
  title: Scanning electron microscopic studies of gill arches and rakers in relation
    to feeding habits of some fresh water fishes
  year: 2013
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'bio_scale_mm is one raker (base to tip), not the arch row: no source reports
  the length of a raker row, so the comb sector is what the printed brick has to size
  itself against. Print scale chosen as a fingertip/segment sector that a 0.4 mm nozzle
  can print in one part with drafted pegs; a plain mechanical argument, no printed
  version exists in this literature. Overlaps pad_bristle (insect grooming setae and
  combs, still no source card): same bristle array, different job - here the array
  is a screen across a flow rather than a contact comb, and it adds real gap/length/count
  numbers pad_bristle has none of. Also overlaps fin_ray (an arch-borne ray) only
  in the supporting-arc idea. The useful transfer is a graded peg row whose gap sets
  what is kept while the tangential stroke keeps it from clogging, which is the failure
  mode of a debris-collecting wipe pad in a wet corner.'
provenance:
  query: gill rakers filter feeding particle capture
  seed: s097
  source: openalex
  worker: s097
  batch: 1
---

# Teleost filiform gill-raker filter comb

Organism: Parapimelodus valenciennis, P. nigribarbis (planktivorous catfish), Hypostomus commersonii (detritivorous loricariid), Iheringichthys labrosus (benthophagous catfish).

Structure. A row of slender, tapering cartilaginous or bony rakers projecting inward from the anterior face of a curved branchial arch, each carrying a field of smaller spines, with the gill filaments behind them. Planktivores and detritivores have long filiform rakers nearly touching; the benthophage has short laminar, widely spaced ones.

Function. Strains particles out of water taken in the mouth and expelled through the arches, retaining plankton and fine detritus while letting sand and inorganic matter pass. It also shields the delicate filaments behind it from abrasion by solid particles.

Mechanism. Sieving at the gap between rakers, with direct interception and inertial impaction on the raker shafts; the cut-off is set by gap width and shaft diameter. In planktivores and detritivores most of the flow runs tangentially along the row (crossflow), so retained particles aggregate into clumps far larger than the apparent pore and are swept toward the oesophagus instead of blinding the screen. Gap, raker length and spine count grow with the fish, so one animal's screen changes its cut-off as it matures.

Scale: organism 1.4 to 36.5 mm; proposed brick 45 to 90 mm.

References:
- Gill rakers in six teleost species: influence of feeding habit and body size (2013), doi:10.1590/s0103-84782013005000142
- Scanning electron microscopic studies of gill arches and rakers in relation to feeding habits of some fresh water fishes (2013), doi:10.1016/j.jobaz.2013.07.005

Notes. bio_scale_mm is one raker (base to tip), not the arch row: no source reports the length of a raker row, so the comb sector is what the printed brick has to size itself against. Print scale chosen as a fingertip/segment sector that a 0.4 mm nozzle can print in one part with drafted pegs; a plain mechanical argument, no printed version exists in this literature. Overlaps pad_bristle (insect grooming setae and combs, still no source card): same bristle array, different job - here the array is a screen across a flow rather than a contact comb, and it adds real gap/length/count numbers pad_bristle has none of. Also overlaps fin_ray (an arch-borne ray) only in the supporting-arc idea. The useful transfer is a graded peg row whose gap sets what is kept while the tangential stroke keeps it from clogging, which is the failure mode of a debris-collecting wipe pad in a wet corner.
