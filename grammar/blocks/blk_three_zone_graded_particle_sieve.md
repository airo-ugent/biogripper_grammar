---
id: blk_three_zone_graded_particle_sieve
name: Three-zone graded particle sieve
organism: Camponotus rufifemur (carpenter ant)
structure: 'The tarsal notch is divided along the stroke into three zones with different
  openings: thick conical bristles with the widest gaps, a regular comb of stiff evenly
  spaced cuticular outgrowths with the narrowest gaps, and a brush of flexible setae
  with intermediate gaps. The tibial spur repeats the comb-plus-brush pairing at smaller
  overall size.'
function: 'It removes and sorts contaminant particles by size in a single pass: the
  widest zone takes the coarsest load first and the finest dust is held in the dense
  brush, largely by adhesion. The ant empties the zones with its mouthparts, which
  keeps the fine end from clogging.'
mechanism: Each zone acts as a sieve whose opening is smaller than the particle it
  retains, so after one stroke 43 um and 25 um beads sat almost exclusively in the
  bristle and comb zones, 10 um beads also appeared in the brush, and 1 um beads were
  caught mainly in the brush. Running wide to narrow along the stroke direction sheds
  the bulk early so it never reaches the fine zone, which is why the brush keeps working.
  Copied as one pad with stepped gap widths, a single wipe becomes a size-fractionated
  capture instead of a smear.
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: zone_count
  min: 3
  max: 5
  unit: count
  note: number of sequential gap-width zones on one pad; the ant has three on the
    notch and two on the spur.
- name: gap_step_ratio
  min: 2
  max: 4
  unit: ratio
  note: consecutive gap widths along the stroke. The source gives the ordering (bristles
    wider than brush wider than comb) and significance tests, not absolute values,
    so this ratio is a design choice.
- name: comb_gap
  min: 0.3
  max: 0.8
  unit: mm
  note: finest printable step; below about 0.3 mm FDM cannot hold the pitch in TPU.
- name: brush_gap
  min: 1.0
  max: 3.0
  unit: mm
  note: middle step, flexible setae.
- name: bristle_gap
  min: 3.0
  max: 8.0
  unit: mm
  note: coarsest leading step.
- name: zone_length
  min: 4
  max: 20
  unit: mm
  note: axial length of each step; must exceed the surface feature it sieves so particles
    are trapped rather than skipped.
- name: retained_particle_min
  min: 200
  max: 5000
  unit: um
  note: finest debris a printed sieve can actually hold; the ant's 1 um fraction is
    unreachable at FDM scale and needs a felt or media layer behind the comb.
references:
- doi: 10.1098/rsos.150129
  arxiv: null
  title: Functional morphology and efficiency of the antenna cleaner in Camponotus
    rufifemur ants
  year: 2015
  resolved: true
tags:
- clean
- capture
- brush
- scrape
confidence: 0.5
status: verified
restricted: false
notes: 'Companion to the notch-spur clamp card, same organ: that one is the clamp
  kinematics, this one is the gap-width sequence, which can be reused on any pad or
  insert. Overlaps pad_bristle, and for particle retention it touches the debris capture
  class. The size-fractionation evidence is direct (bead distribution by zone after
  one stroke), but absolute gap widths are only in figure 3 and the supplied full
  text is truncated before the values, so gap_step_ratio and zone_count are envelopes,
  not source data. print_scale_mm chosen so the stepped gaps span 0.3-8 mm inside
  one 20-60 mm fingertip-sized part, printable without post-processing.'
provenance:
  query: insect antenna cleaning comb mechanics
  seed: s081
  source: s2
  worker: s081
  batch: 1
---

# Three-zone graded particle sieve

Organism: Camponotus rufifemur (carpenter ant).

Structure. The tarsal notch is divided along the stroke into three zones with different openings: thick conical bristles with the widest gaps, a regular comb of stiff evenly spaced cuticular outgrowths with the narrowest gaps, and a brush of flexible setae with intermediate gaps. The tibial spur repeats the comb-plus-brush pairing at smaller overall size.

Function. It removes and sorts contaminant particles by size in a single pass: the widest zone takes the coarsest load first and the finest dust is held in the dense brush, largely by adhesion. The ant empties the zones with its mouthparts, which keeps the fine end from clogging.

Mechanism. Each zone acts as a sieve whose opening is smaller than the particle it retains, so after one stroke 43 um and 25 um beads sat almost exclusively in the bristle and comb zones, 10 um beads also appeared in the brush, and 1 um beads were caught mainly in the brush. Running wide to narrow along the stroke direction sheds the bulk early so it never reaches the fine zone, which is why the brush keeps working. Copied as one pad with stepped gap widths, a single wipe becomes a size-fractionated capture instead of a smear.

Scale: organism 0.15 to 0.6 mm; proposed brick 20 to 60 mm.

References:
- Functional morphology and efficiency of the antenna cleaner in Camponotus rufifemur ants (2015), doi:10.1098/rsos.150129

Notes. Companion to the notch-spur clamp card, same organ: that one is the clamp kinematics, this one is the gap-width sequence, which can be reused on any pad or insert. Overlaps pad_bristle, and for particle retention it touches the debris capture class. The size-fractionation evidence is direct (bead distribution by zone after one stroke), but absolute gap widths are only in figure 3 and the supplied full text is truncated before the values, so gap_step_ratio and zone_count are envelopes, not source data. print_scale_mm chosen so the stepped gaps span 0.3-8 mm inside one 20-60 mm fingertip-sized part, printable without post-processing.
