---
id: blk_buckling_planta_adaptive_finger
name: Buckling planta adaptive finger
organism: Caterpillar proleg (Lepidoptera larvae), engineered version by Jung, Koh
  and Cho
structure: In the insect the planta is the large-deforming soft footpad of the proleg;
  in the gripper it is replaced by flexure joints, and the gripping elements are spines
  arranged along those joints.
function: It lets one finger adapt to rough and rugged surfaces such as cement block
  and brick, and it widens the range of object sizes a fixed-stroke gripper can hold
  at useful force.
mechanism: The joints are laid out so that end force and end moment act on a flexure
  in opposite directions, which drives the flexure into buckling under load. Buckling
  flattens the force-displacement response, creating a long region where gripping
  force stays nearly constant and therefore a larger constant-force gripping range.
  At the same time buckling decouples the spines from each other, so every spine conforms
  independently to the local surface.
bio_scale_mm:
- 0.24
- 3.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flexure joint length
  min: 4
  max: 15
  unit: mm
  note: proposed; no dimensions readable from the abstract
- name: flexure throat thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; sets the buckling load
- name: spine height
  min: 3
  max: 10
  unit: mm
  note: proposed; must exceed surface asperity height of cement block or brick
- name: spine pitch
  min: 3
  max: 8
  unit: mm
  note: proposed
- name: spines per finger row
  min: 3
  max: 12
  unit: count
  note: proposed
- name: buckling end force
  min: null
  max: null
  unit: N
  note: the abstract gives the effect qualitatively only
- name: constant-force travel
  min: null
  max: null
  unit: mm
  note: the quantity to measure on a print; source claims a widened gripping range
    without a value
- name: object size range
  min: 20
  max: 100
  unit: mm
  note: demonstration targets (cement block, brick) suggest the working envelope;
    brick sizes are my estimate
references:
- doi: 10.7736/kspe.2012.29.1.025
  arxiv: null
  title: Adaptive Gripper Mimicking Large Deforming Proleg of Hydraulic Skeleton Caterpillar
  year: 2012
  resolved: true
- doi: 10.1098/rsif.2024.0703
  arxiv: null
  title: Competition between elasticity and adhesion in caterpillar locomotion
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wrap
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Strongest direct gripper hit for this seed and the best printed-geometry candidate:
  buckling is a designed feature here, not a failure. Overlaps the existing flexure
  brick (compliant hinge, biology ''none'') by adding intentional buckling for a constant-force
  range, and overlaps pad_scales and pad_bristle in using independent spines/setae
  for surface adaptation; it belongs to segment/tip rather than lock. The RSIF paper
  is listed only as the biological basis of the deforming planta and the proleg size
  range. No print evidence: the source says a prototype was built but never states
  printing or a filament, so both evidence lists are empty. The same group''s ICRA
  2011 paper, Meso-scale compliant gripper inspired by caterpillar''s proleg (doi
  10.1109/icra.2011.5980319), appears in the hits with an empty abstract, so it is
  deliberately not cited and should be re-scouted for dimensions and the fabrication
  process.'
provenance:
  query: caterpillar proleg grasping
  seed: s015
  source: s2
  worker: s015
  batch: 1
---

# Buckling planta adaptive finger

Organism: Caterpillar proleg (Lepidoptera larvae), engineered version by Jung, Koh and Cho.

Structure. In the insect the planta is the large-deforming soft footpad of the proleg; in the gripper it is replaced by flexure joints, and the gripping elements are spines arranged along those joints.

Function. It lets one finger adapt to rough and rugged surfaces such as cement block and brick, and it widens the range of object sizes a fixed-stroke gripper can hold at useful force.

Mechanism. The joints are laid out so that end force and end moment act on a flexure in opposite directions, which drives the flexure into buckling under load. Buckling flattens the force-displacement response, creating a long region where gripping force stays nearly constant and therefore a larger constant-force gripping range. At the same time buckling decouples the spines from each other, so every spine conforms independently to the local surface.

Scale: organism 0.24 to 3 mm; proposed brick 30 to 70 mm.

References:
- Adaptive Gripper Mimicking Large Deforming Proleg of Hydraulic Skeleton Caterpillar (2012), doi:10.7736/kspe.2012.29.1.025
- Competition between elasticity and adhesion in caterpillar locomotion (2025), doi:10.1098/rsif.2024.0703

Notes. Strongest direct gripper hit for this seed and the best printed-geometry candidate: buckling is a designed feature here, not a failure. Overlaps the existing flexure brick (compliant hinge, biology 'none') by adding intentional buckling for a constant-force range, and overlaps pad_scales and pad_bristle in using independent spines/setae for surface adaptation; it belongs to segment/tip rather than lock. The RSIF paper is listed only as the biological basis of the deforming planta and the proleg size range. No print evidence: the source says a prototype was built but never states printing or a filament, so both evidence lists are empty. The same group's ICRA 2011 paper, Meso-scale compliant gripper inspired by caterpillar's proleg (doi 10.1109/icra.2011.5980319), appears in the hits with an empty abstract, so it is deliberately not cited and should be re-scouted for dimensions and the fabrication process.
