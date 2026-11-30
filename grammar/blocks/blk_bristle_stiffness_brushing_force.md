---
id: blk_bristle_stiffness_brushing_force
name: Bristle stiffness brushing-force cleaning dose
organism: none (nylon bristle field of a denture brush / toothbrush head, loaded against
  a stained acrylic or dentin plate)
structure: Many short nylon rods standing vertically, potted at their bases and trimmed
  to a common free length of 7 mm, presenting a flat bristle face. A universal-testing
  machine presses that face onto a load cell, and the same face scrubs a coated plate
  in a reciprocating rig.
function: Delivers a scrubbing contact to a hard, stained surface so that repeated
  strokes lift the stain off; the harder the brush face resists, the more applied
  load reaches the surface as shear instead of bristle bending.
mechanism: 'The field fails as a bundle, not as individual rods: the load at which
  the whole bristle face collapses (35-47 N) is set by effective contact area, rod
  length and rod count, and it ranked the brushes in the opposite order to single-bristle
  stiffness. Cleaning area grows with applied load only while more load still produces
  contact, so a compliant field is ahead at low load and a stiff field only overtakes
  it above roughly 3 N. Force therefore trades against stiffness rather than replacing
  it.'
bio_scale_mm:
- 7.0
- 20.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: bristle_free_length_mm
  min: 7
  max: 7
  unit: mm
  note: single-bristle specimens trimmed to 7 mm and embedded vertically in autopolymerising
    resin; bent at a 1.0 mm/s crosshead speed
- name: bristle_field_buckling_load_N
  min: 35
  max: 47
  unit: N
  note: whole bristle face pressed onto a load cell at 10.0 mm/s; three brushes at
    35, 45 and 47 N
- name: applied_brushing_force_N
  min: 1
  max: 9.8
  unit: N
  note: 1, 2, 3 and 4 N in the toothbrush trial; 100 g, 300 g and 1000 g (0.98, 2.94,
    9.8 N) constant loads in the plate rig
- name: stroke_rate_per_min
  min: 60
  max: 60
  unit: strokes/min
  note: brushing machine speed
- name: stroke_length_mm
  min: 70
  max: 70
  unit: mm
  note: acrylic plate translated 70 mm per cleaning test on a 20 x 70 mm plate
- name: brushing_duration_min
  min: 2
  max: 25
  unit: min
  note: cleaning measured planimetrically after 2 min and after 25 min
references:
- doi: 10.5167/uzh-234426
  arxiv: null
  title: Effect of Toothbrush Bristle Stiffness and Brushing Force on Cleaning Efficacy
  year: 2023
  resolved: true
tags:
- brush
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Measured values. Tanner/Singh/Svellenti/Hamza 2023 (doi 10.5167/uzh-234426):
  80 bovine dentin samples, 8 groups n=10, tea stain, RDA 67 abrasive, 60 strokes/min,
  25 min total; soft brush showed no force effect at 2 min, at 25 min soft cleaned
  better at 4 N than at 1 N and 2 N; medium brush cleaned worse only at 1 N; at 25
  min soft and medium were statistically indistinguishable. Denture-brush study (Hirota/Watanabe/Sugiura/Sakakibara,
  J. Gifu Dent. Soc. 53(1) 25-34, 2026 - NO DOI in the hit record, pdf at https://asahi-u.repo.nii.ac.jp/record/2000681/files/gifushika531_2534_2026.pdf,
  so cited here rather than in references): bristles trimmed to 7 mm, single-bristle
  buckling strength at 1.0 mm/s showed no significant difference among ten nylon brushes;
  assembly buckling loads 35 N (Tuffdent), 45 N (Sunstar), 47 N (Erac) at 10.0 mm/s,
  ranking inverted relative to single-bristle stiffness; ink/starch paste 2:8 by weight
  coated on a 20 x 70 mm acrylic plate, plate moved 70 mm under 100 g / 300 g / 1000
  g, cleaned area binarised in ImageJ; cleaning area rose at loads >=300 g, load-vs-area
  correlation >=0.9 for Sunstar and Erac but 0.61 for Tuffdent; a silicone assistive
  grip raised brushing pressure by 4.6% (normal men), 21.2% (frail men), 63.6% (normal
  women), 44.2% (frail women); 117 participants aged >=65, grip thresholds 25 kg men
  / 20 kg women. Design rule for a printed brick: put the load-deflection budget in
  the rod length and count, and expect the soft-face brick to win below ~3 N and the
  stiff-face brick above it. Overlap: pad_bristle, and closest to its sources blk_softer_bristles_clean_better_while
  (same stiffness-vs-wear trade) and blk_thin_wall_pla_bristle_beats_soft_resin; this
  card adds a bundle-buckling load in N and a load/cleaning correlation, not a printed
  build. print_scale_mm 25-60 mm is a fingertip brush-pad envelope (a ~20 mm bristle
  face on a printable base), consistent with the 8-30 mm length already templated
  on pad_bristle. No source printed by FDM or any other process, so both evidence
  lists are empty and confidence is capped.'
provenance:
  query: brush cleaning force bristle bending
  seed: w009
  source: openalex
  worker: w009
  batch: 4
---

# Bristle stiffness brushing-force cleaning dose

Organism: none (nylon bristle field of a denture brush / toothbrush head, loaded against a stained acrylic or dentin plate).

Structure. Many short nylon rods standing vertically, potted at their bases and trimmed to a common free length of 7 mm, presenting a flat bristle face. A universal-testing machine presses that face onto a load cell, and the same face scrubs a coated plate in a reciprocating rig.

Function. Delivers a scrubbing contact to a hard, stained surface so that repeated strokes lift the stain off; the harder the brush face resists, the more applied load reaches the surface as shear instead of bristle bending.

Mechanism. The field fails as a bundle, not as individual rods: the load at which the whole bristle face collapses (35-47 N) is set by effective contact area, rod length and rod count, and it ranked the brushes in the opposite order to single-bristle stiffness. Cleaning area grows with applied load only while more load still produces contact, so a compliant field is ahead at low load and a stiff field only overtakes it above roughly 3 N. Force therefore trades against stiffness rather than replacing it.

Scale: organism 7 to 20 mm; proposed brick 25 to 60 mm.

References:
- Effect of Toothbrush Bristle Stiffness and Brushing Force on Cleaning Efficacy (2023), doi:10.5167/uzh-234426

Notes. Measured values. Tanner/Singh/Svellenti/Hamza 2023 (doi 10.5167/uzh-234426): 80 bovine dentin samples, 8 groups n=10, tea stain, RDA 67 abrasive, 60 strokes/min, 25 min total; soft brush showed no force effect at 2 min, at 25 min soft cleaned better at 4 N than at 1 N and 2 N; medium brush cleaned worse only at 1 N; at 25 min soft and medium were statistically indistinguishable. Denture-brush study (Hirota/Watanabe/Sugiura/Sakakibara, J. Gifu Dent. Soc. 53(1) 25-34, 2026 - NO DOI in the hit record, pdf at https://asahi-u.repo.nii.ac.jp/record/2000681/files/gifushika531_2534_2026.pdf, so cited here rather than in references): bristles trimmed to 7 mm, single-bristle buckling strength at 1.0 mm/s showed no significant difference among ten nylon brushes; assembly buckling loads 35 N (Tuffdent), 45 N (Sunstar), 47 N (Erac) at 10.0 mm/s, ranking inverted relative to single-bristle stiffness; ink/starch paste 2:8 by weight coated on a 20 x 70 mm acrylic plate, plate moved 70 mm under 100 g / 300 g / 1000 g, cleaned area binarised in ImageJ; cleaning area rose at loads >=300 g, load-vs-area correlation >=0.9 for Sunstar and Erac but 0.61 for Tuffdent; a silicone assistive grip raised brushing pressure by 4.6% (normal men), 21.2% (frail men), 63.6% (normal women), 44.2% (frail women); 117 participants aged >=65, grip thresholds 25 kg men / 20 kg women. Design rule for a printed brick: put the load-deflection budget in the rod length and count, and expect the soft-face brick to win below ~3 N and the stiff-face brick above it. Overlap: pad_bristle, and closest to its sources blk_softer_bristles_clean_better_while (same stiffness-vs-wear trade) and blk_thin_wall_pla_bristle_beats_soft_resin; this card adds a bundle-buckling load in N and a load/cleaning correlation, not a printed build. print_scale_mm 25-60 mm is a fingertip brush-pad envelope (a ~20 mm bristle face on a printable base), consistent with the 8-30 mm length already templated on pad_bristle. No source printed by FDM or any other process, so both evidence lists are empty and confidence is capped.
