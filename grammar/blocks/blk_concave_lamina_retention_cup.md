---
id: blk_concave_lamina_retention_cup
name: Concave lamina retention cup
organism: Drosera (Droseraceae) — leaf blade centre with its short inner tentacles
structure: The middle of the trap leaf is a deeply concave bowl carrying the shortest
  glands, ringed by longer tentacles that tip inward over it, so the capture surface
  is a cup and not a flat plate.
function: It receives the prey delivered by the snap and peripheral tentacles and
  holds it pooled in secreted fluid, after which the trap curls further closed around
  the meal. It keeps a small item inside the trap once the sticky contacts are no
  longer the only thing retaining it.
mechanism: 'Geometry does the retaining: the inward-facing curved wall presents the
  item to glands all along its surface, and the overhanging rim posts block the escape
  path, so containment survives the loss of individual sticky contacts. On a wall
  print, that means a deep bowl under a bristle field plus an overhanging lip gives
  retention from form, independent of friction or adhesion.'
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cup_opening_diameter_mm
  min: 20
  max: 50
  unit: mm
  note: a cup larger than the biological leaf so it can pool a debris load
- name: depth_to_diameter_ratio
  min: 0.15
  max: 0.6
  unit: '-'
  note: proposed template span; the sources give no ratio
- name: inner_nub_height_mm
  min: 1
  max: 4
  unit: mm
  note: short inner glands inside the cup
- name: rim_post_height_mm
  min: 6
  max: 20
  unit: mm
  note: marginal tentacles overhanging the mouth
- name: wall_thickness_mm
  min: 1.2
  max: 3
  unit: mm
  note: several printable walls for compliance
- name: wall_curvature_radius_mm
  min: 15
  max: 80
  unit: mm
  note: matches the convex bodies the pad has to conform to
references:
- doi: 10.55360/cpn421.sh574
  arxiv: null
  title: 'Catapults into a deadly trap: The unique prey capture mechanism of Drosera
    glanduligera'
  year: 2013
  resolved: true
- doi: 10.3390/plants12091820
  arxiv: null
  title: 'Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis:
    On the Trail of Darwin’s 150-Years-Old Mystery'
  year: 2023
  resolved: true
- doi: 10.1111/nph.14352
  arxiv: null
  title: The role of electrical and jasmonate signalling in the recognition of captured
    prey in the carnivorous sundew plant Drosera capensis.
  year: 2017
  resolved: true
tags:
- conform
- capture
- grasp
- clean
- wipe
confidence: 0.6
status: verified
restricted: false
notes: Overlaps the pad_plain conforming pads, blk_cup_moulding_breast_pressure_pad
  and blk_octopus_sucker_doming_adhesion_pad, and pairs with the snap-tentacle card
  as the receiving geometry. The extra claim that the trap curls further into a closed
  cup after feeding sits only in the title of the 10.1098/rspb.2013.0228 hit, whose
  abstract field was empty in the tool result, so that paper is NOT referenced here
  and the claim stays flagged as unverified; such curling would be a post-buckled
  or origami wall (see wrist_waterbomb). A one-piece deep TPU cup is the most directly
  printable item in this seed, hence the highest confidence. No source printed it,
  so both evidence lists are empty.
provenance:
  query: sundew tentacle prey capture bending
  seed: b020
  source: s2
  worker: b020
  batch: 3
---

# Concave lamina retention cup

Organism: Drosera (Droseraceae) — leaf blade centre with its short inner tentacles.

Structure. The middle of the trap leaf is a deeply concave bowl carrying the shortest glands, ringed by longer tentacles that tip inward over it, so the capture surface is a cup and not a flat plate.

Function. It receives the prey delivered by the snap and peripheral tentacles and holds it pooled in secreted fluid, after which the trap curls further closed around the meal. It keeps a small item inside the trap once the sticky contacts are no longer the only thing retaining it.

Mechanism. Geometry does the retaining: the inward-facing curved wall presents the item to glands all along its surface, and the overhanging rim posts block the escape path, so containment survives the loss of individual sticky contacts. On a wall print, that means a deep bowl under a bristle field plus an overhanging lip gives retention from form, independent of friction or adhesion.

Scale: organism 2 to 12 mm; proposed brick 25 to 60 mm.

References:
- Catapults into a deadly trap: The unique prey capture mechanism of Drosera glanduligera (2013), doi:10.55360/cpn421.sh574
- Water Cannot Activate Traps of the Carnivorous Sundew Plant Drosera capensis: On the Trail of Darwin’s 150-Years-Old Mystery (2023), doi:10.3390/plants12091820
- The role of electrical and jasmonate signalling in the recognition of captured prey in the carnivorous sundew plant Drosera capensis. (2017), doi:10.1111/nph.14352

Notes. Overlaps the pad_plain conforming pads, blk_cup_moulding_breast_pressure_pad and blk_octopus_sucker_doming_adhesion_pad, and pairs with the snap-tentacle card as the receiving geometry. The extra claim that the trap curls further into a closed cup after feeding sits only in the title of the 10.1098/rspb.2013.0228 hit, whose abstract field was empty in the tool result, so that paper is NOT referenced here and the claim stays flagged as unverified; such curling would be a post-buckled or origami wall (see wrist_waterbomb). A one-piece deep TPU cup is the most directly printable item in this seed, hence the highest confidence. No source printed it, so both evidence lists are empty.
