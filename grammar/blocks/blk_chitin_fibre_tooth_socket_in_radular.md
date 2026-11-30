---
id: blk_chitin_fibre_tooth_socket_in_radular
name: Chitin-fibre tooth socket in radular membrane
organism: Paludomidae (13 Lake Tanganyika freshwater gastropod species)
structure: The radula is a chitinous ribbon whose membrane is built of parallel fibres.
  Each tooth sits in a socket made of those same fibres, which run on into the tooth
  body instead of ending at its base.
function: It holds working teeth in a flexible band while the animal rasps organics
  off soft or solid substrate, so the drag of the stroke cannot peel a tooth out.
  Which anchorage a species has tracks its preferred feeding substrate, so it is a
  feeding adaptation rather than passive glue.
mechanism: Load entering at the crown is transferred into the membrane as shear along
  continuous parallel fibres, so retention comes from a fibre-reinforced wrap plus
  embedment depth rather than from an adhesive layer. Varying that wrap also varies
  how far a tooth may tilt under load, grading one band from rigid scrapers to compliant
  collectors. Krings 2020 concluded the anchorage, not the crown, is the element that
  shifts with substrate, and noted the anchorage had never been examined before.
bio_scale_mm:
- 0.1
- 3.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: teeth per transverse row
  min: 3
  max: 7
  unit: count
  note: 'Vortsepneva 2022: 3 then 5 (docoglossan), 7 (rhipidoglossan), 7 (taenioglossan).
    Gajera 2022 half-row counts run R1+L1..5+M(uncountable), so a full row exceeds
    12 elements.'
- name: reported tooth-row scale
  min: 0.1
  max: 0.3
  unit: mm
  note: SEM scale bars in Gajera 2022 Figs. 2-3; the only row sizes stated in the
    texts read. Krings 2020 gives no dimension.
- name: tooth pitch
  min: 1.5
  max: 6
  unit: mm
  note: Printed suggestion, about 10x the biological row scale so a 0.4 mm nozzle
    can form the socket walls.
- name: band width
  min: 15
  max: 50
  unit: mm
  note: Printed suggestion for a cobot fingertip pad.
- name: embedment depth to tooth height
  min: 0.3
  max: 1.0
  unit: ratio
  note: No number in the abstract; design knob trading retention against tooth replaceability.
- name: membrane fibre spread
  min: 0
  max: 30
  unit: deg
  note: Source reports parallel fibres only; the spread is my knob for tilt stiffness.
- name: membrane thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: 'Printed: enough TPU perimeters to close a socket around a stiff insert tooth.'
references:
- doi: 10.4002/040.063.0108
  arxiv: null
  title: 'Tightening it Up: Diversity of the Chitin Anchorage of Radular-Teeth in
    Paludomid Freshwater-Gastropods'
  year: 2020
  resolved: true
- doi: 10.1002/jmor.21538
  arxiv: null
  title: Main patterns of radula formation and ontogeny in Gastropoda
  year: 2022
  resolved: true
- doi: 10.3389/fmars.2022.657124
  arxiv: null
  title: Radular Morphology and Relationship Between Shell Size and Radula Size of
    Few Dominating Intertidal Gastropod Mollusks of Veraval Coast, Gujarat
  year: 2022
  resolved: true
tags:
- scrape
- brush
- clean
- capture
confidence: 0.7
status: parked
restricted: false
notes: 'Overlap: blk_gastropod_rasping_ribbon_on_chitin, blk_mollusc_radular_tooth_ribbon
  and blk_advancing_radular_tooth_row_ribbon all take the ribbon-plus-teeth idea;
  this card adds the anchorage itself as the tuned parameter (socket wrap plus fibre
  continuity into the tooth), which Krings 2020 says was unexamined before, and which
  is also the retention problem in blk_tapered_rooted_hair_bristle_array. Closest
  printed analogues in the library are blk_chitin-matrix_grit_anchoring_scaffold and
  blk_groove-anchored_papillae_with_protective_walls. bio_scale_mm upper bound is
  my reading of a sub-to-whole mm ribbon; the sources give only the 0.1-0.3 mm figure
  scale bars, so treat 3.0 mm as an assumption. print_scale_mm chosen as a fingertip
  pad band with tooth pitch about 10x biological, which is the coarsest sensible FDM
  pitch for a socketed tooth. No source in this seed printed anything, so both evidence
  lists are empty by rule. Actuation from the biology: the animal''s own buccal press
  (host_jaw) plus tendon-like advance of the ribbon; the anchorage itself is passive.'
provenance:
  query: radula functional morphology feeding gastropod
  seed: z009
  source: openalex
  worker: z009
  batch: 2
---

# Chitin-fibre tooth socket in radular membrane

Organism: Paludomidae (13 Lake Tanganyika freshwater gastropod species).

Structure. The radula is a chitinous ribbon whose membrane is built of parallel fibres. Each tooth sits in a socket made of those same fibres, which run on into the tooth body instead of ending at its base.

Function. It holds working teeth in a flexible band while the animal rasps organics off soft or solid substrate, so the drag of the stroke cannot peel a tooth out. Which anchorage a species has tracks its preferred feeding substrate, so it is a feeding adaptation rather than passive glue.

Mechanism. Load entering at the crown is transferred into the membrane as shear along continuous parallel fibres, so retention comes from a fibre-reinforced wrap plus embedment depth rather than from an adhesive layer. Varying that wrap also varies how far a tooth may tilt under load, grading one band from rigid scrapers to compliant collectors. Krings 2020 concluded the anchorage, not the crown, is the element that shifts with substrate, and noted the anchorage had never been examined before.

Scale: organism 0.1 to 3 mm; proposed brick 20 to 60 mm.

References:
- Tightening it Up: Diversity of the Chitin Anchorage of Radular-Teeth in Paludomid Freshwater-Gastropods (2020), doi:10.4002/040.063.0108
- Main patterns of radula formation and ontogeny in Gastropoda (2022), doi:10.1002/jmor.21538
- Radular Morphology and Relationship Between Shell Size and Radula Size of Few Dominating Intertidal Gastropod Mollusks of Veraval Coast, Gujarat (2022), doi:10.3389/fmars.2022.657124

Notes. Overlap: blk_gastropod_rasping_ribbon_on_chitin, blk_mollusc_radular_tooth_ribbon and blk_advancing_radular_tooth_row_ribbon all take the ribbon-plus-teeth idea; this card adds the anchorage itself as the tuned parameter (socket wrap plus fibre continuity into the tooth), which Krings 2020 says was unexamined before, and which is also the retention problem in blk_tapered_rooted_hair_bristle_array. Closest printed analogues in the library are blk_chitin-matrix_grit_anchoring_scaffold and blk_groove-anchored_papillae_with_protective_walls. bio_scale_mm upper bound is my reading of a sub-to-whole mm ribbon; the sources give only the 0.1-0.3 mm figure scale bars, so treat 3.0 mm as an assumption. print_scale_mm chosen as a fingertip pad band with tooth pitch about 10x biological, which is the coarsest sensible FDM pitch for a socketed tooth. No source in this seed printed anything, so both evidence lists are empty by rule. Actuation from the biology: the animal's own buccal press (host_jaw) plus tendon-like advance of the ribbon; the anchorage itself is passive.
