---
id: blk_leaky_bristle_comb_for_wet_strokes
name: Leaky bristle comb for wet strokes
organism: Tiny flying insects under 2 mm body length with bristled wings (taxon not
  named in the source)
structure: The wing membrane is largely replaced by a comb of long, thin, closely
  spaced bristles carried on a narrow stalk, and the two combs clap together and fling
  apart once per stroke.
function: The comb lets the animal shed the fluid load on the return stroke while
  still pushing on fluid during the power stroke, augmenting lift and cutting the
  drag cost of clap-and-fling at chord-based Reynolds numbers of order ten.
mechanism: 'How much fluid can leak back through the array is captured by a dimensionless
  reverse-flow-capacity index set by gap spacing relative to bristle diameter. When
  the spacing is tight the shear layers grown on neighbouring bristles merge and block
  the gaps, so the comb behaves like a solid plate: closing the spacing raises lift
  but also drag. Rotating the comb about its trailing edge and translating it at a
  steeper angle vents the pressure between paired combs and lowers cycle-averaged
  drag, which is why tiny insects use large rotational angles.'
bio_scale_mm:
- 1.0
- 2.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: insect body length
  min: null
  max: 2
  unit: mm
  note: source gives only 'under 2 mm'; no lower bound reported
- name: chord-based Reynolds number
  min: 10
  max: 10
  unit: dimensionless
  note: order ten, the operating regime of the bristled-wing models tested
- name: inter-comb spacing delta
  min: null
  max: null
  unit: mm
  note: 'the studied variable: decreasing delta raised lift (stronger positive pressure
    between paired combs) and raised drag; numeric values are in figures the extraction
    dropped'
- name: rotation angle about trailing edge
  min: null
  max: null
  unit: deg
  note: cycle-averaged drag fell as this angle increased; measured from vertical in
    the abstract
- name: translation angle of the linear stroke
  min: null
  max: null
  unit: deg
  note: cycle-averaged drag fell as this angle increased
- name: bristle gap fraction (reverse flow capacity)
  min: null
  max: null
  unit: dimensionless
  note: RFC is the leakiness index; it peaks when gaps are wide relative to bristle
    diameter, but shear-layer blockage cancels it at small spacing
- name: printed comb bristle length (proposed)
  min: 5
  max: 20
  unit: mm
  note: 'my proposal, not a source value: scaled up geometrically the way a dynamically
    scaled physical model is scaled'
- name: printed comb gap (proposed)
  min: 1
  max: 4
  unit: mm
  note: my proposal; wide enough to drain water and let FDM strands stand apart, narrow
    enough that the bristle tips still carry contact
references:
- doi: 10.1063/5.0036018
  arxiv: '2011.00939'
  title: Aerodynamic interaction of bristled wing pairs in fling
  year: 2020
  resolved: true
tags:
- brush
- wipe
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: candidate source card for pad_bristle, but a different sub-mechanism
  from the anisotropic-friction card: here the useful variable is the gap between
  bristles, not their tilt. The brick it suggests is a comb whose gaps drain water
  or air ahead of the pad, so a sweeping fingertip does not plane a fluid wedge over
  a wet curved surface and skate, while the bristle tips keep scrubbing contact; the
  same gap gradient sorts debris by size, which is why capture is tagged. SCALE CHOICE:
  no source gives a printed comb size, so 30-90 mm was chosen as a fingertip-scale
  strip carrying 5-20 mm bristles, which is what a 0.4 mm nozzle can span without
  collapse. CAVEATS: the biological function is fluid-dynamic and Reynolds-number
  dependent, so a 5-150 mm print reproduces the geometry but not the flow regime;
  the drag-reduction claim would need a coupon test in water, not just a print. The
  paper drove physical bristled-wing models on a dynamically scaled robotic platform,
  but material and process are not stated, so neither evidence list carries an entry
  and no print evidence exists for this card. bio_scale_mm bounds are body length
  as reported (upper 2 mm) and the same figure as the functional-unit proxy, since
  no wing or bristle dimension appears in the abstract.'
provenance:
  query: bristle robot
  seed: s085
  source: arxiv
  worker: s085
  batch: 1
---

# Leaky bristle comb for wet strokes

Organism: Tiny flying insects under 2 mm body length with bristled wings (taxon not named in the source).

Structure. The wing membrane is largely replaced by a comb of long, thin, closely spaced bristles carried on a narrow stalk, and the two combs clap together and fling apart once per stroke.

Function. The comb lets the animal shed the fluid load on the return stroke while still pushing on fluid during the power stroke, augmenting lift and cutting the drag cost of clap-and-fling at chord-based Reynolds numbers of order ten.

Mechanism. How much fluid can leak back through the array is captured by a dimensionless reverse-flow-capacity index set by gap spacing relative to bristle diameter. When the spacing is tight the shear layers grown on neighbouring bristles merge and block the gaps, so the comb behaves like a solid plate: closing the spacing raises lift but also drag. Rotating the comb about its trailing edge and translating it at a steeper angle vents the pressure between paired combs and lowers cycle-averaged drag, which is why tiny insects use large rotational angles.

Scale: organism 1 to 2 mm; proposed brick 30 to 90 mm.

References:
- Aerodynamic interaction of bristled wing pairs in fling (2020), doi:10.1063/5.0036018

Notes. OVERLAP: candidate source card for pad_bristle, but a different sub-mechanism from the anisotropic-friction card: here the useful variable is the gap between bristles, not their tilt. The brick it suggests is a comb whose gaps drain water or air ahead of the pad, so a sweeping fingertip does not plane a fluid wedge over a wet curved surface and skate, while the bristle tips keep scrubbing contact; the same gap gradient sorts debris by size, which is why capture is tagged. SCALE CHOICE: no source gives a printed comb size, so 30-90 mm was chosen as a fingertip-scale strip carrying 5-20 mm bristles, which is what a 0.4 mm nozzle can span without collapse. CAVEATS: the biological function is fluid-dynamic and Reynolds-number dependent, so a 5-150 mm print reproduces the geometry but not the flow regime; the drag-reduction claim would need a coupon test in water, not just a print. The paper drove physical bristled-wing models on a dynamically scaled robotic platform, but material and process are not stated, so neither evidence list carries an entry and no print evidence exists for this card. bio_scale_mm bounds are body length as reported (upper 2 mm) and the same figure as the functional-unit proxy, since no wing or bristle dimension appears in the abstract.
