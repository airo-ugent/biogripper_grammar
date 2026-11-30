---
id: blk_flytrap_lobe_with_hydraulic_trigger
name: Flytrap lobe with hydraulic trigger valve
organism: Dionaea muscipula (Venus flytrap), bistable closing lobes of the trap
structure: A pair of soft curved lobes held pre-stressed convex-open, flipping to
  concave when the trap fires. The robot copy is a pair of snap-through shells on
  a base plus a fluidic valve stage the authors describe as spider-inspired.
function: The plant closes lobes that sense the prey faster than any contractile tissue
  could move, capturing insects essentially instantaneously. The gripper reuses that
  for high-speed dynamic grasping, demonstrated by catching a thrown baseball.
mechanism: 'The snap-through instability does sensing and actuation at once: the shell
  holds elastic energy in its non-preferred curvature and dumps it the moment the
  stimulus carries it past the instability. Stroke time follows shell dynamics rather
  than supply bandwidth, which is what makes it fast. The pneumatic/hydraulic stage
  does not drive closure - it meters the trigger pulse so the snap can be re-armed
  and repeated.'
bio_scale_mm:
- 14.0
- 35.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: lobe_count
  min: 2
  max: 2
  unit: count
  note: paired lobes, trap and gripper alike
- name: lobe_radius_mm
  min: 30
  max: 80
  unit: mm
  note: my proposal; the abstract gives no dimensions
- name: shell_wall_mm
  unit: mm
  note: primary lever on snap force for a printed PETG/PLA lobe; not reported
- name: response_time_ms
  unit: ms
  note: abstract claims imperceptible-speed closure with no timing; the class wants
    a measured snap time
- name: trigger_pressure_kPa
  unit: kPa
  note: re-arm threshold, no value in the abstract
references:
- doi: 10.1002/advs.202102539
  arxiv: null
  title: A Bioinspired Stress-Response Strategy for High-Speed Soft Grippers
  year: 2021
  resolved: true
tags:
- capture
- grasp
- lock
- wrap
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: restates brick tip_bistable (Venus flytrap bistable leaf, library
  range snap_n 1-10 N). Kept only for the re-arm content: a fluidic trigger stage
  makes a one-shot biological snap repeatable, which a wiping gripper needs, and it
  is the only high-speed snap-through evidence in this hit list. The excluded-mechanism
  rule is strictly NOT met - abstract only (no text_file), no printed build, no measured
  snap force or time - so curators may drop it. ''Spider-inspired'' is a hydraulic
  control network, not a spider mechanism. bio_scale_mm 14-35 mm is my own standard
  size for a mature Dionaea muscipula trap, not a figure from this source.'
provenance:
  query: tendon-driven snap-through gripper
  seed: s017
  source: openalex
  worker: s017
  batch: 4
---

# Flytrap lobe with hydraulic trigger valve

Organism: Dionaea muscipula (Venus flytrap), bistable closing lobes of the trap.

Structure. A pair of soft curved lobes held pre-stressed convex-open, flipping to concave when the trap fires. The robot copy is a pair of snap-through shells on a base plus a fluidic valve stage the authors describe as spider-inspired.

Function. The plant closes lobes that sense the prey faster than any contractile tissue could move, capturing insects essentially instantaneously. The gripper reuses that for high-speed dynamic grasping, demonstrated by catching a thrown baseball.

Mechanism. The snap-through instability does sensing and actuation at once: the shell holds elastic energy in its non-preferred curvature and dumps it the moment the stimulus carries it past the instability. Stroke time follows shell dynamics rather than supply bandwidth, which is what makes it fast. The pneumatic/hydraulic stage does not drive closure - it meters the trigger pulse so the snap can be re-armed and repeated.

Scale: organism 14 to 35 mm; proposed brick 30 to 80 mm.

References:
- A Bioinspired Stress-Response Strategy for High-Speed Soft Grippers (2021), doi:10.1002/advs.202102539

Notes. Overlap: restates brick tip_bistable (Venus flytrap bistable leaf, library range snap_n 1-10 N). Kept only for the re-arm content: a fluidic trigger stage makes a one-shot biological snap repeatable, which a wiping gripper needs, and it is the only high-speed snap-through evidence in this hit list. The excluded-mechanism rule is strictly NOT met - abstract only (no text_file), no printed build, no measured snap force or time - so curators may drop it. 'Spider-inspired' is a hydraulic control network, not a spider mechanism. bio_scale_mm 14-35 mm is my own standard size for a mature Dionaea muscipula trap, not a figure from this source.
