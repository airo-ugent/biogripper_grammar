---
id: blk_fatigue_decoupled_latched_spring
name: Fatigue-decoupled latched spring mandible
organism: 'Trap-jaw ants (Formicidae): four latch-mediated-spring species against
  two directly actuated species, not named in the abstract'
structure: 'A latch-mediated spring actuated joint: the adductor strains an elastic
  element slowly, a catch at the modified mandibular articulations holds the loaded
  spring, and the mandible is released from the catch rather than driven by the muscle
  directly.'
function: It decouples muscle activity from movement so the strike keeps its kinematics
  under repeated use, which matters for a worker that must bite, snap and carry many
  times per trip; the same trap-jaw system is also used to launch loads and to snap.
mechanism: 'After repeated strikes, strike duration, acceleration and peak velocity
  did not decline in the latched species, while the interval between strikes grew,
  so fatigue showed up only in the spring-loading phase; one directly actuated species
  instead lost bite force over time. The holding element carries the load with elastic
  strain, so actuator power is spent on re-arming, not on holding. A printed media
  clamp can copy that partition: cock the pinch with the jaw''s own travel, let a
  compliant catch hold the cloth at constant force with no current, and open it with
  a small release pull.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: kinematics_preserved_under_fatigue
  min: 3
  max: 3
  unit: count
  note: strike duration, acceleration and peak velocity did not decline with repeated
    use in the latched species
- name: fatigue_limited_variable
  min: 1
  max: 1
  unit: count
  note: inter-strike interval increased with repeated strikes, i.e. re-cocking is
    the tired step; size the actuator for re-cock rate, not hold force
- name: species_comparison
  min: 4
  max: 2
  unit: count
  note: four latched spring species versus two directly actuated species; one direct
    species declined in bite force over time
- name: release_pull_to_hold_force
  min: null
  max: null
  unit: fraction
  note: 'PROPOSED but unquantified by the source: the release should cost far less
    than the stored hold force'
- name: catch_stiffness_and_geometry
  min: null
  max: null
  unit: '-'
  note: no spring or latch dimensions in the abstract; the compliant-catch geometry
    must come from the library's own bistable and latch bricks
references:
- doi: 10.1093/icb/icac091
  arxiv: null
  title: Muscle Fatigue in the Latch-Mediated Spring Actuated Mandibles of Trap-Jaw
    Ants
  year: 2022
  resolved: true
tags:
- lock
- grasp
- wipe
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: direct repeat of the mechanism in ''Trap-jaw ant latched spring strike''
  (blk_trap_jaw_ant_latched_spring_strike), and it leans on ''Compliant TPU jointless
  latch-striker'', ''FDM small-scale bistable arch latch'', ''Click beetle latched
  resilin thoracic spring'' and ''Avian digital tendon-locking mechanism'' for printable
  latch geometry. Kept as a separate card because the fatigue partition is a distinct,
  useful claim: the latched species kept duration, acceleration and peak velocity
  while only the inter-strike interval grew, which argues for holding cloth or sponge
  with a passive catch instead of servo current. I saw only the abstract: no species
  names, no latch geometry, no stiffness or force values, hence the null parameters
  and the low confidence, and bio_scale_mm 1.0-3.0 mm is an ESTIMATE for a trap-jaw
  mandible. print_scale_mm 15-40 mm is a fingertip clamp that a jaw stroke can cock.'
provenance:
  query: ant mandible load carrying
  seed: m019
  source: openalex
  worker: m019
  batch: 3
---

# Fatigue-decoupled latched spring mandible

Organism: Trap-jaw ants (Formicidae): four latch-mediated-spring species against two directly actuated species, not named in the abstract.

Structure. A latch-mediated spring actuated joint: the adductor strains an elastic element slowly, a catch at the modified mandibular articulations holds the loaded spring, and the mandible is released from the catch rather than driven by the muscle directly.

Function. It decouples muscle activity from movement so the strike keeps its kinematics under repeated use, which matters for a worker that must bite, snap and carry many times per trip; the same trap-jaw system is also used to launch loads and to snap.

Mechanism. After repeated strikes, strike duration, acceleration and peak velocity did not decline in the latched species, while the interval between strikes grew, so fatigue showed up only in the spring-loading phase; one directly actuated species instead lost bite force over time. The holding element carries the load with elastic strain, so actuator power is spent on re-arming, not on holding. A printed media clamp can copy that partition: cock the pinch with the jaw's own travel, let a compliant catch hold the cloth at constant force with no current, and open it with a small release pull.

Scale: organism 1 to 3 mm; proposed brick 15 to 40 mm.

References:
- Muscle Fatigue in the Latch-Mediated Spring Actuated Mandibles of Trap-Jaw Ants (2022), doi:10.1093/icb/icac091

Notes. Overlap: direct repeat of the mechanism in 'Trap-jaw ant latched spring strike' (blk_trap_jaw_ant_latched_spring_strike), and it leans on 'Compliant TPU jointless latch-striker', 'FDM small-scale bistable arch latch', 'Click beetle latched resilin thoracic spring' and 'Avian digital tendon-locking mechanism' for printable latch geometry. Kept as a separate card because the fatigue partition is a distinct, useful claim: the latched species kept duration, acceleration and peak velocity while only the inter-strike interval grew, which argues for holding cloth or sponge with a passive catch instead of servo current. I saw only the abstract: no species names, no latch geometry, no stiffness or force values, hence the null parameters and the low confidence, and bio_scale_mm 1.0-3.0 mm is an ESTIMATE for a trap-jaw mandible. print_scale_mm 15-40 mm is a fingertip clamp that a jaw stroke can cock.
