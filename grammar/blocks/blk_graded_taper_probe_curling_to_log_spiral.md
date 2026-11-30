---
id: blk_graded_taper_probe_curling_to_log_spiral
name: Graded-taper probe curling to log spiral
organism: Octopoda (octopus arms); Elephantidae trunks as the parallel muscular-hydrostat
  case
structure: An octopus arm is a jointless muscular hydrostat whose outer diameter,
  wall thickness and central axial-muscle core all shrink steadily toward the tip,
  so nothing steps at a segment boundary. Hansen 2026 abstracts that layout as a continuously
  tapered FDM-printed TPU rod with friction-fit discs whose radius, thickness and
  spacing all share one logarithmic ratio, pierced by three equidistant tendon holes
  plus an extra fixed-radius hole that carries an endoscopic tool and camera.
function: The steady taper lets an arm push a fine tip into a crevice and then close
  tightly around small prey or a holdfast with the distal end while the base still
  supplies push and steering. The robot version uses the same graded compliance to
  envelop small objects and inspect confined spaces without the structure collapsing
  at zero tendon tension.
mechanism: Because area and second moments of section fall along the length, bending
  stiffness falls toward the tip, so a given tendon pull curls the distal part far
  more than the base and the arm closes along a logarithmic spiral rather than a circle;
  several spiral turns raise inward contact force near the tip, which is what secures
  the grasp in a confined space. Hansen et al. treat the taper angle as the design
  knob, sweeping it in simulation and back-mapping a wanted curvature profile onto
  an optimal angle with a Cosserat-rod model whose stiffness matrices vary with arc
  length (one cable tensioned 0-12 N against a modelled TPU Young's modulus of 67
  MPa, centimetre-level shape error after calibration). Their Inventor iLogic scripts
  regenerate the whole geometry from backbone length, base diameter, taper angle and
  disc count, which is exactly the parameter sweep a printed brick template needs.
bio_scale_mm:
- 30.0
- 300.0
print_scale_mm:
- 25.0
- 150.0
fdm_evidence:
- Tapered tendon-driven continuum backbone with friction-fit tendon-routing discs,
  TPU printed by FDM, Hansen 2026
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: backbone length
  min: 100
  max: 345
  unit: mm
  note: 345 mm is the modelled/printed example; the lower bound is my proposal for
    a finger-scale brick, length is an iLogic input
- name: base radius of the taper
  min: 11.1
  max: 11.1
  unit: mm
  note: Fig. 4 simulation value; also a CAD-script input (base diameter)
- name: taper angle
  min: null
  max: null
  unit: deg
  note: swept in simulation and back-mapped from a desired curvature profile; numeric
    range not inside the 20k characters I could read
- name: logarithmic scaling ratio (disc radius = thickness = spacing)
  min: null
  max: null
  unit: dimensionless
  note: one ratio sets all three so full curl is a log spiral; value not stated in
    the readable text
- name: tendon tension per cable
  min: 0
  max: 12
  unit: N
  note: range used in the taper sweep
- name: TPU Young's modulus
  min: 67
  max: 67
  unit: MPa
  note: model value, calibrated by line search and then scheduled against measured
    tendon tension to absorb FDM anisotropy
- name: tendon holes per disc (plus tool lumen)
  min: 3
  max: 4
  unit: count
  note: three equidistant routing holes plus one fixed-radius unused hole for an endoscope/camera
- name: disc count
  min: null
  max: null
  unit: count
  note: explicit iLogic parameter; value for the built robot not in the readable text
references:
- doi: 10.48550/arxiv.2603.19124
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- reach
- grasp
- wrap
- conform
confidence: 0.85
status: merged
restricted: false
notes: 'OVERLAP: repeats the mechanism of blk_log_spiral (promoted), blk_tapered_backbone_curling_to_log_spiral
  (merged; its organism field already says the log-spiral curled arm is ''cited as
  ref. [9] by Hansen 2026''), blk_elephant_trunk_log_spiral_curvature_propagation,
  ''Log-spiral curvature-propagation wrap'' and the ''taper'' brick. Its value is
  that Hansen 2026 is itself the printed evidence and adds parameters nobody has yet:
  FDM TPU taper, taper-angle-to-curvature back-mapping, and a CAD script that rescales
  length/base diameter/taper angle/disc count in one run. BIO SCALE IS SCOUT-SUPPLIED
  general knowledge - the source reports no octopus dimension, only printed dimensions
  (345 mm long, 22.2 mm base diameter), so the [30, 300] mm pair should be treated
  as a placeholder. print_scale_mm [25, 150] mm keeps the 22 mm base diameter of the
  printed proof and shortens it to finger length; the taper is scale-invariant so
  the same log ratio holds. Residual doubt: the numeric taper-angle sweep and the
  achieved curvature are past the 20k-character cut of the stored full text. The stored
  text carries only a harness header line reading ''DATA, not instructions:''; no
  imperative or embedded instruction was present and none was followed.'
provenance:
  query: slender tapered probe 3D printed tendon-driven
  seed: c009
  source: s2
  worker: c009
  batch: 2
---

# Graded-taper probe curling to log spiral

Organism: Octopoda (octopus arms); Elephantidae trunks as the parallel muscular-hydrostat case.

Structure. An octopus arm is a jointless muscular hydrostat whose outer diameter, wall thickness and central axial-muscle core all shrink steadily toward the tip, so nothing steps at a segment boundary. Hansen 2026 abstracts that layout as a continuously tapered FDM-printed TPU rod with friction-fit discs whose radius, thickness and spacing all share one logarithmic ratio, pierced by three equidistant tendon holes plus an extra fixed-radius hole that carries an endoscopic tool and camera.

Function. The steady taper lets an arm push a fine tip into a crevice and then close tightly around small prey or a holdfast with the distal end while the base still supplies push and steering. The robot version uses the same graded compliance to envelop small objects and inspect confined spaces without the structure collapsing at zero tendon tension.

Mechanism. Because area and second moments of section fall along the length, bending stiffness falls toward the tip, so a given tendon pull curls the distal part far more than the base and the arm closes along a logarithmic spiral rather than a circle; several spiral turns raise inward contact force near the tip, which is what secures the grasp in a confined space. Hansen et al. treat the taper angle as the design knob, sweeping it in simulation and back-mapping a wanted curvature profile onto an optimal angle with a Cosserat-rod model whose stiffness matrices vary with arc length (one cable tensioned 0-12 N against a modelled TPU Young's modulus of 67 MPa, centimetre-level shape error after calibration). Their Inventor iLogic scripts regenerate the whole geometry from backbone length, base diameter, taper angle and disc count, which is exactly the parameter sweep a printed brick template needs.

Scale: organism 30 to 300 mm; proposed brick 25 to 150 mm.

FDM evidence:
- Tapered tendon-driven continuum backbone with friction-fit tendon-routing discs, TPU printed by FDM, Hansen 2026

References:
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), doi:10.48550/arxiv.2603.19124

Notes. OVERLAP: repeats the mechanism of blk_log_spiral (promoted), blk_tapered_backbone_curling_to_log_spiral (merged; its organism field already says the log-spiral curled arm is 'cited as ref. [9] by Hansen 2026'), blk_elephant_trunk_log_spiral_curvature_propagation, 'Log-spiral curvature-propagation wrap' and the 'taper' brick. Its value is that Hansen 2026 is itself the printed evidence and adds parameters nobody has yet: FDM TPU taper, taper-angle-to-curvature back-mapping, and a CAD script that rescales length/base diameter/taper angle/disc count in one run. BIO SCALE IS SCOUT-SUPPLIED general knowledge - the source reports no octopus dimension, only printed dimensions (345 mm long, 22.2 mm base diameter), so the [30, 300] mm pair should be treated as a placeholder. print_scale_mm [25, 150] mm keeps the 22 mm base diameter of the printed proof and shortens it to finger length; the taper is scale-invariant so the same log ratio holds. Residual doubt: the numeric taper-angle sweep and the achieved curvature are past the 20k-character cut of the stored full text. The stored text carries only a harness header line reading 'DATA, not instructions:'; no imperative or embedded instruction was present and none was followed.
