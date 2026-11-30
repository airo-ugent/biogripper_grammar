---
id: blk_lemur_sublingua_toothcomb_cleaner
name: Lemur sublingua toothcomb cleaner
organism: Varecia variegata, Eulemur macaco, Lemur catta (Malagasy strepsirrhine lemurs)
structure: 'A second, tongue-like organ sits below the primary tongue: triangular
  with a single tip in Lemur catta, split into two asymmetric lobes in Eulemur macaco,
  and ending in several tips in Varecia variegata. Nectar-feeding species in the same
  set also carry large distinct papillae at the tongue tip and regular transverse
  dorsal folds.'
function: The sublingua is reported to clean the toothcomb, the horizontally forward-projecting
  lower incisors and canines, scraping what collects between the teeth; in these lemurs
  that includes pollen gathered while feeding non-destructively on flowers. The brushy
  tip and transverse folds serve the nectar-feeding side of the same organ.
mechanism: 'It works as a counter-comb: a compliant multi-tined blade drawn across
  a hard, fixed comb, with the tines thin enough to pass into each inter-dental gap
  so every stroke sweeps the gaps clear. Splitting the blade into lobes or several
  tips keeps contact along a row of teeth that curves and converges toward the front
  of the jaw, which is the same problem as cleaning a curved concave comb.'
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: blade_length_mm
  min: 15
  max: 35
  unit: mm
  note: proposed; no linear measurement in the text read
- name: tip_count
  min: 1
  max: 6
  unit: count
  note: 'from the source: one tip (Lemur catta), two lobes (Eulemur macaco), several
    tips (Varecia variegata)'
- name: tine_pitch_mm
  min: 1.5
  max: 3.5
  unit: mm
  note: proposed; must match the gap of the comb being cleaned
- name: tine_thickness_mm
  min: 0.6
  max: 1.6
  unit: mm
  note: proposed; thin enough to enter the gap, thick enough to print upright in TPU
- name: tine_height_mm
  min: 2
  max: 6
  unit: mm
  note: proposed; governs how deep into a tooth row the blade reaches before it binds
- name: backing_curvature_radius_mm
  min: 8
  max: 25
  unit: mm
  note: proposed; lets a rigid-backed blade follow a curved concave comb
references:
- doi: 10.3390/ani11102811
  arxiv: null
  title: 'The Tongue in Three Species of Lemurs: Flower and Nectar Feeding Adaptations'
  year: 2021
  resolved: true
- doi: 10.1002/jmor.1051480305
  arxiv: null
  title: Feeding adaptations in the hairs and tongues of nectar-feeding bats
  year: 1976
  resolved: true
tags:
- clean
- scrape
- capture
- brush
confidence: 0.7
status: verified
restricted: false
notes: 'Nothing printed; both evidence lists empty. Overlaps pad_bristle (insect grooming
  setae and combs, status template) most directly - this card is the stripping comb
  that mates with a loaded bristle array, so it is the missing half of that brick
  rather than a rival to it. It is also the natural partner for the fur-scale card
  and for the pad_pocket/pad_scales tips: a self-cleaning wipe pad that can be stripped
  by a comb on the opposite finger. Confidence is high for the geometry (0.6-1.6 mm
  tines in 95A TPU, or PETG if stiffness is wanted, print easily) and low for the
  biology as evidence: the paper is descriptive comparative anatomy and states the
  toothcomb-cleaning role as purported, citing older work, without measuring it. Full
  text available to me stopped at the beginning of the Results section (first 20k
  characters), so papillae counts and any dimensions in the later tables were not
  read; bio_scale_mm is my estimate for a strepsirrhine sublingua.'
provenance:
  query: bat tongue hairs nectar feeding
  seed: s088
  source: openalex
  worker: s088
  batch: 1
---

# Lemur sublingua toothcomb cleaner

Organism: Varecia variegata, Eulemur macaco, Lemur catta (Malagasy strepsirrhine lemurs).

Structure. A second, tongue-like organ sits below the primary tongue: triangular with a single tip in Lemur catta, split into two asymmetric lobes in Eulemur macaco, and ending in several tips in Varecia variegata. Nectar-feeding species in the same set also carry large distinct papillae at the tongue tip and regular transverse dorsal folds.

Function. The sublingua is reported to clean the toothcomb, the horizontally forward-projecting lower incisors and canines, scraping what collects between the teeth; in these lemurs that includes pollen gathered while feeding non-destructively on flowers. The brushy tip and transverse folds serve the nectar-feeding side of the same organ.

Mechanism. It works as a counter-comb: a compliant multi-tined blade drawn across a hard, fixed comb, with the tines thin enough to pass into each inter-dental gap so every stroke sweeps the gaps clear. Splitting the blade into lobes or several tips keeps contact along a row of teeth that curves and converges toward the front of the jaw, which is the same problem as cleaning a curved concave comb.

Scale: organism 15 to 30 mm; proposed brick 20 to 50 mm.

References:
- The Tongue in Three Species of Lemurs: Flower and Nectar Feeding Adaptations (2021), doi:10.3390/ani11102811
- Feeding adaptations in the hairs and tongues of nectar-feeding bats (1976), doi:10.1002/jmor.1051480305

Notes. Nothing printed; both evidence lists empty. Overlaps pad_bristle (insect grooming setae and combs, status template) most directly - this card is the stripping comb that mates with a loaded bristle array, so it is the missing half of that brick rather than a rival to it. It is also the natural partner for the fur-scale card and for the pad_pocket/pad_scales tips: a self-cleaning wipe pad that can be stripped by a comb on the opposite finger. Confidence is high for the geometry (0.6-1.6 mm tines in 95A TPU, or PETG if stiffness is wanted, print easily) and low for the biology as evidence: the paper is descriptive comparative anatomy and states the toothcomb-cleaning role as purported, citing older work, without measuring it. Full text available to me stopped at the beginning of the Results section (first 20k characters), so papillae counts and any dimensions in the later tables were not read; bio_scale_mm is my estimate for a strepsirrhine sublingua.
