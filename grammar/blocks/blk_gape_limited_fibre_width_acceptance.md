---
id: blk_gape_limited_fibre_width_acceptance
name: Gape-limited fibre width acceptance
organism: 'Remiz spp. (penduline tits: R. coronatus, R. consobrinus, R. macronyx)'
structure: A closed bill makes a fixed envelope around a single strand at a time;
  penduline tit nests are built of that envelope, out of shredded plant stems, plant
  down, wool and, in R. coronatus, mud, with reed-leaf shreds and reed down in R.
  macronyx.
function: 'It sets which fibres the bird can pick up and lay at all, so wall composition
  follows the gripper: species with larger mean beak size tended to use wider nest
  fibres in the sampled nests.'
mechanism: A strand thicker than the closing envelope cannot be pinched securely and
  is dropped; a strand much thinner than it is gripped but the hold slips along the
  fibre, so the workable band sits below the gape. The wall thickness and loft that
  result are set by the accepted fibre band rather than by the material that happens
  to be available.
bio_scale_mm:
- 7.0
- 12.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: 'gape envelope: max media thickness accepted'
  min: 2
  max: 14
  unit: mm
  note: proposed print ladder; the source reports only the direction of the beak-size
    to fibre-width trend.
- name: single-strand acceptance slot widths on the pad face
  min: 0.5
  max: 8
  unit: mm
  note: proposed; sweep as a stepped ladder so one brick sorts media by gauge.
- name: number of acceptance slots across the pad
  min: 3
  max: 9
  unit: count
  note: proposed; more steps per print, coarser grip area each.
- name: slot depth below the pad face
  min: 2
  max: 10
  unit: mm
  note: proposed; must be deeper than the largest accepted fibre or nothing is held.
- name: pad-face land between slots
  min: 1
  max: 4
  unit: mm
  note: proposed; printable in PETG at the low end, keeps the gauge rigid.
- name: resulting packed media loft (output, not input)
  min: 3
  max: 25
  unit: mm
  note: proposed; the nest-scale analogue of wall thickness, which Hao 2026 quantifies
    as a nest parameter.
references:
- doi: 10.1002/ece3.73935
  arxiv: null
  title: A Comparison of Nest Structure and Materials in Three Species of Penduline
    Tits (Remiz spp.)
  year: 2026
  resolved: true
- doi: 10.1098/rstb.2022.0147
  arxiv: null
  title: Beak shape and nest material use in birds
  year: 2023
  resolved: true
tags:
- grasp
- capture
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Direct repeat of blk_beak_gape_gauge_for_media_sizing; kept only because it
  adds two references and a parameter axis the existing card lacks: Hao 2026 gives
  the first quantitative nest parameters (nest width, wall thickness, corridor length,
  nest mass) for penduline tits plus a material list per species, and reports that
  larger mean beak size goes with wider fibres and greater body length with larger
  nest inner diameter; Sheard 2023 shows beak morphology with diet and material access
  predicts material use across 5924 species at 68-97 percent accuracy. Both correlations
  are explicitly hedged by their authors as partly phylogenetic signal and sampling
  bias, so treat the direction, not the slope, as usable. New engineering content
  is the stepped-slot ladder idea: sort or reject the wipe media by gauge at the pad
  face. bio_scale_mm is my estimate for a penduline-tit bill; no source reports mm.
  Print scale chosen as a pad-face insert smaller than card 1 because it is a gauging
  skin, not a whole finger.'
provenance:
  query: bird beak manipulation nest material
  seed: m012
  source: s2
  worker: m012
  batch: 3
---

# Gape-limited fibre width acceptance

Organism: Remiz spp. (penduline tits: R. coronatus, R. consobrinus, R. macronyx).

Structure. A closed bill makes a fixed envelope around a single strand at a time; penduline tit nests are built of that envelope, out of shredded plant stems, plant down, wool and, in R. coronatus, mud, with reed-leaf shreds and reed down in R. macronyx.

Function. It sets which fibres the bird can pick up and lay at all, so wall composition follows the gripper: species with larger mean beak size tended to use wider nest fibres in the sampled nests.

Mechanism. A strand thicker than the closing envelope cannot be pinched securely and is dropped; a strand much thinner than it is gripped but the hold slips along the fibre, so the workable band sits below the gape. The wall thickness and loft that result are set by the accepted fibre band rather than by the material that happens to be available.

Scale: organism 7 to 12 mm; proposed brick 25 to 60 mm.

References:
- A Comparison of Nest Structure and Materials in Three Species of Penduline Tits (Remiz spp.) (2026), doi:10.1002/ece3.73935
- Beak shape and nest material use in birds (2023), doi:10.1098/rstb.2022.0147

Notes. Direct repeat of blk_beak_gape_gauge_for_media_sizing; kept only because it adds two references and a parameter axis the existing card lacks: Hao 2026 gives the first quantitative nest parameters (nest width, wall thickness, corridor length, nest mass) for penduline tits plus a material list per species, and reports that larger mean beak size goes with wider fibres and greater body length with larger nest inner diameter; Sheard 2023 shows beak morphology with diet and material access predicts material use across 5924 species at 68-97 percent accuracy. Both correlations are explicitly hedged by their authors as partly phylogenetic signal and sampling bias, so treat the direction, not the slope, as usable. New engineering content is the stepped-slot ladder idea: sort or reject the wipe media by gauge at the pad face. bio_scale_mm is my estimate for a penduline-tit bill; no source reports mm. Print scale chosen as a pad-face insert smaller than card 1 because it is a gauging skin, not a whole finger.
