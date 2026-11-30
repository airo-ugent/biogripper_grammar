---
id: blk_slender_high_aspect_probing_bill
name: Slender high-aspect probing bill
organism: Tidal-marsh sparrows (10 convergent Passerellidae taxa; the source names
  no genera)
structure: 'The whole bill: an elongated, narrowed rhinotheca of two mandibles over
  light bony struts, with length increased and width reduced relative to body mass.
  Ten independent tidal-marsh taxa converged on the same proportion, so the shape
  is a strong selection target rather than a lineage quirk.'
function: It lets the bird push into sediment cracks and marsh crevices to capture
  invertebrates that a short deep seed-crushing bill cannot reach, and accompanies
  a diet shift toward invertebrates. The parallelism across ten taxa is the evidence
  that crevice foraging, not allometry, drives the shape.
mechanism: 'Entry is set by cross-section width and reach by length, so a slim long
  cantilever gets into a narrow gap and still bottoms out at depth. The price is bending
  and buckling stiffness, which is why bill geometry and material trade off against
  one another: the same mass is spent on a thin stiff shell rather than a deep crushing
  frame, and tip force capacity falls as the profile approaches a needle.'
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: probe_length_mm
  min: 15
  max: 90
  unit: mm
  note: Reach class; sets deepest crevice sampled. Design range, not a source value.
- name: tip_width_mm
  min: 2.5
  max: 12
  unit: mm
  note: Minimum gap the brick can enter; the thinner half of the sparrow result, reported
    only as a relative proportion.
- name: length_to_width_aspect_ratio
  min: 4
  max: 16
  unit: ratio
  note: The single number a template should sweep; birds move up this axis to reach
    deeper gaps.
- name: minor_to_major_axis_ratio
  min: 0.2
  max: 0.7
  unit: ratio
  note: Lens-shaped (laterally compressed) versus round section; compression buys
    depth reach for the same bending stiffness.
- name: taper_half_angle_deg
  min: 2
  max: 12
  unit: deg
  note: Leading-edge wedge angle that converts an axial push into gap spreading.
- name: shell_wall_thickness_mm
  min: 1.2
  max: 3.2
  unit: mm
  note: Two to five perimeters; thin stiff shell rather than solid rod, mirroring
    the bill's mass economics.
- name: apex_radius_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: Rounded rather than sharp so the tip finds rather than digs into the substrate.
references:
- doi: 10.1111/j.0014-3820.2005.tb01808.x
  arxiv: null
  title: 'A BIOGEOGRAPHIC PATTERN IN SPARROW BILL MORPHOLOGY: PARALLEL ADAPTATION
    TO TIDAL MARSHES'
  year: 2005
  resolved: true
- doi: 10.1242/jeb.245171
  arxiv: null
  title: Biomechanics illuminates form-function relationships in bird bills
  year: 2023
  resolved: true
- doi: 10.1098/rspb.2023.1387
  arxiv: null
  title: Ecological predictors of interspecific variation in bird bill and leg lengths
    on a global scale
  year: 2023
  resolved: true
tags:
- reach
- clean
- capture
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: closest existing is blk_crevice_wedging_tapered_probe_tip (earthworm,
  bricks.json line 1227) and the taper brick; this card adds the avian convergent
  evidence and the width-versus-length decomposition (aspect ratio and lateral compression
  as design axes) that the earthworm brick does not carry. Also adjacent to blk_low_mechanical_advantage_beak_pinch
  (line 2662). Doubt: none of the three sources gives absolute millimetre dimensions
  - the abstracts report only relative proportions (longer, thinner against body mass;
  invertivores have longer bills globally), so bio_scale_mm and every parameter value
  here is my own assumption for a small passerine bill and a cobot fingertip probe,
  not source data. No source printed anything, so both evidence lists are empty. The
  black oystercatcher thesis in the same hit set (10.14288/1.0101057) reports several
  hunting modes and above-average prey selection on a rocky shore but gives no bill
  geometry, so it is not cited here.'
provenance:
  query: bird bill probing crevices foraging morphology
  seed: c014
  source: openalex
  worker: c014
  batch: 2
---

# Slender high-aspect probing bill

Organism: Tidal-marsh sparrows (10 convergent Passerellidae taxa; the source names no genera).

Structure. The whole bill: an elongated, narrowed rhinotheca of two mandibles over light bony struts, with length increased and width reduced relative to body mass. Ten independent tidal-marsh taxa converged on the same proportion, so the shape is a strong selection target rather than a lineage quirk.

Function. It lets the bird push into sediment cracks and marsh crevices to capture invertebrates that a short deep seed-crushing bill cannot reach, and accompanies a diet shift toward invertebrates. The parallelism across ten taxa is the evidence that crevice foraging, not allometry, drives the shape.

Mechanism. Entry is set by cross-section width and reach by length, so a slim long cantilever gets into a narrow gap and still bottoms out at depth. The price is bending and buckling stiffness, which is why bill geometry and material trade off against one another: the same mass is spent on a thin stiff shell rather than a deep crushing frame, and tip force capacity falls as the profile approaches a needle.

Scale: organism 8 to 30 mm; proposed brick 20 to 90 mm.

References:
- A BIOGEOGRAPHIC PATTERN IN SPARROW BILL MORPHOLOGY: PARALLEL ADAPTATION TO TIDAL MARSHES (2005), doi:10.1111/j.0014-3820.2005.tb01808.x
- Biomechanics illuminates form-function relationships in bird bills (2023), doi:10.1242/jeb.245171
- Ecological predictors of interspecific variation in bird bill and leg lengths on a global scale (2023), doi:10.1098/rspb.2023.1387

Notes. Overlap: closest existing is blk_crevice_wedging_tapered_probe_tip (earthworm, bricks.json line 1227) and the taper brick; this card adds the avian convergent evidence and the width-versus-length decomposition (aspect ratio and lateral compression as design axes) that the earthworm brick does not carry. Also adjacent to blk_low_mechanical_advantage_beak_pinch (line 2662). Doubt: none of the three sources gives absolute millimetre dimensions - the abstracts report only relative proportions (longer, thinner against body mass; invertivores have longer bills globally), so bio_scale_mm and every parameter value here is my own assumption for a small passerine bill and a cobot fingertip probe, not source data. No source printed anything, so both evidence lists are empty. The black oystercatcher thesis in the same hit set (10.14288/1.0101057) reports several hunting modes and above-average prey selection on a rocky shore but gives no bill geometry, so it is not cited here.
