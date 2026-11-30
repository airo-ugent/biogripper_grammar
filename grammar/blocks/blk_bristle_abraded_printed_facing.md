---
id: blk_bristle_abraded_printed_facing
name: Bristle-abraded printed facing
organism: 'none (device part: 3D-printed restorative facing abraded by a rotating
  bristle brush and paste)'
structure: Disc specimens printed in three dental restorative materials, finished
  three ways - light-cured varnish, diamond-impregnated rubber polisher, or bristle
  brush with abrasive paste - then scrubbed by a simulated toothbrush.
function: Tells you which printed skin survives sustained bristle scrubbing and which
  finishing brush action helps or hurts it, i.e. the counter-face and self-polish
  behaviour of a printed part in a brushing duty.
mechanism: 'Abrasive removal by a bristle brush polishes by micro-cutting the high
  points, and it works better the softer the printed material is, because the paste-loaded
  bristles conform and the surface yields; on the hardest print the same protocol
  left the least gloss. A filler-laden printed surface therefore trades finish for
  wear: roughness stayed clinically acceptable after 20 000 cycles while gloss fell
  markedly, meaning the loss is a surface-film effect rather than gross abrasion.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Disc specimens (n = 90) 3D-printed from three commercial crown materials - Rodin
  Sculpture, VarseoSmile TriniQ, OnX Tough 2 - post-processed per manufacturer instructions,
  printing process not stated in the abstract; Rojas-Rueda/Hammamy 2025
actuation:
- passive
- host_jaw
parameters:
- name: brushing_cycles
  min: 20000
  max: 20000
  unit: cycles
  note: simulated toothbrushing between the initial and repeat roughness/gloss measurement
- name: surface_roughness_ra_um
  min: 0.0
  max: 0.2
  unit: um
  note: all finishing methods stayed below 0.2 um Ra, before and after brushing
- name: specimen_count
  min: 90
  max: 90
  unit: count
  note: three printed materials x three surface treatments x replicates
- name: material_hardness_vhv
  min: null
  max: null
  unit: HV
  note: Vickers microhardness and filler weight % were measured but the values are
    not in the text I read
references:
- doi: 10.3390/ma18143308
  arxiv: null
  title: Roughness and Gloss of 3D-Printed Crowns Following Polishing or Varnish Application
  year: 2025
  resolved: true
- doi: 10.17615/rt7b-sx54
  arxiv: null
  title: Roughness and Gloss of 3D-Printed Crowns Following Polishing or Varnish Application
  year: 2025
  resolved: true
tags:
- clean
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: nothing in pad_bristle or pad_tread covers how a printed facing behaves
  under bristle abrasion; it is the reciprocal question and belongs beside pad_tread/pad_plain
  if the library wants a durability axis. Weakest mechanism fit of this batch - the
  brush is the tool, not the printed brick, so I am carding it for the durability
  datum on printed skins (relevant to a wiping fingertip facing kept in service).
  Measurements: 20 000 brushing cycles, Ra < 0.2 um sustained by every treatment,
  varnish gave the statistically lowest roughness on all three materials, bristle
  brush plus abrasive paste gave the greatest gloss on the softest material (VarseoSmile
  TriniQ) and the lowest on the hardest (Rodin Sculpture), the diamond-impregnated
  rubber polisher gave equal gloss on all three, and gloss fell considerably after
  brushing while roughness barely changed; two-way ANOVA at p < 0.05. Absolute hardness
  and filler wt % were measured but not visible in what I read, so those entries are
  nulls. The two references are the same study under two identifiers (journal DOI
  and a repository DOI), kept because both abstracts appeared in my results. No FDM
  evidence: none of the three materials or the process is named as fused filament,
  so this is deliberately in other_print_evidence.'
provenance:
  query: 3D printed toothbrush bristles
  seed: w004
  source: openalex
  worker: w004
  batch: 4
---

# Bristle-abraded printed facing

Organism: none (device part: 3D-printed restorative facing abraded by a rotating bristle brush and paste).

Structure. Disc specimens printed in three dental restorative materials, finished three ways - light-cured varnish, diamond-impregnated rubber polisher, or bristle brush with abrasive paste - then scrubbed by a simulated toothbrush.

Function. Tells you which printed skin survives sustained bristle scrubbing and which finishing brush action helps or hurts it, i.e. the counter-face and self-polish behaviour of a printed part in a brushing duty.

Mechanism. Abrasive removal by a bristle brush polishes by micro-cutting the high points, and it works better the softer the printed material is, because the paste-loaded bristles conform and the surface yields; on the hardest print the same protocol left the least gloss. A filler-laden printed surface therefore trades finish for wear: roughness stayed clinically acceptable after 20 000 cycles while gloss fell markedly, meaning the loss is a surface-film effect rather than gross abrasion.

Scale: organism 10 to 30 mm; proposed brick 20 to 50 mm.

Other print evidence (not FDM):
- Disc specimens (n = 90) 3D-printed from three commercial crown materials - Rodin Sculpture, VarseoSmile TriniQ, OnX Tough 2 - post-processed per manufacturer instructions, printing process not stated in the abstract; Rojas-Rueda/Hammamy 2025

References:
- Roughness and Gloss of 3D-Printed Crowns Following Polishing or Varnish Application (2025), doi:10.3390/ma18143308
- Roughness and Gloss of 3D-Printed Crowns Following Polishing or Varnish Application (2025), doi:10.17615/rt7b-sx54

Notes. OVERLAP: nothing in pad_bristle or pad_tread covers how a printed facing behaves under bristle abrasion; it is the reciprocal question and belongs beside pad_tread/pad_plain if the library wants a durability axis. Weakest mechanism fit of this batch - the brush is the tool, not the printed brick, so I am carding it for the durability datum on printed skins (relevant to a wiping fingertip facing kept in service). Measurements: 20 000 brushing cycles, Ra < 0.2 um sustained by every treatment, varnish gave the statistically lowest roughness on all three materials, bristle brush plus abrasive paste gave the greatest gloss on the softest material (VarseoSmile TriniQ) and the lowest on the hardest (Rodin Sculpture), the diamond-impregnated rubber polisher gave equal gloss on all three, and gloss fell considerably after brushing while roughness barely changed; two-way ANOVA at p < 0.05. Absolute hardness and filler wt % were measured but not visible in what I read, so those entries are nulls. The two references are the same study under two identifiers (journal DOI and a repository DOI), kept because both abstracts appeared in my results. No FDM evidence: none of the three materials or the process is named as fused filament, so this is deliberately in other_print_evidence.
