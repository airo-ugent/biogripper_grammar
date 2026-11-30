---
id: blk_branching_food_groove_debris_channels
name: Branching food-groove debris channels
organism: Scaphechinus mirabilis (burrowing sand dollar)
structure: 'The ventral food-groove field: root-like branching grooves that start
  at the test margin and converge into five main grooves running to a circular mouth
  2.92 (+/-0.28) mm across, which is covered by a peristomal membrane of outer cuticle
  over dense collagenous connective tissue.'
function: It moves settled particles and food across the body surface inward to the
  mouth in a deposit feeder that lives burrowed 1-4 cm under sand. The grooved disc
  is the sweeping and conveying surface; the lantern only processes what reaches the
  aperture.
mechanism: Material resting on the disc is stepped inward groove by groove toward
  the aperture, so the working surface is a radial channel map rather than a brush,
  and the compliant membrane keeps the outlet sealed until the lantern takes load.
  Printed as a fingertip pad whose face carries converging channels that sweep debris
  off a curved or concave surface into a central outlet that can double as a particle
  sump or a cloth pin. It has no actuation of its own; the host finger's stroke does
  the work and the channels only steer what is already moving.
bio_scale_mm:
- 2.92
- 40.77
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: grooved field diameter
  min: 40
  max: 90
  unit: mm
  note: adult test length 40.77 +/- 5.03 mm, range 33.38-63.06 (Kim 2026); printed
    pad at fingertip scale
- name: central outlet diameter
  min: 3
  max: 12
  unit: mm
  note: mouth 2.92 +/- 0.28 mm (Kim 2026)
- name: main channel count
  min: 5
  max: 5
  unit: channels
  note: five main food grooves converge on the mouth (Kim 2026)
- name: secondary branch count
  min: null
  max: null
  unit: branches
  note: multiple margin grooves branch root-like into the five mains; source gives
    no count
- name: channel width
  min: 1
  max: 6
  unit: mm
  note: design value; no groove width reported
- name: channel depth
  min: 0.8
  max: 4
  unit: mm
  note: design value; must exceed the particle it must clear while staying printable
    as an open groove
- name: convergence angle to outlet
  min: 20
  max: 90
  unit: deg
  note: design value for the radial-in sweep; grooves run margin-to-mouth (Kim 2026)
- name: outlet rim compliance
  min: null
  max: null
  unit: mm
  note: the cuticle-over-collagen peristomal membrane covers the mouth (Kim 2026);
    printed as a compliant rim, no dimension reported
references:
- doi: 10.3390/ani16172733
  arxiv: null
  title: 'Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus
    mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy
    and Three-Dimensional X-Ray Microscopy'
  year: 2026
  resolved: true
tags:
- wipe
- capture
- clean
- conform
confidence: 0.8
status: verified
restricted: false
notes: Overlaps the registry gap pad_bristle (textured wiping pad with no source card)
  more than any existing brick, but it is channels rather than bristles, so the curator
  may prefer it as a variant of pad_plain (merge) instead of a new brick; it sits
  closer to the debris-capture class than to scraping, and I filed it under this seed's
  class because the source presents it as the conveying surface feeding the lantern.
  print_scale_mm [40,90] = a pad disc at roughly the 40.77 mm ventral field it copies,
  up to twice that so a swept field converges on an outlet a cobot finger can carry.
  Highest confidence of the four because a grooved pad face is a plain FDM coupon;
  particle transport is not measured in any source here, only inferred from the geometry.
provenance:
  query: sea urchin Aristotle's lantern grasping
  seed: s070
  source: s2
  worker: s070
  batch: 1
---

# Branching food-groove debris channels

Organism: Scaphechinus mirabilis (burrowing sand dollar).

Structure. The ventral food-groove field: root-like branching grooves that start at the test margin and converge into five main grooves running to a circular mouth 2.92 (+/-0.28) mm across, which is covered by a peristomal membrane of outer cuticle over dense collagenous connective tissue.

Function. It moves settled particles and food across the body surface inward to the mouth in a deposit feeder that lives burrowed 1-4 cm under sand. The grooved disc is the sweeping and conveying surface; the lantern only processes what reaches the aperture.

Mechanism. Material resting on the disc is stepped inward groove by groove toward the aperture, so the working surface is a radial channel map rather than a brush, and the compliant membrane keeps the outlet sealed until the lantern takes load. Printed as a fingertip pad whose face carries converging channels that sweep debris off a curved or concave surface into a central outlet that can double as a particle sump or a cloth pin. It has no actuation of its own; the host finger's stroke does the work and the channels only steer what is already moving.

Scale: organism 2.92 to 40.77 mm; proposed brick 40 to 90 mm.

References:
- Micromorphology of the Aristotle’s Lantern in the Sand Dollar, Scaphechinus mirabilis (Echinoidea: Echinolampadacea): Insights from Scanning Electron Microscopy and Three-Dimensional X-Ray Microscopy (2026), doi:10.3390/ani16172733

Notes. Overlaps the registry gap pad_bristle (textured wiping pad with no source card) more than any existing brick, but it is channels rather than bristles, so the curator may prefer it as a variant of pad_plain (merge) instead of a new brick; it sits closer to the debris-capture class than to scraping, and I filed it under this seed's class because the source presents it as the conveying surface feeding the lantern. print_scale_mm [40,90] = a pad disc at roughly the 40.77 mm ventral field it copies, up to twice that so a swept field converges on an outlet a cobot finger can carry. Highest confidence of the four because a grooved pad face is a plain FDM coupon; particle transport is not measured in any source here, only inferred from the geometry.
