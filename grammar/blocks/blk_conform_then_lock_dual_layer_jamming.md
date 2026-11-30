---
id: blk_conform_then_lock_dual_layer_jamming
name: Conform-then-lock dual-layer jamming palm
organism: None stated by the sources; an engineered two-chamber particle and layer
  bed
structure: 'Lee et al. build a palm as two stacked layers: a particle layer whose
  vacuum sets stiffness and an air layer whose pressure shapes the palm surface. Chen
  et al. split the same two jobs in a finger, with a fibre-reinforced soft pneumatic
  chamber for bending and a layer-jamming sleeve that both shape-locks and generates
  active vacuum adhesion.'
function: 'No animal is claimed, so the value is functional: a contact surface that
  first moulds itself onto a flat, concave or convex object and then becomes rigid
  enough to push, pull and lift through the shape it just took, which is what wiping
  and scraping a curved surface needs.'
mechanism: 'Conforming and stiffening need opposite pressure signs, so they are put
  in separate chambers and sequenced: shape first with the air layer, then lock with
  the jamming layer. Evacuating the particle layer moved palm stiffness across 0.20
  to 2.53 N/mm, raised contact area 180 per cent over a single-layer palm and let
  it hold 13.9 N as a universal gripper, with grasp force 2.0 to 3.1 times the flat-skin
  case. Because the palm''s internal pressure rises by itself as it wraps an object,
  jamming can be triggered from that pressure alone with no tactile or visual feedback,
  which is a passive auto-lock. The finger version lifts roughly 470 g off flat, 683
  g off concave and 268 g off convex surfaces using pneumatic inputs only, and still
  grips curved surfaces down to a 30 to 40 mm radius of curvature.'
bio_scale_mm:
- 30.0
- 40.0
print_scale_mm:
- 80.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: number of jamming layers over the contact surface
  min: 2
  max: 2
  unit: count
  note: dual-layer (stiffness layer plus shaping layer) gave 180% more contact area
    than a single layer, Lee 2021
- name: particle size in the jamming layer
  min: null
  max: null
  unit: mm
  note: not stated in the abstract
- name: vacuum pressure range for stiffness tuning
  min: null
  max: null
  unit: kPa
  note: the source reports the stiffness range over varying vacuum but not the pressures
    themselves in the abstract
- name: tunable contact-surface bending stiffness
  min: 0.2
  max: 2.53
  unit: N/mm
  note: the measured stiffness window, Lee 2021
- name: palm holding force as a universal gripper
  min: 13.9
  max: 13.9
  unit: N
  note: small-object holding force at full jamming, Lee 2021
- name: minimum grippable object radius of curvature
  min: 30
  max: 40
  unit: mm
  note: Chen 2020; the conforming target for a printed pad on a curved surface
- name: layer thickness of the jamming bed
  min: null
  max: null
  unit: mm
  note: not stated in the abstract
- name: load carried by adhesion, flat / concave / convex
  min: 268
  max: 683
  unit: g
  note: about 470 g flat, 683 g concave, 268 g convex with pneumatic inputs only,
    Chen 2020
references:
- doi: 10.1109/tmech.2021.3077941
  arxiv: null
  title: Soft Robotic Palm With Tunable Stiffness Using Dual-Layered Particle Jamming
    Mechanism
  year: 2021
  resolved: true
- doi: 10.1088/1361-665x/aba848
  arxiv: null
  title: Variable stiffness soft pneumatic grippers augmented with active vacuum adhesion
  year: 2020
  resolved: true
tags:
- conform
- stiffen
- grasp
- lock
- adhere
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: ''Soft-particle bed wraps then jams'' already owns conform-then-jam
  for granular media, ''Vacuum-jammed interlocked printed fabric palm'' the interlocked-element
  version, ''Particle-fibre jamming self-lock'' and ''Helical electrostatic layer-jamming
  sleeve'' the self-locking and vacuum-free variants, ''Lockable differential pose
  hold'' the pose-holding end. New content is the SEPARATION of the shaping chamber
  from the stiffening chamber, the quantified stiffness window in N/mm for a palm-sized
  brick, and above all the auto-jamming trigger: internal pressure alone signals that
  the surface has conformed, so a printed brick can lock with no tactile sensor. That
  control trick is the transferable part; the vacuum plumbing is not what the seed
  asked for, so this card is a stiffness-switching reference rather than a vacuum-free
  candidate. bio_scale_mm [30, 40] mm is NOT an organism size - neither source reports
  one - it is Chen''s minimum object radius of curvature, the only linear dimension
  in either abstract, and it should be read as the conform target rather than a biological
  measurement. No print evidence at all: neither abstract states a manufacturing process,
  so both evidence lists are empty. Confidence 0.5 because the mechanism needs sealed
  bladders over a particle or layered bed, which is doable in printed TPU but pressure-cycling
  is the failure mode.'
provenance:
  query: tendon-driven layer jamming finger without vacuum
  seed: r033
  source: s2
  worker: r033
  batch: 2
---

# Conform-then-lock dual-layer jamming palm

Organism: None stated by the sources; an engineered two-chamber particle and layer bed.

Structure. Lee et al. build a palm as two stacked layers: a particle layer whose vacuum sets stiffness and an air layer whose pressure shapes the palm surface. Chen et al. split the same two jobs in a finger, with a fibre-reinforced soft pneumatic chamber for bending and a layer-jamming sleeve that both shape-locks and generates active vacuum adhesion.

Function. No animal is claimed, so the value is functional: a contact surface that first moulds itself onto a flat, concave or convex object and then becomes rigid enough to push, pull and lift through the shape it just took, which is what wiping and scraping a curved surface needs.

Mechanism. Conforming and stiffening need opposite pressure signs, so they are put in separate chambers and sequenced: shape first with the air layer, then lock with the jamming layer. Evacuating the particle layer moved palm stiffness across 0.20 to 2.53 N/mm, raised contact area 180 per cent over a single-layer palm and let it hold 13.9 N as a universal gripper, with grasp force 2.0 to 3.1 times the flat-skin case. Because the palm's internal pressure rises by itself as it wraps an object, jamming can be triggered from that pressure alone with no tactile or visual feedback, which is a passive auto-lock. The finger version lifts roughly 470 g off flat, 683 g off concave and 268 g off convex surfaces using pneumatic inputs only, and still grips curved surfaces down to a 30 to 40 mm radius of curvature.

Scale: organism 30 to 40 mm; proposed brick 80 to 140 mm.

References:
- Soft Robotic Palm With Tunable Stiffness Using Dual-Layered Particle Jamming Mechanism (2021), doi:10.1109/tmech.2021.3077941
- Variable stiffness soft pneumatic grippers augmented with active vacuum adhesion (2020), doi:10.1088/1361-665x/aba848

Notes. Overlap: 'Soft-particle bed wraps then jams' already owns conform-then-jam for granular media, 'Vacuum-jammed interlocked printed fabric palm' the interlocked-element version, 'Particle-fibre jamming self-lock' and 'Helical electrostatic layer-jamming sleeve' the self-locking and vacuum-free variants, 'Lockable differential pose hold' the pose-holding end. New content is the SEPARATION of the shaping chamber from the stiffening chamber, the quantified stiffness window in N/mm for a palm-sized brick, and above all the auto-jamming trigger: internal pressure alone signals that the surface has conformed, so a printed brick can lock with no tactile sensor. That control trick is the transferable part; the vacuum plumbing is not what the seed asked for, so this card is a stiffness-switching reference rather than a vacuum-free candidate. bio_scale_mm [30, 40] mm is NOT an organism size - neither source reports one - it is Chen's minimum object radius of curvature, the only linear dimension in either abstract, and it should be read as the conform target rather than a biological measurement. No print evidence at all: neither abstract states a manufacturing process, so both evidence lists are empty. Confidence 0.5 because the mechanism needs sealed bladders over a particle or layered bed, which is doable in printed TPU but pressure-cycling is the failure mode.
