---
id: blk_snail_radula_sawing_stroke_with_jaw
name: Snail radula sawing stroke with jaw counter-bearing
organism: Stylommatophoran snails and slugs (Lissachatina fulica, Helix pomatia, Cepaea
  nemoralis, Cepaea hortensis, Arion vulgaris), radula with the odontognathous jaw
structure: A wide isodont ribbon of 51 to 87 near-identical small teeth per row, stretched
  over thick odontophoral cartilages and driven by the buccal mass, working against
  a separate thick, curved, ribbed chitinous jaw plate that closes over it.
function: 'Licks and rasps food off a surface and then severs it: the ribbon loosens
  and collects particles on the out-stroke and carries them into the mouth on the
  return, while jaw and radula together squeeze and tear larger pieces off.'
mechanism: 'One cycle loads the teeth along two axes: the organ is driven ventrally
  and anteriorly at once, then pulled dorsally and posteriorly as the mouth closes,
  so it works as a two-directional saw rather than a one-way scraper. Small animals
  use the horizontal sawing phase and take small particles, large animals shift the
  peak load into the vertical pull and tear, and force rises with body mass and buccal-muscle
  mass.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: teeth_per_row
  min: 51
  max: 87
  unit: count
  note: Cepaea spp. ~51, Arion vulgaris ~75, Lissachatina fulica ~84, Helix pomatia
    ~87 per row; a printed 25 mm strip at 1.5-3 mm pitch carries 8-16
- name: stroke_amplitude_mm
  min: 2
  max: 8
  unit: mm
  note: proposed reciprocation of the toothed strip along the scraping direction;
    source gives no stroke length
- name: tilt_amplitude_deg
  min: 5
  max: 25
  unit: deg
  note: proposed vertical component of the same stroke, the second axis the animal
    loads
- name: jaw_rib_pitch_mm
  min: 1
  max: 3
  unit: mm
  note: proposed counter-face ribs on the opposing jaw; the biological jaw is described
    only as thick, curved and ribbed
- name: counter_bearing_area_mm2
  min: 50
  max: 300
  unit: mm2
  note: proposed contact patch of the ribbed counter-face; forces in the source are
    also normalised per radular area (mN/mm2) but no area value is in the readable
    text
- name: test_food_strip_mm
  min: 20
  max: 40
  unit: mm
  note: food strips the snails were measured on, 3 wide x 2 long x 20 or 40 high mm,
    glued to a needle through a 4 mm platform hole
- name: body_mass_class_g
  min: 0.7
  max: 105
  unit: g
  note: 'the three measured mass classes: small 0.7-3.6 g, medium 10-38 g, large 75-105
    g; force scales with these'
- name: radular_force_quotient
  min: 4.3
  max: 4.3
  unit: mN/g^0.67
  note: AFQ = mean absolute force over body mass^0.67, the source's scaling constant
    for predicting gastropod radular force
references:
- doi: 10.1038/s41598-021-89892-z
  arxiv: null
  title: Radular force performance of stylommatophoran gastropods (Mollusca) with
    distinct body masses
  year: 2021
  resolved: true
- doi: 10.21203/rs.3.rs-151726/v1
  arxiv: null
  title: Radular Force Performance of Stylommatophoran Gastropods (Mollusca) with
    Distinct Body Masses Reflect Diverging Feeding Patterns
  year: 2021
  resolved: true
tags:
- scrape
- clean
- capture
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'MEASURED: 4407 individual force peaks evaluated; radular force quotient AFQ
  = mean absolute force / bodymass^0.67 of 4.3, proposed by the authors for predicting
  forces in other Gastropoda; three body mass classes, 75-105 g (mature L. fulica,
  N=5), 10-38 g (H. pomatia plus immature L. fulica, N=10) and 0.7-3.6 g (C. nemoralis,
  C. hortensis, A. vulgaris, N=9); sensors 1000 g for mature L. fulica and 25 g for
  all others, peaks resolved in vertical and horizontal axes separately; food strips
  3 x 2 x 20 or 40 mm through a 4 mm hole in an acrylic platform (the figure caption
  says 2 mm); teeth per row ~84 / ~87 / ~75 / ~51; small individuals needed roughly
  800-900% and medium ones 400-500% more time than large ones on the same food item;
  force correlates positively with body mass and buccal-muscle mass. Absolute peak
  forces in mN sit in figures and supplements beyond the 20,000-character extract,
  so only the quotient, the classes and the sensor ranges could be recorded here.
  bio_scale_mm [1,10] is set from the reported mouth-opening image scale bar (1 cm)
  and the animal sizes; no radular length or width value is in the readable text.
  BRICK: a toothed scraping lip on one fingertip plus a ribbed counter-face on the
  opposing jaw, driven as a short two-axis reciprocation so the work happens on both
  the push and the pull; with the cobot''s own oscillation the strip can stay passive.
  Confidence is the lowest of the batch because the mechanism depends on a motion,
  not just a shape - a static printed strip only reproduces half of it. PRINT GATE:
  no printing of any process in any source. OVERLAP: the anisotropic push/pull loading
  is adjacent to pad_tread (print-ridge and layer-ridge directional friction faces)
  and the toothed ribbon to pad_bristle; the squeeze-and-tear pair is adjacent to
  tip_nail_scoop''s counter-finger idea but adds measured force scaling with body
  mass, which none of them carry. No embedded instructions in the fetched texts.'
provenance:
  query: molluscan radula scraping mechanics
  seed: k018
  source: openalex
  worker: k018
  batch: 4
---

# Snail radula sawing stroke with jaw counter-bearing

Organism: Stylommatophoran snails and slugs (Lissachatina fulica, Helix pomatia, Cepaea nemoralis, Cepaea hortensis, Arion vulgaris), radula with the odontognathous jaw.

Structure. A wide isodont ribbon of 51 to 87 near-identical small teeth per row, stretched over thick odontophoral cartilages and driven by the buccal mass, working against a separate thick, curved, ribbed chitinous jaw plate that closes over it.

Function. Licks and rasps food off a surface and then severs it: the ribbon loosens and collects particles on the out-stroke and carries them into the mouth on the return, while jaw and radula together squeeze and tear larger pieces off.

Mechanism. One cycle loads the teeth along two axes: the organ is driven ventrally and anteriorly at once, then pulled dorsally and posteriorly as the mouth closes, so it works as a two-directional saw rather than a one-way scraper. Small animals use the horizontal sawing phase and take small particles, large animals shift the peak load into the vertical pull and tear, and force rises with body mass and buccal-muscle mass.

Scale: organism 1 to 10 mm; proposed brick 20 to 45 mm.

References:
- Radular force performance of stylommatophoran gastropods (Mollusca) with distinct body masses (2021), doi:10.1038/s41598-021-89892-z
- Radular Force Performance of Stylommatophoran Gastropods (Mollusca) with Distinct Body Masses Reflect Diverging Feeding Patterns (2021), doi:10.21203/rs.3.rs-151726/v1

Notes. MEASURED: 4407 individual force peaks evaluated; radular force quotient AFQ = mean absolute force / bodymass^0.67 of 4.3, proposed by the authors for predicting forces in other Gastropoda; three body mass classes, 75-105 g (mature L. fulica, N=5), 10-38 g (H. pomatia plus immature L. fulica, N=10) and 0.7-3.6 g (C. nemoralis, C. hortensis, A. vulgaris, N=9); sensors 1000 g for mature L. fulica and 25 g for all others, peaks resolved in vertical and horizontal axes separately; food strips 3 x 2 x 20 or 40 mm through a 4 mm hole in an acrylic platform (the figure caption says 2 mm); teeth per row ~84 / ~87 / ~75 / ~51; small individuals needed roughly 800-900% and medium ones 400-500% more time than large ones on the same food item; force correlates positively with body mass and buccal-muscle mass. Absolute peak forces in mN sit in figures and supplements beyond the 20,000-character extract, so only the quotient, the classes and the sensor ranges could be recorded here. bio_scale_mm [1,10] is set from the reported mouth-opening image scale bar (1 cm) and the animal sizes; no radular length or width value is in the readable text. BRICK: a toothed scraping lip on one fingertip plus a ribbed counter-face on the opposing jaw, driven as a short two-axis reciprocation so the work happens on both the push and the pull; with the cobot's own oscillation the strip can stay passive. Confidence is the lowest of the batch because the mechanism depends on a motion, not just a shape - a static printed strip only reproduces half of it. PRINT GATE: no printing of any process in any source. OVERLAP: the anisotropic push/pull loading is adjacent to pad_tread (print-ridge and layer-ridge directional friction faces) and the toothed ribbon to pad_bristle; the squeeze-and-tear pair is adjacent to tip_nail_scoop's counter-finger idea but adds measured force scaling with body mass, which none of them carry. No embedded instructions in the fetched texts.
