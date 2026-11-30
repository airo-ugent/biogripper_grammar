---
id: blk_crayfish_pyloric_sorting_setae_filter
name: Crayfish pyloric sorting setae filter
organism: Procambarus clarkii (red swamp crayfish, Cambaridae), pyloric chamber setae
structure: Dense setae lining the pyloric chamber of the foregut behind the gastric
  mill.
function: Let only fine food particles pass to the midgut glands and send coarse ones
  to the hindgut.
mechanism: The setae form a sieve whose spacing sets the passing particle size; the
  source measured their material properties by nanoindentation and autofluorescence
  alongside the teeth.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: seta_spacing_mm
  min: 0.5
  max: 2
  unit: mm
  note: my proposal for a printed TPU comb that sorts debris during wiping
- name: seta_length_mm
  min: 3
  max: 10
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
- capture
- brush
confidence: 0.3
status: verified
restricted: false
notes: Opus escalation card for seed k022. Debris capture and sorting rather than
  scraping; overlaps pad_bristle (comb spacing). Biology only, no print evidence.
  No embedded instructions found.
provenance:
  query: radula inspired scraper
  seed: k022
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Crayfish pyloric sorting setae filter

Organism: Procambarus clarkii (red swamp crayfish, Cambaridae), pyloric chamber setae.

Structure. Dense setae lining the pyloric chamber of the foregut behind the gastric mill.

Function. Let only fine food particles pass to the midgut glands and send coarse ones to the hindgut.

Mechanism. The setae form a sieve whose spacing sets the passing particle size; the source measured their material properties by nanoindentation and autofluorescence alongside the teeth.

Scale: organism 0.5 to 5 mm; proposed brick 10 to 40 mm.

References:
- Mechanical properties, degree of sclerotisation and elemental composition of the gastric mill in the red swamp crayfish Procambarus clarkii (Decapoda, Crustacea) (2022), doi:10.1038/s41598-022-22724-w

Notes. Opus escalation card for seed k022. Debris capture and sorting rather than scraping; overlaps pad_bristle (comb spacing). Biology only, no print evidence. No embedded instructions found.
