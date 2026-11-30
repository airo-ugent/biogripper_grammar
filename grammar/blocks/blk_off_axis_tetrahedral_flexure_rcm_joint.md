---
id: blk_off_axis_tetrahedral_flexure_rcm_joint
name: Off-axis tetrahedral flexure RCM joint
organism: None - engineered monolithic compliant joint, Tetra II concept (a constrained-rotation
  flexure analog of a surgical trocar fulcrum)
structure: 'A tetrahedral cage of printed flexure panels: mobility panels sized to
  make the joint compliance nearly isotropic, plus constraining panels added to keep
  the rotation center on target. The tool is carried OUTSIDE the tetrahedron, so the
  remote center sits on an empty axis behind the working tip.'
function: In neuroendoscopy it holds the tool pivot fixed at a burr hole or trocar
  while the instrument rocks, with a clear sight line, easier sterilization and a
  fast tool release. For a gripper it is a two-axis wrist whose rotation center lies
  in free space behind the pad, which is what you want when a tool must enter a gap
  or aperture without the mechanism fouling the surround.
mechanism: 'Two-stage synthesis: size the mobility panels against a compliance-based
  isotropy objective, then add constraining panels found by finite-element feasibility
  search, trading stiffness isotropy against drift of the remote center. The chosen
  geometry reports a stiffness-ellipse principal axis ratio of 1.37 and a parasitic-to-useful
  rotation ratio of 0.63%, with predicted RCM drift 0.015-0.172 mm under a 4.5 deg
  rotation, and fatigue-bounded stress limiting usable rotation to 12.1-34.4 deg depending
  on direction.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Monolithic off-axis compliant RCM joint, PA12 produced by selective laser sintering,
  Mariano et al. 2026 (no FDM/filament version reported)
actuation:
- passive
- servo
parameters:
- name: stiffness-ellipse principal axis ratio (PAR)
  min: 1.37
  max: 1.37
  unit: ratio
  note: Near-isotropy target of the mobility-panel sizing; 1.0 is perfectly isotropic
- name: parasitic-to-useful rotation ratio (PRR)
  min: 0.63
  max: 0.63
  unit: '%'
  note: Unwanted translation per unit of commanded rock
- name: remote-center drift
  min: 0.015
  max: 0.172
  unit: mm
  note: Predicted drift of the RCM point under 4.5 deg commanded rotation with a 2
    N radial load at the end-effector
- name: commanded rotation in the validation load case
  min: 4.5
  max: 4.5
  unit: deg
  note: 'Bench case: 2 N radial load, 6-DOF electromagnetic pose sensing'
- name: fatigue-bounded rotational workspace
  min: 12.1
  max: 34.4
  unit: deg
  note: Direction dependent, set by the fatigue stress constraint on the panels
- name: sim-to-experiment stiffness deviation
  min: 6
  max: 30
  unit: '%'
  note: Experiments reproduced the simulated directional stiffness trend within this
    band
- name: constraining-panel count / layout
  min: null
  max: null
  unit: null
  note: Abstract describes a feasibility search over constraining panels but gives
    no panel dimensions or thicknesses
references:
- doi: null
  arxiv: '2603.28240'
  title: Off-Axis Compliant RCM Joint with Near-Isotropic Stiffness and Minimal Parasitic
    Error
  year: 2026
  resolved: true
- doi: null
  arxiv: '2509.14075'
  title: RCM Constraint-Consistent Dynamic Control in Surgical Robots
  year: 2025
  resolved: true
tags:
- reach
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: blk_isotropic_circular_periodic_rcc_ring (isotropy-objective compliant
  ring) and wrist_cross_flexure / blk_cross_axis_flexural_pivot_wrist_joint (two-axis
  flexure wrist). What it adds: the off-axis layout (tool carried outside the flexure
  cage so the pivot is clear of the mechanism and the sight line), an isotropy metric
  a template can be scored against (PAR 1.37, PRR 0.63%, sub-0.2 mm drift), and a
  fatigue-bounded workspace figure. Only the abstract is available for this hit (no
  text_file), so every number above is abstract-level and no panel dimension is recoverable
  - do not build a template from this card alone. Confidence 0.45: FDM is a poor substitute
  here, because the design depends on near-isotropic panel compliance and printed
  layers are strongly anisotropic - arXiv 2203.07130 measured 68-74% error in the
  transverse direction when isotropy was assumed for a printed flexure, so a PETG/TPU
  reprint should be expected to lose the isotropy objective unless rotated per panel.
  The second reference (2509.14075) is the control-side alternative, virtual RCM by
  torque-level constraint projection in simulation and on a training platform, printed
  nothing; it is here only to record that the same behavior can be software rather
  than a brick. bio_scale_mm 10-60 mm is my estimate for a surgical-scale joint (the
  abstract gives angles and microns, no envelope); print_scale_mm 60-140 mm is my
  proposal for a cobot wrist.'
provenance:
  query: remote center compliance
  seed: t006
  source: arxiv
  worker: t006
  batch: 2
---

# Off-axis tetrahedral flexure RCM joint

Organism: None - engineered monolithic compliant joint, Tetra II concept (a constrained-rotation flexure analog of a surgical trocar fulcrum).

Structure. A tetrahedral cage of printed flexure panels: mobility panels sized to make the joint compliance nearly isotropic, plus constraining panels added to keep the rotation center on target. The tool is carried OUTSIDE the tetrahedron, so the remote center sits on an empty axis behind the working tip.

Function. In neuroendoscopy it holds the tool pivot fixed at a burr hole or trocar while the instrument rocks, with a clear sight line, easier sterilization and a fast tool release. For a gripper it is a two-axis wrist whose rotation center lies in free space behind the pad, which is what you want when a tool must enter a gap or aperture without the mechanism fouling the surround.

Mechanism. Two-stage synthesis: size the mobility panels against a compliance-based isotropy objective, then add constraining panels found by finite-element feasibility search, trading stiffness isotropy against drift of the remote center. The chosen geometry reports a stiffness-ellipse principal axis ratio of 1.37 and a parasitic-to-useful rotation ratio of 0.63%, with predicted RCM drift 0.015-0.172 mm under a 4.5 deg rotation, and fatigue-bounded stress limiting usable rotation to 12.1-34.4 deg depending on direction.

Scale: organism 10 to 60 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- Monolithic off-axis compliant RCM joint, PA12 produced by selective laser sintering, Mariano et al. 2026 (no FDM/filament version reported)

References:
- Off-Axis Compliant RCM Joint with Near-Isotropic Stiffness and Minimal Parasitic Error (2026), arXiv:2603.28240
- RCM Constraint-Consistent Dynamic Control in Surgical Robots (2025), arXiv:2509.14075

Notes. OVERLAP: blk_isotropic_circular_periodic_rcc_ring (isotropy-objective compliant ring) and wrist_cross_flexure / blk_cross_axis_flexural_pivot_wrist_joint (two-axis flexure wrist). What it adds: the off-axis layout (tool carried outside the flexure cage so the pivot is clear of the mechanism and the sight line), an isotropy metric a template can be scored against (PAR 1.37, PRR 0.63%, sub-0.2 mm drift), and a fatigue-bounded workspace figure. Only the abstract is available for this hit (no text_file), so every number above is abstract-level and no panel dimension is recoverable - do not build a template from this card alone. Confidence 0.45: FDM is a poor substitute here, because the design depends on near-isotropic panel compliance and printed layers are strongly anisotropic - arXiv 2203.07130 measured 68-74% error in the transverse direction when isotropy was assumed for a printed flexure, so a PETG/TPU reprint should be expected to lose the isotropy objective unless rotated per panel. The second reference (2509.14075) is the control-side alternative, virtual RCM by torque-level constraint projection in simulation and on a training platform, printed nothing; it is here only to record that the same behavior can be software rather than a brick. bio_scale_mm 10-60 mm is my estimate for a surgical-scale joint (the abstract gives angles and microns, no envelope); print_scale_mm 60-140 mm is my proposal for a cobot wrist.
