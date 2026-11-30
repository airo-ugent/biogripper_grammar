---
id: blk_parallel_myoseptal_bands_as_tendon
name: Parallel myoseptal bands as tendon guides
organism: Hippocampus (seahorses), conical comparison in pipefishes and pipehorses
structure: The caudal muscle is divided into blocks by connective-tissue sheets, the
  myosepta, which insert on the dermal skeleton along the ventral hemal spines and
  the anteroposteriorly thickened lateral processes. In seahorses these sheets run
  parallel to the tail axis, whereas pipefish and pipehorses keep the ancestral conical
  arrangement.
function: The sheets transmit muscle shortening into segmental bending of an armoured
  tail and keep the muscle blocks in register while the chain curls around a perch.
mechanism: 'Sheet orientation decides the direction each block loads the skeleton
  and how far that load spreads: parallel sheets load the adjacent segments along
  the axis and can slide over one another instead of bulging, while conical sheets
  spread the same contraction over the whole ring. Neutens 2014 is explicit that the
  parallel arrangement is a seahorse apomorphy and not a necessity for grasping, since
  prehensile pipehorses grasp with conical sheets, so the two arrangements are alternative
  force-routing solutions.'
bio_scale_mm:
- 22.0
- 382.0
print_scale_mm:
- 4.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
parameters:
- name: band_angle_to_axis_deg
  min: 0
  max: 70
  unit: deg
  note: 0 = parallel as in seahorses, roughly 45-70 = conical as in pipefish and pipehorses;
    the sources do not publish measured angles
- name: bands_per_segment
  min: 1
  max: 3
  unit: null
  note: one band per vertebral segment at minimum; sub-segment banding is a design
    choice
- name: band_spacing_mm
  min: 3.0
  max: 12.0
  unit: mm
  note: design range tied to segment pitch
- name: band_thickness_mm
  min: 0.8
  max: 2.4
  unit: mm
  note: design value; thin printed sheets need at least two perimeters
- name: anchor_process_length_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: hemal spine or lateral process the band is tied to, varied along the tail
references:
- doi: 10.1111/joa.12181
  arxiv: null
  title: 'Grasping convergent evolution in syngnathids: a unique tale of tails'
  year: 2014
  resolved: true
- doi: 10.1016/j.zool.2016.11.002
  arxiv: null
  title: 'Prehensile and non-prehensile tails among syngnathid fishes: what''s the
    difference?'
  year: 2016
  resolved: true
tags:
- wrap
- stiffen
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Best current candidate for a source card for the registry brick route (family
  tendon, biology ''intersegmental muscle bands'', status available, no source card).
  Caveat carried from the source itself: the parallel band arrangement is not required
  for grasping, so a template should read this as a tendon-routing and bulging-resistance
  pattern, not as a functional requirement. Evidence is from the 2014 abstract only
  (histological sectioning, muCT, phase-contrast synchrotron, virtual 3D reconstruction);
  nothing was printed in either source, so confidence is the lowest of the batch at
  0.55 - printing 0.8-2.4 mm internal sheets that still slide in one TPU part is the
  unproven step. bio_scale_mm 22-382 mm is Table 1 total length from Neutens 2016;
  a single myoseptal band is a sub-segment feature and no band dimension is reported
  - print_scale_mm 4-30 mm is the segment-scale insert it would become.'
provenance:
  query: prehensile tail biomechanics grasping
  seed: s001
  source: openalex
  worker: s001
  batch: 1
---

# Parallel myoseptal bands as tendon guides

Organism: Hippocampus (seahorses), conical comparison in pipefishes and pipehorses.

Structure. The caudal muscle is divided into blocks by connective-tissue sheets, the myosepta, which insert on the dermal skeleton along the ventral hemal spines and the anteroposteriorly thickened lateral processes. In seahorses these sheets run parallel to the tail axis, whereas pipefish and pipehorses keep the ancestral conical arrangement.

Function. The sheets transmit muscle shortening into segmental bending of an armoured tail and keep the muscle blocks in register while the chain curls around a perch.

Mechanism. Sheet orientation decides the direction each block loads the skeleton and how far that load spreads: parallel sheets load the adjacent segments along the axis and can slide over one another instead of bulging, while conical sheets spread the same contraction over the whole ring. Neutens 2014 is explicit that the parallel arrangement is a seahorse apomorphy and not a necessity for grasping, since prehensile pipehorses grasp with conical sheets, so the two arrangements are alternative force-routing solutions.

Scale: organism 22 to 382 mm; proposed brick 4 to 30 mm.

References:
- Grasping convergent evolution in syngnathids: a unique tale of tails (2014), doi:10.1111/joa.12181
- Prehensile and non-prehensile tails among syngnathid fishes: what's the difference? (2016), doi:10.1016/j.zool.2016.11.002

Notes. Best current candidate for a source card for the registry brick route (family tendon, biology 'intersegmental muscle bands', status available, no source card). Caveat carried from the source itself: the parallel band arrangement is not required for grasping, so a template should read this as a tendon-routing and bulging-resistance pattern, not as a functional requirement. Evidence is from the 2014 abstract only (histological sectioning, muCT, phase-contrast synchrotron, virtual 3D reconstruction); nothing was printed in either source, so confidence is the lowest of the batch at 0.55 - printing 0.8-2.4 mm internal sheets that still slide in one TPU part is the unproven step. bio_scale_mm 22-382 mm is Table 1 total length from Neutens 2016; a single myoseptal band is a sub-segment feature and no band dimension is reported - print_scale_mm 4-30 mm is the segment-scale insert it would become.
