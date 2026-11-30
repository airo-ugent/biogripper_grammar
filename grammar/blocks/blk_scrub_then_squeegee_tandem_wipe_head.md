---
id: blk_scrub_then_squeegee_tandem_wipe_head
name: Scrub-then-squeegee tandem wipe head
organism: None reported (hand glass-cleaning tools and facade-cleaning robot heads;
  the sources give a tool and a machine, not an organism)
structure: 'One carriage carries two contact elements in the direction of travel:
  first a wetted scrub band of bristles or microfibre that loosens and lifts soil,
  then directly behind it a thin flexible lamina whose long edge lies against the
  panel. Only the lamina removes liquid; the scrub band only wets and agitates.'
function: 'Cleans a vertical transparent panel in a single pass: soil is taken up
  into a liquid film and that film is swept off the surface, so nothing drips back
  onto cleaned areas or onto the facade below. This is the two-stage wash-and-wipe
  sequence a human window cleaner performs with a scrubber and a squeegee.'
mechanism: 'The scrub band wets and agitates - the sources state that brushing is
  what frees particles lodged in the crevices of the panel - and the trailing lamina
  drags the resulting film off the surface in the same stroke. Streak-free contact
  depends on three conditions the sources state: the lamina touches along its whole
  length, each column is wiped in a single direction working top to bottom, and the
  lamina traces exactly the band the scrub band wetted. Normal-direction compliance
  is what holds that full-length contact while the head steps over frame protrusions.'
bio_scale_mm:
- 60.0
- 300.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
- vacuum
parameters:
- name: blade_span_mm
  min: 50
  max: 110
  unit: mm
  note: Proposed, not source-reported. One to two finger-widths so a gripper-mounted
    head spans a wipe column.
- name: lamella_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: Proposed. Lower end is the FDM floor at a 0.4 mm nozzle; thicker lamella behaves
    as a springy lip rather than a blade.
- name: blade_rake_angle_deg
  min: 30
  max: 80
  unit: deg
  note: Proposed angle between lamina and surface during the stroke; the sources require
    single-direction wiping but give no angle.
- name: normal_preload_N
  min: 2
  max: 20
  unit: N
  note: Proposed press force needed for the lamina to keep line contact on a vertical
    panel; no source number.
- name: gap_scrubber_to_blade_mm
  min: 5
  max: 30
  unit: mm
  note: Proposed. The blade must catch the wetted band before it dries, so the two
    elements sit close on one carriage.
- name: scrub_band_width_mm
  min: 20
  max: 80
  unit: mm
  note: Proposed width of the bristle or microfibre band; the blade should trace this
    band, so it is at most the blade span.
- name: column_overlap_percent
  min: 5
  max: 25
  unit: '%'
  note: Proposed overlap between successive single-direction columns, following the
    survey's coverage requirement rather than a measured value.
- name: stroke_order
  min: null
  max: null
  unit: null
  note: 'Qualitative, source-stated: top to bottom, one direction per column, blade
    path equals scrubber path.'
references:
- doi: 10.3390/inventions2030018
  arxiv: null
  title: A Novel Nested Reconfigurable Approach for a Glass Façade Cleaning Robot
  year: 2017
  resolved: true
- doi: 10.15017/21998
  arxiv: null
  title: Research for a Glass Cleaning Robot
  year: 2012
  resolved: true
- doi: 10.1109/acc.1994.751894
  arxiv: null
  title: Robot control system for window cleaning
  year: 2005
  resolved: true
- doi: 10.22214/ijraset.2025.71887
  arxiv: null
  title: Autonomous Dual-Sided Magnetic Window Cleaning Robot for Skyscraper Maintenance
    Applications
  year: 2025
  resolved: true
- doi: 10.1109/access.2021.3103757
  arxiv: null
  title: A Survey on Techniques and Applications of Window-Cleaning Robots
  year: 2021
  resolved: true
tags:
- wipe
- scrape
- brush
- clean
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'No organism in any hit and no printing evidence, so this card does NOT satisfy
  the FDM-evidence requirement of its class - it is kept only as an engineering anchor
  for the two-stage wipe strategy, in the house style of blk_compliant_cleaning_head_for_confined
  (organism ''None reported''). Overlaps: blk_damselfly_seta_backed_squeegee_lamina
  (same trailing-lamina idea, but biological and single-element), blk_leaky_bristle_comb_for_wet_strokes
  (bristles used on a wet surface), blk_angled_groove_swappable_bristle_comb and blk_magnet_clamped_interchangeable_bristle_base
  (the replaceable bristle stage), pad_bristle family generally. The new content versus
  those is the phase relationship between the two stages, which no library brick states.
  What each source contributes: the 2017 paper records the expert strategy and the
  design choice of a squeegee mounted beside an individually controlled scrubber;
  the 2012 thesis abstract records the choice of pressing a water-soaked sponge and
  a squeegee against the glass and dragging both, plus a magnetic-adhesion and two-wheel-drive
  platform; the 1994 abstract records force and compliance control with one tool-handling
  head that swaps applicator and squeegee. bio_scale_mm is NOT source-reported - no
  hit gives a part dimension; it is an order-of-magnitude span of the hand-tool head,
  and print_scale_mm is my proposal for a cobot fingertip-mounted head, both flagged
  here because the schema requires numbers. The IJRASET 2025 hit is a low-quality
  venue (no experiment, descriptive only): it contributes ''a second roller or suction
  squeegee collected the remaining water'' and a rotating-brush-then-microfibre-pad
  order, so treat its evidence weight as near zero; its ABS casing is not a print
  claim and is not listed as print evidence. Confidence 0.35 reflects ease of printing
  a TPU lip and bristle band, not evidence: nothing in this seed shows anyone printing
  this. The 10.1109/acc.1994.751894 year is copied as the hit reports it (2005) although
  the DOI is a 1994 ACC paper.'
provenance:
  query: robotic window cleaning squeegee
  seed: p020
  source: openalex
  worker: p020
  batch: 3
---

# Scrub-then-squeegee tandem wipe head

Organism: None reported (hand glass-cleaning tools and facade-cleaning robot heads; the sources give a tool and a machine, not an organism).

Structure. One carriage carries two contact elements in the direction of travel: first a wetted scrub band of bristles or microfibre that loosens and lifts soil, then directly behind it a thin flexible lamina whose long edge lies against the panel. Only the lamina removes liquid; the scrub band only wets and agitates.

Function. Cleans a vertical transparent panel in a single pass: soil is taken up into a liquid film and that film is swept off the surface, so nothing drips back onto cleaned areas or onto the facade below. This is the two-stage wash-and-wipe sequence a human window cleaner performs with a scrubber and a squeegee.

Mechanism. The scrub band wets and agitates - the sources state that brushing is what frees particles lodged in the crevices of the panel - and the trailing lamina drags the resulting film off the surface in the same stroke. Streak-free contact depends on three conditions the sources state: the lamina touches along its whole length, each column is wiped in a single direction working top to bottom, and the lamina traces exactly the band the scrub band wetted. Normal-direction compliance is what holds that full-length contact while the head steps over frame protrusions.

Scale: organism 60 to 300 mm; proposed brick 50 to 110 mm.

References:
- A Novel Nested Reconfigurable Approach for a Glass Façade Cleaning Robot (2017), doi:10.3390/inventions2030018
- Research for a Glass Cleaning Robot (2012), doi:10.15017/21998
- Robot control system for window cleaning (2005), doi:10.1109/acc.1994.751894
- Autonomous Dual-Sided Magnetic Window Cleaning Robot for Skyscraper Maintenance Applications (2025), doi:10.22214/ijraset.2025.71887
- A Survey on Techniques and Applications of Window-Cleaning Robots (2021), doi:10.1109/access.2021.3103757

Notes. No organism in any hit and no printing evidence, so this card does NOT satisfy the FDM-evidence requirement of its class - it is kept only as an engineering anchor for the two-stage wipe strategy, in the house style of blk_compliant_cleaning_head_for_confined (organism 'None reported'). Overlaps: blk_damselfly_seta_backed_squeegee_lamina (same trailing-lamina idea, but biological and single-element), blk_leaky_bristle_comb_for_wet_strokes (bristles used on a wet surface), blk_angled_groove_swappable_bristle_comb and blk_magnet_clamped_interchangeable_bristle_base (the replaceable bristle stage), pad_bristle family generally. The new content versus those is the phase relationship between the two stages, which no library brick states. What each source contributes: the 2017 paper records the expert strategy and the design choice of a squeegee mounted beside an individually controlled scrubber; the 2012 thesis abstract records the choice of pressing a water-soaked sponge and a squeegee against the glass and dragging both, plus a magnetic-adhesion and two-wheel-drive platform; the 1994 abstract records force and compliance control with one tool-handling head that swaps applicator and squeegee. bio_scale_mm is NOT source-reported - no hit gives a part dimension; it is an order-of-magnitude span of the hand-tool head, and print_scale_mm is my proposal for a cobot fingertip-mounted head, both flagged here because the schema requires numbers. The IJRASET 2025 hit is a low-quality venue (no experiment, descriptive only): it contributes 'a second roller or suction squeegee collected the remaining water' and a rotating-brush-then-microfibre-pad order, so treat its evidence weight as near zero; its ABS casing is not a print claim and is not listed as print evidence. Confidence 0.35 reflects ease of printing a TPU lip and bristle band, not evidence: nothing in this seed shows anyone printing this. The 10.1109/acc.1994.751894 year is copied as the hit reports it (2005) although the DOI is a 1994 ACC paper.
