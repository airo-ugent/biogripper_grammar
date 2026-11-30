---
id: blk_continuous_disc_bristle_friction_field
name: Continuous-disc bristle friction field
organism: None reported (dense artificial bristle field modelled as a continuous contact
  disc)
structure: A bristle field packed densely enough that, under a normal load, its contact
  patch behaves as a solid disc of radius R rather than as separate filaments. In
  the source the field is a purchased brush face pressed normal to the surface and
  spun about the patch centre.
function: It turns an applied normal force into a scrubbing moment distributed over
  the whole contact patch, which is what breaks the adhesion bonds of stuck-on residue.
  The compliant filaments also let one patch follow mildly curved household surfaces
  such as plates and toilet seats.
mechanism: Friction on each annulus of the loaded patch scales with local pressure
  and radius, and its moment arm adds a second factor of radius, so the total scrubbing
  moment goes as the cube of contact radius (M = 2 pi mu P R^3 / 3 for a solid disc).
  Tripling patch radius therefore multiplies cleaning torque by twenty-seven at the
  same force. The law holds only while bristle spacing stays small relative to patch
  radius, which is the density condition that makes the field a continuum.
bio_scale_mm:
- 50.0
- 89.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: contact patch radius
  min: 10.0
  max: 44.45
  unit: mm
  note: 44.45 mm is the built face in the source; the 10 mm end is my fingertip-pad
    proposal, below which the R^3 torque falls off fast and more normal force must
    be bought instead
- name: normal pressure force
  min: 1.0
  max: 8.5
  unit: N
  note: demonstrated scrubbing window
- name: moment-vs-radius exponent
  min: 3.0
  max: 3.0
  unit: dimensionless
  note: from the source's Eq. 4 integration of a uniform-pressure disc; the sizing
    lever for a brush brick template
- name: annulus fraction of patch carrying torque
  min: 0.37
  max: 1.0
  unit: dimensionless
  note: torque is weighted to the outer radius; a ring face between 0.79 R and R delivers
    the same moment as a full disc, which is how the counter-rotating head balances
    its two faces
- name: dynamic friction coefficient of bristles on contaminant
  min: null
  max: null
  unit: dimensionless
  note: the authors extracted it from the unidirectional-brush moment fit against
    60-grit abrasive (R^2 0.999), but the numeric value sits in a blanked inline equation
    and could not be read
- name: bristle spacing to patch radius ratio for continuum behaviour
  min: null
  max: null
  unit: dimensionless
  note: the source only requires a 'dense distribution of bristles' and reports that
    commercial radial bristle spacing limited how closely the built radii matched
    the ideal; no pitch is given
- name: contamination removed per scrub pass
  min: 47.1
  max: 99.7
  unit: '%'
  note: wetting and rinsing alone vs brush scrubbing of burnt ketchup and fruit preserve
- name: patch radius relative to surface radius of curvature
  min: null
  max: null
  unit: mm
  note: 'from the coverage-cleaning hit: a concave washbasin is discretised into local
    circular patches each carrying a radius, centre and normal, and the tool must
    approach along the patch normal, so a brush patch should stay smaller than the
    local radius of curvature to keep loading normal'
references:
- doi: null
  arxiv: '2507.06053'
  title: 'SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2304.08246'
  title: Base Placement Optimization for Coverage Mobile Manipulation Tasks
  year: 2023
  resolved: true
tags:
- brush
- clean
- scrape
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Declared overlap: this repeats the mechanism of blk_dense_bristle_field_transmitting,
  whose organism line (''artificial brush bristles on a soft robotic scrubbing arm'')
  shows it came from this same paper. It is kept only because it adds quantities that
  brick''s mechanism statement does not carry: the cube-of-radius moment law, the
  1-8.5 N force window, the continuum-density condition, and the patch-radius-vs-surface-curvature
  matching taken from the second hit. Printability evidence for the field itself is
  inherited, not new: the source used a store-bought brush and CNC-milled its faces,
  so both evidence lists are empty here; the library''s FDM bristle precedents are
  blk_long_span_bridged_brush_tuft and blk_tapered_rooted_hair_bristle_array. The
  second reference is a planning paper: it supports the surface-patch geometry argument
  and nothing about bristles. Settle the pad-vs-finger scale with a print test, since
  the seed gives no printed bristle field.'
provenance:
  query: toilet cleaning robot
  seed: r094
  source: arxiv
  worker: r094
  batch: 2
---

# Continuous-disc bristle friction field

Organism: None reported (dense artificial bristle field modelled as a continuous contact disc).

Structure. A bristle field packed densely enough that, under a normal load, its contact patch behaves as a solid disc of radius R rather than as separate filaments. In the source the field is a purchased brush face pressed normal to the surface and spun about the patch centre.

Function. It turns an applied normal force into a scrubbing moment distributed over the whole contact patch, which is what breaks the adhesion bonds of stuck-on residue. The compliant filaments also let one patch follow mildly curved household surfaces such as plates and toilet seats.

Mechanism. Friction on each annulus of the loaded patch scales with local pressure and radius, and its moment arm adds a second factor of radius, so the total scrubbing moment goes as the cube of contact radius (M = 2 pi mu P R^3 / 3 for a solid disc). Tripling patch radius therefore multiplies cleaning torque by twenty-seven at the same force. The law holds only while bristle spacing stays small relative to patch radius, which is the density condition that makes the field a continuum.

Scale: organism 50 to 89 mm; proposed brick 15 to 60 mm.

References:
- SCCRUB: Surface Cleaning Compliant Robot Utilizing Bristles (2025), arXiv:2507.06053
- Base Placement Optimization for Coverage Mobile Manipulation Tasks (2023), arXiv:2304.08246

Notes. Declared overlap: this repeats the mechanism of blk_dense_bristle_field_transmitting, whose organism line ('artificial brush bristles on a soft robotic scrubbing arm') shows it came from this same paper. It is kept only because it adds quantities that brick's mechanism statement does not carry: the cube-of-radius moment law, the 1-8.5 N force window, the continuum-density condition, and the patch-radius-vs-surface-curvature matching taken from the second hit. Printability evidence for the field itself is inherited, not new: the source used a store-bought brush and CNC-milled its faces, so both evidence lists are empty here; the library's FDM bristle precedents are blk_long_span_bridged_brush_tuft and blk_tapered_rooted_hair_bristle_array. The second reference is a planning paper: it supports the surface-patch geometry argument and nothing about bristles. Settle the pad-vs-finger scale with a print test, since the seed gives no printed bristle field.
