---
id: blk_tube_foot_attach_pull_switch_stepping
name: Tube-foot attach-pull-switch stepping gait
organism: Asteroidea (starfish) locomotion gait; biomimetic stick-slip actuator
structure: Two opposed podium-like feet on a symmetric flexure-hinge carriage, each
  loaded in the normal direction by its own piezoelectric stack, so at least one foot
  is always in effective contact with the slider being moved.
function: It walks a load in discrete steps in either direction without the backward
  slip that conventional stick-slip drives suffer, and it holds position under load
  while the other foot lifts and resets.
mechanism: 'The attach-pull-switch sequence: the driving foot presses onto the slider
  to make contact, drags it tangentially, the opposite foot then takes over load support
  and locks, and only after that does the driver disengage and reset out of contact.
  Because a foot only slides while it is unloaded, direction selectivity comes from
  the timing of normal preload rather than from an anisotropic surface texture. The
  prototype reached 4.31 mm/s and held about 1.7 mm/s at 150 V and 100 Hz under a
  10 N carrying load.'
bio_scale_mm:
- 0.9
- 15.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: feet in simultaneous contact
  min: 1
  max: 2
  unit: count
  note: the invariant that suppresses return-stage backward motion
- name: stepping frequency
  min: 100
  max: 100
  unit: Hz
  note: condition at which stable bidirectional motion was held under load
- name: drive voltage
  min: 150
  max: 150
  unit: V
  note: per stack; the normal-load knob of the sequence
- name: carrying load
  min: 10
  max: 10
  unit: N
  note: load sustained during stepping
- name: step speed
  min: 1.7
  max: 4.31
  unit: mm/s
  note: under 10 N load to unloaded maximum
- name: sequence phases
  min: 3
  max: 3
  unit: count
  note: attach, pull, switch, per side
- name: flexure hinge thickness
  min: null
  max: null
  unit: mm
  note: tuned by a direct FEM parameter scan in the source; no value in the abstract
    - sweep it in print
- name: actuator stacks
  min: 4
  max: 4
  unit: count
  note: four stacks on a symmetric hinge, two per foot
references:
- doi: 10.1088/1361-665x/aea94a
  arxiv: null
  title: Design and experimental investigation of a bidirectional stick-slip piezoelectric
    actuator inspired by the gait of starfish tube feet
  year: 2026
  resolved: true
- doi: 10.1242/jeb.01683
  arxiv: null
  title: Adhesion of echinoderm tube feet to rough surfaces
  year: 2005
  resolved: true
- doi: 10.1242/jcs.s3-100.52.539
  arxiv: null
  title: The Histology and Activities of the Tube-feet of Echinocyamus pusillus
  year: 1959
  resolved: true
tags:
- adhere
- lock
- wipe
confidence: 0.4
status: verified
restricted: false
notes: 'This is a control-sequence brick rather than a shape: a printed TPU foot pair
  with two independent normal preloads (tendon or pneumatic instead of piezo) could
  reproduce the attach-pull-switch timing for a directional wiping or scraping stroke
  that never drags backward. Overlap: pad_scales / blk_snake_scale achieves direction-selective
  friction geometrically through scale texture, whereas this achieves it temporally
  through preload phasing, and the two are complementary; lock is the shared function
  with ratchet. Confidence is capped at 0.4 because the reported device is piezoelectric,
  which a 5-150 mm FDM print cannot provide. The prototype is fabricated but no process
  is stated and it is not identified as additive, so I left both evidence lists empty
  rather than listing it as a print. Sizes are biological podium ranges; the source
  gives only speeds and loads.'
provenance:
  query: starfish tube feet attachment
  seed: s061
  source: openalex
  worker: s061
  batch: 1
---

# Tube-foot attach-pull-switch stepping gait

Organism: Asteroidea (starfish) locomotion gait; biomimetic stick-slip actuator.

Structure. Two opposed podium-like feet on a symmetric flexure-hinge carriage, each loaded in the normal direction by its own piezoelectric stack, so at least one foot is always in effective contact with the slider being moved.

Function. It walks a load in discrete steps in either direction without the backward slip that conventional stick-slip drives suffer, and it holds position under load while the other foot lifts and resets.

Mechanism. The attach-pull-switch sequence: the driving foot presses onto the slider to make contact, drags it tangentially, the opposite foot then takes over load support and locks, and only after that does the driver disengage and reset out of contact. Because a foot only slides while it is unloaded, direction selectivity comes from the timing of normal preload rather than from an anisotropic surface texture. The prototype reached 4.31 mm/s and held about 1.7 mm/s at 150 V and 100 Hz under a 10 N carrying load.

Scale: organism 0.9 to 15 mm; proposed brick 40 to 90 mm.

References:
- Design and experimental investigation of a bidirectional stick-slip piezoelectric actuator inspired by the gait of starfish tube feet (2026), doi:10.1088/1361-665x/aea94a
- Adhesion of echinoderm tube feet to rough surfaces (2005), doi:10.1242/jeb.01683
- The Histology and Activities of the Tube-feet of Echinocyamus pusillus (1959), doi:10.1242/jcs.s3-100.52.539

Notes. This is a control-sequence brick rather than a shape: a printed TPU foot pair with two independent normal preloads (tendon or pneumatic instead of piezo) could reproduce the attach-pull-switch timing for a directional wiping or scraping stroke that never drags backward. Overlap: pad_scales / blk_snake_scale achieves direction-selective friction geometrically through scale texture, whereas this achieves it temporally through preload phasing, and the two are complementary; lock is the shared function with ratchet. Confidence is capped at 0.4 because the reported device is piezoelectric, which a 5-150 mm FDM print cannot provide. The prototype is fabricated but no process is stated and it is not identified as additive, so I left both evidence lists empty rather than listing it as a print. Sizes are biological podium ranges; the source gives only speeds and loads.
