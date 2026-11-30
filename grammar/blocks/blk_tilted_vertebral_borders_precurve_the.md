---
id: blk_tilted_vertebral_borders_precurve_the
name: Tilted vertebral borders precurve the chain
organism: Hippocampus and pipehorses (Syngnathidae)
structure: Caudal vertebrae are amphicoelous with a well-developed neural arch and
  anteroposteriorly thickened lateral processes, and the posterior articular border
  of each body is inclined against the anterior border, the inclination, hemal-spine
  length and hemal-spine orientation all changing along the tail. Along the same axis
  the dermal plates change shape from rectangular at the anterior end to square at
  the posterior end.
function: The tail rests in a ventrally curled pose instead of straight, and at maximal
  bend its centreline approximates a golden spiral, so the animal begins a wrap already
  partly closed around a perch or grass stem.
mechanism: 'Each joint contributes a small fixed wedge angle and the angles accumulate,
  so curvature grows towards the tip while segment size shrinks: a graded precurve,
  not a uniform hinge. Non-prehensile pipefish instead show only a linear increase
  in curvature from front to back, and type-II pipehorses split the tail into a rigid
  anterior part and a flexible posterior part, so the gradient can be smooth or stepped.'
bio_scale_mm:
- 22.0
- 382.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: wedge_angle_deg
  min: 1.5
  max: 8.0
  unit: deg
  note: per-joint inclination of posterior against anterior vertebral border; design
    range, the source reports the anterior-to-posterior trend only
- name: taper_ratio
  min: 0.6
  max: 0.95
  unit: null
  note: 'segment size decrease towards the tip (source: marked size decrease; maximal-bend
    shape approximates a golden spiral)'
- name: segments
  min: 4
  max: 10
  unit: null
  note: count; with wedge_angle it sets the rest curl
- name: rest_curl_deg
  min: 60
  max: 400
  unit: deg
  note: design range from accumulating the per-joint wedge; no value in the sources
- name: plate_aspect
  min: 1.0
  max: 1.6
  unit: null
  note: rectangular anterior plates (aspect above 1) grading to square distal plates,
    per the abstract
- name: rigid_front_segments
  min: 0
  max: 3
  unit: null
  note: 'type-II pipehorse condition: stiff anterior part plus flexible posterior
    part'
- name: hemal_spine_length_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: ventral process whose length and orientation vary along prehensile tails;
    design range
references:
- doi: 10.1016/j.zool.2016.11.002
  arxiv: null
  title: 'Prehensile and non-prehensile tails among syngnathid fishes: what''s the
    difference?'
  year: 2016
  resolved: true
- doi: 10.1111/joa.12181
  arxiv: null
  title: 'Grasping convergent evolution in syngnathids: a unique tale of tails'
  year: 2014
  resolved: true
tags:
- wrap
- grasp
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: high with blk_log_spiral and the taper brick, which already carry
  FDM evidence (SpiRobs eTPU-95A, tapered TPU backbone). The distinct contribution
  here is a per-joint wedge-angle parameter that the taper and log_spiral cards do
  not have - size taper alone does not set a rest curl - plus the stepped variant
  (rigid front, flexible rear). Suggest the curator treat this as parameter evidence
  for log_spiral/taper, not a new brick. The inclination-angle finding is reported
  by Neutens 2016 as summarising Bruner and Bartolino 2008 (single Hippocampus hippocampus
  specimen, seven 2D landmarks); I did not read that 2008 paper, so it is not a reference
  and its numbers are not quoted. bio_scale_mm is Table 1 total length again (22-382
  mm), not a tail length. print_scale_mm 40-150 mm is one wrapping finger spanning
  the batch-1 targets (convex pipe, petri-dish rim, concave bowl) at a 4-14 mm segment
  pitch. confidence 0.75: a precurved tendon chain is a routinely printed part; the
  unproven step is holding a 1.5-8 deg per-joint wedge at 4-14 mm pitch in FDM. No
  print evidence in these sources.'
provenance:
  query: prehensile tail biomechanics grasping
  seed: s001
  source: openalex
  worker: s001
  batch: 1
---

# Tilted vertebral borders precurve the chain

Organism: Hippocampus and pipehorses (Syngnathidae).

Structure. Caudal vertebrae are amphicoelous with a well-developed neural arch and anteroposteriorly thickened lateral processes, and the posterior articular border of each body is inclined against the anterior border, the inclination, hemal-spine length and hemal-spine orientation all changing along the tail. Along the same axis the dermal plates change shape from rectangular at the anterior end to square at the posterior end.

Function. The tail rests in a ventrally curled pose instead of straight, and at maximal bend its centreline approximates a golden spiral, so the animal begins a wrap already partly closed around a perch or grass stem.

Mechanism. Each joint contributes a small fixed wedge angle and the angles accumulate, so curvature grows towards the tip while segment size shrinks: a graded precurve, not a uniform hinge. Non-prehensile pipefish instead show only a linear increase in curvature from front to back, and type-II pipehorses split the tail into a rigid anterior part and a flexible posterior part, so the gradient can be smooth or stepped.

Scale: organism 22 to 382 mm; proposed brick 40 to 150 mm.

References:
- Prehensile and non-prehensile tails among syngnathid fishes: what's the difference? (2016), doi:10.1016/j.zool.2016.11.002
- Grasping convergent evolution in syngnathids: a unique tale of tails (2014), doi:10.1111/joa.12181

Notes. OVERLAP: high with blk_log_spiral and the taper brick, which already carry FDM evidence (SpiRobs eTPU-95A, tapered TPU backbone). The distinct contribution here is a per-joint wedge-angle parameter that the taper and log_spiral cards do not have - size taper alone does not set a rest curl - plus the stepped variant (rigid front, flexible rear). Suggest the curator treat this as parameter evidence for log_spiral/taper, not a new brick. The inclination-angle finding is reported by Neutens 2016 as summarising Bruner and Bartolino 2008 (single Hippocampus hippocampus specimen, seven 2D landmarks); I did not read that 2008 paper, so it is not a reference and its numbers are not quoted. bio_scale_mm is Table 1 total length again (22-382 mm), not a tail length. print_scale_mm 40-150 mm is one wrapping finger spanning the batch-1 targets (convex pipe, petri-dish rim, concave bowl) at a 4-14 mm segment pitch. confidence 0.75: a precurved tendon chain is a routinely printed part; the unproven step is holding a 1.5-8 deg per-joint wedge at 4-14 mm pitch in FDM. No print evidence in these sources.
