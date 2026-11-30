---
id: blk_crayfish_gastric_mill_graded_teeth
name: Crayfish gastric mill graded teeth
organism: Procambarus clarkii (red swamp crayfish, Cambaridae), gastric mill lateral
  and medial teeth
structure: Opposing lateral teeth with ridges and cusps and a medial tooth inside
  the foregut, millimetre scale, with a silicon-rich hard epicuticle over a softer
  exocuticle and endocuticle.
function: The teeth grind and fragment food against each other inside the stomach.
mechanism: Hardness and stiffness fall from the working surface towards the interior,
  so a thin hard skin takes the abrasive contact while a tougher, softer core carries
  bending; the epicuticle is among the hardest invertebrate materials because of its
  silicon content.
bio_scale_mm:
- 0.8
- 10.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: skin_thickness_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: 'my proposal: PLA or PETG skin over a TPU 95A core printed in one job'
- name: ridge_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: my proposal for a ridged scraper face
- name: tooth_length_mm
  min: 10
  max: 40
  unit: mm
  note: my proposal
references:
- doi: 10.1038/s41598-022-22724-w
  arxiv: null
  title: Mechanical properties, degree of sclerotisation and elemental composition
    of the gastric mill in the red swamp crayfish Procambarus clarkii (Decapoda, Crustacea)
  year: 2022
  resolved: true
tags:
- scrape
confidence: 0.4
status: verified
restricted: false
notes: 'Opus escalation card for seed k022 (worker output failed the schema twice:
  cards without restricted), from the abstract and full text 00. Printable framing,
  not from the source: a ridged scraper edge with a hard PLA or PETG skin over a TPU
  core, a two-material print on the H2D. Scale bars in the source span 0.8 to 3 mm
  for teeth and the whole mill. No print evidence. The other hits (flatworm thesis
  summary, three 19th- and 20th-century natural-history books) carry no mechanism
  and were not carded. No embedded instructions found.'
provenance:
  query: radula inspired scraper
  seed: k022
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Crayfish gastric mill graded teeth

Organism: Procambarus clarkii (red swamp crayfish, Cambaridae), gastric mill lateral and medial teeth.

Structure. Opposing lateral teeth with ridges and cusps and a medial tooth inside the foregut, millimetre scale, with a silicon-rich hard epicuticle over a softer exocuticle and endocuticle.

Function. The teeth grind and fragment food against each other inside the stomach.

Mechanism. Hardness and stiffness fall from the working surface towards the interior, so a thin hard skin takes the abrasive contact while a tougher, softer core carries bending; the epicuticle is among the hardest invertebrate materials because of its silicon content.

Scale: organism 0.8 to 10 mm; proposed brick 10 to 40 mm.

References:
- Mechanical properties, degree of sclerotisation and elemental composition of the gastric mill in the red swamp crayfish Procambarus clarkii (Decapoda, Crustacea) (2022), doi:10.1038/s41598-022-22724-w

Notes. Opus escalation card for seed k022 (worker output failed the schema twice: cards without restricted), from the abstract and full text 00. Printable framing, not from the source: a ridged scraper edge with a hard PLA or PETG skin over a TPU core, a two-material print on the H2D. Scale bars in the source span 0.8 to 3 mm for teeth and the whole mill. No print evidence. The other hits (flatworm thesis summary, three 19th- and 20th-century natural-history books) carry no mechanism and were not carded. No embedded instructions found.
