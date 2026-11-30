---
id: blk_rate_gated_snap_from_fast_clamp_rotation
name: Rate-gated snap from fast clamp rotation
organism: none (buckled strip with one stepper-driven clamp)
structure: A flat PET strip buckled sideways by end compression at strain epsilon,
  one end on a stepper-motor clamp that can be rotated and the other fixed; the rotation
  breaks the up/down symmetry of the two buckles until, at a critical angle, the more
  bent stable shape merges with an unstable one at a saddle-node.
function: 'A snap triggered by how fast you arrive, not how far: a deformation that
  never snaps quasi-statically does snap if reached quickly. Read as a brick this
  is a rate-selective tip, quiet under slow placement and snapping only on a fast
  wipe or scrape stroke, with the gate set by print geometry rather than electronics.'
mechanism: Throughout actuation the strip stays close to the instantaneous quasi-static
  equilibrium, so the kinetic energy accumulated while riding that branch follows
  from the actuation time alone; snapping occurs when it exceeds the elastic-energy
  barrier between the current shape and the unstable branch, yielding a critical actuation
  time well below the quasi-static snap angle with no fitting parameter. That threshold
  diverges as the target angle approaches the static one. Very near the fold the static
  branch itself moves ever faster for equal angle steps, a geometric boost, and with
  the least stable mode critically slowed down this catapults that mode, so slower
  actuation than the energy criterion predicts still snaps. Below the fundamental
  flexural period many modes are excited and neither criterion holds.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
- other
parameters:
- name: compressive_strain_epsilon
  min: 0.005
  max: 0.05
  unit: '-'
  note: source stays in the small-strain limit; its numeric range was stripped, band
    proposed
- name: target_clamp_angle_deg
  min: 5
  max: 30
  unit: deg
  note: always below the quasi-static critical angle; that is the point
- name: actuation_time_ms
  min: 10
  max: 5000
  unit: ms
  note: the gate; keep above the fundamental flexural period for the energy criterion
- name: angular_speed_deg_per_s
  min: 5
  max: 2000
  unit: deg/s
  note: linear ramp of clamp angle over the actuation time, as in the experiment
- name: fundamental_flexural_period_ms
  min: 10
  max: 300
  unit: ms
  note: lower bound on usable actuation time; set by L, bending rigidity and mass
    per unit length
- name: strip_thickness_mm
  min: 0.2
  max: 1.0
  unit: mm
  note: source used a thickness range that was stripped; proposed FDM band
- name: strip_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed
- name: strip_width_mm
  min: 6
  max: 20
  unit: mm
  note: proposed
references:
- doi: 10.48550/arxiv.2609.15914
  arxiv: null
  title: Dynamically triggered snap-through
  year: 2026
  resolved: true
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
- wipe
- scrape
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: new versus tip_bistable because the control variable is loading rate,
  not shape; the mechanism card for a velocity-gated snap ribbon. MEASURED VALUES:
  none transcribable. The arXiv text (2609.15914v1) lost all inline numerals, so PET
  Young''s modulus, Poisson ratio, length/width/thickness ranges, imposed strain,
  static critical angle, camera frame rate and the critical actuation times are absent.
  Surviving: the protocol (stepper-driven linear angle ramp, critical time bracketed
  by shortening it until snapping appears), the rescaled master curve, a Cosserat-rod
  critical angle slightly below the Euler-beam value, and a parameter-free WKB mode-amplitude
  fit. Liu-Gomez-Vella 2021 (abstract only; its text_file held only publisher metadata)
  is the mirror case, ramping end-shortening at constant rate DELAYS the snap to beyond
  the static value, with delay growing with loading rate and shrinking with external
  viscous damping. A printed brick must be tested both ways, too-fast snapping below
  threshold and ramped snapping above it; the pair brackets the design window. bio_scale_mm
  is my estimate.'
provenance:
  query: snap-through time bistable strip dynamics
  seed: s012
  source: openalex
  worker: s012
  batch: 4
---

# Rate-gated snap from fast clamp rotation

Organism: none (buckled strip with one stepper-driven clamp).

Structure. A flat PET strip buckled sideways by end compression at strain epsilon, one end on a stepper-motor clamp that can be rotated and the other fixed; the rotation breaks the up/down symmetry of the two buckles until, at a critical angle, the more bent stable shape merges with an unstable one at a saddle-node.

Function. A snap triggered by how fast you arrive, not how far: a deformation that never snaps quasi-statically does snap if reached quickly. Read as a brick this is a rate-selective tip, quiet under slow placement and snapping only on a fast wipe or scrape stroke, with the gate set by print geometry rather than electronics.

Mechanism. Throughout actuation the strip stays close to the instantaneous quasi-static equilibrium, so the kinetic energy accumulated while riding that branch follows from the actuation time alone; snapping occurs when it exceeds the elastic-energy barrier between the current shape and the unstable branch, yielding a critical actuation time well below the quasi-static snap angle with no fitting parameter. That threshold diverges as the target angle approaches the static one. Very near the fold the static branch itself moves ever faster for equal angle steps, a geometric boost, and with the least stable mode critically slowed down this catapults that mode, so slower actuation than the energy criterion predicts still snaps. Below the fundamental flexural period many modes are excited and neither criterion holds.

Scale: organism 20 to 100 mm; proposed brick 40 to 100 mm.

References:
- Dynamically triggered snap-through (2026), doi:10.48550/arxiv.2609.15914
- Critical slowing down in purely elastic 'snap-through' instabilities (2016), doi:10.1038/nphys3915
- Delayed bifurcation in elastic snap-through instabilities (2021), doi:10.1016/j.jmps.2021.104386

Notes. OVERLAP: new versus tip_bistable because the control variable is loading rate, not shape; the mechanism card for a velocity-gated snap ribbon. MEASURED VALUES: none transcribable. The arXiv text (2609.15914v1) lost all inline numerals, so PET Young's modulus, Poisson ratio, length/width/thickness ranges, imposed strain, static critical angle, camera frame rate and the critical actuation times are absent. Surviving: the protocol (stepper-driven linear angle ramp, critical time bracketed by shortening it until snapping appears), the rescaled master curve, a Cosserat-rod critical angle slightly below the Euler-beam value, and a parameter-free WKB mode-amplitude fit. Liu-Gomez-Vella 2021 (abstract only; its text_file held only publisher metadata) is the mirror case, ramping end-shortening at constant rate DELAYS the snap to beyond the static value, with delay growing with loading rate and shrinking with external viscous damping. A printed brick must be tested both ways, too-fast snapping below threshold and ramped snapping above it; the pair brackets the design window. bio_scale_mm is my estimate.
