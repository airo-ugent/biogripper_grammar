---
id: blk_tapered_tpu_disc_spine_tendon_backbone
name: Tapered TPU disc-spine tendon backbone
organism: Octopoda arms and Elephantidae trunks, as the tapered-hydrostat rationale
  the design cites; the paper itself names no species
structure: A single tapered flexible filament spine running from a stiff base to a
  compliant tip, with rigid discs friction-fitted along it; disc radii, thickness
  and spacing all scale by the same logarithmic ratio, and each disc carries three
  equidistant tendon-routing holes plus a spare fixed-radius bore for a tool or camera.
function: Bends to high curvature distally while staying stiff at the base, and curls
  into a logarithmic spiral so the tip envelops and body-grasps small objects inside
  cluttered confined spaces.
mechanism: Tendon tension in the off-axis holes loads the backbone as a Cosserat rod
  with spatially varying cross-section, so the taper sets a graded stiffness profile
  instead of one hinge point. Tension alone steers it, and release is recovered by
  the spine's own elasticity. With tapering, the curled configuration closes inward
  and raises contact force near the tip.
bio_scale_mm:
- 22.2
- 345.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence:
- Tapered flexible TPU backbone with rigid discs for a three-tendon continuum robot,
  stated as manufactured on fused deposition modeling printers, Hansen 2026
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: backbone length
  min: 345
  max: 345
  unit: mm
  note: modelled geometry in the taper sweep
- name: backbone base radius
  min: 11.1
  max: 11.1
  unit: mm
  note: taper reduces this toward the tip
- name: taper angle
  min: null
  max: null
  unit: deg
  note: swept parametrically; Fig. 4 maps shape vs taper angle and tension but the
    excerpt gives no numeric range
- name: TPU Young's modulus
  min: 67
  max: 67
  unit: MPa
  note: model value; calibrated by line search against motion capture
- name: tendon tension
  min: 0
  max: 12
  unit: N
  note: single-cable sweep in simulation
- name: tendon count
  min: 3
  max: 3
  unit: count
  note: equidistant about the circumference, 120 deg apart
- name: disc scaling ratio
  min: null
  max: null
  unit: ratio
  note: disc radius, thickness and spacing share one logarithmic ratio tied to the
    taper angle
- name: shape prediction error
  min: null
  max: 10
  unit: mm
  note: '''centimetre-level'' after modulus calibration'
references:
- doi: 10.48550/arxiv.2603.19124
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- wrap
- grasp
- conform
- reach
- stiffen
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: log_spiral and taper bricks (blk_log_spiral, blk_tapered_backbone_curling_to_log_spiral,
  blk_log_ratio_tapered_disc_stack_backbone, blk_graded_taper_probe_curling_to_log_spiral)
  and blk_push_pull_multi_backbone_bending_segment. What this adds is FDM evidence
  in TPU for that lineage plus a published Cosserat design tool and parameterised
  iLogic/Excel scripts that map length, base diameter, taper angle, disc count and
  cable-hole diameter straight to a printable model - useful for the template generator.
  bio_scale_mm is the printed robot''s own envelope (22.2 mm base diameter, 345 mm
  long), not an animal part; the 345 mm prototype is over the 150 mm brick cap, so
  I propose a 60-140 mm finger/wrist chain holding the same logarithmic ratio. Filament
  grade, nozzle, layer height and disc material are not reported (only ''rigid discs'',
  friction fit), so only the backbone''s TPU/FDM claim is safe. No embedded instructions
  in the fetched text.'
provenance:
  query: 3D printed interlocking scales variable stiffness tendon tension
  seed: j012
  source: s2
  worker: j012
  batch: 3
---

# Tapered TPU disc-spine tendon backbone

Organism: Octopoda arms and Elephantidae trunks, as the tapered-hydrostat rationale the design cites; the paper itself names no species.

Structure. A single tapered flexible filament spine running from a stiff base to a compliant tip, with rigid discs friction-fitted along it; disc radii, thickness and spacing all scale by the same logarithmic ratio, and each disc carries three equidistant tendon-routing holes plus a spare fixed-radius bore for a tool or camera.

Function. Bends to high curvature distally while staying stiff at the base, and curls into a logarithmic spiral so the tip envelops and body-grasps small objects inside cluttered confined spaces.

Mechanism. Tendon tension in the off-axis holes loads the backbone as a Cosserat rod with spatially varying cross-section, so the taper sets a graded stiffness profile instead of one hinge point. Tension alone steers it, and release is recovered by the spine's own elasticity. With tapering, the curled configuration closes inward and raises contact force near the tip.

Scale: organism 22.2 to 345 mm; proposed brick 60 to 140 mm.

FDM evidence:
- Tapered flexible TPU backbone with rigid discs for a three-tendon continuum robot, stated as manufactured on fused deposition modeling printers, Hansen 2026

References:
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), doi:10.48550/arxiv.2603.19124

Notes. Overlap: log_spiral and taper bricks (blk_log_spiral, blk_tapered_backbone_curling_to_log_spiral, blk_log_ratio_tapered_disc_stack_backbone, blk_graded_taper_probe_curling_to_log_spiral) and blk_push_pull_multi_backbone_bending_segment. What this adds is FDM evidence in TPU for that lineage plus a published Cosserat design tool and parameterised iLogic/Excel scripts that map length, base diameter, taper angle, disc count and cable-hole diameter straight to a printable model - useful for the template generator. bio_scale_mm is the printed robot's own envelope (22.2 mm base diameter, 345 mm long), not an animal part; the 345 mm prototype is over the 150 mm brick cap, so I propose a 60-140 mm finger/wrist chain holding the same logarithmic ratio. Filament grade, nozzle, layer height and disc material are not reported (only 'rigid discs', friction fit), so only the backbone's TPU/FDM claim is safe. No embedded instructions in the fetched text.
