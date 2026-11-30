---
id: blk_root_anchor_position_programs_hydrostat
name: Root anchor position programs hydrostat shape
organism: Homo sapiens (adult human tongue; living 3T MRI atlas, n = 20 volunteers)
structure: The tongue's fascicle architecture is suspended between the mandible and
  the hyoid, so the position of the hyoid relative to the mandibular plane is part
  of the organ's boundary condition, not a separate component; the body itself is
  crossed by three orthogonal fibre sets and has no skeleton.
function: In a population statistical shape model, the largest single source of variation
  in tongue muscle architecture was the position of the hyoid relative to the mandibular
  plane; a lower hyoid was more common in males (13 mm) than females (9 mm), p = 0.009.
mechanism: 'Because the body is nearly incompressible and internally crossed by fibre
  bundles, moving its proximal anchor re-tensions every fascicle and shifts the whole
  resting shape without any change in which muscles are present - one geometric variable
  at the root accounts for most of the observed shape space. Read as a design rule:
  a root block carrying a row of anchor slots, or a thumbwheel that walks the proximal
  cord anchors over 5 to 15 mm, retunes a soft finger''s resting curvature and its
  reachable workspace while the finger itself stays identical. The adjustment is pure
  boundary condition - strain is redistributed, never added.'
bio_scale_mm:
- 9.0
- 13.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: root anchor offset
  min: 9
  max: 13
  unit: mm
  note: 'source value: hyoid below the mandibular plane, female 9 mm and male 13 mm
    (Lloyd 2025); the measured span of the dominant shape variable'
- name: anchor travel provided by the mount
  min: 5
  max: 15
  unit: mm
  note: proposal spanning the source range with margin; PETG or printed PA on a TPU
    finger
- name: slot pitch
  min: 2
  max: 5
  unit: mm
  note: proposal; one per ~10 percent of the observed 9-13 mm span
- name: number of discrete anchor positions
  min: 2
  max: 5
  unit: count
  note: proposal; the atlas reports a continuum, not a set of poses
- name: anchor block footprint
  min: 25
  max: 60
  unit: mm
  note: chosen to fit the existing mount family (dxl_wrist, rm49, iso50) rather than
    derived from the source
references:
- doi: 10.1016/j.compbiomed.2025.110006
  arxiv: null
  title: 'How mandibular and hyoid morphology alters tongue muscle architecture in
    healthy adults: An anatomical atlas and statistical shape model of the tongue'
  year: 2025
  resolved: true
tags:
- conform
- wrap
- grasp
- reach
confidence: 0.75
status: parked
restricted: false
notes: 'OVERLAP: blk_ratcheting_tether_cleat_for_pretension already makes a cord adjustable
  in the field, but it trims SLACK in an unchanged geometry; this mount changes anchor
  POSITION and therefore the shape envelope itself, which is why it is a separate
  (and much easier to print) element. blk_tilted_vertebral_borders_precurve_the_chain
  fixes pre-curvature at print time; this one makes it tunable after printing. Candidate
  host bricks: dxl_wrist, rm49, iso50, finger_root. Highest confidence in this seed
  because the printed half is rigid-body geometry - a slotted block in PETG - and
  nothing has to hold pressure. Honesty: the atlas is a correlation across 20 subjects
  from registered MRI, with architecture prediction accuracy of LACC 0.66 +/- 0.04
  using both anatomical and diffusion images and 0.52 +/- 0.04 from anatomical images
  alone, so ''the anchor position dominates the shape space'' is a population statistic,
  and the claim that re-anchoring re-tensions every fascicle through an incompressible
  body is my mechanism reading, not an experiment in the paper. The fetched full text
  (hits/z016/02.txt) turned out to be a repository record with no methods or extra
  numbers, so everything above comes from the abstract. bio_scale_mm carries the only
  real source dimension in the paper (the 9-13 mm anchor offset); the source gives
  no tongue length, so this is deliberately the size of the functional geometric feature
  rather than of the whole organ.'
provenance:
  query: muscular hydrostat tongue shape change
  seed: z016
  source: s2
  worker: z016
  batch: 2
---

# Root anchor position programs hydrostat shape

Organism: Homo sapiens (adult human tongue; living 3T MRI atlas, n = 20 volunteers).

Structure. The tongue's fascicle architecture is suspended between the mandible and the hyoid, so the position of the hyoid relative to the mandibular plane is part of the organ's boundary condition, not a separate component; the body itself is crossed by three orthogonal fibre sets and has no skeleton.

Function. In a population statistical shape model, the largest single source of variation in tongue muscle architecture was the position of the hyoid relative to the mandibular plane; a lower hyoid was more common in males (13 mm) than females (9 mm), p = 0.009.

Mechanism. Because the body is nearly incompressible and internally crossed by fibre bundles, moving its proximal anchor re-tensions every fascicle and shifts the whole resting shape without any change in which muscles are present - one geometric variable at the root accounts for most of the observed shape space. Read as a design rule: a root block carrying a row of anchor slots, or a thumbwheel that walks the proximal cord anchors over 5 to 15 mm, retunes a soft finger's resting curvature and its reachable workspace while the finger itself stays identical. The adjustment is pure boundary condition - strain is redistributed, never added.

Scale: organism 9 to 13 mm; proposed brick 25 to 60 mm.

References:
- How mandibular and hyoid morphology alters tongue muscle architecture in healthy adults: An anatomical atlas and statistical shape model of the tongue (2025), doi:10.1016/j.compbiomed.2025.110006

Notes. OVERLAP: blk_ratcheting_tether_cleat_for_pretension already makes a cord adjustable in the field, but it trims SLACK in an unchanged geometry; this mount changes anchor POSITION and therefore the shape envelope itself, which is why it is a separate (and much easier to print) element. blk_tilted_vertebral_borders_precurve_the_chain fixes pre-curvature at print time; this one makes it tunable after printing. Candidate host bricks: dxl_wrist, rm49, iso50, finger_root. Highest confidence in this seed because the printed half is rigid-body geometry - a slotted block in PETG - and nothing has to hold pressure. Honesty: the atlas is a correlation across 20 subjects from registered MRI, with architecture prediction accuracy of LACC 0.66 +/- 0.04 using both anatomical and diffusion images and 0.52 +/- 0.04 from anatomical images alone, so 'the anchor position dominates the shape space' is a population statistic, and the claim that re-anchoring re-tensions every fascicle through an incompressible body is my mechanism reading, not an experiment in the paper. The fetched full text (hits/z016/02.txt) turned out to be a repository record with no methods or extra numbers, so everything above comes from the abstract. bio_scale_mm carries the only real source dimension in the paper (the 9-13 mm anchor offset); the source gives no tongue length, so this is deliberately the size of the functional geometric feature rather than of the whole organ.
