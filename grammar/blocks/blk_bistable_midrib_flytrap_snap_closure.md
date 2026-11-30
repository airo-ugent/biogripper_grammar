---
id: blk_bistable_midrib_flytrap_snap_closure
name: Bistable midrib flytrap snap closure
organism: Dionaea muscipula (Venus flytrap), hyperbolic trap lobes and the midrib
  joining them
structure: Two negatively curved (hyperbolic) artificial leaves plus a stiffer artificial
  midrib, both antisymmetric laminated carbon-fibre-reinforced prepreg, driven from
  behind by soft fibre-reinforced bending actuators.
function: Widens the capture range to 180 degrees while making closure much faster
  at low working pressure, with a demonstrated grasping capability.
mechanism: The antisymmetric laminate has two stable curvatures described by a two-parameter
  model. The bending actuators rotate the leaves slowly until the midrib inverts to
  its second stable curvature, and that curvature change releases stored elastic energy
  as a 52 ms snap. Critical trigger force and tip force couple leaf/midrib to actuator,
  letting actuator dimensions be optimised to cut working pressure.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: snap_time_ms
  min: 52
  max: 52
  unit: ms
  note: measured closure time once the artificial midrib is introduced
- name: capture_range_deg
  min: 180
  max: 180
  unit: deg
  note: closure range with the bistable midrib
- name: biological_closure_ms
  min: 100
  max: 500
  unit: ms
  note: plant reference quoted in the same abstract
- name: working_pressure
  min: null
  max: null
  unit: kPa
  note: described as low and further reduced by the optimisation framework; value
    not in the abstract
- name: critical_trigger_force
  min: null
  max: null
  unit: N
  note: coupling quantity introduced by the source; magnitude not in the abstract
- name: tip_force
  min: null
  max: null
  unit: N
  note: second coupling quantity; magnitude not in the abstract
- name: laminate_layup
  min: null
  max: null
  unit: null
  note: antisymmetric lay-up produces the second stable curvature; ply angles not
    in the abstract
references:
- doi: 10.3390/biomimetics8020181
  arxiv: null
  title: Design of a Bistable Artificial Venus Flytrap Actuated by Low Pressure with
    Larger Capture Range and Faster Responsiveness
  year: 2023
  resolved: true
tags:
- capture
- grasp
- lock
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: sibling of tip_bistable (flytrap snap) with a measured snap time,
  which is why it earns a card under the brief''s snap rule; the transferable part
  is a SEPARATE stiff bistable element (midrib) rather than a snapping lobe of one
  material. Abstract read only. No printing process named for the CFRP leaves or the
  actuators (prepreg is cured, not deposited), so both evidence lists are empty. FDM
  hypothesis to test: print the midrib as a thin PETG or CF-nylon strip with an asymmetric
  wall (one-sided raster or one-sided dense skin mimicking the antisymmetric lay-up)
  clipped between two TPU 95A lobes, driven by a printed fibre-reinforced chamber;
  that hybrid is why confidence is 0.55 and not the 0.75 of the all-TPE lobe. bio_scale_mm
  comes from the companion flytrap papers, not this source, which gives no plant dimensions.'
provenance:
  query: Venus flytrap inspired 3D printed gripper
  seed: c029
  source: openalex
  worker: c029
  batch: 4
---

# Bistable midrib flytrap snap closure

Organism: Dionaea muscipula (Venus flytrap), hyperbolic trap lobes and the midrib joining them.

Structure. Two negatively curved (hyperbolic) artificial leaves plus a stiffer artificial midrib, both antisymmetric laminated carbon-fibre-reinforced prepreg, driven from behind by soft fibre-reinforced bending actuators.

Function. Widens the capture range to 180 degrees while making closure much faster at low working pressure, with a demonstrated grasping capability.

Mechanism. The antisymmetric laminate has two stable curvatures described by a two-parameter model. The bending actuators rotate the leaves slowly until the midrib inverts to its second stable curvature, and that curvature change releases stored elastic energy as a 52 ms snap. Critical trigger force and tip force couple leaf/midrib to actuator, letting actuator dimensions be optimised to cut working pressure.

Scale: organism 20 to 45 mm; proposed brick 50 to 90 mm.

References:
- Design of a Bistable Artificial Venus Flytrap Actuated by Low Pressure with Larger Capture Range and Faster Responsiveness (2023), doi:10.3390/biomimetics8020181

Notes. OVERLAP: sibling of tip_bistable (flytrap snap) with a measured snap time, which is why it earns a card under the brief's snap rule; the transferable part is a SEPARATE stiff bistable element (midrib) rather than a snapping lobe of one material. Abstract read only. No printing process named for the CFRP leaves or the actuators (prepreg is cured, not deposited), so both evidence lists are empty. FDM hypothesis to test: print the midrib as a thin PETG or CF-nylon strip with an asymmetric wall (one-sided raster or one-sided dense skin mimicking the antisymmetric lay-up) clipped between two TPU 95A lobes, driven by a printed fibre-reinforced chamber; that hybrid is why confidence is 0.55 and not the 0.75 of the all-TPE lobe. bio_scale_mm comes from the companion flytrap papers, not this source, which gives no plant dimensions.
