---
id: blk_tendril_apical_touch_sensitivity
name: Tendril apical touch-sensitivity gradient
organism: Passiflora caerulea (blue passion flower) tendril
structure: The same slender filamentous tendril, read as four evenly sized zones along
  its length from the stem (S1) to the tip (S4), each with a different sensitivity
  and tissue flexibility, the apical zone being the softest and most excitable.
function: 'It makes the searching tip, not the whole organ, do the grabbing: the tendril
  curls locally where it made contact, so touching a support high up the filament
  bends only that stretch and leaves the base anchored. The gradient also biases which
  part of a hanging filament wraps a newly encountered support.'
mechanism: 'Stroking one zone in isolation produced a curl confined to that zone,
  and the magnitude depended on position: responsiveness was highest in the apical
  segment, which the authors attribute to higher mechano-sensitivity and greater tissue
  flexibility there, consistent with the cited finding that sensitivity falls with
  distance from the tip. The curled shape is not constant-curvature, it is a smooth
  clothoid-like variation of curvature along the arc, and the zone that is stimulated
  decides whether the curl stays planar or crosses out of plane. For a brick this
  reads as a flexibility gradient along a finger: bending localises at the softest
  zone, so the print wraps whatever it touches without a controller deciding where
  to bend.'
bio_scale_mm:
- 1.0
- 100.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: number of sensitivity zones
  min: 4
  max: 4
  unit: '-'
  note: four evenly divided stimulation portions along the tendril length
- name: zone position from base
  min: 0
  max: 100
  unit: '% of length'
  note: S1 begins at the stem, S4 ends at the apical tip; a printed finger could step
    its softness over the same four bands
- name: responsiveness vs distance from tip
  min: null
  max: null
  unit: '-'
  note: monotonically decreasing away from the apex; the source gives no fit or units
    I could read
- name: tissue flexibility gradient
  min: null
  max: null
  unit: '-'
  note: inferred by the authors for the apical segment; no modulus reported
- name: curl localisation
  min: null
  max: null
  unit: '-'
  note: curl confined to the stimulated quarter; off-plane cross-intersection from
    S3 only
- name: length-to-diameter ratio
  min: 100
  max: 200
  unit: :1
  note: 'source: exceeding 100:1'
references:
- doi: null
  arxiv: '2511.11639'
  title: Image-based Morphological Characterization of Filamentous Biological Structures
    with Non-constant Curvature Shape Feature
  year: 2025
  resolved: true
tags:
- wrap
- conform
- grasp
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'Split from the first card on purpose: card 1 is the coiling grasp, this card
  is the spatial gradient that localises bending, which is the part a print reproduces
  cheaply (variable wall count, infill density, or filament durometer along one finger;
  graded TPU Shore in a single print). Highest FDM confidence in the seed for that
  reason, though the claim is a compliance gradient, not a sensitivity gradient -
  the biological sensing half does not transfer. actuation: ''passive'' is what the
  print actually is (a graded-compliance finger), ''host_jaw'' and ''tendon'' are
  how our own library would drive such a finger and are NOT claimed by this source,
  which states no robotic actuation. OVERLAP: with blk_flexure, blk_return_strip and
  the dxl_joint/dxl_wrist family, which all reach compliance by discrete hinges; this
  card''s alternative is a continuous gradient. Weakest evidence of the four cards
  - it rests on one figure-panel observation plus the abstract''s apical-responsiveness
  finding, and the numerals for stimulus force and frequency were lost in extraction,
  so ''higher responsiveness'' is qualitative. Separate card from blk_log_spiral,
  whose taper is a geometric (diameter) gradient rather than a material one. No embedded
  instructions found in the fetched text.'
provenance:
  query: tendril robot
  seed: s009
  source: arxiv
  worker: s009
  batch: 1
---

# Tendril apical touch-sensitivity gradient

Organism: Passiflora caerulea (blue passion flower) tendril.

Structure. The same slender filamentous tendril, read as four evenly sized zones along its length from the stem (S1) to the tip (S4), each with a different sensitivity and tissue flexibility, the apical zone being the softest and most excitable.

Function. It makes the searching tip, not the whole organ, do the grabbing: the tendril curls locally where it made contact, so touching a support high up the filament bends only that stretch and leaves the base anchored. The gradient also biases which part of a hanging filament wraps a newly encountered support.

Mechanism. Stroking one zone in isolation produced a curl confined to that zone, and the magnitude depended on position: responsiveness was highest in the apical segment, which the authors attribute to higher mechano-sensitivity and greater tissue flexibility there, consistent with the cited finding that sensitivity falls with distance from the tip. The curled shape is not constant-curvature, it is a smooth clothoid-like variation of curvature along the arc, and the zone that is stimulated decides whether the curl stays planar or crosses out of plane. For a brick this reads as a flexibility gradient along a finger: bending localises at the softest zone, so the print wraps whatever it touches without a controller deciding where to bend.

Scale: organism 1 to 100 mm; proposed brick 30 to 100 mm.

References:
- Image-based Morphological Characterization of Filamentous Biological Structures with Non-constant Curvature Shape Feature (2025), arXiv:2511.11639

Notes. Split from the first card on purpose: card 1 is the coiling grasp, this card is the spatial gradient that localises bending, which is the part a print reproduces cheaply (variable wall count, infill density, or filament durometer along one finger; graded TPU Shore in a single print). Highest FDM confidence in the seed for that reason, though the claim is a compliance gradient, not a sensitivity gradient - the biological sensing half does not transfer. actuation: 'passive' is what the print actually is (a graded-compliance finger), 'host_jaw' and 'tendon' are how our own library would drive such a finger and are NOT claimed by this source, which states no robotic actuation. OVERLAP: with blk_flexure, blk_return_strip and the dxl_joint/dxl_wrist family, which all reach compliance by discrete hinges; this card's alternative is a continuous gradient. Weakest evidence of the four cards - it rests on one figure-panel observation plus the abstract's apical-responsiveness finding, and the numerals for stimulus force and frequency were lost in extraction, so 'higher responsiveness' is qualitative. Separate card from blk_log_spiral, whose taper is a geometric (diameter) gradient rather than a material one. No embedded instructions found in the fetched text.
