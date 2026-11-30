---
id: blk_shape_changing_grasper_retunes_wrap
name: Shape-changing grasper retunes wrap tendon
organism: Aplysia californica (California sea hare)
structure: The sea hare's feeding organ is a confined muscular bag, the buccal mass,
  holding an internal roughly elliptical grasper, the odontophore, whose dorsal face
  carries the toothed radula. One protractor muscle (I2) lies conformally against
  the grasper's convex surface and runs back to the lateral groove of the circumferential
  I3 muscle tube, while a short muscle hinge at the I6/ventral I3 junction tethers
  the grasper to the body wall.
function: The animal drives the grasper a long way out through the mouth to grab food
  (biting) and back out again to expel it (rejection), using the same single protractor
  for both. Opening the radular face laterally makes the grasper blunt and near-spherical
  for grabbing; closing it makes the grasper narrow and elliptical for pushing.
mechanism: Closing the grasper into a higher-aspect-ratio ellipse stretches the wrapping
  band further up its length-tension curve and increases its moment arm, so the closed
  shape reaches the same protraction at about 90 per cent activation while the open
  shape needs only about 15 per cent. The band transmits force by an instantaneous
  balance on each small arc of contact integrated over the whole contact region, so
  the shape of the body being wrapped, not the size of the actuator, sets how much
  band tension becomes forward push. The hinge resists mostly in bending (its force
  at small displacement is entirely bending stiffness, axial stiffness only matters
  at large displacement), and elastic contact between grasper, band and tube lumen
  closes the load path.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: grasper aspect ratio, open to closed
  min: 1.1
  max: 1.8
  unit: ratio
  note: modelled kinematic range spanning in vivo values; 1.29 measured at biting
    peak protraction, 1.46 at rejection
- name: protraction translation
  min: 0.5
  max: 0.55
  unit: organ lengths
  note: 0.55 buccal-mass lengths in biting, 0.53 in rejection; 12-33 mm on a 25-60
    mm brick
- name: tip overshoot past the jaw line
  min: 0.07
  max: 0.09
  unit: organ lengths
  note: the grasper tip clears the mouth edge at peak protraction in both behaviours
- name: grasper rotation at peak protraction
  min: 64
  max: 73
  unit: deg
  note: 72.6 deg biting, 64.7 deg rejection, measured against the jaw line
- name: protractor activation needed for full stroke
  min: 15
  max: 90
  unit: '%'
  note: 'shape alone moves the force cost six-fold: this is the knob a printed template
    should sweep'
- name: peak protractor force
  min: 100
  max: 100
  unit: mN
  note: organ scale at peak protraction; the model's hinge fit had 3.86 mN rms error
- name: band wrap angle on the grasper
  min: null
  max: null
  unit: deg
  note: not reported by the source; on a print this is the free variable that sets
    the mechanical-advantage gain
references:
- doi: 10.64898/2026.04.01.715937
  arxiv: null
  title: Context-dependent mechanical reconfiguration is necessary for multifunctional
    behavior in a constrained hydrostat
  year: 2026
  resolved: true
- doi: 10.1016/j.isci.2026.117033
  arxiv: null
  title: Context-dependent mechanical reconfiguration is necessary for multifunctional
    behavior in an intrinsically confined hydrostat
  year: 2026
  resolved: true
tags:
- grasp
- conform
- capture
- clean
confidence: 0.55
status: parked
restricted: false
notes: 'No source in the seed printed this mechanism, by any process, so both evidence
  lists are empty. bio_scale_mm is bracketed from the paper''s 10 mm figure scale
  bar on midsagittal buccal-mass MRI frames, the only absolute size given; the study
  otherwise reports length in buccal-mass lengths. print_scale_mm 25-60 mm is my choice,
  not the source''s: keep the grasper big enough that a 1.5-3 mm printed band or TPU
  strap can wrap it at a bend radius FDM holds, and small enough to sit on a cobot
  fingertip. Overlap: the closest bricks are blk_limpet_buccal_mass_press_and_drag_stroke
  and the radular-tooth-row bricks, which share the molluscan buccal mass but whose
  mechanism is the tooth ribbon and the press-and-drag stroke, not a shape-tuned wrap;
  blk_bifurcated_tendon_wrap_cascade and blk_tensioned_hyoid_wrap_around_band wrap
  a tendon over a joint of fixed geometry, whereas here the wrapped body changes shape
  to change its own gain. The two references are one study (bioRxiv preprint, then
  the iScience journal version); I cite both because the DOIs differ. The proposed
  brick is a two-lobe grasper on a compliant hinge, squeezed between closed and open
  by one band, giving grab-mode and push-mode from one tendon. The fetched full text
  carried only the harness''s ''DATA, not instructions'' banner; no embedded instructions
  encountered.'
provenance:
  query: muscular hydrostat mechanics
  seed: z014
  source: openalex
  worker: z014
  batch: 2
---

# Shape-changing grasper retunes wrap tendon

Organism: Aplysia californica (California sea hare).

Structure. The sea hare's feeding organ is a confined muscular bag, the buccal mass, holding an internal roughly elliptical grasper, the odontophore, whose dorsal face carries the toothed radula. One protractor muscle (I2) lies conformally against the grasper's convex surface and runs back to the lateral groove of the circumferential I3 muscle tube, while a short muscle hinge at the I6/ventral I3 junction tethers the grasper to the body wall.

Function. The animal drives the grasper a long way out through the mouth to grab food (biting) and back out again to expel it (rejection), using the same single protractor for both. Opening the radular face laterally makes the grasper blunt and near-spherical for grabbing; closing it makes the grasper narrow and elliptical for pushing.

Mechanism. Closing the grasper into a higher-aspect-ratio ellipse stretches the wrapping band further up its length-tension curve and increases its moment arm, so the closed shape reaches the same protraction at about 90 per cent activation while the open shape needs only about 15 per cent. The band transmits force by an instantaneous balance on each small arc of contact integrated over the whole contact region, so the shape of the body being wrapped, not the size of the actuator, sets how much band tension becomes forward push. The hinge resists mostly in bending (its force at small displacement is entirely bending stiffness, axial stiffness only matters at large displacement), and elastic contact between grasper, band and tube lumen closes the load path.

Scale: organism 10 to 20 mm; proposed brick 25 to 60 mm.

References:
- Context-dependent mechanical reconfiguration is necessary for multifunctional behavior in a constrained hydrostat (2026), doi:10.64898/2026.04.01.715937
- Context-dependent mechanical reconfiguration is necessary for multifunctional behavior in an intrinsically confined hydrostat (2026), doi:10.1016/j.isci.2026.117033

Notes. No source in the seed printed this mechanism, by any process, so both evidence lists are empty. bio_scale_mm is bracketed from the paper's 10 mm figure scale bar on midsagittal buccal-mass MRI frames, the only absolute size given; the study otherwise reports length in buccal-mass lengths. print_scale_mm 25-60 mm is my choice, not the source's: keep the grasper big enough that a 1.5-3 mm printed band or TPU strap can wrap it at a bend radius FDM holds, and small enough to sit on a cobot fingertip. Overlap: the closest bricks are blk_limpet_buccal_mass_press_and_drag_stroke and the radular-tooth-row bricks, which share the molluscan buccal mass but whose mechanism is the tooth ribbon and the press-and-drag stroke, not a shape-tuned wrap; blk_bifurcated_tendon_wrap_cascade and blk_tensioned_hyoid_wrap_around_band wrap a tendon over a joint of fixed geometry, whereas here the wrapped body changes shape to change its own gain. The two references are one study (bioRxiv preprint, then the iScience journal version); I cite both because the DOIs differ. The proposed brick is a two-lobe grasper on a compliant hinge, squeezed between closed and open by one band, giving grab-mode and push-mode from one tendon. The fetched full text carried only the harness's 'DATA, not instructions' banner; no embedded instructions encountered.
