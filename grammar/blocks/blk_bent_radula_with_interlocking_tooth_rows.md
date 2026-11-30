---
id: blk_bent_radula_with_interlocking_tooth_rows
name: Bent radula with interlocking tooth rows
organism: Vittina turrita (neritid snail, family Neritidae), radular membrane with
  its heterodont tooth rows
structure: A thin flexible chitinous membrane carrying about 150 transversal rows,
  each with the formula 40 plus 1 plus 1 plus central plus 1 plus 1 plus 40, i.e.
  one central tooth, one lateral I, one dominant lateral II and about 40 thin marginals
  per side. Teeth differ in height across a row, with lateral II tallest and thick-cored
  and the central tooth lowest, and small hardened interlocking structures sit between
  adjacent teeth.
function: Grazes algae paste off rock and glass. Because the membrane bends over the
  odontophore during feeding, only a defined subset of teeth and only one facet of
  each tooth actually touches the substrate, so wear concentrates in predictable places
  and the rest of the ribbon stays intact.
mechanism: Buccal musculature spans and pulls the membrane, so it rides in tension
  and the ribbon curves out of plane. Tooth-height grading across the row selects
  the contact set, and the small worn facet of each tooth sets how force transfers
  into the substrate. Row-to-row interlocking structures key adjacent teeth together
  so a pulling stroke is carried as shear through the ribbon instead of peeling single
  teeth out of the membrane, while the anterior degenerative zone digests spent teeth
  away.
bio_scale_mm:
- 0.9
- 1.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tooth_rows_per_radula
  min: 149
  max: 151
  unit: count
  note: reported as 150 +/- 1 rows along the longitudinal axis
- name: marginal_teeth_per_side
  min: 25
  max: 40
  unit: count
  note: inner 15 marginals differ morphologically from the outer 25
- name: tooth_row_width_mm
  min: 0.9
  max: 1.0
  unit: mm
  note: 'DERIVED, not stated: lateral I is 135-173 um wide and 15-18% of a transverse
    row'
- name: central_tooth_size_mm
  min: 0.052
  max: 0.074
  unit: mm
  note: 52-70 um wide, 51-74 um long, 40-43 um high; 6-7% of row width
- name: dominant_tooth_height_mm
  min: 0.09
  max: 0.11
  unit: mm
  note: lateral II; its contacting part is only 9-17 um thick over a 33-39 um thickened
    core, i.e. thick back, thin edge
- name: marginal_stylus_height_mm
  min: 0.08
  max: 0.11
  unit: mm
  note: inner marginals, stylus 20-30 um thick, denticulate cusp 27-40 um long and
    3-4 um thick
- name: interlock_block_size_mm
  min: 0.042
  max: 0.077
  unit: mm
  note: the two interlocking structures between lateral I and lateral II, 42-50 um
    wide (5-6% of row) by 52-77 um high
- name: printed_ribbon_bend_radius_mm
  min: 10
  max: 30
  unit: mm
  note: 'PROPOSED: the source shows the ribbon bent in the feeding posture but gives
    no radius; print the backing curved so only the intended teeth touch'
references:
- doi: 10.1038/s41598-021-88953-7
  arxiv: null
  title: Feeding experiments on Vittina turrita (Mollusca, Gastropoda, Neritidae)
    reveal tooth contact areas and bent radular shape during foraging
  year: 2021
  resolved: true
tags:
- scrape
- clean
- conform
- brush
confidence: 0.6
status: verified
restricted: false
notes: 'Full text read, truncated at the first 20000 characters, so Tables 2 and 3,
  which hold the area-loss and volume-loss percentages, were not available. Wear first
  appears at tooth row 11, which the authors define as the 100% reference. MEASURED
  VALUES with units: shell height 15-26 mm; 150 +/- 1 tooth rows; central tooth 52-70
  um wide (6-7% of row), 51-74 um long, 40-43 um high; lateral I 135-173 um wide (15-18%
  of row), at maximum 58-75 um long, 28-33 um high medially and 7-9 um high laterally,
  with a 7-10 um thickening or edge; lateral II 110-152 um wide (14-15%), maximal
  height 90-110 um, cusp core 33-39 um thick versus 9-17 um thick where it meets ingesta;
  interlocking structures 42-50 um wide (5-6%) and 52-77 um high; inner-15 marginal
  styli 80-110 um high and 20-30 um thick with cusps 27-40 um long and 3-4 um thick;
  counter-surface sandpaper per ISO 25178 with Ra 21.1 / 5.2 / 3.8 um, RSm 195.7 /
  28.1 / 22.3 um and Rc 80.6 / 19.1 / 17.5 um for P180 / P600 / P800; animals fed
  algae paste for seven to eight weeks. NO PRINT: SEM, hand modelling and boolean
  subtraction only, so both evidence lists are empty. Brick value is three design
  rules for a printed rasp insert: grade tooth height across the ribbon so one curved
  backing selects the contact set; make the cutting part thin in front of a thick
  back (9-17 um over 33-39 um); key rows together with interlocking tabs so a pull
  stroke shears the whole ribbon rather than pulling teeth out. The authors note their
  contact-area work could contribute to radula-inspired soft grasping robotics, citing
  an Aplysia study; I saw only that sentence, not that paper, so it is a lead for
  a later seed and not a reference here. PRINT SCALE 30 by 70 mm: one printed working
  row is about 1 mm across in the snail, so a brick carrying a dozen scaled rows fits
  a gripper-face width. OVERLAP: pad_bristle (arrays of discrete protrusions), to
  which this card adds lateral height grading and interlock tabs; also touches pad_core
  (skin over a compliant backing).'
provenance:
  query: radula inspired robot
  seed: c016
  source: openalex
  worker: c016
  batch: 4
---

# Bent radula with interlocking tooth rows

Organism: Vittina turrita (neritid snail, family Neritidae), radular membrane with its heterodont tooth rows.

Structure. A thin flexible chitinous membrane carrying about 150 transversal rows, each with the formula 40 plus 1 plus 1 plus central plus 1 plus 1 plus 40, i.e. one central tooth, one lateral I, one dominant lateral II and about 40 thin marginals per side. Teeth differ in height across a row, with lateral II tallest and thick-cored and the central tooth lowest, and small hardened interlocking structures sit between adjacent teeth.

Function. Grazes algae paste off rock and glass. Because the membrane bends over the odontophore during feeding, only a defined subset of teeth and only one facet of each tooth actually touches the substrate, so wear concentrates in predictable places and the rest of the ribbon stays intact.

Mechanism. Buccal musculature spans and pulls the membrane, so it rides in tension and the ribbon curves out of plane. Tooth-height grading across the row selects the contact set, and the small worn facet of each tooth sets how force transfers into the substrate. Row-to-row interlocking structures key adjacent teeth together so a pulling stroke is carried as shear through the ribbon instead of peeling single teeth out of the membrane, while the anterior degenerative zone digests spent teeth away.

Scale: organism 0.9 to 1 mm; proposed brick 30 to 70 mm.

References:
- Feeding experiments on Vittina turrita (Mollusca, Gastropoda, Neritidae) reveal tooth contact areas and bent radular shape during foraging (2021), doi:10.1038/s41598-021-88953-7

Notes. Full text read, truncated at the first 20000 characters, so Tables 2 and 3, which hold the area-loss and volume-loss percentages, were not available. Wear first appears at tooth row 11, which the authors define as the 100% reference. MEASURED VALUES with units: shell height 15-26 mm; 150 +/- 1 tooth rows; central tooth 52-70 um wide (6-7% of row), 51-74 um long, 40-43 um high; lateral I 135-173 um wide (15-18% of row), at maximum 58-75 um long, 28-33 um high medially and 7-9 um high laterally, with a 7-10 um thickening or edge; lateral II 110-152 um wide (14-15%), maximal height 90-110 um, cusp core 33-39 um thick versus 9-17 um thick where it meets ingesta; interlocking structures 42-50 um wide (5-6%) and 52-77 um high; inner-15 marginal styli 80-110 um high and 20-30 um thick with cusps 27-40 um long and 3-4 um thick; counter-surface sandpaper per ISO 25178 with Ra 21.1 / 5.2 / 3.8 um, RSm 195.7 / 28.1 / 22.3 um and Rc 80.6 / 19.1 / 17.5 um for P180 / P600 / P800; animals fed algae paste for seven to eight weeks. NO PRINT: SEM, hand modelling and boolean subtraction only, so both evidence lists are empty. Brick value is three design rules for a printed rasp insert: grade tooth height across the ribbon so one curved backing selects the contact set; make the cutting part thin in front of a thick back (9-17 um over 33-39 um); key rows together with interlocking tabs so a pull stroke shears the whole ribbon rather than pulling teeth out. The authors note their contact-area work could contribute to radula-inspired soft grasping robotics, citing an Aplysia study; I saw only that sentence, not that paper, so it is a lead for a later seed and not a reference here. PRINT SCALE 30 by 70 mm: one printed working row is about 1 mm across in the snail, so a brick carrying a dozen scaled rows fits a gripper-face width. OVERLAP: pad_bristle (arrays of discrete protrusions), to which this card adds lateral height grading and interlock tabs; also touches pad_core (skin over a compliant backing).
