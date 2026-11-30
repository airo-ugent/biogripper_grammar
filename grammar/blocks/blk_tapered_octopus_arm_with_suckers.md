---
id: blk_tapered_octopus_arm_with_suckers
name: Tapered octopus arm with suckers
organism: Octopoda (octopus arms); inter-species variation in arm taper angle
structure: An octopus arm is a cone, thickest at the shoulder and thinning toward
  the tip, with suckers set along its length. The source reproduces this as a conical
  fluidic body instead of the usual cylindrical actuator, with vacuum-actuated suckers
  built into it.
function: One tapered arm can catch prey of very different shapes and sizes and can
  be pushed through an opening too tight for a uniform limb, then pull the object
  back out. In the robot the same cone gives a chosen bend curvature and retrieves
  objects through narrow openings.
mechanism: Bending curvature varies inversely with taper angle while applied bending
  force varies directly with it, so the cone's slope alone trades reach against force
  with no change of material or chamber. The conical body is more flexible than a
  cylindrical counterpart, so more of its surface conforms to the object. Suckers
  added along the taper raise gripping power and need significantly larger forces
  to be detached from flat and curved surfaces alike.
bio_scale_mm:
- 80.0
- 300.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- vacuum
parameters:
- name: Taper angle
  min: null
  max: null
  unit: deg
  note: 'The single design knob: curvature falls and bending force rises with it;
    abstract gives no numeric range'
- name: Base-to-tip diameter ratio
  min: null
  max: null
  unit: ratio
  note: Equivalent expression of the taper for a printed template
- name: Actuator length
  min: null
  max: null
  unit: mm
  note: Sets insertion depth into a gap; not reported in the abstract
- name: Sucker diameter
  min: null
  max: null
  unit: mm
  note: Not reported; governs the smallest curved surface a sucker can seal on
- name: Sucker spacing along taper
  min: null
  max: null
  unit: mm
  note: Not reported; controls how much of a wrapped object is held
references:
- doi: 10.1089/soro.2019.0082
  arxiv: null
  title: Octopus Arm-Inspired Tapered Soft Actuators with Suckers for Improved Grasping
  year: 2020
  resolved: true
tags:
- reach
- grasp
- conform
- adhere
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Class: corner and gap reach; this is the seed''s own query concept. Abstract
  only, no text file supplied. Overlaps: brick taper, blk_log_spiral and blk_tapered_backbone_curling_to_log_spiral
  (those record the spiral curling taper, this one the straight conical taper angle
  as a curvature-and-force knob); sucker part overlaps brick pad_plain alternatives
  blk_octopus_sucker_passive_suction_pad, _doming_adhesion_pad, _wet_adhesion_dome_array;
  wedged insertion overlaps blk_crevice_wedging_tapered_probe_tip. The genuinely new
  content for a brick is taper angle as a single printed parameter that sets bend
  curvature and gripping force in opposite directions, plus the narrow-opening retrieval
  demonstration. No dimensions, materials or process in the abstract, so both evidence
  lists empty and bio_scale_mm is an order-of-magnitude octopus arm figure, not a
  source value; print_scale_mm caps at the 150 mm print window. Vacuum ducts through
  a tapered printed body are the hard part, hence 0.6 rather than higher.'
provenance:
  query: tapered soft finger narrow gap grasping
  seed: c010
  source: s2
  worker: c010
  batch: 2
---

# Tapered octopus arm with suckers

Organism: Octopoda (octopus arms); inter-species variation in arm taper angle.

Structure. An octopus arm is a cone, thickest at the shoulder and thinning toward the tip, with suckers set along its length. The source reproduces this as a conical fluidic body instead of the usual cylindrical actuator, with vacuum-actuated suckers built into it.

Function. One tapered arm can catch prey of very different shapes and sizes and can be pushed through an opening too tight for a uniform limb, then pull the object back out. In the robot the same cone gives a chosen bend curvature and retrieves objects through narrow openings.

Mechanism. Bending curvature varies inversely with taper angle while applied bending force varies directly with it, so the cone's slope alone trades reach against force with no change of material or chamber. The conical body is more flexible than a cylindrical counterpart, so more of its surface conforms to the object. Suckers added along the taper raise gripping power and need significantly larger forces to be detached from flat and curved surfaces alike.

Scale: organism 80 to 300 mm; proposed brick 60 to 150 mm.

References:
- Octopus Arm-Inspired Tapered Soft Actuators with Suckers for Improved Grasping (2020), doi:10.1089/soro.2019.0082

Notes. Class: corner and gap reach; this is the seed's own query concept. Abstract only, no text file supplied. Overlaps: brick taper, blk_log_spiral and blk_tapered_backbone_curling_to_log_spiral (those record the spiral curling taper, this one the straight conical taper angle as a curvature-and-force knob); sucker part overlaps brick pad_plain alternatives blk_octopus_sucker_passive_suction_pad, _doming_adhesion_pad, _wet_adhesion_dome_array; wedged insertion overlaps blk_crevice_wedging_tapered_probe_tip. The genuinely new content for a brick is taper angle as a single printed parameter that sets bend curvature and gripping force in opposite directions, plus the narrow-opening retrieval demonstration. No dimensions, materials or process in the abstract, so both evidence lists empty and bio_scale_mm is an order-of-magnitude octopus arm figure, not a source value; print_scale_mm caps at the 150 mm print window. Vacuum ducts through a tapered printed body are the hard part, hence 0.6 rather than higher.
