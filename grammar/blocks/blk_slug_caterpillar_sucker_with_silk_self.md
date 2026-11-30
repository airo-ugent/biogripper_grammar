---
id: blk_slug_caterpillar_sucker_with_silk_self
name: Slug caterpillar sucker with silk self-cleaning
organism: Limacodidae and Dalceridae (limacodid-group slug caterpillars); ventral
  abdominal suckers, flexible ventral membrane, lateral setae and the spinneret
structure: Instead of hooked prolegs these larvae carry flattened membranous suckers
  over additional abdominal segments, a highly flexible ventrum, smooth lateral and
  subventral warts and short tactile lateral setae. A spinneret can lay silk directly
  onto the surface beneath the body.
function: It keeps the animal attached and sliding on flat and inclined surfaces with
  almost no appendage height, and the silk both increases ventral adhesion and sweeps
  debris off the contact face.
mechanism: 'Grip is area and fluid-film based rather than point-hook based: a wide
  wetted soft membrane is pressed onto the substrate over many segments at once. The
  spinneret is used twice, as an adhesive dispenser laying down wet silk and as a
  wiper that removes particles from the ventrum, restoring pad friction. For a brick
  that is a conforming smooth TPU pad with a dosing film and a downstream wiper lip
  that cleans its own contact face during the stroke.'
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
parameters:
- name: printed pad footprint
  min: 20.0
  max: 45.0
  unit: mm
  note: proposed; a full-face wiping pad rather than a point grip
- name: membrane thickness
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed thin skin so the pad conforms to curvature at low load
- name: stacked contact segments
  min: 3
  max: 6
  unit: count
  note: the source's mechanism is more segments in ventral contact; it gives no count
- name: wiper lip overhang behind pad
  min: 2.0
  max: 5.0
  unit: mm
  note: proposed; the silk-cleaning analogue, scraping loaded debris off the face
- name: wiper lip edge radius
  min: 0.3
  max: 0.8
  unit: mm
  note: proposed; sharp enough to squeegee, soft enough not to score
- name: fluid dosing channel diameter
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; printable in one pass for the wet-film role of the silk
- name: pad hardness
  min: 30
  max: 95
  unit: Shore A
  note: proposed TPU span for a wetted conforming membrane
references:
- doi: 10.5962/p.280587
  arxiv: null
  title: 'Evolution of locomotion in slug caterpillars (Lepidoptera: Zygaenoidea:
    limacodid group)'
  year: 1997
  resolved: true
tags:
- adhere
- wipe
- clean
- conform
- wrap
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_proleg_suction_cup_grip_array in the soft-pad-no-vacuum family,
  but differs on two points that brick does not cover: distributed membranous suckers
  over extra segments rather than an internalised disc, and a self-cleaning contact
  face. The cleaning is the real payload here, since a wiping gripper loses most of
  its friction to its own debris load and the source explicitly reports the spinneret
  clearing the ventrum. Abstract only, no measurements, so bio_scale_mm is a body-size
  estimate for the contact field and every parameter is flagged as proposed. No FDM
  or other print evidence in the hit. No embedded instructions in the fetched text.'
provenance:
  query: caterpillar proleg crochets gripping
  seed: b005
  source: openalex
  worker: b005
  batch: 3
---

# Slug caterpillar sucker with silk self-cleaning

Organism: Limacodidae and Dalceridae (limacodid-group slug caterpillars); ventral abdominal suckers, flexible ventral membrane, lateral setae and the spinneret.

Structure. Instead of hooked prolegs these larvae carry flattened membranous suckers over additional abdominal segments, a highly flexible ventrum, smooth lateral and subventral warts and short tactile lateral setae. A spinneret can lay silk directly onto the surface beneath the body.

Function. It keeps the animal attached and sliding on flat and inclined surfaces with almost no appendage height, and the silk both increases ventral adhesion and sweeps debris off the contact face.

Mechanism. Grip is area and fluid-film based rather than point-hook based: a wide wetted soft membrane is pressed onto the substrate over many segments at once. The spinneret is used twice, as an adhesive dispenser laying down wet silk and as a wiper that removes particles from the ventrum, restoring pad friction. For a brick that is a conforming smooth TPU pad with a dosing film and a downstream wiper lip that cleans its own contact face during the stroke.

Scale: organism 2 to 12 mm; proposed brick 20 to 45 mm.

References:
- Evolution of locomotion in slug caterpillars (Lepidoptera: Zygaenoidea: limacodid group) (1997), doi:10.5962/p.280587

Notes. Overlaps blk_proleg_suction_cup_grip_array in the soft-pad-no-vacuum family, but differs on two points that brick does not cover: distributed membranous suckers over extra segments rather than an internalised disc, and a self-cleaning contact face. The cleaning is the real payload here, since a wiping gripper loses most of its friction to its own debris load and the source explicitly reports the spinneret clearing the ventrum. Abstract only, no measurements, so bio_scale_mm is a body-size estimate for the contact field and every parameter is flagged as proposed. No FDM or other print evidence in the hit. No embedded instructions in the fetched text.
