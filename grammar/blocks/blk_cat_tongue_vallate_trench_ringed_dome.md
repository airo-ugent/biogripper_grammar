---
id: blk_cat_tongue_vallate_trench_ringed_dome
name: Cat tongue vallate trench-ringed dome
organism: Felis catus (domestic cat), circumvallate papillae of the lingual root
structure: Five papillae - the largest and the fewest of the five types - arranged
  in an inverted-V arc on the dorsal root. Each dome sits recessed inside a thick
  pad that encloses a trench running around it from all directions.
function: 'Gustatory: the ring holds the taste dome down in a protected moat, shielded
  from the abrasive filiform field that sweeps over the rest of the surface. The source
  relates the number and position of these papillae to the animal''s diet.'
mechanism: 'A raised annular rim around a recessed compliant dome: the rim takes the
  sliding contact and the wear, the dome stays shielded below it, and the closed annular
  groove is a channel that admits fluid and traps particles away from the working
  face. Transferred to a wiping brick that is a contact or sensing dome sunk inside
  an annular debris-and-fluid channel, with the rim as a replaceable wear land and
  the channel as a reservoir for cleaning fluid.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 10.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: dome_count
  min: 5
  max: 5
  unit: domes
  note: 'reported directly: exactly five circumvallate papillae'
- name: arc_arrangement
  min: 30
  max: 60
  unit: deg included angle
  note: the source says inverted-V; it gives no angle, so this is proposed
- name: dome_d_mm
  min: 3
  max: 10
  unit: mm
  note: proposed coarse-scale stand-in for the largest papilla type
- name: trench_width_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: the surrounding groove
- name: trench_depth_mm
  min: 0.6
  max: 2.0
  unit: mm
  note: keep below about 2 mm so a closed-loop trench prints cleanly in TPU
- name: rim_height_over_dome_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: how far the wear rim stands above the recessed dome
- name: material
  min: null
  max: null
  unit: null
  note: tpu95a|petg|pla; no source printed it
references:
- doi: 10.30526/37.1.3274
  arxiv: null
  title: Morphological Features of Tongue in Domestic Cat Felis Catus
  year: 2024
  resolved: true
tags:
- conform
- clean
- wipe
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: closest to pad_core (compliant bodies recessed in a pad wall, e.g.
  ''spring-lamella TPU fingertip pad'') and to pad_tread''s ''honeycomb pad face true-contact
  friction'' for channel geometry. The only source-reported numbers on this card are
  the count (five) and the inverted-V layout, plus the qualitative ''thick pad enclosing
  a trench on all directions''; the wear-rim and fluid-channel reading is my inference,
  as is every millimetre value (the paper reports no dimensions). No FDM print, no
  adhesion, friction or cleaning measurement, so this is a layout lead for a trench-ringed
  wiping pad, not a validated brick. print_scale_mm [10,25] chosen so a 3-10 mm dome
  plus a 1 mm trench and 1 mm rim fit on a fingertip pad.'
provenance:
  query: cat tongue papillae printed
  seed: w015
  source: s2
  worker: w015
  batch: 4
---

# Cat tongue vallate trench-ringed dome

Organism: Felis catus (domestic cat), circumvallate papillae of the lingual root.

Structure. Five papillae - the largest and the fewest of the five types - arranged in an inverted-V arc on the dorsal root. Each dome sits recessed inside a thick pad that encloses a trench running around it from all directions.

Function. Gustatory: the ring holds the taste dome down in a protected moat, shielded from the abrasive filiform field that sweeps over the rest of the surface. The source relates the number and position of these papillae to the animal's diet.

Mechanism. A raised annular rim around a recessed compliant dome: the rim takes the sliding contact and the wear, the dome stays shielded below it, and the closed annular groove is a channel that admits fluid and traps particles away from the working face. Transferred to a wiping brick that is a contact or sensing dome sunk inside an annular debris-and-fluid channel, with the rim as a replaceable wear land and the channel as a reservoir for cleaning fluid.

Scale: organism 10 to 30 mm; proposed brick 10 to 25 mm.

References:
- Morphological Features of Tongue in Domestic Cat Felis Catus (2024), doi:10.30526/37.1.3274

Notes. Overlap: closest to pad_core (compliant bodies recessed in a pad wall, e.g. 'spring-lamella TPU fingertip pad') and to pad_tread's 'honeycomb pad face true-contact friction' for channel geometry. The only source-reported numbers on this card are the count (five) and the inverted-V layout, plus the qualitative 'thick pad enclosing a trench on all directions'; the wear-rim and fluid-channel reading is my inference, as is every millimetre value (the paper reports no dimensions). No FDM print, no adhesion, friction or cleaning measurement, so this is a layout lead for a trench-ringed wiping pad, not a validated brick. print_scale_mm [10,25] chosen so a 3-10 mm dome plus a 1 mm trench and 1 mm rim fit on a fingertip pad.
