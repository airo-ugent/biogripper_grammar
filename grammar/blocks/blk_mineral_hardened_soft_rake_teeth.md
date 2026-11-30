---
id: blk_mineral_hardened_soft_rake_teeth
name: Mineral-hardened soft rake teeth
organism: Limnotrochus thomsoni and Lavigeria grandis (family Paludomidae, gastropods),
  radular teeth
structure: Relatively soft, chitinous radular teeth whose every surface carries a
  high proportion of calcium, and which contain an internal canal, not previously
  detected in Gastropoda, proposed as the pathway that delivers minerals during tooth
  maturation. Limnotrochus rakes algae off sand grains; Lavigeria uses soft outer
  teeth to gather particles already loosened from rock.
function: 'Lets the animal forage on abrasive sand without the heavily mineralised
  hard tips that rock grazers use: the surface enrichment reduces abrasion and the
  internal canal keeps re-supplying it, so the tooth keeps working instead of blunting.'
mechanism: Wear is handled as a sacrificial, continuously replenished surface rather
  than as bulk hardness. Scratches on all tooth faces mean every side meets abrasive
  particles, so the mineral enrichment is spread over the whole tooth rather than
  concentrated at the tip. The tooth stays compliant in bulk so it can rake and survive
  impact while its outer layer carries the abrasive contact against particles of 10-20
  um.
bio_scale_mm:
- 0.05
- 0.2
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: ingested_particle_diameter_mm
  min: 0.01
  max: 0.02
  unit: mm
  note: 'stomach-content analysis: sand particles 10-20 um, i.e. the abrasive the
    tooth face must survive'
- name: surface_calcium_enrichment
  min: null
  max: null
  unit: EDX signal
  note: EDX/EDS found high Ca proportions on all surfaces; reported qualitatively,
    no percentage in the abstract
- name: internal_mineral_canal
  min: null
  max: null
  unit: present
  note: a canal within the teeth, proposed delivery path for minerals during maturation;
    diameter not reported
- name: tooth_element_height_mm
  min: 3
  max: 10
  unit: mm
  note: PROPOSED for a printed rake tooth; the source gives no tooth dimensions
- name: mineral_load_pct
  min: 5
  max: 40
  unit: wt% filament filler
  note: 'PROPOSED: stands in for the surface mineral enrichment via an abrasive-filled
    filament; the snail gives no fraction'
- name: wear_cap_travel_mm
  min: 1
  max: 10
  unit: mm
  note: 'PROPOSED: how far a replaceable hard wear cap must advance before it is spent'
references:
- doi: 10.1111/ivb.12410
  arxiv: null
  title: 'Foraging on sand particles: Coatings of soft radular teeth (Paludomidae,
    Gastropoda, Mollusca)'
  year: 2023
  resolved: true
- doi: 10.1038/s41598-021-88953-7
  arxiv: null
  title: Feeding experiments on Vittina turrita (Mollusca, Gastropoda, Neritidae)
    reveal tooth contact areas and bent radular shape during foraging
  year: 2021
  resolved: true
tags:
- scrape
- brush
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only; this hit had no text_file. Everything quantified that I could
  see: sand particles of 10-20 um diameter ingested; high Ca proportions on all tooth
  surfaces by EDX/EDS; scratches on all surfaces of the teeth; first evidence of a
  canal within the teeth, which the authors themselves hedge with could potentially
  serve as. bio_scale_mm 0.05-0.2 mm is INFERRED from the radular tooth sizes Krings
  2021 reports (50-170 um range across tooth types); the Paludomidae abstract gives
  no size, and the 10-20 um figure is the abrasive rather than the functional unit,
  so it is not used as the bio scale. NO PRINT of any kind, so both evidence lists
  are empty. Brick proposal: a compliant TPU rake or brush tooth whose wear face is
  a separate harder replaceable cap, or is printed in a mineral- or abrasive-filled
  filament, i.e. bulk compliance for surviving impact plus a sacrificial hardened
  surface. This is the design answer to bristle wear-out, which the library currently
  handles only by choosing a softer bristle. OVERLAP: pad_bristle, and specifically
  its source blk_softer_bristles_clean_better_while (softer bristles clean better
  while wearing); this card adds a mollusc mechanism for the same problem, a hard
  wearing face on a compliant body, plus a route to renewing it from inside rather
  than only by replacement. Confidence is second lowest of the set because nothing
  in the abstract is quantified geometrically.'
provenance:
  query: radula inspired robot
  seed: c016
  source: openalex
  worker: c016
  batch: 4
---

# Mineral-hardened soft rake teeth

Organism: Limnotrochus thomsoni and Lavigeria grandis (family Paludomidae, gastropods), radular teeth.

Structure. Relatively soft, chitinous radular teeth whose every surface carries a high proportion of calcium, and which contain an internal canal, not previously detected in Gastropoda, proposed as the pathway that delivers minerals during tooth maturation. Limnotrochus rakes algae off sand grains; Lavigeria uses soft outer teeth to gather particles already loosened from rock.

Function. Lets the animal forage on abrasive sand without the heavily mineralised hard tips that rock grazers use: the surface enrichment reduces abrasion and the internal canal keeps re-supplying it, so the tooth keeps working instead of blunting.

Mechanism. Wear is handled as a sacrificial, continuously replenished surface rather than as bulk hardness. Scratches on all tooth faces mean every side meets abrasive particles, so the mineral enrichment is spread over the whole tooth rather than concentrated at the tip. The tooth stays compliant in bulk so it can rake and survive impact while its outer layer carries the abrasive contact against particles of 10-20 um.

Scale: organism 0.05 to 0.2 mm; proposed brick 10 to 30 mm.

References:
- Foraging on sand particles: Coatings of soft radular teeth (Paludomidae, Gastropoda, Mollusca) (2023), doi:10.1111/ivb.12410
- Feeding experiments on Vittina turrita (Mollusca, Gastropoda, Neritidae) reveal tooth contact areas and bent radular shape during foraging (2021), doi:10.1038/s41598-021-88953-7

Notes. Abstract only; this hit had no text_file. Everything quantified that I could see: sand particles of 10-20 um diameter ingested; high Ca proportions on all tooth surfaces by EDX/EDS; scratches on all surfaces of the teeth; first evidence of a canal within the teeth, which the authors themselves hedge with could potentially serve as. bio_scale_mm 0.05-0.2 mm is INFERRED from the radular tooth sizes Krings 2021 reports (50-170 um range across tooth types); the Paludomidae abstract gives no size, and the 10-20 um figure is the abrasive rather than the functional unit, so it is not used as the bio scale. NO PRINT of any kind, so both evidence lists are empty. Brick proposal: a compliant TPU rake or brush tooth whose wear face is a separate harder replaceable cap, or is printed in a mineral- or abrasive-filled filament, i.e. bulk compliance for surviving impact plus a sacrificial hardened surface. This is the design answer to bristle wear-out, which the library currently handles only by choosing a softer bristle. OVERLAP: pad_bristle, and specifically its source blk_softer_bristles_clean_better_while (softer bristles clean better while wearing); this card adds a mollusc mechanism for the same problem, a hard wearing face on a compliant body, plus a route to renewing it from inside rather than only by replacement. Confidence is second lowest of the set because nothing in the abstract is quantified geometrically.
