---
id: blk_bristled_wing_gap_sets_reverse_flow
name: Bristled wing gap sets reverse flow
organism: Tiny flying insects under 2 mm body length with bristled wings (thrips-type,
  Thysanoptera); the source names no species or family
structure: A wing that is a leading vein carrying a row of long, closely spaced bristles
  instead of a membrane, with the spacing between neighbouring bristles comparable
  with the chord, used in pairs that clap and fling.
function: 'Lets a sub-2 mm insect make lift and cut drag in the O(10) Reynolds-number
  world, where a solid membrane would stick fluid to itself and shed huge drag: the
  bristle row resists flow enough to behave like a surface on the power stroke and
  leaks flow when leakage helps.'
mechanism: 'Two knobs set the trade-off: the initial spacing between the bristle rows
  of the two wings, and how much rotation about the trailing edge overlaps the linear
  translation. Tighter spacing raises lift by making the circulation around the leading
  and trailing edge vortices asymmetric, but the shear layers growing around each
  bristle then block the flow between them, so drag rises; large rotational angles
  let fluid bleed through and lower drag, which is why real tiny insects rotate so
  far. A reverse-flow-capacity index states the maximum leakage a bristle row could
  pass, and the experiments show it is not the same thing as the leakage that actually
  happens.'
bio_scale_mm:
- 0.2
- 2.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: chord Reynolds number
  min: 10
  max: 10
  unit: dimensionless
  note: the regime the result holds in; a 20-60 mm print in air is orders of magnitude
    above it
- name: insect body length
  min: 0
  max: 2
  unit: mm
  note: source says 'under 2 mm'; the 0.2 mm lower bound of bio_scale_mm is my inference
    for the wing of such an insect, not a source value
- name: inter-bristle spacing
  min: null
  max: null
  unit: mm
  note: varied as delta in the study; values are in figures not text, and only the
    abstract was available
- name: rotation angle about trailing edge
  min: null
  max: null
  unit: deg
  note: theta_r, measured from vertical; larger values reduced cycle-averaged drag
- name: translation angle
  min: null
  max: null
  unit: deg
  note: theta_t, fixed during each translation phase; angle between rotation and translation
    was the overlap control
- name: reverse flow capacity (RFC)
  min: null
  max: null
  unit: dimensionless
  note: the paper's new leakage index - the transferable quantity for a printed bristle
    comb
references:
- doi: 10.1063/5.0036018
  arxiv: '2011.00939'
  title: Aerodynamic interaction of bristled wing pairs in fling
  year: 2020
  resolved: true
tags:
- brush
- clean
- wipe
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Only the abstract was available (no text_file), and the dynamically scaled
  robotic wing models are not described as printed, so both evidence lists are empty.
  Kept because the transferable rule is cheap and useful for a wet-cleaning brick:
  the gap fraction between bristles, not the bristle count, decides whether a bristled
  element drags fluid and holds slurry or lets it pass - a bristle comb that wipes
  a wet surface without pumping liquid through itself. Overlaps blk_leaky_bristle_comb_for_wet_strokes
  and blk_hairy_comb_viscous_entrainment_density (both wet-stroke comb bricks) and
  blk_teleost_filiform_gill_raker_filter_comb for the leak-through metric. Main doubt,
  stated with confidence 0.4: the physics is Reynolds-dependent and O(10) does not
  survive scaling to 20-60 mm, so an FDM print reproduces the geometric design rule,
  not the force result; anything wet at gripper scale sits far above Re 10 anyway.
  No organism named in the source, which weakens this for the insect/plant/reptile/mollusc
  class too.'
provenance:
  query: bristle robot
  seed: p002
  source: arxiv
  worker: p002
  batch: 3
---

# Bristled wing gap sets reverse flow

Organism: Tiny flying insects under 2 mm body length with bristled wings (thrips-type, Thysanoptera); the source names no species or family.

Structure. A wing that is a leading vein carrying a row of long, closely spaced bristles instead of a membrane, with the spacing between neighbouring bristles comparable with the chord, used in pairs that clap and fling.

Function. Lets a sub-2 mm insect make lift and cut drag in the O(10) Reynolds-number world, where a solid membrane would stick fluid to itself and shed huge drag: the bristle row resists flow enough to behave like a surface on the power stroke and leaks flow when leakage helps.

Mechanism. Two knobs set the trade-off: the initial spacing between the bristle rows of the two wings, and how much rotation about the trailing edge overlaps the linear translation. Tighter spacing raises lift by making the circulation around the leading and trailing edge vortices asymmetric, but the shear layers growing around each bristle then block the flow between them, so drag rises; large rotational angles let fluid bleed through and lower drag, which is why real tiny insects rotate so far. A reverse-flow-capacity index states the maximum leakage a bristle row could pass, and the experiments show it is not the same thing as the leakage that actually happens.

Scale: organism 0.2 to 2 mm; proposed brick 20 to 60 mm.

References:
- Aerodynamic interaction of bristled wing pairs in fling (2020), doi:10.1063/5.0036018

Notes. Only the abstract was available (no text_file), and the dynamically scaled robotic wing models are not described as printed, so both evidence lists are empty. Kept because the transferable rule is cheap and useful for a wet-cleaning brick: the gap fraction between bristles, not the bristle count, decides whether a bristled element drags fluid and holds slurry or lets it pass - a bristle comb that wipes a wet surface without pumping liquid through itself. Overlaps blk_leaky_bristle_comb_for_wet_strokes and blk_hairy_comb_viscous_entrainment_density (both wet-stroke comb bricks) and blk_teleost_filiform_gill_raker_filter_comb for the leak-through metric. Main doubt, stated with confidence 0.4: the physics is Reynolds-dependent and O(10) does not survive scaling to 20-60 mm, so an FDM print reproduces the geometric design rule, not the force result; anything wet at gripper scale sits far above Re 10 anyway. No organism named in the source, which weakens this for the insect/plant/reptile/mollusc class too.
