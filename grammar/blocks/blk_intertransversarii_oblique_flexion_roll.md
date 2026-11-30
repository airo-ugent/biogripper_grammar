---
id: blk_intertransversarii_oblique_flexion_roll
name: Intertransversarii oblique flexion-roll pull
organism: Ateles geoffroyi (live stimulation), Ateles paniscus and Lagothrix lagotricha
  (dissections), plus Alouatta, Cebus apella and nonprehensile comparators
structure: 'Intertransversarii caudae, a segmented muscle lying dorsolateral to flexor
  caudae longus along the border of the caudal transverse processes: each segment
  starts on the ventrolateral face of one vertebra''s transverse process by a short
  tendon, fleshes onto the body of the next vertebra, and ends in a flat wide tendon
  on the lateral border of both transverse-process orders of the third vertebra, fanning
  over the belly of the following segment. Its insertion blends with the lateral tendon
  network of flexor caudae longus into a single tendinous sheath, and in Ateles the
  first segment arises as cranially as the third caudal vertebra, overlapping the
  abductor caudae lateralis above it.'
function: 'It steers and braces the tail sideways and obliquely: stimulating segments
  at midtail and in the caudal third produced ventral flexion combined with lateral
  flexion toward the stimulated side, with some axial rotation. Its greater development
  in spider monkeys is tied to arm-swinging, where the tail is a third contact point
  that has to hold while the body swings past.'
mechanism: Each segment spans exactly 3 vertebrae and pulls on a flange offset to
  one side of the chain, so one contraction bends the tail ventrally and laterally
  at once and rolls it a little; the oblique components of successive segments add
  up so the tip sits at an angle in the frontal plane to the more cranial segments.
  The animal can then rotate and reposition its whole body while the ventral tip stays
  anchored on the branch, and the same off-axis set resists the tension and lateral
  excursion loaded into the intervertebral joints when the body hangs from the tail
  alone. For a brick, route one tendon from a ventrolateral peg on link 1 to the lateral
  flange of link 3, deliberately out of the bend plane, so a single pull couples pitch
  and roll and a wrap can close on a pipe or convex bar without a second actuator.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 35.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: segment_span_joints
  min: 3
  max: 3
  unit: null
  note: each intertransversarii caudae segment covers 3 vertebrae from origin to insertion;
    the same 3-joint span recurs in the caudad flexor brevis and extensor medialis
    segments
- name: route_offset_out_of_bend_plane_deg
  min: 20
  max: 70
  unit: deg
  note: proposed; the source reports an oblique resultant (ventral plus lateral flexion
    with some axial rotation) but never an angle
- name: first_segment_link
  min: 3
  max: 8
  unit: null
  note: in Ateles the first segment arises at the third caudal vertebra; in the other
    prehensile-tailed platyrrhines it starts at the last vertebra of the cranial region,
    where the abductor caudae lateralis ends
- name: flange_anchors_per_link
  min: 1
  max: 2
  unit: null
  note: caudal-region vertebrae carry two orders of transverse process and both are
    insertion surfaces
- name: insertion_fan_overlap
  min: 0.3
  max: 0.8
  unit: null
  note: the flat wide insertion covers the belly of the following segment; fraction
    proposed, coverage itself is reported
- name: shared_sheath_links
  min: 2
  max: 4
  unit: null
  note: the segment tendon and the lateral-network flexor tendon blend into one sheath
    over the transverse processes they cross
- name: free_roll_deg
  min: 0
  max: 20
  unit: deg
  note: proposed coupon target for the coupled roll; the paper says only 'some axial
    rotation'
- name: link_length_mm
  min: 12
  max: 33
  unit: mm
  note: proposed for a 35-100 mm three-link group
references:
- doi: 10.1002/jmor.1052240308
  arxiv: null
  title: Comparative and functional myology of the prehensile tail in New World monkeys
  year: 1995
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.6
status: merged
restricted: false
notes: 'This is the payload the abstract-only cards could not carry: blk_short_crossing_caudal_tendon_belts
  and blk_uniform_caudal_extensor_and_flexor_mass (batch 01) both record that the
  stimulation ''method'' was reported and its outcome was not, so segment-by-segment
  control stayed an inference. The full text gives the outcome (ventral and lateral
  flexion toward the stimulated side, plus some axial rotation, oblique resultant,
  tip angled in the frontal plane) and the 3-vertebra segment span, so this card should
  be merged into that card or into route rather than promoted beside blk_flared_vertebral_wings_for_axial_twist
  (batch 01, German 1982 and muscle-force models), which gets twist from flange geometry
  only, and beside blk_caudal_transverse_process_lever_tuning, which is a modelled
  lever. Overlaps bricks route, vertebra, dxl_joint. bio_scale_mm [40, 120] is my
  estimate for one segment with its blended tendon run, derived from the 320-838 mm
  tail lengths of table 1 and the 3-joint span; the paper gives no millimetre dimension
  for a segment. Doubt: the roll degree of freedom rests on one sentence (''some axial
  rotation'') and on the comparison drawn with lateral excursion of the centre of
  gravity, and the suspension case in fig. 8 is Brachyteles artwork from Nishimura
  et al. 1988, a secondary source I did not read; the coupled bend-roll needs a printed
  coupon before promotion. No print evidence of any process. DOI copied from experiments/scout/batch-01/hits/h02.json:5,
  absent from the supplied text.'
provenance:
  query: Comparative and functional myology of the prehensile tail in New World monkeys
  seed: h02
  source: human
  worker: h02
  batch: 2
---

# Intertransversarii oblique flexion-roll pull

Organism: Ateles geoffroyi (live stimulation), Ateles paniscus and Lagothrix lagotricha (dissections), plus Alouatta, Cebus apella and nonprehensile comparators.

Structure. Intertransversarii caudae, a segmented muscle lying dorsolateral to flexor caudae longus along the border of the caudal transverse processes: each segment starts on the ventrolateral face of one vertebra's transverse process by a short tendon, fleshes onto the body of the next vertebra, and ends in a flat wide tendon on the lateral border of both transverse-process orders of the third vertebra, fanning over the belly of the following segment. Its insertion blends with the lateral tendon network of flexor caudae longus into a single tendinous sheath, and in Ateles the first segment arises as cranially as the third caudal vertebra, overlapping the abductor caudae lateralis above it.

Function. It steers and braces the tail sideways and obliquely: stimulating segments at midtail and in the caudal third produced ventral flexion combined with lateral flexion toward the stimulated side, with some axial rotation. Its greater development in spider monkeys is tied to arm-swinging, where the tail is a third contact point that has to hold while the body swings past.

Mechanism. Each segment spans exactly 3 vertebrae and pulls on a flange offset to one side of the chain, so one contraction bends the tail ventrally and laterally at once and rolls it a little; the oblique components of successive segments add up so the tip sits at an angle in the frontal plane to the more cranial segments. The animal can then rotate and reposition its whole body while the ventral tip stays anchored on the branch, and the same off-axis set resists the tension and lateral excursion loaded into the intervertebral joints when the body hangs from the tail alone. For a brick, route one tendon from a ventrolateral peg on link 1 to the lateral flange of link 3, deliberately out of the bend plane, so a single pull couples pitch and roll and a wrap can close on a pipe or convex bar without a second actuator.

Scale: organism 40 to 120 mm; proposed brick 35 to 100 mm.

References:
- Comparative and functional myology of the prehensile tail in New World monkeys (1995), doi:10.1002/jmor.1052240308

Notes. This is the payload the abstract-only cards could not carry: blk_short_crossing_caudal_tendon_belts and blk_uniform_caudal_extensor_and_flexor_mass (batch 01) both record that the stimulation 'method' was reported and its outcome was not, so segment-by-segment control stayed an inference. The full text gives the outcome (ventral and lateral flexion toward the stimulated side, plus some axial rotation, oblique resultant, tip angled in the frontal plane) and the 3-vertebra segment span, so this card should be merged into that card or into route rather than promoted beside blk_flared_vertebral_wings_for_axial_twist (batch 01, German 1982 and muscle-force models), which gets twist from flange geometry only, and beside blk_caudal_transverse_process_lever_tuning, which is a modelled lever. Overlaps bricks route, vertebra, dxl_joint. bio_scale_mm [40, 120] is my estimate for one segment with its blended tendon run, derived from the 320-838 mm tail lengths of table 1 and the 3-joint span; the paper gives no millimetre dimension for a segment. Doubt: the roll degree of freedom rests on one sentence ('some axial rotation') and on the comparison drawn with lateral excursion of the centre of gravity, and the suspension case in fig. 8 is Brachyteles artwork from Nishimura et al. 1988, a secondary source I did not read; the coupled bend-roll needs a printed coupon before promotion. No print evidence of any process. DOI copied from experiments/scout/batch-01/hits/h02.json:5, absent from the supplied text.
