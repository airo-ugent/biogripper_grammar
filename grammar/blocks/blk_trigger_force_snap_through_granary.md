---
id: blk_trigger_force_snap_through_granary
name: Trigger-force snap-through granary finger
organism: 'none (granary soft gripper: chamber palm, palm cap and three compliant
  fingers)'
structure: A granary-shaped soft gripper whose three finger walls each carry a 3-dimensional
  snap-through bistable mechanism, so a finger has two stable shapes separated by
  a buckling barrier, mounted on a chambered palm with a removable cap.
function: 'A grasping brick with no controller and no electronics: contact at the
  finger''s trigger position with sufficient force makes that finger snap, which both
  initiates the grasp and latches it, and the transition itself reports that a threshold
  force was reached. The same body can envelope, pinch or cage, and holds objects
  through external disturbance.'
mechanism: The object's contact force supplies the work that pushes the pre-buckled
  wall over its snap-through energy barrier; past the limit point the finger jumps
  to the second stable shape and stays there, so hold force comes from the bistable
  geometry rather than continuous input. The threshold is set by the wall's initial
  curvature and thickness, which is why the authors describe sensing and actuation
  as purely passive and mechanical.
bio_scale_mm:
- 10.0
- 80.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence:
- GSG gripper built by integrated mould technology (a cast/moulded elastomer part;
  polymer, mould process and printer not stated in the abstract read) (Dong 2021)
actuation:
- passive
- host_jaw
parameters:
- name: finger_length_mm
  min: 25
  max: 80
  unit: mm
  note: proposal sized to the library palm (finger spacing 20-62 mm); source dimensions
    not in the abstract
- name: finger_wall_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposal; wall thickness is the main lever on trigger force
- name: bistable_arch_rise_mm
  min: 1
  max: 8
  unit: mm
  note: proposal; rise sets the snap-through energy barrier and the force threshold
- name: trigger_position_pct_of_finger_length
  min: 30
  max: 80
  unit: '%'
  note: the trigger point along the finger; abstract says grasping starts once the
    trigger position is touched
- name: snap_deflection_deg
  min: 10
  max: 60
  unit: deg
  note: proposal; angular travel between the two stable finger shapes
- name: finger_count
  min: 3
  max: 3
  unit: count
  note: source gripper has three fingers
references:
- doi: null
  arxiv: '2111.04046'
  title: 'GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional
    Snap-Through Structure'
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- lock
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract only for this hit - no text_file was provided, so NO snap force,
  NO snap time and NO finger dimension is quoted and the parameter rows are my proposals,
  not source values; the finite-element and grasping results behind the paper''s threshold
  claims need a full-text pass before this becomes a brick. Fabrication is described
  as ''integrated mould technology'', which is casting/moulding, so under the batch
  rule it goes to other_print_evidence and the FDM column stays empty - do not read
  filament printing into it. Overlap: distinct from the excluded snap-through spherical
  rim gripper (a rim-latched spherical shell) and sea-anemone bistable pin dome (a
  pin-loaded dome) in that the trigger here is a contact FORCE at a point on a finger
  rather than a displacement or a rim load, and it doubles as mechanical force sensing;
  nearest library bricks are tip_bistable (snap pinch for cloth) and intervertebral
  (a passive mechanical lock) - this adds the force-threshold trigger and the ''the
  snap event is the sensor'' idea, which neither carries. Two of the four snap mechanisms
  the brief excludes are grippers, so flag this card''s overlap honestly rather than
  assume novelty: the specific new claim is enveloping + pinching + caging in one
  bistable body with purely passive force sensing. Confidence is low because there
  is no printed evidence and the geometry is unquantified.'
provenance:
  query: snap-through actuator
  seed: s002
  source: arxiv
  worker: s002
  batch: 4
---

# Trigger-force snap-through granary finger

Organism: none (granary soft gripper: chamber palm, palm cap and three compliant fingers).

Structure. A granary-shaped soft gripper whose three finger walls each carry a 3-dimensional snap-through bistable mechanism, so a finger has two stable shapes separated by a buckling barrier, mounted on a chambered palm with a removable cap.

Function. A grasping brick with no controller and no electronics: contact at the finger's trigger position with sufficient force makes that finger snap, which both initiates the grasp and latches it, and the transition itself reports that a threshold force was reached. The same body can envelope, pinch or cage, and holds objects through external disturbance.

Mechanism. The object's contact force supplies the work that pushes the pre-buckled wall over its snap-through energy barrier; past the limit point the finger jumps to the second stable shape and stays there, so hold force comes from the bistable geometry rather than continuous input. The threshold is set by the wall's initial curvature and thickness, which is why the authors describe sensing and actuation as purely passive and mechanical.

Scale: organism 10 to 80 mm; proposed brick 25 to 90 mm.

Other print evidence (not FDM):
- GSG gripper built by integrated mould technology (a cast/moulded elastomer part; polymer, mould process and printer not stated in the abstract read) (Dong 2021)

References:
- GSG: A Granary Soft Gripper with Mechanical Force Sensing via 3-Dimensional Snap-Through Structure (2021), arXiv:2111.04046

Notes. Abstract only for this hit - no text_file was provided, so NO snap force, NO snap time and NO finger dimension is quoted and the parameter rows are my proposals, not source values; the finite-element and grasping results behind the paper's threshold claims need a full-text pass before this becomes a brick. Fabrication is described as 'integrated mould technology', which is casting/moulding, so under the batch rule it goes to other_print_evidence and the FDM column stays empty - do not read filament printing into it. Overlap: distinct from the excluded snap-through spherical rim gripper (a rim-latched spherical shell) and sea-anemone bistable pin dome (a pin-loaded dome) in that the trigger here is a contact FORCE at a point on a finger rather than a displacement or a rim load, and it doubles as mechanical force sensing; nearest library bricks are tip_bistable (snap pinch for cloth) and intervertebral (a passive mechanical lock) - this adds the force-threshold trigger and the 'the snap event is the sensor' idea, which neither carries. Two of the four snap mechanisms the brief excludes are grippers, so flag this card's overlap honestly rather than assume novelty: the specific new claim is enveloping + pinching + caging in one bistable body with purely passive force sensing. Confidence is low because there is no printed evidence and the geometry is unquantified.
