---
id: blk_softer_bristles_clean_better_while
name: Softer bristles clean better while wearing
organism: 'Homo sapiens (natural and restored dentition: enamel, composite and ceramic
  surfaces with bonded brackets, as the counter-surface)'
structure: A bristle field whose lateral stiffness comes from monofilament diameter
  and polymer, loaded against a harder or softer counter-surface; with use the tips
  splay and round off, so the field gets softer as it ages.
function: Sweeps biofilm and staining off curved, out-of-line surfaces (bracket wings,
  wire under-edges, printed restorations) without gouging them. Counter-intuitively
  the sweep improves rather than degrades over months of tip wear.
mechanism: 'Contact pressure is set by bristle bending stiffness against the surface
  profile. Softer bristles conform and keep the whole field loaded, so more area is
  cleaned per stroke; stiffer bristles bridge the concavity and load only the crests,
  and they also abrade the softer counter-surface. The same compliance governs polishing:
  the bristle-and-paste protocol gained the most gloss on the softest printed resin
  and the least on the hardest. Worn, fuzzed tips are softer still, which explains
  the measured improvement over 2, 4 and 6 months.'
bio_scale_mm:
- 5.0
- 10.0
print_scale_mm:
- 8.0
- 45.0
fdm_evidence:
- bristle-like filaments printed by FDM in PLA, conductive filament and iron-loaded
  magnetic filament, showing slender printed hairs stand and bend (Kamata 2023); no
  toothbrush-analogue bristle field of this stiffness comparison was printed
other_print_evidence:
- 'printed substrates, not the brush: denture-base resin discs printed on an LCD/DLP
  resin printer (FlashForge Hunter, 50 micrometre layers, 90-degree orientation, isopropyl
  wash) then brushed 10 000-20 000 cycles - Oliveira 2025'
- printed crowns of three commercial crown resins (Rodin Sculpture, VarseoSmile TriniQ,
  OnX Tough 2) abraded by a bristle brush and paste at 20 000 cycles, print process
  unstated - Rojas-Rueda 2025
- 3D-printed typodont with brackets and wire, used to age the toothbrushes, process
  unstated - Wuthrich 2026
- 3D-printed ceramic-reinforced composite specimens (Ceramic Crown, OnX, Tough 2)
  brushed 3650 cycles in water or citric acid - Alnafaiy 2025
actuation:
- passive
- host_jaw
parameters:
- name: bristle hardness class
  min: null
  max: null
  unit: null
  note: soft outperformed medium at every timepoint and both stroke patterns (Wuthrich
    2026); no Shore value given
- name: stroke pattern
  min: null
  max: null
  unit: null
  note: horizontal beat circular on bracketed teeth (Wuthrich 2026); relevant to how
    a gripper wipes a concave surface
- name: simulated service life
  min: 2
  max: 6
  unit: months
  note: cleaning performance improved with tip aging, not degraded (Wuthrich 2026)
- name: abrasion dose
  min: 3650
  max: 20000
  unit: cycles
  note: translucency loss after 3650 cycles (Alnafaiy 2025); colour, roughness and
    hardness change after 10 000-20 000 cycles, i.e. 1-2 simulated years (Oliveira
    2025)
- name: normal load
  min: 1.96
  max: 3.43
  unit: N
  note: 200 g (Oliveira 2025) to 350 g (Rojas-Rueda 2025)
- name: acceptable post-wipe roughness
  min: 0
  max: 0.2
  unit: um Ra
  note: the clinically acceptable band all printed crowns stayed in after 20 000 brushing
    cycles (Rojas-Rueda 2025)
- name: starting surface roughness
  min: 2.7
  max: 3.7
  unit: um Ra
  note: discs selected in this band to mimic a tissue-facing denture surface before
    brushing (Oliveira 2025)
- name: medium and speed
  min: null
  max: null
  unit: null
  note: dentifrice roughened and softened both resins while disinfectant soap was
    least aggressive (Oliveira 2025); bristle-polishing brush run at 10 000 rpm with
    abrasive paste (Rojas-Rueda 2025); printing speed, orientation, layer thickness
    and post-curing set the finish being abraded (Sulaya 2024)
references:
- doi: 10.3290/j.ohpd.c_2638
  arxiv: null
  title: Impact of Bristle Hardness of Manual Toothbrushes on the Cleaning Efficacy
    of Teeth with Fixed Orthodontic Appliances
  year: 2026
  resolved: true
- doi: 10.1038/s41598-025-21212-1
  arxiv: null
  title: Effect of prolonged brushing with different agents on surface characteristics
    of conventional and 3D-printed denture resins
  year: 2025
  resolved: true
- doi: 10.3390/ma18143308
  arxiv: null
  title: Roughness and Gloss of 3D-Printed Crowns Following Polishing or Varnish Application
  year: 2025
  resolved: true
- doi: 10.3390/polym17202772
  arxiv: null
  title: Effect of Acidic Environment and Tooth Brushing on the Color and Translucency
    of 3D-Printed Ceramic-Reinforced Composite Resins for Indirect Restorations and
    Hybrid Prostheses
  year: 2025
  resolved: true
- doi: 10.12688/f1000research.157596.1
  arxiv: null
  title: The science of printing and polishing 3D printed dentures
  year: 2024
  resolved: true
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects
  year: 2023
  resolved: true
tags:
- brush
- clean
- wipe
- scrape
- conform
confidence: 0.65
status: merged
restricted: false
notes: Overlaps blk_bristle_tuft_abrasion_of_a_petg_skin and blk_thin_wall_pla_bristle_beats_soft_resin,
  which already cover a stiff bristle beating a softer printed sheet; the new content
  is the direction of that rule as a design constraint (bristle stiffness must stay
  below the counter-surface, otherwise the printed part is what gets roughened, Ra
  up and hardness down over 20 000 cycles, Oliveira 2025) plus the counter-surface
  hardness ranking from Rojas-Rueda 2025 and the wear-improves-cleaning result from
  Wuthrich 2026, which argues for a TPU bristle field designed to fuzz rather than
  to stay stiff. organism is the counter-surface, not the mechanism's owner - honest
  reading is 'None reported' with Homo sapiens dentition as the contact geometry.
  bio_scale_mm is the size of the abraded specimen the sources report (10 mm discs,
  5 mm windows), not a biological functional unit. No source printed a bristle field
  of graded stiffness, so fdm_evidence is only the Kamata printability anchor and
  confidence is capped.
provenance:
  query: 3D printed brush bristles
  seed: p017
  source: openalex
  worker: p017
  batch: 3
---

# Softer bristles clean better while wearing

Organism: Homo sapiens (natural and restored dentition: enamel, composite and ceramic surfaces with bonded brackets, as the counter-surface).

Structure. A bristle field whose lateral stiffness comes from monofilament diameter and polymer, loaded against a harder or softer counter-surface; with use the tips splay and round off, so the field gets softer as it ages.

Function. Sweeps biofilm and staining off curved, out-of-line surfaces (bracket wings, wire under-edges, printed restorations) without gouging them. Counter-intuitively the sweep improves rather than degrades over months of tip wear.

Mechanism. Contact pressure is set by bristle bending stiffness against the surface profile. Softer bristles conform and keep the whole field loaded, so more area is cleaned per stroke; stiffer bristles bridge the concavity and load only the crests, and they also abrade the softer counter-surface. The same compliance governs polishing: the bristle-and-paste protocol gained the most gloss on the softest printed resin and the least on the hardest. Worn, fuzzed tips are softer still, which explains the measured improvement over 2, 4 and 6 months.

Scale: organism 5 to 10 mm; proposed brick 8 to 45 mm.

FDM evidence:
- bristle-like filaments printed by FDM in PLA, conductive filament and iron-loaded magnetic filament, showing slender printed hairs stand and bend (Kamata 2023); no toothbrush-analogue bristle field of this stiffness comparison was printed

Other print evidence (not FDM):
- printed substrates, not the brush: denture-base resin discs printed on an LCD/DLP resin printer (FlashForge Hunter, 50 micrometre layers, 90-degree orientation, isopropyl wash) then brushed 10 000-20 000 cycles - Oliveira 2025
- printed crowns of three commercial crown resins (Rodin Sculpture, VarseoSmile TriniQ, OnX Tough 2) abraded by a bristle brush and paste at 20 000 cycles, print process unstated - Rojas-Rueda 2025
- 3D-printed typodont with brackets and wire, used to age the toothbrushes, process unstated - Wuthrich 2026
- 3D-printed ceramic-reinforced composite specimens (Ceramic Crown, OnX, Tough 2) brushed 3650 cycles in water or citric acid - Alnafaiy 2025

References:
- Impact of Bristle Hardness of Manual Toothbrushes on the Cleaning Efficacy of Teeth with Fixed Orthodontic Appliances (2026), doi:10.3290/j.ohpd.c_2638
- Effect of prolonged brushing with different agents on surface characteristics of conventional and 3D-printed denture resins (2025), doi:10.1038/s41598-025-21212-1
- Roughness and Gloss of 3D-Printed Crowns Following Polishing or Varnish Application (2025), doi:10.3390/ma18143308
- Effect of Acidic Environment and Tooth Brushing on the Color and Translucency of 3D-Printed Ceramic-Reinforced Composite Resins for Indirect Restorations and Hybrid Prostheses (2025), doi:10.3390/polym17202772
- The science of printing and polishing 3D printed dentures (2024), doi:10.12688/f1000research.157596.1
- Conductive, Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects (2023), doi:10.1145/3586182.3615823

Notes. Overlaps blk_bristle_tuft_abrasion_of_a_petg_skin and blk_thin_wall_pla_bristle_beats_soft_resin, which already cover a stiff bristle beating a softer printed sheet; the new content is the direction of that rule as a design constraint (bristle stiffness must stay below the counter-surface, otherwise the printed part is what gets roughened, Ra up and hardness down over 20 000 cycles, Oliveira 2025) plus the counter-surface hardness ranking from Rojas-Rueda 2025 and the wear-improves-cleaning result from Wuthrich 2026, which argues for a TPU bristle field designed to fuzz rather than to stay stiff. organism is the counter-surface, not the mechanism's owner - honest reading is 'None reported' with Homo sapiens dentition as the contact geometry. bio_scale_mm is the size of the abraded specimen the sources report (10 mm discs, 5 mm windows), not a biological functional unit. No source printed a bristle field of graded stiffness, so fdm_evidence is only the Kamata printability anchor and confidence is capped.
