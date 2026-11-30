---
id: blk_chiton_tooth_stiffness_graded_tip
name: Chiton tooth stiffness-graded tip
organism: Cryptochiton stelleri (rock-grazing chiton, Polyplacophora), radular tooth
  cusp and stylus
structure: A single grazing tooth built from two amorphous but structurally distinct
  mineral phases sitting in neighbouring microarchitectural domains, with nano-dispersed
  santabarbaraite, an amorphous iron hydroxyphosphate of low iron and high water content,
  in the stylus behind the harder mineralised cusp. The result is a continuous gradient
  rather than a hard part joined to a soft one.
function: 'Lets the chiton rasp organisms off rock: the tip stays hard enough to cut
  while the stylus behind it is stiff yet tough and low-density, so the tooth survives
  repeated impact against stone without shattering.'
mechanism: Biomineralisation places two amorphous phases side by side, and this persistent
  polyamorphism extends the range over which hardness and stiffness vary by at least
  a factor of two across one tooth. Load entering the hard tip is graded down through
  the stylus, so the stress step at the interface with the soft radular membrane is
  spread out instead of concentrated at a joint. The authors note that ferric phosphates
  with low iron and high water content are a stratagem for strong composites of low
  density.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence:
- Bio-inspired inks of chitosan plus mineral precursors, three-dimensional printed
  into tunable composites strengthened by amorphous nanoparticles precipitated in
  situ (process unstated, ink-based and not filament), Stegbauer 2021
actuation:
- passive
- host_jaw
parameters:
- name: hardness_stiffness_range
  min: 2
  max: null
  unit: ratio
  note: the tooth hardness and stiffness vary by at least a factor of two across its
    domains, the target for a dual-durometer print
- name: phase_type
  min: null
  max: null
  unit: null
  note: two amorphous (non-crystalline) phases in neighbouring domains, not a crystalline
    versus amorphous pair
- name: stylus_mineral
  min: null
  max: null
  unit: null
  note: santabarbaraite, an amorphous iron hydroxyphosphate, nano-dispersed, low iron
    and high water content
- name: gradient_zones
  min: 2
  max: 4
  unit: count
  note: 'PROPOSED: discrete print zones standing in for the continuous biological
    gradient'
- name: tip_to_body_stiffness_ratio
  min: 2
  max: 20
  unit: '-'
  note: 'PROPOSED: reachable by pairing TPU 85A or 95A body with a PETG tip insert;
    no filament data in the source'
- name: tooth_length_mm
  min: 8
  max: 25
  unit: mm
  note: PROPOSED brick size; the abstract gives no tooth dimensions
references:
- doi: 10.1073/pnas.2020160118
  arxiv: null
  title: 'Persistent polyamorphism in the chiton tooth: From a new biomineral to inks
    for additive manufacturing'
  year: 2021
  resolved: true
tags:
- scrape
- clean
- stiffen
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Abstract only; this hit had no text_file. The one quantitative claim available
  is that hardness and stiffness vary by at least a factor of two, so no dimensions,
  forces or modulus values were visible and every geometric parameter is marked PROPOSED.
  bio_scale_mm 0.1-2.0 mm is an INFERRED order of magnitude for a grazing radular
  tooth together with its stylus, since the source reports none. The mineralogy (santabarbaraite,
  chitosan inks) cannot be reproduced in TPU, PETG or PLA at all, so confidence is
  the lowest of the set and what transfers is only the stiffness GRADING, achievable
  by dual-extruding a hard tip into a soft tooth body or by setting a PETG tip into
  a TPU print. The printing in the source is ink-based additive manufacturing with
  an unstated process, not fused filament, so it sits in other_print_evidence and
  fdm_evidence stays empty per the batch rule. OVERLAP: tip_nail_scoop, whose sources
  blk_duck_lingual_nail_hard_backed_soft_tip and blk_soft_tpu_fingertip_with_embedded_nail
  already carry the hard-tip-on-soft-body idea; this card adds the mollusc mechanism,
  the factor-of-two target for the gradient and a printed-composite reference. It
  also cuts against pad_bristle source blk_thin_wall_pla_bristle_beats_soft_resin,
  which argues the rigid element wins; same design question, opposite conclusion,
  so the comparison is worth keeping.'
provenance:
  query: radula inspired robot
  seed: c016
  source: openalex
  worker: c016
  batch: 4
---

# Chiton tooth stiffness-graded tip

Organism: Cryptochiton stelleri (rock-grazing chiton, Polyplacophora), radular tooth cusp and stylus.

Structure. A single grazing tooth built from two amorphous but structurally distinct mineral phases sitting in neighbouring microarchitectural domains, with nano-dispersed santabarbaraite, an amorphous iron hydroxyphosphate of low iron and high water content, in the stylus behind the harder mineralised cusp. The result is a continuous gradient rather than a hard part joined to a soft one.

Function. Lets the chiton rasp organisms off rock: the tip stays hard enough to cut while the stylus behind it is stiff yet tough and low-density, so the tooth survives repeated impact against stone without shattering.

Mechanism. Biomineralisation places two amorphous phases side by side, and this persistent polyamorphism extends the range over which hardness and stiffness vary by at least a factor of two across one tooth. Load entering the hard tip is graded down through the stylus, so the stress step at the interface with the soft radular membrane is spread out instead of concentrated at a joint. The authors note that ferric phosphates with low iron and high water content are a stratagem for strong composites of low density.

Scale: organism 0.1 to 2 mm; proposed brick 8 to 25 mm.

Other print evidence (not FDM):
- Bio-inspired inks of chitosan plus mineral precursors, three-dimensional printed into tunable composites strengthened by amorphous nanoparticles precipitated in situ (process unstated, ink-based and not filament), Stegbauer 2021

References:
- Persistent polyamorphism in the chiton tooth: From a new biomineral to inks for additive manufacturing (2021), doi:10.1073/pnas.2020160118

Notes. Abstract only; this hit had no text_file. The one quantitative claim available is that hardness and stiffness vary by at least a factor of two, so no dimensions, forces or modulus values were visible and every geometric parameter is marked PROPOSED. bio_scale_mm 0.1-2.0 mm is an INFERRED order of magnitude for a grazing radular tooth together with its stylus, since the source reports none. The mineralogy (santabarbaraite, chitosan inks) cannot be reproduced in TPU, PETG or PLA at all, so confidence is the lowest of the set and what transfers is only the stiffness GRADING, achievable by dual-extruding a hard tip into a soft tooth body or by setting a PETG tip into a TPU print. The printing in the source is ink-based additive manufacturing with an unstated process, not fused filament, so it sits in other_print_evidence and fdm_evidence stays empty per the batch rule. OVERLAP: tip_nail_scoop, whose sources blk_duck_lingual_nail_hard_backed_soft_tip and blk_soft_tpu_fingertip_with_embedded_nail already carry the hard-tip-on-soft-body idea; this card adds the mollusc mechanism, the factor-of-two target for the gradient and a printed-composite reference. It also cuts against pad_bristle source blk_thin_wall_pla_bristle_beats_soft_resin, which argues the rigid element wins; same design question, opposite conclusion, so the comparison is worth keeping.
