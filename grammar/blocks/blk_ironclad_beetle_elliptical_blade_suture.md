---
id: blk_ironclad_beetle_elliptical_blade_suture
name: Ironclad beetle elliptical blade suture
organism: Diabolical ironclad beetle (Coleoptera, elytral joint)
structure: The two forewing cases meet along the midline of the back in a seam whose
  mating edges carry repeating elliptical, blade-like teeth that hook into one another,
  so the closing line is a wavy interlocking boundary instead of a straight butt overlap.
function: It clamps the armoured forewings into one continuous load-bearing shield
  and still lets them be released, absorbing energy in bending without permanent damage
  to the joint.
mechanism: Load across the seam is carried by the flanks of the elliptical teeth bearing
  on each other, so tension spreads over the whole wavy line instead of concentrating
  at one contact; the joint stays compliant while the teeth slide and stiffens as
  they fully engage. The composite-joint review identifies the weak mode of elliptical
  and dovetail interlocking joints as the female member bending outward under tension,
  so the two halves must be stiff out of the seam plane or pressed together by an
  external preload.
bio_scale_mm:
- 11.0
- 16.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence:
- Elliptical interlocking suture specimens in PLA printed by fused deposition modelling
  and tested in three-point bending with digital image correlation and FE simulation,
  Wickramasinghe 2022
other_print_evidence:
- Tension specimens with sutural tessellation inspired by Portulaca (purslane) seed
  coats, described as 3D printed with the process unstated, strength and fracture
  toughness rising with the degree of waviness, as reported in Wu 2022
actuation:
- passive
parameters:
- name: tooth pitch (wavelength A)
  min: 3
  max: 20
  unit: mm
  note: brick scale, matches pitch_mm 3.0-20.0 of grammar/bricks/vertebra.yaml:9;
    source gives no absolute value
- name: tooth depth (amplitude H)
  min: 1.5
  max: 8
  unit: mm
  note: proposed; keep at least twice the 0.8 mm min wall of TPU 95A in grammar/bricks/vertebra.yaml:18
- name: amplitude to pitch ratio
  min: 0.2
  max: 0.6
  unit: ratio
  note: higher waviness raises strength and toughness simultaneously (Wu 2022 reading
    of printed sutural-tessellation tension tests)
- name: tooth ellipse aspect ratio
  min: 1
  max: 3
  unit: ratio
  note: the elliptical blade shape the PLA specimens copied; no number given in the
    fetched abstract
- name: teeth per seam
  min: 2
  max: 6
  unit: count
  note: proposed for a 12-25 mm segment face
- name: flank clearance
  min: 0.1
  max: 0.4
  unit: mm
  note: proposed FDM form-fit allowance for a seam that must be openable and re-closeable
- name: seam length
  min: 12
  max: 25
  unit: mm
  note: segment width range 6-25 mm in grammar/bricks/vertebra.yaml:11
references:
- doi: 10.18063/msam.v1i2.9
  arxiv: null
  title: Flexural behavior of 3D printed bio-inspired interlocking suture structures
  year: 2022
  resolved: true
- doi: 10.3390/jcs9070359
  arxiv: null
  title: Mechanisms and Performance of Composite Joints Through Adhesive and Interlocking
    Means—A Review
  year: 2025
  resolved: true
- doi: 10.1007/s10483-022-2907-5
  arxiv: null
  title: Stiffness and toughness of soft/stiff suture joints in biological composites
  year: 2022
  resolved: true
- doi: 10.1016/j.apples.2021.100056
  arxiv: null
  title: Interlocking mechanism design based on deep-learning methods
  year: 2021
  resolved: true
tags:
- lock
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: blk_brittle_star_lock / brick intervertebral is the same lock family
  with a single boss-and-recess; this card adds a repeating multi-tooth seam and the
  seed set''s only FDM evidence (PLA, three-point bending), so it is a merge candidate
  rather than a new family. It is a fifth value for the joint enum of grammar/bricks/vertebra.yaml:13
  (round, rectangular, full_width, half_round_lock), which today has no toothed option,
  and it also fits the finger_root/palm seam. bio_scale_mm [11, 16] is my estimate
  of the animal''s body width: the fetched abstract gives no dimension for the beetle,
  only that its elytral suture is elliptical and interlocking, and the paper itself
  is cited only from the publisher landing page, so specimen dimensions in its body
  were not available to me. print_scale_mm chosen as the seam of one finger segment
  (12-25 mm) against the 60-180 mm finger length in docs/plans/2026-10-03-biogripper-grammar-plan.md:1130.
  No embedded instructions in the fetched text beyond site navigation and cookie banner
  wording.'
provenance:
  query: interlocking suture joints biological
  seed: s029
  source: openalex
  worker: s029
  batch: 1
---

# Ironclad beetle elliptical blade suture

Organism: Diabolical ironclad beetle (Coleoptera, elytral joint).

Structure. The two forewing cases meet along the midline of the back in a seam whose mating edges carry repeating elliptical, blade-like teeth that hook into one another, so the closing line is a wavy interlocking boundary instead of a straight butt overlap.

Function. It clamps the armoured forewings into one continuous load-bearing shield and still lets them be released, absorbing energy in bending without permanent damage to the joint.

Mechanism. Load across the seam is carried by the flanks of the elliptical teeth bearing on each other, so tension spreads over the whole wavy line instead of concentrating at one contact; the joint stays compliant while the teeth slide and stiffens as they fully engage. The composite-joint review identifies the weak mode of elliptical and dovetail interlocking joints as the female member bending outward under tension, so the two halves must be stiff out of the seam plane or pressed together by an external preload.

Scale: organism 11 to 16 mm; proposed brick 12 to 25 mm.

FDM evidence:
- Elliptical interlocking suture specimens in PLA printed by fused deposition modelling and tested in three-point bending with digital image correlation and FE simulation, Wickramasinghe 2022

Other print evidence (not FDM):
- Tension specimens with sutural tessellation inspired by Portulaca (purslane) seed coats, described as 3D printed with the process unstated, strength and fracture toughness rising with the degree of waviness, as reported in Wu 2022

References:
- Flexural behavior of 3D printed bio-inspired interlocking suture structures (2022), doi:10.18063/msam.v1i2.9
- Mechanisms and Performance of Composite Joints Through Adhesive and Interlocking Means—A Review (2025), doi:10.3390/jcs9070359
- Stiffness and toughness of soft/stiff suture joints in biological composites (2022), doi:10.1007/s10483-022-2907-5
- Interlocking mechanism design based on deep-learning methods (2021), doi:10.1016/j.apples.2021.100056

Notes. Overlap: blk_brittle_star_lock / brick intervertebral is the same lock family with a single boss-and-recess; this card adds a repeating multi-tooth seam and the seed set's only FDM evidence (PLA, three-point bending), so it is a merge candidate rather than a new family. It is a fifth value for the joint enum of grammar/bricks/vertebra.yaml:13 (round, rectangular, full_width, half_round_lock), which today has no toothed option, and it also fits the finger_root/palm seam. bio_scale_mm [11, 16] is my estimate of the animal's body width: the fetched abstract gives no dimension for the beetle, only that its elytral suture is elliptical and interlocking, and the paper itself is cited only from the publisher landing page, so specimen dimensions in its body were not available to me. print_scale_mm chosen as the seam of one finger segment (12-25 mm) against the 60-180 mm finger length in docs/plans/2026-10-03-biogripper-grammar-plan.md:1130. No embedded instructions in the fetched text beyond site navigation and cookie banner wording.
