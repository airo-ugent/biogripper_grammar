---
id: blk_rate_gated_snap_through_of_a_buckled
name: Rate-gated snap-through of a buckled strip
organism: none (double-clamped buckled strip, one clamp rotated by a stepper motor)
structure: A flat slender strip, initially laid horizontal and made to buckle up or
  down by shortening it between two parallel clamps, so the two buckled directions
  are energetically equivalent. One clamp is mounted on a stepper motor that rotates
  it through a set angle at a set angular speed while a high-speed camera records
  the strip.
function: Rotating the clamp breaks the up/down symmetry and walks the preferred buckled
  state toward a saddle-node bifurcation at which that state ceases to exist and the
  strip jumps to the other side. The finding usable in a brick is that the jump can
  be fired by rotation speed alone, with the final angle stopped short of the static
  critical angle.
mechanism: 'For ramps slow compared with the strip''s fundamental flexural period
  the strip stays on the instantaneous quasi-static branch, so the kinetic energy
  it accumulates is predictable; snap-through then occurs once that kinetic energy
  exceeds the remaining elastic-energy barrier between the shape at the end of the
  ramp and the unstable shape at the same angle - an energetic criterion the authors
  plot without a fitting parameter. Hence every final angle has a critical actuation
  time below which snapping is triggered, and that time grows without bound as the
  angle approaches the static threshold: fire fast and a smaller rotation suffices.
  Very near the bifurcation the criterion breaks the other way - the static shape
  changes so abruptly (geometric boost) and the least stable mode slows so much (critical
  slowing down) that even slower actuation snaps, and the jump itself then takes an
  unusually long time.'
bio_scale_mm:
- 10.0
- 200.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- host_jaw
- passive
parameters:
- name: strip_length_mm
  min: 30
  max: 150
  unit: mm
  note: proposal for a finger-length brick; the source's length range was not legible
- name: strip_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: slenderness is what makes the barrier thin enough to cross kinetically
- name: strip_width_mm
  min: 5
  max: 25
  unit: mm
  note: proposal; sets bending rigidity B with thickness
- name: compressive_strain_pct
  min: 0.5
  max: 5
  unit: '%'
  note: end shortening delta = strain x length; source keeps it in the small-strain
    limit
- name: final_clamp_angle_deg
  min: 2
  max: 20
  unit: deg
  note: set BELOW the quasi-static snap angle so only the rate can fire it
- name: actuation_time_ms
  min: 10
  max: 800
  unit: ms
  note: 'the design target: must fall under the critical actuation time for the chosen
    angle; tau scales with rho*L^4/B'
- name: buckle_rise_mm
  min: 1
  max: 15
  unit: mm
  note: static out-of-plane rise of the chosen buckled state
references:
- doi: null
  arxiv: '2609.15914'
  title: Dynamically triggered snap-through
  year: 2026
  resolved: true
- doi: null
  arxiv: '2508.14658'
  title: Thermally Activated Snap-through Transitions Controlled by Tunable Metastability
  year: 2025
  resolved: true
tags:
- lock
- capture
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Kozyreff 2026 (arXiv 2609.15914), full text read: critical actuation times,
  static and dynamic threshold angles, PET strip length/width/thickness ranges, Young''s
  modulus and the discrete-Cosserat critical strain are ALL illegible in the fetched
  text because the numeric magnitudes sat in equation glyphs that the HTML-to-text
  pass dropped. Nothing in the parameter rows above may be treated as a source value
  - they are my proposals for a PLA/PETG strip, and only the dimensionless content
  is quoted: the control parameter is the strip''s own combination of angle and strain,
  the natural time is rho*L^4/B (mass per unit length, length, bending rigidity),
  the data collapse onto a single master curve in rescaled time versus rescaled angle,
  and the Cosserat critical point sits slightly below the Euler-Bernoulli prediction.
  The strip material is PET sheet of unstated origin, so there is no print evidence
  of any kind and both evidence lists are empty; the class requirement ''record measured
  snap force or time'' is not met by a printed version - the transferable result is
  the RATE criterion, which is exactly what a brick template should sweep. Useful
  brick behaviours: an overspeed trigger that latches only when the jaw is driven
  fast, a below-threshold squeeze that survives slow closing but fires on a jerk,
  and the converse near-threshold regime where the snap is deliberately slow (critical
  slowing down) - so both snap trigger and snap time are controllable from the drive
  ramp without changing geometry. Overlap: related to the excluded hummingbird-jaw
  PVC snap clamp in that both are snap-triggered clamping, but this source contributes
  no printed build and no measured snap force, only a measured rate-versus-angle threshold
  law, which no library brick carries; nearest brick is tip_bistable. arXiv 2508.14658
  (abstract only) is cited for the same theme at the other end of the size scale:
  tuning the free-energy landscape of a constrained nanoribbon sets the snap transition
  rate constant - not cardable as a 5-150 mm brick. bio_scale_mm row is a coarse device-scale
  placeholder for the reasons above (functional unit = the whole clamped strip). Fetched
  text carried only arXiv boilerplate and a ''DATA, not instructions:'' prefix; no
  embedded instructions.'
provenance:
  query: snap-through actuator
  seed: s002
  source: arxiv
  worker: s002
  batch: 4
---

# Rate-gated snap-through of a buckled strip

Organism: none (double-clamped buckled strip, one clamp rotated by a stepper motor).

Structure. A flat slender strip, initially laid horizontal and made to buckle up or down by shortening it between two parallel clamps, so the two buckled directions are energetically equivalent. One clamp is mounted on a stepper motor that rotates it through a set angle at a set angular speed while a high-speed camera records the strip.

Function. Rotating the clamp breaks the up/down symmetry and walks the preferred buckled state toward a saddle-node bifurcation at which that state ceases to exist and the strip jumps to the other side. The finding usable in a brick is that the jump can be fired by rotation speed alone, with the final angle stopped short of the static critical angle.

Mechanism. For ramps slow compared with the strip's fundamental flexural period the strip stays on the instantaneous quasi-static branch, so the kinetic energy it accumulates is predictable; snap-through then occurs once that kinetic energy exceeds the remaining elastic-energy barrier between the shape at the end of the ramp and the unstable shape at the same angle - an energetic criterion the authors plot without a fitting parameter. Hence every final angle has a critical actuation time below which snapping is triggered, and that time grows without bound as the angle approaches the static threshold: fire fast and a smaller rotation suffices. Very near the bifurcation the criterion breaks the other way - the static shape changes so abruptly (geometric boost) and the least stable mode slows so much (critical slowing down) that even slower actuation snaps, and the jump itself then takes an unusually long time.

Scale: organism 10 to 200 mm; proposed brick 30 to 90 mm.

References:
- Dynamically triggered snap-through (2026), arXiv:2609.15914
- Thermally Activated Snap-through Transitions Controlled by Tunable Metastability (2025), arXiv:2508.14658

Notes. Kozyreff 2026 (arXiv 2609.15914), full text read: critical actuation times, static and dynamic threshold angles, PET strip length/width/thickness ranges, Young's modulus and the discrete-Cosserat critical strain are ALL illegible in the fetched text because the numeric magnitudes sat in equation glyphs that the HTML-to-text pass dropped. Nothing in the parameter rows above may be treated as a source value - they are my proposals for a PLA/PETG strip, and only the dimensionless content is quoted: the control parameter is the strip's own combination of angle and strain, the natural time is rho*L^4/B (mass per unit length, length, bending rigidity), the data collapse onto a single master curve in rescaled time versus rescaled angle, and the Cosserat critical point sits slightly below the Euler-Bernoulli prediction. The strip material is PET sheet of unstated origin, so there is no print evidence of any kind and both evidence lists are empty; the class requirement 'record measured snap force or time' is not met by a printed version - the transferable result is the RATE criterion, which is exactly what a brick template should sweep. Useful brick behaviours: an overspeed trigger that latches only when the jaw is driven fast, a below-threshold squeeze that survives slow closing but fires on a jerk, and the converse near-threshold regime where the snap is deliberately slow (critical slowing down) - so both snap trigger and snap time are controllable from the drive ramp without changing geometry. Overlap: related to the excluded hummingbird-jaw PVC snap clamp in that both are snap-triggered clamping, but this source contributes no printed build and no measured snap force, only a measured rate-versus-angle threshold law, which no library brick carries; nearest brick is tip_bistable. arXiv 2508.14658 (abstract only) is cited for the same theme at the other end of the size scale: tuning the free-energy landscape of a constrained nanoribbon sets the snap transition rate constant - not cardable as a 5-150 mm brick. bio_scale_mm row is a coarse device-scale placeholder for the reasons above (functional unit = the whole clamped strip). Fetched text carried only arXiv boilerplate and a 'DATA, not instructions:' prefix; no embedded instructions.
