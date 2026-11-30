---
id: blk_bistable_clamped_arch_snap_timing
name: Bistable clamped-arch snap timing
organism: none (bistable buckled arch strip, both ends clamped at set angles)
structure: A thin flat strip (PET or stainless shim) whose ends are gripped at an
  inclination angle and pushed together until it buckles into an arch with two stable
  shapes, natural and inverted. Holding one end horizontal instead of both angled
  converts the instability from a subcritical pitchfork to a saddle-node, so the inverted
  state ceases to exist rather than going unstable.
function: 'The timing element of a snap ribbon: stores energy under slow jaw closure
  and returns it in one jump, with the jump duration set by how far past the threshold
  the strip is taken. The sources invoke the same arch geometry for Venus flytrap
  lobe closure and hummingbird beak snap.'
mechanism: 'Releasing an inverted arch held at an end-shortening just past the fold
  leaves it near the ghost of the vanished equilibrium: midpoint displacement grows
  quadratically in time (ballistic, not exponential) and snap-through time rises steeply
  as distance to the bifurcation vanishes, i.e. inertial critical slowing down with
  no dissipation. One dimensionless control parameter, clamp angle over the angle
  imposed by inextensional confinement, collapses snapping times across materials,
  lengths and thicknesses onto a master curve. Far past the transition the snap time
  falls back to the characteristic elastic timescale set by bending inertia.'
bio_scale_mm:
- 30.0
- 150.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: end_shortening_ratio_delta_over_L
  min: 0.05
  max: 0.3
  unit: '-'
  note: bistability needs a 'large enough' end-shortening; no number in source, band
    proposed for PETG/PLA
- name: overshoot_past_saddle_node
  min: 0
  max: 0.2
  unit: '-'
  note: fraction of the bistable window past the fold; this is the timing knob, 0
    = very slow
- name: clamp_angle_deg
  min: 5
  max: 40
  unit: deg
  note: proposed; one end at 0 deg selects the saddle-node route over the pitchfork
    route
- name: strip_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed fingertip-to-finger ribbon
- name: strip_thickness_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed; 1-2 perimeters, buckles rather than crushes
- name: strip_width_mm
  min: 8
  max: 25
  unit: mm
  note: proposed; compression is load per unit width
- name: slenderness_L_over_h
  min: 60
  max: 300
  unit: '-'
  note: proposed; keep in the Euler-beam bending regime
- name: snap_time_ms
  min: null
  max: null
  unit: ms
  note: source defines it as time to first vibration peak, mean of 3 runs; no value
    transcribable, see notes
references:
- doi: 10.1038/nphys3915
  arxiv: null
  title: Critical slowing down in purely elastic 'snap-through' instabilities
  year: 2016
  resolved: true
- doi: 10.1016/j.jmps.2021.104386
  arxiv: null
  title: Delayed bifurcation in elastic snap-through instabilities
  year: 2021
  resolved: true
tags:
- lock
- stiffen
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: restates tip_bistable geometry but adds the snap-time law versus
  distance past the fold, which no existing brick carries. None of the four excluded
  snap mechanisms is re-carded. MEASURED VALUES: none. The extracted arXiv text (1609.03809v2)
  dropped every inline numeral and equation symbol, so L, h, the snapping threshold
  and the ms snap times are lost; surviving results are qualitative (ballistic t-squared
  midpoint growth, snap-time divergence approaching the fold, master-curve collapse
  for PET and steel shim, snap time = time to first vibration peak averaged over 3
  runs). bio_scale_mm is my estimate of the bench specimen scale, not a source number;
  print_scale_mm is my proposal. Confidence 0.8: bistable arches print trivially in
  PETG/PLA, the timing law needs re-measurement per printer.'
provenance:
  query: snap-through time bistable strip dynamics
  seed: s012
  source: openalex
  worker: s012
  batch: 4
---

# Bistable clamped-arch snap timing

Organism: none (bistable buckled arch strip, both ends clamped at set angles).

Structure. A thin flat strip (PET or stainless shim) whose ends are gripped at an inclination angle and pushed together until it buckles into an arch with two stable shapes, natural and inverted. Holding one end horizontal instead of both angled converts the instability from a subcritical pitchfork to a saddle-node, so the inverted state ceases to exist rather than going unstable.

Function. The timing element of a snap ribbon: stores energy under slow jaw closure and returns it in one jump, with the jump duration set by how far past the threshold the strip is taken. The sources invoke the same arch geometry for Venus flytrap lobe closure and hummingbird beak snap.

Mechanism. Releasing an inverted arch held at an end-shortening just past the fold leaves it near the ghost of the vanished equilibrium: midpoint displacement grows quadratically in time (ballistic, not exponential) and snap-through time rises steeply as distance to the bifurcation vanishes, i.e. inertial critical slowing down with no dissipation. One dimensionless control parameter, clamp angle over the angle imposed by inextensional confinement, collapses snapping times across materials, lengths and thicknesses onto a master curve. Far past the transition the snap time falls back to the characteristic elastic timescale set by bending inertia.

Scale: organism 30 to 150 mm; proposed brick 40 to 120 mm.

References:
- Critical slowing down in purely elastic 'snap-through' instabilities (2016), doi:10.1038/nphys3915
- Delayed bifurcation in elastic snap-through instabilities (2021), doi:10.1016/j.jmps.2021.104386

Notes. OVERLAP: restates tip_bistable geometry but adds the snap-time law versus distance past the fold, which no existing brick carries. None of the four excluded snap mechanisms is re-carded. MEASURED VALUES: none. The extracted arXiv text (1609.03809v2) dropped every inline numeral and equation symbol, so L, h, the snapping threshold and the ms snap times are lost; surviving results are qualitative (ballistic t-squared midpoint growth, snap-time divergence approaching the fold, master-curve collapse for PET and steel shim, snap time = time to first vibration peak averaged over 3 runs). bio_scale_mm is my estimate of the bench specimen scale, not a source number; print_scale_mm is my proposal. Confidence 0.8: bistable arches print trivially in PETG/PLA, the timing law needs re-measurement per printer.
