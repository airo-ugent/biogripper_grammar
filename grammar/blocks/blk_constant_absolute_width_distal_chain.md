---
id: blk_constant_absolute_width_distal_chain
name: Constant absolute width distal chain
organism: Prehensile-tailed platyrrhines (Ateles geoffroyi, Alouatta villosa, Cebus
  albifrons) contrasted with non-prehensile Pithecia and Chiropotes and the catarrhine
  control Presbytis
structure: 'German measures each caudal vertebra at two stations: the width at midbone,
  taken at the narrowest point halfway between the proximal and distal ends, and the
  width at the proximal end, taken at the widest point. The mid-waist width divided
  by bone length is her robustness metric, and the separation between loaded and unloaded
  tails appears only in the distal part of the chain.'
function: A tail that never grasps only has to carry the mass of tail behind each
  vertebra, so each bone can shrink in width exactly as fast as it shrinks in length.
  A tail that hangs the animal must hold that whole weight at every distal bone, so
  its bones stay relatively stout while they shorten.
mechanism: 'Waist width tracks cumulative load: in the non-prehensile series the mid-waist
  over length ratio is flat along the tail so the bones become absolutely narrower
  as they become shorter, keeping the same shape, while in the prehensile series that
  ratio rises toward the tip and the bones approach a constant absolute waist width.
  A printed chain can copy either arm. Holding neck width constant while shortening
  the links makes the distal links stiffer and stronger relative to their length exactly
  where a wrapping fingertip presses and carries payload; scaling neck width with
  link length instead gives a light, soft, conforming tip. Because the waist is the
  minimum section of the bone, it is the waist, not the proximal flare, that buys
  bending strength.'
bio_scale_mm:
- 150.0
- 900.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: waist_to_link_length
  min: 0.25
  max: 0.7
  unit: ratio
  note: German's robustness ratio (midbone width over length); she reports prehensile
    forms as proportionally higher at every point along the tail but publishes no
    ratio value in the text, so the range is proposed
- name: tip_waist_to_base_waist
  min: 0.5
  max: 1.0
  unit: ratio
  note: 'the two arms of the law: an unloaded chain narrows in absolute waist toward
    the tip (lower values, proposed), a loaded chain approaches 1.0, which is the
    source''s phrase closer to maintaining the same absolute width'
- name: tip_relative_robustness_gain
  min: 1.0
  max: 1.8
  unit: ratio
  note: rise in waist-to-length ratio from base to tip; flat in non-prehensile forms
    and rising in prehensile forms per Fig. 8, whose values are not in the extracted
    text; range proposed
- name: graded_zone_start_fraction
  min: 0.3
  max: 0.6
  unit: ratio
  note: the discriminator lives distal to the transition vertebra; German states the
    proximal vertebrae do not separate prehensile from non-prehensile monkeys, so
    grading the first third of a printed chain buys nothing
- name: link_length_mm
  min: 10
  max: 45
  unit: mm
  note: proposed; links shorten at a constant rate along the chain
- name: waist_diameter_mm
  min: 6
  max: 26
  unit: mm
  note: proposed; the minimum section of the link, held constant in the loaded arm
    of the law
- name: independent_dimensions_per_link
  min: 3
  max: 3
  unit: count
  note: 'source finding: length, midbone width and proximal-end width. German also
    measured the distal-end width and dropped it as so correlated with the proximal
    width that it held no independent information, so a template needs only these
    three'
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The Functional Morphology of Caudal Vertebrae in New World Monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- stiffen
- conform
confidence: 0.7
status: merged
restricted: false
notes: 'CORRECTION for the curator: batch-01 h01 card blk_robust_midshaft_with_slim_joint_ends
  proposes a barrelled midshaft with slim joint ends and wall loops thickened at midspan.
  The full text contradicts the shape half of that - German defines the midbone measurement
  as the narrowest point of the bone, so the vertebra is waisted at midspan and flared
  at the proximal end, and her robustness statement means the waist is fatter in loaded
  tails, not that the middle bulges. Her methods sentence is the evidence; the beam-strength
  reading of it is mine. OVERLAP: blk_constant_rate_caudal_segment_taper (same seed,
  same paper) is the length law; this card is the width law and German keeps them
  separate, since the length rate is shared by all six species while only the width
  ratios discriminate. blk_allometric_caudal_bending_strength reaches a comparable
  strength reserve by ontogenetic scaling from a different paper. New content over
  the batch-01 abstract cards is the direction of the ratio gradient along the tail,
  the constant-shape control arm, the confinement of the effect to the distal portion,
  and the redundant fourth measurement. No millimetre value appears anywhere in this
  paper; bio_scale_mm [150, 900] is my estimate of the graded tail run across these
  taxa and the ratios are the real source content. print_scale_mm [40, 150] = a 4
  to 6 link graded finger at the brick cap, 10 to 45 mm per link, so the constant-waist
  arm is legible over the chain.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: human
  worker: h01
  batch: 2
---

# Constant absolute width distal chain

Organism: Prehensile-tailed platyrrhines (Ateles geoffroyi, Alouatta villosa, Cebus albifrons) contrasted with non-prehensile Pithecia and Chiropotes and the catarrhine control Presbytis.

Structure. German measures each caudal vertebra at two stations: the width at midbone, taken at the narrowest point halfway between the proximal and distal ends, and the width at the proximal end, taken at the widest point. The mid-waist width divided by bone length is her robustness metric, and the separation between loaded and unloaded tails appears only in the distal part of the chain.

Function. A tail that never grasps only has to carry the mass of tail behind each vertebra, so each bone can shrink in width exactly as fast as it shrinks in length. A tail that hangs the animal must hold that whole weight at every distal bone, so its bones stay relatively stout while they shorten.

Mechanism. Waist width tracks cumulative load: in the non-prehensile series the mid-waist over length ratio is flat along the tail so the bones become absolutely narrower as they become shorter, keeping the same shape, while in the prehensile series that ratio rises toward the tip and the bones approach a constant absolute waist width. A printed chain can copy either arm. Holding neck width constant while shortening the links makes the distal links stiffer and stronger relative to their length exactly where a wrapping fingertip presses and carries payload; scaling neck width with link length instead gives a light, soft, conforming tip. Because the waist is the minimum section of the bone, it is the waist, not the proximal flare, that buys bending strength.

Scale: organism 150 to 900 mm; proposed brick 40 to 150 mm.

References:
- The Functional Morphology of Caudal Vertebrae in New World Monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. CORRECTION for the curator: batch-01 h01 card blk_robust_midshaft_with_slim_joint_ends proposes a barrelled midshaft with slim joint ends and wall loops thickened at midspan. The full text contradicts the shape half of that - German defines the midbone measurement as the narrowest point of the bone, so the vertebra is waisted at midspan and flared at the proximal end, and her robustness statement means the waist is fatter in loaded tails, not that the middle bulges. Her methods sentence is the evidence; the beam-strength reading of it is mine. OVERLAP: blk_constant_rate_caudal_segment_taper (same seed, same paper) is the length law; this card is the width law and German keeps them separate, since the length rate is shared by all six species while only the width ratios discriminate. blk_allometric_caudal_bending_strength reaches a comparable strength reserve by ontogenetic scaling from a different paper. New content over the batch-01 abstract cards is the direction of the ratio gradient along the tail, the constant-shape control arm, the confinement of the effect to the distal portion, and the redundant fourth measurement. No millimetre value appears anywhere in this paper; bio_scale_mm [150, 900] is my estimate of the graded tail run across these taxa and the ratios are the real source content. print_scale_mm [40, 150] = a 4 to 6 link graded finger at the brick cap, 10 to 45 mm per link, so the constant-waist arm is legible over the chain.
