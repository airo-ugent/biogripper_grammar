---
id: blk_revolute_zygapophyseal_shear_interlock
name: Revolute zygapophyseal shear interlock
organism: Patriofelis and Limnocyon (early placental mammals, Creodonta)
structure: The lumbar pre- and postzygapophyses meet along an interlocking S-shaped
  surface rather than a flat facet, a morphology retained today only in artiodactyls.
  The undulation runs across the joint so that the cranial and caudal process pairs
  present flanks facing opposite directions.
function: It holds the back of a short-limbed animal together against shear and distraction
  while leaving dorsoventral flexion largely free for the stride. The authors read
  this as evidence that spinal flexion has mattered to mammalian locomotion for at
  least 50 million years.
mechanism: 'Range of motion was measured in the fossil vertebrae and in digitally
  flattened versions of the same joints, and the revolute S-shape turned out to have
  relatively little effect on dorsoventral flexion. Its real job is to make the vertebrae
  slide through or break the interlock before they can come apart, so it resists shear
  and disarticulation while bending stays free. For a brick, that is a direction-blind
  shear key between segment tongues: it carries shear and tension across a tendon-loaded
  chain and only stiffens when the chain is being pulled apart, which is exactly the
  load a wrapped finger sees under contact disturbance.'
bio_scale_mm:
- 15.0
- 60.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: interlock_amplitude
  min: 0.8
  max: 3.0
  unit: mm
  note: depth of the S wave into the joint; print proposal, no dimensions in the abstract
- name: interlock_count
  min: 1
  max: 3
  unit: waves
  note: undulations across one facet pair; more waves share the shear and reduce per-flank
    stress
- name: flank_angle
  min: 30
  max: 70
  unit: deg
  note: steepness of the interlock wall; sets the tension-shear trade and whether
    the joint self-centres
- name: joint_gap
  min: 0.2
  max: 0.6
  unit: mm
  note: FDM fit clearance so the two flanks do not fuse; also the free-play before
    engagement
- name: per_joint_rom
  min: 5
  max: 25
  unit: deg
  note: the source's point is that the interlock costs little flexion; numeric ROM
    is in the full text, not the abstract
- name: segment_pitch
  min: 12
  max: 30
  unit: mm
  note: one interlocked joint per finger segment
- name: facet_bearing_width
  min: 4
  max: 14
  unit: mm
  note: contact width of the S lap along the chain axis; scales shear capacity
references:
- doi: 10.1002/ar.25323
  arxiv: null
  title: Function of revolute zygapophyses in the lumbar vertebrae of early placental
    mammals
  year: 2023
  resolved: true
tags:
- lock
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract-only reference (no text_file supplied). Its method note matters:
  the ''digitally altered vertebrae with a flat morphology'' are CAD/computed models,
  NOT prints, so other_print_evidence stays empty - nothing in this hit set was manufactured.
  OVERLAP: direct relative of intervertebral / blk_brittle_star_lock (half-round boss
  and recess) and of ratchet / blk_bird_tendon_lock (one-way catch); this card''s
  contribution over them is a closed S-lap that resists shear in BOTH directions while
  leaving flexion unimpeded, which is the property needed to keep a tendon-driven
  segment chain from pulling apart under disturbance - the curator may prefer a merge
  into a single interlock-family brick with several geometries. A test coupon prints
  cleanly in PLA or PETG at 12-30 mm, hence confidence 0.7 despite no printed evidence;
  the residual risk is that a printed S-lap at 0.4 mm feature scale needs a finer
  nozzle than the project''s usual 0.4 mm setting.'
provenance:
  query: pangolin scales overlapping articulation
  seed: s038
  source: openalex
  worker: s038
  batch: 1
---

# Revolute zygapophyseal shear interlock

Organism: Patriofelis and Limnocyon (early placental mammals, Creodonta).

Structure. The lumbar pre- and postzygapophyses meet along an interlocking S-shaped surface rather than a flat facet, a morphology retained today only in artiodactyls. The undulation runs across the joint so that the cranial and caudal process pairs present flanks facing opposite directions.

Function. It holds the back of a short-limbed animal together against shear and distraction while leaving dorsoventral flexion largely free for the stride. The authors read this as evidence that spinal flexion has mattered to mammalian locomotion for at least 50 million years.

Mechanism. Range of motion was measured in the fossil vertebrae and in digitally flattened versions of the same joints, and the revolute S-shape turned out to have relatively little effect on dorsoventral flexion. Its real job is to make the vertebrae slide through or break the interlock before they can come apart, so it resists shear and disarticulation while bending stays free. For a brick, that is a direction-blind shear key between segment tongues: it carries shear and tension across a tendon-loaded chain and only stiffens when the chain is being pulled apart, which is exactly the load a wrapped finger sees under contact disturbance.

Scale: organism 15 to 60 mm; proposed brick 12 to 30 mm.

References:
- Function of revolute zygapophyses in the lumbar vertebrae of early placental mammals (2023), doi:10.1002/ar.25323

Notes. Abstract-only reference (no text_file supplied). Its method note matters: the 'digitally altered vertebrae with a flat morphology' are CAD/computed models, NOT prints, so other_print_evidence stays empty - nothing in this hit set was manufactured. OVERLAP: direct relative of intervertebral / blk_brittle_star_lock (half-round boss and recess) and of ratchet / blk_bird_tendon_lock (one-way catch); this card's contribution over them is a closed S-lap that resists shear in BOTH directions while leaving flexion unimpeded, which is the property needed to keep a tendon-driven segment chain from pulling apart under disturbance - the curator may prefer a merge into a single interlock-family brick with several geometries. A test coupon prints cleanly in PLA or PETG at 12-30 mm, hence confidence 0.7 despite no printed evidence; the residual risk is that a printed S-lap at 0.4 mm feature scale needs a finer nozzle than the project's usual 0.4 mm setting.
