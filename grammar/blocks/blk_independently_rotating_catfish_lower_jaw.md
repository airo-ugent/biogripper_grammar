---
id: blk_independently_rotating_catfish_lower_jaw
name: Independently rotating catfish lower-jaw halves
organism: Pterygoplichthys disjunctivus (suckermouth armoured catfish, Loricariidae),
  left and right lower jaws with their ventral tooth rows plus the protrusible upper
  jaws
structure: The two lower jaws are not locked to one another and each is a separate
  ventrally facing lever carrying its tooth row and its coronoid process on opposite
  sides, so the teeth point down and medially. Each half pivots on the suspensorial
  articulation and can also roll around its own longitudinal axis, while the upper
  jaw is protrusible and slides rostrocaudally on a communal suspension point.
function: 'One scraping stroke sweeps a large and non planar area: the tooth rows
  roll over bumps and drop into grooves, the two sides move asymmetrically, and the
  mouth stays in contact with irregular or concave substrate without the head having
  to reorient.'
mechanism: Rotation at the suspensorium combined with axial torsion of each jaw makes
  the tooth row a rolling sweep rather than a rigid plough, so the contact line continuously
  relays itself onto the surface. The muscles that close the mouth in other catfishes
  instead pull these jaws caudad and roll them about their own axis. Because the halves
  are decoupled each loads the surface on its own, while the fused neurocranium and
  pectoral girdle give a rigid back frame to react against.
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: leaf_length_mm
  min: 12
  max: 30
  unit: mm
  note: proposed length of one independently pivoting scraper leaf
- name: sweep_angle_deg
  min: 10
  max: 45
  unit: deg
  note: proposed, the source quantifies mobility by kinematics but reports no angle
    in the abstract
- name: axial_roll_deg
  min: 0
  max: 40
  unit: deg
  note: proposed, source reports rotation of each lower jaw about its own longitudinal
    axis without a value
- name: median_gap_mm
  min: 1
  max: 4
  unit: mm
  note: clearance that lets the two leaves tilt apart over an inside corner
- name: hinge_thickness_mm
  min: 0.8
  max: 2
  unit: mm
  note: printed living hinge, matching the flexure brick range
- name: upper_slide_mm
  min: 2
  max: 10
  unit: mm
  note: proposed stroke for a sliding upper element
- name: leaf_width_mm
  min: 6
  max: 20
  unit: mm
  note: proposed width of the toothed contact strip
- name: left_right_asymmetry_deg
  min: 0
  max: 20
  unit: deg
  note: proposed differential tilt, source observes left right asymmetry during scraping
references:
- doi: 10.1086/594378
  arxiv: null
  title: 'Extensive Jaw Mobility in Suckermouth Armored Catfishes (Loricariidae):
    A Morphological and Kinematic Analysis of Substrate Scraping Mode of Feeding'
  year: 2008
  resolved: true
- doi: 10.1098/rsos.220713
  arxiv: null
  title: Evolutionary integration and modularity in the diversity of the suckermouth
    armoured catfishes
  year: 2022
  resolved: true
tags:
- scrape
- conform
- wipe
- reach
- clean
confidence: 0.7
status: parked
restricted: false
notes: 'Mechanically it sweeps two independently laid down tooth rows over an irregular
  surface by combining a pivot with a roll about each rows own axis; it does not bite,
  pinch or set a controlled normal force, the stroke comes from the animal sliding
  and no return spring is described. Measured values: Adriaens 2008 is a high speed
  and X ray kinematic study of Pterygoplichthys disjunctivus with no numeric angle,
  excursion or force in the abstract, so every parameter above is flagged as proposed,
  the reported facts are ventrally oriented jaws, protrusible upper jaws with unusual
  rostrocaudal mobility, left right decoupled lower jaws with teeth and coronoid process
  at opposite sides, rotation about both the suspensorial articulation and the longitudinal
  axis, and left right asymmetry during scraping. Black 2022 contributes only comparative
  counts: 209 adult specimens, 71 species, 4 subfamilies with Hypoptopomatinae 6,
  Hypostominae 50, Lithogeninae 1 and Loricariinae 13, 33 landmarks, 3 to 5 individuals
  per species, cameras about 35 degrees apart, an 8 by 6 180 pixel chequerboard, about
  7 percent of the family sampled, and the statement that a new division of the adductor
  mandibulae operates the premaxillae, that the two lower jaws are decoupled and move
  independently, and that the interopercular to mandibular ligament coupling was lost.
  That paper also argues jaw modules can be swapped without changing the rest of the
  anatomy, which is the case for making this a bolt on brick rather than a monolithic
  finger. bio_scale_mm 5 to 40 is my estimate of the span of the paired lower jaws,
  not reported. print_scale_mm 25 to 60 chosen as a two leaf fingertip that straddles
  an inside corner, comparable with existing tip lengths of 12 to 30 mm plus a mount.
  Overlap: strongest with tip_corner_scraper, to which it adds a second decoupled
  leaf and a roll degree of freedom; also wrist_cross_flexure, which is a cross axis
  pivot but blade driven rather than passively laid down; pad_miura is related in
  that both conform by hinging discrete leaves. Printed evidence is absent, both sources
  are pure morphology and kinematics, so both evidence lists are empty. The hit list
  also contains a 2010 Ghent conference abstract on the same jaws stating that they
  cannot bite or even close the mouth, but it carries no DOI and no arXiv id so it
  is not citable under the identifier rule and is reported here as context only.'
provenance:
  query: suckermouth catfish teeth scraping
  seed: a01
  source: openalex
  worker: a01
  batch: 5
---

# Independently rotating catfish lower-jaw halves

Organism: Pterygoplichthys disjunctivus (suckermouth armoured catfish, Loricariidae), left and right lower jaws with their ventral tooth rows plus the protrusible upper jaws.

Structure. The two lower jaws are not locked to one another and each is a separate ventrally facing lever carrying its tooth row and its coronoid process on opposite sides, so the teeth point down and medially. Each half pivots on the suspensorial articulation and can also roll around its own longitudinal axis, while the upper jaw is protrusible and slides rostrocaudally on a communal suspension point.

Function. One scraping stroke sweeps a large and non planar area: the tooth rows roll over bumps and drop into grooves, the two sides move asymmetrically, and the mouth stays in contact with irregular or concave substrate without the head having to reorient.

Mechanism. Rotation at the suspensorium combined with axial torsion of each jaw makes the tooth row a rolling sweep rather than a rigid plough, so the contact line continuously relays itself onto the surface. The muscles that close the mouth in other catfishes instead pull these jaws caudad and roll them about their own axis. Because the halves are decoupled each loads the surface on its own, while the fused neurocranium and pectoral girdle give a rigid back frame to react against.

Scale: organism 5 to 40 mm; proposed brick 25 to 60 mm.

References:
- Extensive Jaw Mobility in Suckermouth Armored Catfishes (Loricariidae): A Morphological and Kinematic Analysis of Substrate Scraping Mode of Feeding (2008), doi:10.1086/594378
- Evolutionary integration and modularity in the diversity of the suckermouth armoured catfishes (2022), doi:10.1098/rsos.220713

Notes. Mechanically it sweeps two independently laid down tooth rows over an irregular surface by combining a pivot with a roll about each rows own axis; it does not bite, pinch or set a controlled normal force, the stroke comes from the animal sliding and no return spring is described. Measured values: Adriaens 2008 is a high speed and X ray kinematic study of Pterygoplichthys disjunctivus with no numeric angle, excursion or force in the abstract, so every parameter above is flagged as proposed, the reported facts are ventrally oriented jaws, protrusible upper jaws with unusual rostrocaudal mobility, left right decoupled lower jaws with teeth and coronoid process at opposite sides, rotation about both the suspensorial articulation and the longitudinal axis, and left right asymmetry during scraping. Black 2022 contributes only comparative counts: 209 adult specimens, 71 species, 4 subfamilies with Hypoptopomatinae 6, Hypostominae 50, Lithogeninae 1 and Loricariinae 13, 33 landmarks, 3 to 5 individuals per species, cameras about 35 degrees apart, an 8 by 6 180 pixel chequerboard, about 7 percent of the family sampled, and the statement that a new division of the adductor mandibulae operates the premaxillae, that the two lower jaws are decoupled and move independently, and that the interopercular to mandibular ligament coupling was lost. That paper also argues jaw modules can be swapped without changing the rest of the anatomy, which is the case for making this a bolt on brick rather than a monolithic finger. bio_scale_mm 5 to 40 is my estimate of the span of the paired lower jaws, not reported. print_scale_mm 25 to 60 chosen as a two leaf fingertip that straddles an inside corner, comparable with existing tip lengths of 12 to 30 mm plus a mount. Overlap: strongest with tip_corner_scraper, to which it adds a second decoupled leaf and a roll degree of freedom; also wrist_cross_flexure, which is a cross axis pivot but blade driven rather than passively laid down; pad_miura is related in that both conform by hinging discrete leaves. Printed evidence is absent, both sources are pure morphology and kinematics, so both evidence lists are empty. The hit list also contains a 2010 Ghent conference abstract on the same jaws stating that they cannot bite or even close the mouth, but it carries no DOI and no arXiv id so it is not citable under the identifier rule and is reported here as context only.
