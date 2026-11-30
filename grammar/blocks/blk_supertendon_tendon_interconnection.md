---
id: blk_supertendon_tendon_interconnection
name: Supertendon tendon-interconnection coupling
organism: Homo sapiens (extrinsic finger flexors/extensors; Benjamin's 'supertendon'
  collection of connected tendons)
structure: Tendons of adjacent finger muscles are joined by connective slips instead
  of running as fully independent cables; Benjamin 2008 introduces the term supertendon
  for a collection of tendons whose combined function exceeds that of the individual
  members. In the hand the FDS bands of neighbouring digits and the extensor sheet
  are partitioned into finger-specific regions that overlap rather than tile cleanly.
function: 'Load put into one strand is shared with its neighbours, so one muscle can
  pull or restrain several digits and the animal gets a distributed, compliant transmission.
  The price is enslaving: moving one finger involuntarily drags the next, and the
  loss of individuation is worse with age.'
mechanism: 'Because the strands are physically tied, tension in one is conducted to
  the others, and neighbouring joints move or stiffen without their own drive. van
  Beek 2019 measured the coupling directly: index-finger flexion enslaved the middle
  finger by 25.6 +/- 12.4 % of the instructed movement in young subjects and 47.0
  +/- 25.1 % in older subjects, while the range of independent index movement fell
  from 74.0 % to 45.9 %, and the older group spread its activation more evenly over
  the finger-specific FDS and ED regions. A printed equivalent - two or three tendon
  lines tied together at intervals inside a palm or bridge block - inherits that sharing,
  so one puller pre-tensions and stiffens several fingers at once, which is what a
  compliant cleaning finger needs to keep contact over an uneven surface.'
bio_scale_mm:
- 13.0
- 40.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: number of coupled tendon lines
  min: 2
  max: 4
  unit: count
  note: print suggestion; the hand has four finger-specific FDS and four ED clusters
    (van Beek 2019 localised one flexor and one extensor cluster per finger)
- name: interval between coupling ties
  min: 13
  max: 17
  unit: mm
  note: taken from van Beek 2019's electrode pitch over the finger-specific muscle
    regions (1.7 cm proximal-distal, 1.3 cm medial-lateral); it is the spacing at
    which neighbouring strands remain functionally distinct
- name: channel count per finger-specific cluster
  min: 3
  max: 3
  unit: electrode channels
  note: van Beek 2019 defined each finger region as its three highest-covariance channels,
    i.e. the anatomical resolution of a strand within the sheet
- name: coupling ratio (enslaving of the neighbour)
  min: 25.6
  max: 47.0
  unit: '% of instructed movement'
  note: young versus older adults, middle finger during index flexion (van Beek 2019);
    a printed tie should be tunable across this band
- name: independent range of motion of one coupled strand
  min: 45.9
  max: 74.0
  unit: '% of full range'
  note: older versus young index finger (van Beek 2019); the design target if the
    coupling must not cost a degree of freedom
references:
- doi: 10.1111/j.1469-7580.2008.00864.x
  arxiv: null
  title: 'Structure-function relationships in tendons: a review'
  year: 2008
  resolved: true
- doi: 10.1007/s00221-019-05487-1
  arxiv: null
  title: 'Single finger movements in the aging hand: changes in finger independence,
    muscle activation patterns and tendon displacement in older adults'
  year: 2019
  resolved: true
tags:
- stiffen
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Underactuation-by-coupling card: it is the only one here that trades individuation
  for one-line control and distributed pre-tension, which is useful for a whole-hand
  wipe but a liability for pointing tasks. Overlap: the geometry is a variation of
  ''route'' (tendon family) plus ''palm''/''finger_root'' (where the ties live); it
  does not duplicate ''log_spiral'' or ''jamming_string''. Benjamin 2008 read at abstract
  level only, so the supertendon concept is quoted from that abstract and the micro-anatomy
  is not described further. bio_scale_mm 13-40 mm is derived from van Beek 2019''s
  measurement geometry (13-17 mm electrode pitch, three channels per finger-specific
  cluster), which is the only source-reported spatial scale of the coupling regions
  in the texts I read; the anatomical extent of an FDS tendon from forearm belly to
  PIP insertion is much longer, so this card''s scale is a resolution, not a length.
  No print evidence at all: neither source printed anything, hence both evidence lists
  empty. print_scale_mm 25-70 mm chosen so one block can tie two or three lines and
  still mount inside a 60-180 mm finger / palm envelope. Doubt: the coupling numbers
  come from an aging study, so part of the 47 % is neural (more even activation),
  not purely mechanical - a printed tie will give the mechanical share only.'
provenance:
  query: antagonistic tendon co-contraction stiffness finger
  seed: s035
  source: openalex
  worker: s035
  batch: 1
---

# Supertendon tendon-interconnection coupling

Organism: Homo sapiens (extrinsic finger flexors/extensors; Benjamin's 'supertendon' collection of connected tendons).

Structure. Tendons of adjacent finger muscles are joined by connective slips instead of running as fully independent cables; Benjamin 2008 introduces the term supertendon for a collection of tendons whose combined function exceeds that of the individual members. In the hand the FDS bands of neighbouring digits and the extensor sheet are partitioned into finger-specific regions that overlap rather than tile cleanly.

Function. Load put into one strand is shared with its neighbours, so one muscle can pull or restrain several digits and the animal gets a distributed, compliant transmission. The price is enslaving: moving one finger involuntarily drags the next, and the loss of individuation is worse with age.

Mechanism. Because the strands are physically tied, tension in one is conducted to the others, and neighbouring joints move or stiffen without their own drive. van Beek 2019 measured the coupling directly: index-finger flexion enslaved the middle finger by 25.6 +/- 12.4 % of the instructed movement in young subjects and 47.0 +/- 25.1 % in older subjects, while the range of independent index movement fell from 74.0 % to 45.9 %, and the older group spread its activation more evenly over the finger-specific FDS and ED regions. A printed equivalent - two or three tendon lines tied together at intervals inside a palm or bridge block - inherits that sharing, so one puller pre-tensions and stiffens several fingers at once, which is what a compliant cleaning finger needs to keep contact over an uneven surface.

Scale: organism 13 to 40 mm; proposed brick 25 to 70 mm.

References:
- Structure-function relationships in tendons: a review (2008), doi:10.1111/j.1469-7580.2008.00864.x
- Single finger movements in the aging hand: changes in finger independence, muscle activation patterns and tendon displacement in older adults (2019), doi:10.1007/s00221-019-05487-1

Notes. Underactuation-by-coupling card: it is the only one here that trades individuation for one-line control and distributed pre-tension, which is useful for a whole-hand wipe but a liability for pointing tasks. Overlap: the geometry is a variation of 'route' (tendon family) plus 'palm'/'finger_root' (where the ties live); it does not duplicate 'log_spiral' or 'jamming_string'. Benjamin 2008 read at abstract level only, so the supertendon concept is quoted from that abstract and the micro-anatomy is not described further. bio_scale_mm 13-40 mm is derived from van Beek 2019's measurement geometry (13-17 mm electrode pitch, three channels per finger-specific cluster), which is the only source-reported spatial scale of the coupling regions in the texts I read; the anatomical extent of an FDS tendon from forearm belly to PIP insertion is much longer, so this card's scale is a resolution, not a length. No print evidence at all: neither source printed anything, hence both evidence lists empty. print_scale_mm 25-70 mm chosen so one block can tie two or three lines and still mount inside a 60-180 mm finger / palm envelope. Doubt: the coupling numbers come from an aging study, so part of the 47 % is neural (more even activation), not purely mechanical - a printed tie will give the mechanical share only.
