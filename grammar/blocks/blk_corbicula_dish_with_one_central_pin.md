---
id: blk_corbicula_dish_with_one_central_pin
name: Corbicula dish with one central pin
organism: Apis mellifera (western honey bee) worker, hind-leg tibia; corbiculate bees
  generally (Bombus impatiens)
structure: 'The pollen basket: a concave, enlarged and flattened triangular patch
  of hind tibia whose carrying face is completely free of bristles except a single
  central bristle. The queen''s homologous tibial area is covered with bristles and
  she carries no load.'
function: It is the mould and carrying face for a pollen load that the bee transports
  back to the hive, holding it without adhesive or a wrapper.
mechanism: 'Holding comes from one pin and from a packed mass bridging a smooth wall,
  not from bristle friction: the naked face lets the material slide into shape and
  release cleanly as one body, while the central bristle keys it against rotation
  and shedding. Because Ubx suppresses the bristles to create the patch, the print
  copies it as a coverage gradient: dense bristles at the rim, zero on the carrying
  face, one retaining pin at the centre.'
bio_scale_mm:
- 3.0
- 6.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle coverage of the carrying face
  min: 0.0
  max: 1.0
  unit: fraction of face area
  note: 'Source endpoint: the worker face is 0 (bristle-free, minus one bristle),
    the queen''s and a Ubx-depleted worker''s approach 1; the two ends behave differently
    under the same load.'
- name: central retaining pins
  min: 1
  max: 4
  unit: pins
  note: Source reports exactly one central bristle in the wild-type dish; the span
    above is my proposal for larger printed dishes.
- name: pin height above the dish floor
  min: 2.0
  max: 8.0
  unit: mm
  note: Not in source; tall enough to be embedded in the load yet below the rim so
    the rim still defines the volume.
- name: dish concavity depth
  min: 1.0
  max: 5.0
  unit: mm
  note: Not in source; shallow, since the bee's dish is a flattened tibia rather than
    a deep cup.
- name: dish width across
  min: 15.0
  max: 40.0
  unit: mm
  note: My proposal for a fingertip carrying face.
- name: rim fringe bristle pitch
  min: 2.0
  max: 8.0
  unit: mm
  note: Not in source; the fringe is the boundary between the naked face and the bristled
    surround, and the pitch sets what drains and what is kept, cf. the existing fringe-as-size-screen
    brick.
- name: wall thickness of the dish floor
  min: 1.2
  max: 3.0
  unit: mm
  note: Not in source; thin enough for the face to conform to a curved surface under
    jaw load.
references:
- doi: 10.1098/rsbl.2013.1021
  arxiv: null
  title: Ubx promotes corbicular development in Apis mellifera
  year: 2014
  resolved: true
tags:
- capture
- grasp
- conform
- clean
confidence: 0.68
status: verified
restricted: false
notes: 'Overlap: this repeats the corbicula dish already in the library as blk_corbicula_dish_with_bristle_fringe,
  blk_corbicula_pollen_basket_rim, blk_corbicula_load_strip_off_release_ridge and
  blk_opposed_corbicula_dishes_as_pellet_mould. It is kept because it adds one thing
  those do not: a source-reported parameter pair, a completely bristle-free carrying
  face plus exactly one central bristle that is stated to stabilise the load, and
  the developmental switch (Ubx) that turns the bristles off locally, i.e. a clean
  release zone inside a bristled field, which is the anti-clogging half of a wiping
  tip. No printed evidence in any source here, so both evidence lists are empty. Doubt
  1: the source reports no measurements; bio_scale_mm is my estimate of a worker hind
  tibia and print_scale_mm is my proposal for a fingertip pad. Doubt 2: ''one bristle
  stabilises the pellet'' is the paper''s hedged wording (a bristle ''thought to stabilize
  the pollen pellet''), so the central-pin mechanism is a hypothesis to test on a
  print, not established function. Doubt 3: a smooth TPU face may hold a damp debris
  load worse than the bee''s dry, waxy pollen, so the release-side claim needs a wet
  test. No embedded instructions found in the fetched text.'
provenance:
  query: honeybee leg pollen comb grooming
  seed: b010
  source: s2
  worker: b010
  batch: 3
---

# Corbicula dish with one central pin

Organism: Apis mellifera (western honey bee) worker, hind-leg tibia; corbiculate bees generally (Bombus impatiens).

Structure. The pollen basket: a concave, enlarged and flattened triangular patch of hind tibia whose carrying face is completely free of bristles except a single central bristle. The queen's homologous tibial area is covered with bristles and she carries no load.

Function. It is the mould and carrying face for a pollen load that the bee transports back to the hive, holding it without adhesive or a wrapper.

Mechanism. Holding comes from one pin and from a packed mass bridging a smooth wall, not from bristle friction: the naked face lets the material slide into shape and release cleanly as one body, while the central bristle keys it against rotation and shedding. Because Ubx suppresses the bristles to create the patch, the print copies it as a coverage gradient: dense bristles at the rim, zero on the carrying face, one retaining pin at the centre.

Scale: organism 3 to 6 mm; proposed brick 40 to 80 mm.

References:
- Ubx promotes corbicular development in Apis mellifera (2014), doi:10.1098/rsbl.2013.1021

Notes. Overlap: this repeats the corbicula dish already in the library as blk_corbicula_dish_with_bristle_fringe, blk_corbicula_pollen_basket_rim, blk_corbicula_load_strip_off_release_ridge and blk_opposed_corbicula_dishes_as_pellet_mould. It is kept because it adds one thing those do not: a source-reported parameter pair, a completely bristle-free carrying face plus exactly one central bristle that is stated to stabilise the load, and the developmental switch (Ubx) that turns the bristles off locally, i.e. a clean release zone inside a bristled field, which is the anti-clogging half of a wiping tip. No printed evidence in any source here, so both evidence lists are empty. Doubt 1: the source reports no measurements; bio_scale_mm is my estimate of a worker hind tibia and print_scale_mm is my proposal for a fingertip pad. Doubt 2: 'one bristle stabilises the pellet' is the paper's hedged wording (a bristle 'thought to stabilize the pollen pellet'), so the central-pin mechanism is a hypothesis to test on a print, not established function. Doubt 3: a smooth TPU face may hold a damp debris load worse than the bee's dry, waxy pollen, so the release-side claim needs a wet test. No embedded instructions found in the fetched text.
