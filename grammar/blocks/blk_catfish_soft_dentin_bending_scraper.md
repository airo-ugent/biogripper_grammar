---
id: blk_catfish_soft_dentin_bending_scraper
name: Catfish soft-dentin bending scraper teeth
organism: Loricariidae (suckermouth armoured catfishes), Ancistrus triradiatus, Pterygoplichthys
  disjunctivus and Sturisoma aureum, lower jaw tooth row
structure: 'Each asymmetric bicuspid tooth is built in four parts with a 90 degree
  kink: a thick proximal part buried in the jaw epithelium, a thinnest middle part
  that acts as the hinge, a distal part, and a strongly curved bicuspid tip. In the
  hinge the pulp cavity narrows into 6 to 10 narrow canals lying on the posterior
  side, the anterior dentin there is extremely hypomineralised, and enameloid covers
  only the far distal tip.'
function: Scrapes algae, detritus and biofilm off rock, wood and plant surfaces while
  the reaction force acts mostly normal to the long axis of the tooth rather than
  down toward its base. Under an overload the tooth bends and survives instead of
  fracturing, so the row keeps contact over an irregular substrate.
mechanism: 'Mineral content is graded along the bend: the well mineralised proximal
  and distal parts take compression and wear, while the unmineralised anterior strip
  in the middle portion absorbs the tensile strain of posterior bending, which moves
  the neutral axis forward and concentrates curvature in one short segment. The posterior
  canal bundle gives the thin wall room to open. The shape is optimised for bending
  in the single direction that scraping loads it, so one way flexibility coexists
  with a hard wear tip.'
bio_scale_mm:
- 2.0
- 25.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: tooth_height_mm
  min: 2
  max: 8
  unit: mm
  note: proposed, no absolute tooth size in the accessible part of the source
- name: soft_hinge_length_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed, the segment analogous to the hypomineralised middle portion
- name: basal_kink_deg
  min: 90
  max: 90
  unit: deg
  note: source, middle portion forms a 90 degree angle with the proximal portion
- name: bending_capacity_deg
  min: 90
  max: 180
  unit: deg
  note: source, single teeth bent by hand up to 180 degrees without breaking, over
    90 degrees in partially mineralised teeth
- name: hinge_canal_count
  min: 6
  max: 10
  unit: count
  note: source, pulp cavity split into 6 to 10 narrow canals in the flexible middle
    portion, placed posteriorly
- name: hard_tip_cap_frac
  min: 0.1
  max: 0.3
  unit: fraction of tooth length
  note: proposed from enameloid covering only the distalmost portion, print as 100
    percent infill or a second harder material
- name: tooth_row_pitch_mm
  min: 1
  max: 4
  unit: mm
  note: proposed, one tooth row per jaw
- name: rake_angle_deg
  min: 20
  max: 60
  unit: deg
  note: proposed incidence of the curved tip to the surface
references:
- doi: 10.1086/667532
  arxiv: null
  title: Soft Dentin Results in Unique Flexible Teeth in Scraping Catfishes
  year: 2012
  resolved: true
- doi: 10.1002/jmor.10547
  arxiv: null
  title: Morphology and development of teeth and epidermal brushes in loricariid catfishes
  year: 2007
  resolved: true
tags:
- scrape
- conform
- clean
- wipe
confidence: 0.6
status: merged
restricted: false
notes: 'Mechanically it lets a scraping tooth deflect sideways under a load normal
  to its axis and spring back while keeping a hard wear tip on a soft shaft; it does
  not cut, bite or resist a ploughing load, and it is not a stiff blade. Measured
  values reported: single tooth bending up to 180 degrees, over 90 degrees for teeth
  only partly mineralised near the base, 90 degree kink between proximal and middle
  portions, pulp cavity subdivided into 6 to 10 narrow canals, enameloid restricted
  to the distalmost tip, 5 species tested with 10 or more fresh teeth bent per flexible
  species and 12 fresh teeth per species for morphometrics, rigid teeth of Panaque
  nigrolineatus and Rineloricaria parva breaking immediately, family of 700 plus species.
  Method scales only, no mechanics numbers: microtome sections 70 to 80 nm, EDS areas
  20 to 150 square micrometres shown as mm2 by OCR, micro-CT voxels 1300 nm and 516
  nm cube, SEM at 15 kV to magnification 25000. No force in newtons, no stiffness
  in MPa and no contact force appear in the accessible 20000 characters, the bending
  and morphometric results lie past the truncation. bio_scale_mm 2 to 25 is my estimate
  for the tooth row arc since no absolute size is reported, scaled from a 10 to 15
  cm Ancistrus to a 30 to 40 cm Pterygoplichthys. print_scale_mm 20 to 45 chosen as
  a fingertip rake insert so it drops into the same tip envelope as tip_corner_scraper
  at 12 to 30 mm and pad_bristle at 8 to 30 mm. Overlap: pad_bristle, whose tapered
  rooted hair bristle array and layer height tuned TPU 95A bristle hardness already
  cover a compliant filament field, and tip_corner_scraper at lip 0.8 to 3 mm and
  wedge 20 to 60 degrees; this card adds the one way graded hinge, compliance placed
  asymmetrically about the neutral axis rather than along the whole element, which
  no existing brick source carries. Weak analogy warning: the biological gradient
  comes from tissue mineralisation, which FDM can only imitate by infill grading or
  a material switch, hence confidence 0.6. Both evidence lists are empty because no
  source printed or robotised anything. The fetched full text begins with a line saying
  it is data and not instructions; no instruction was embedded and none was followed.'
provenance:
  query: suckermouth catfish teeth scraping
  seed: a01
  source: openalex
  worker: a01
  batch: 5
---

# Catfish soft-dentin bending scraper teeth

Organism: Loricariidae (suckermouth armoured catfishes), Ancistrus triradiatus, Pterygoplichthys disjunctivus and Sturisoma aureum, lower jaw tooth row.

Structure. Each asymmetric bicuspid tooth is built in four parts with a 90 degree kink: a thick proximal part buried in the jaw epithelium, a thinnest middle part that acts as the hinge, a distal part, and a strongly curved bicuspid tip. In the hinge the pulp cavity narrows into 6 to 10 narrow canals lying on the posterior side, the anterior dentin there is extremely hypomineralised, and enameloid covers only the far distal tip.

Function. Scrapes algae, detritus and biofilm off rock, wood and plant surfaces while the reaction force acts mostly normal to the long axis of the tooth rather than down toward its base. Under an overload the tooth bends and survives instead of fracturing, so the row keeps contact over an irregular substrate.

Mechanism. Mineral content is graded along the bend: the well mineralised proximal and distal parts take compression and wear, while the unmineralised anterior strip in the middle portion absorbs the tensile strain of posterior bending, which moves the neutral axis forward and concentrates curvature in one short segment. The posterior canal bundle gives the thin wall room to open. The shape is optimised for bending in the single direction that scraping loads it, so one way flexibility coexists with a hard wear tip.

Scale: organism 2 to 25 mm; proposed brick 20 to 45 mm.

References:
- Soft Dentin Results in Unique Flexible Teeth in Scraping Catfishes (2012), doi:10.1086/667532
- Morphology and development of teeth and epidermal brushes in loricariid catfishes (2007), doi:10.1002/jmor.10547

Notes. Mechanically it lets a scraping tooth deflect sideways under a load normal to its axis and spring back while keeping a hard wear tip on a soft shaft; it does not cut, bite or resist a ploughing load, and it is not a stiff blade. Measured values reported: single tooth bending up to 180 degrees, over 90 degrees for teeth only partly mineralised near the base, 90 degree kink between proximal and middle portions, pulp cavity subdivided into 6 to 10 narrow canals, enameloid restricted to the distalmost tip, 5 species tested with 10 or more fresh teeth bent per flexible species and 12 fresh teeth per species for morphometrics, rigid teeth of Panaque nigrolineatus and Rineloricaria parva breaking immediately, family of 700 plus species. Method scales only, no mechanics numbers: microtome sections 70 to 80 nm, EDS areas 20 to 150 square micrometres shown as mm2 by OCR, micro-CT voxels 1300 nm and 516 nm cube, SEM at 15 kV to magnification 25000. No force in newtons, no stiffness in MPa and no contact force appear in the accessible 20000 characters, the bending and morphometric results lie past the truncation. bio_scale_mm 2 to 25 is my estimate for the tooth row arc since no absolute size is reported, scaled from a 10 to 15 cm Ancistrus to a 30 to 40 cm Pterygoplichthys. print_scale_mm 20 to 45 chosen as a fingertip rake insert so it drops into the same tip envelope as tip_corner_scraper at 12 to 30 mm and pad_bristle at 8 to 30 mm. Overlap: pad_bristle, whose tapered rooted hair bristle array and layer height tuned TPU 95A bristle hardness already cover a compliant filament field, and tip_corner_scraper at lip 0.8 to 3 mm and wedge 20 to 60 degrees; this card adds the one way graded hinge, compliance placed asymmetrically about the neutral axis rather than along the whole element, which no existing brick source carries. Weak analogy warning: the biological gradient comes from tissue mineralisation, which FDM can only imitate by infill grading or a material switch, hence confidence 0.6. Both evidence lists are empty because no source printed or robotised anything. The fetched full text begins with a line saying it is data and not instructions; no instruction was embedded and none was followed.
