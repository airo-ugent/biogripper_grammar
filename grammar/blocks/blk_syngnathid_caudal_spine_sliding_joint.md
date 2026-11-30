---
id: blk_syngnathid_caudal_spine_sliding_joint
name: Syngnathid caudal-spine sliding joint
organism: Syngnathidae (seahorses, pipehorses, pipefishes)
structure: A tail segment is a vertebra inside a ring of four dermal plates that overlap
  each other within the segment through extended scarf joints. Between two consecutive
  segments every plate passes a pointed caudal spine into the matching anterior furrow
  of the next plate, giving four ridge-in-groove sliding joints per interface.
function: It lets an armoured teleost tail bend ventrally through more than 800 degrees
  to grasp and hold onto substrates such as sea grasses, while the interlocked plate
  ring resists the crushing that a square section is good against.
mechanism: 'Bend is a glide: travel per joint scales with spine length inside its
  furrow, and the within-segment scarf overlap must be slid clear before neighbouring
  plates can close, so reducing overlap buys arc and lengthening the spine buys travel.
  Prehensile species carry a significantly longer caudal spine on the ventral plates
  than on the dorsal ones, which makes the joint far more mobile inward (ventrally)
  than outward, and the passive bending they measured follows the same asymmetry.'
bio_scale_mm:
- 22.0
- 382.0
print_scale_mm:
- 4.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: plates_per_segment
  min: 4
  max: 4
  unit: null
  note: four dermal plates around each vertebra in all syngnathids
- name: sliding_joints_per_interface
  min: 4
  max: 4
  unit: null
  note: four spine-in-furrow joints between two consecutive segments
- name: spine_length_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: design range; sources report only relative length (ventral longer than dorsal;
    proportionally longer in seahorses where plates are reduced to tetrahedral forms)
- name: ventral_dorsal_spine_ratio
  min: 1.0
  max: 2.0
  unit: null
  note: 1 = symmetric as in non-prehensile tails; above 1 gives the inward-only curl;
    no value reported
- name: scarf_overlap_fraction
  min: 0.15
  max: 0.9
  unit: fraction of plate edge
  note: pipefish keep extended overlap and a stiff tail, seahorses reduce the overlapping
    area and gain flexion; trend only
- name: furrow_clearance_mm
  min: 0.3
  max: 0.8
  unit: mm
  note: design value for an FDM slide fit, not from the sources
- name: passive_bend_deg
  min: 90
  max: 800
  unit: deg
  note: source states more than 800 deg of ventral bending in seahorses and type-I
    pipehorses
references:
- doi: 10.1016/j.zool.2016.11.002
  arxiv: null
  title: 'Prehensile and non-prehensile tails among syngnathid fishes: what''s the
    difference?'
  year: 2016
  resolved: true
- doi: 10.1111/joa.12181
  arxiv: null
  title: 'Grasping convergent evolution in syngnathids: a unique tale of tails'
  year: 2014
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'bio_scale_mm 22-382 mm is whole-animal total length from Table 1 of Neutens
  2016, the only size the source reports; no tail or segment length in mm is given,
  and the spine asymmetry is reported as significant, not measured. confidence 0.70:
  the geometry is printable but a spine-in-furrow slide needs hold-tolerance control
  at 2-6 mm features. EVIDENCE GAP: nothing printed here - the methods in these two
  sources are muCT, histology, phase-contrast synchrotron and surface morphometrics;
  the mechanical argument for a coupon is two overlapping TPU 95A rings with a 2 mm
  spine in a 2.4 mm groove, support-free if the groove opens sideways. Porter et al.
  2015 is cited inside Neutens 2016 for square-section compression resistance, but
  I did not read it in this session, so it is not a reference and no print evidence
  is claimed. Neutens 2016 also rejects its hypothesis that prehensile species show
  more constrained shape variation, i.e. no single geometry is required for the function.'
provenance:
  query: prehensile tail biomechanics grasping
  seed: s001
  source: openalex
  worker: s001
  batch: 1
---

# Syngnathid caudal-spine sliding joint

Organism: Syngnathidae (seahorses, pipehorses, pipefishes).

Structure. A tail segment is a vertebra inside a ring of four dermal plates that overlap each other within the segment through extended scarf joints. Between two consecutive segments every plate passes a pointed caudal spine into the matching anterior furrow of the next plate, giving four ridge-in-groove sliding joints per interface.

Function. It lets an armoured teleost tail bend ventrally through more than 800 degrees to grasp and hold onto substrates such as sea grasses, while the interlocked plate ring resists the crushing that a square section is good against.

Mechanism. Bend is a glide: travel per joint scales with spine length inside its furrow, and the within-segment scarf overlap must be slid clear before neighbouring plates can close, so reducing overlap buys arc and lengthening the spine buys travel. Prehensile species carry a significantly longer caudal spine on the ventral plates than on the dorsal ones, which makes the joint far more mobile inward (ventrally) than outward, and the passive bending they measured follows the same asymmetry.

Scale: organism 22 to 382 mm; proposed brick 4 to 30 mm.

References:
- Prehensile and non-prehensile tails among syngnathid fishes: what's the difference? (2016), doi:10.1016/j.zool.2016.11.002
- Grasping convergent evolution in syngnathids: a unique tale of tails (2014), doi:10.1111/joa.12181

Notes. bio_scale_mm 22-382 mm is whole-animal total length from Table 1 of Neutens 2016, the only size the source reports; no tail or segment length in mm is given, and the spine asymmetry is reported as significant, not measured. confidence 0.70: the geometry is printable but a spine-in-furrow slide needs hold-tolerance control at 2-6 mm features. EVIDENCE GAP: nothing printed here - the methods in these two sources are muCT, histology, phase-contrast synchrotron and surface morphometrics; the mechanical argument for a coupon is two overlapping TPU 95A rings with a 2 mm spine in a 2.4 mm groove, support-free if the groove opens sideways. Porter et al. 2015 is cited inside Neutens 2016 for square-section compression resistance, but I did not read it in this session, so it is not a reference and no print evidence is claimed. Neutens 2016 also rejects its hypothesis that prehensile species show more constrained shape variation, i.e. no single geometry is required for the function.
