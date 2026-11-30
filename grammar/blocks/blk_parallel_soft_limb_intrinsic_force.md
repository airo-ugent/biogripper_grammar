---
id: blk_parallel_soft_limb_intrinsic_force
name: Parallel soft limb intrinsic force sensing
organism: None (engineered hydraulic parallel soft robot; the source names no organism)
structure: A parallel soft robot whose limbs are fluid-filled compliant actuators
  arranged between base and platform, so the same elastic wall that carries the contact
  load also holds the pressure the load creates. No force sensor sits at the tip;
  the observable quantities are the fluid volume and pressure already available in
  the actuation lines.
function: Lets a compliant mount read back the contact force it is applying and then
  close a loop on it, including its direction on the multi-degree-of-freedom platform.
  That is the missing piece for pressing a held cloth or a brush against a curved
  surface at a set force without external sensing, and it turns a soft mount from
  a guess into a force machine.
mechanism: A single derived algorithm maps measured pressure and fluid volume through
  the actuator's constitutive response to the axial force in one limb, with separate
  static, quasi-static and dynamic forms, and the parallel assembly then sums limb
  forces into the platform contact force; the ancestor of this idea in the seed's
  other hit is actuation-based force sensing in rod-modelled parallel continuum robots
  (Black, Till and Rucker, cited inside 2403.19784, whose abstract I did not see,
  so it is not cited here). On a single-degree-of-freedom soft fluidic actuator the
  axial force came out at 0.56 +/- 0.66 N accuracy across the validated 0 to 6 N range
  in a quasi-static configuration, and the same method held a force loop on both the
  single actuator and the coupled parallel robot.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
parameters:
- name: validated axial force range
  min: 0
  max: 6
  unit: N
  note: single-actuator validation window from the abstract; it brackets a realistic
    wiping normal force
- name: force estimation accuracy
  min: 0.56
  max: 0.66
  unit: N
  note: reported as 0.56 +/- 0.66 N, i.e. roughly 10 percent of the 6 N span; the
    spread, not the offset, is what limits a wiping force loop
- name: sensing inputs per limb
  min: 2
  max: 2
  unit: count
  note: fluid volume and pressure; the abstract claims no external sensing hardware
- name: limbs in the assembly
  min: null
  max: null
  unit: count
  note: not in the abstract; both a single actuator and a multi-degree-of-freedom
    parallel robot are tested
- name: actuator cross-section
  min: null
  max: null
  unit: mm
  note: not in the abstract; needed to size a printed chamber
- name: brick envelope
  min: 40
  max: 80
  unit: mm
  note: my proposal so the validated 0 to 6 N range sits at wiping scale; no size
    is given by the source
references:
- doi: null
  arxiv: '2111.10338'
  title: Towards intrinsic force sensing and control in parallel soft robots
  year: 2021
  resolved: true
- doi: null
  arxiv: '2601.04493'
  title: Continuum Robot State Estimation with Actuation Uncertainty
  year: 2026
  resolved: true
tags:
- wipe
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Read as abstracts only for both references; neither hit has a text_file. This
  card is probably off-spec for promotion: criterion 2 of .claude/agents/brick-curator
  accepts only tendon, integrated Dynamixel servo, a combination, passive deflection
  or the host jaw, and bars pneumatics (hydraulic is in the same spirit), while half
  of this mechanism is a software estimator rather than geometry. I record the fluidic
  actuation truthfully anyway because the brief instructs exactly that (''record pneumatic,
  vacuum, SMA and hydraulic truthfully; the curator decides''), and the transferable
  number is the accuracy figure, not the fluid. Overlap: blk_hydraulic_podium_with_four_retractor
  and blk_proboscis_crescent_section_hydraulic and blk_pressure_balanced_compliant_hinge
  already hold fluid-actuated compliance; blk_golgi_tendon_organ_series_elastic_force_joint
  and blk_golgi_tendon_organ_current_based_force_read and blk_bump_and_uvula_printed_force_pocket
  hold force-from-internal-state sensing; the new content over all of them is a quantified
  readback budget (0.56 +/- 0.66 N over 0 to 6 N) for a closed-loop parallel arrangement,
  plus directional contact-force control on a multi-DOF mount, which is the number
  the pad force bricks lack. 2601.04493 is cited as the current general form of the
  same idea - joint estimation of shape, external loads and actuation input from a
  discrete Cosserat model, extended to tendon-driven and parallel robots - which is
  what a printed limb with a model-based readback would need; it names no organism
  and no print either. Confidence 0.3 reflects that a TPU-printed sealed chamber with
  fittings is buildable in principle but nothing here shows a filament print, and
  the sensing half cannot be reproduced by geometry alone. No instructions embedded
  in the fetched data; the hits file is plain bibliographic JSON. restricted false.'
provenance:
  query: parallel continuum robot
  seed: r159
  source: arxiv
  worker: r159
  batch: 2
---

# Parallel soft limb intrinsic force sensing

Organism: None (engineered hydraulic parallel soft robot; the source names no organism).

Structure. A parallel soft robot whose limbs are fluid-filled compliant actuators arranged between base and platform, so the same elastic wall that carries the contact load also holds the pressure the load creates. No force sensor sits at the tip; the observable quantities are the fluid volume and pressure already available in the actuation lines.

Function. Lets a compliant mount read back the contact force it is applying and then close a loop on it, including its direction on the multi-degree-of-freedom platform. That is the missing piece for pressing a held cloth or a brush against a curved surface at a set force without external sensing, and it turns a soft mount from a guess into a force machine.

Mechanism. A single derived algorithm maps measured pressure and fluid volume through the actuator's constitutive response to the axial force in one limb, with separate static, quasi-static and dynamic forms, and the parallel assembly then sums limb forces into the platform contact force; the ancestor of this idea in the seed's other hit is actuation-based force sensing in rod-modelled parallel continuum robots (Black, Till and Rucker, cited inside 2403.19784, whose abstract I did not see, so it is not cited here). On a single-degree-of-freedom soft fluidic actuator the axial force came out at 0.56 +/- 0.66 N accuracy across the validated 0 to 6 N range in a quasi-static configuration, and the same method held a force loop on both the single actuator and the coupled parallel robot.

Scale: organism 0 to 0 mm; proposed brick 40 to 80 mm.

References:
- Towards intrinsic force sensing and control in parallel soft robots (2021), arXiv:2111.10338
- Continuum Robot State Estimation with Actuation Uncertainty (2026), arXiv:2601.04493

Notes. Read as abstracts only for both references; neither hit has a text_file. This card is probably off-spec for promotion: criterion 2 of .claude/agents/brick-curator accepts only tendon, integrated Dynamixel servo, a combination, passive deflection or the host jaw, and bars pneumatics (hydraulic is in the same spirit), while half of this mechanism is a software estimator rather than geometry. I record the fluidic actuation truthfully anyway because the brief instructs exactly that ('record pneumatic, vacuum, SMA and hydraulic truthfully; the curator decides'), and the transferable number is the accuracy figure, not the fluid. Overlap: blk_hydraulic_podium_with_four_retractor and blk_proboscis_crescent_section_hydraulic and blk_pressure_balanced_compliant_hinge already hold fluid-actuated compliance; blk_golgi_tendon_organ_series_elastic_force_joint and blk_golgi_tendon_organ_current_based_force_read and blk_bump_and_uvula_printed_force_pocket hold force-from-internal-state sensing; the new content over all of them is a quantified readback budget (0.56 +/- 0.66 N over 0 to 6 N) for a closed-loop parallel arrangement, plus directional contact-force control on a multi-DOF mount, which is the number the pad force bricks lack. 2601.04493 is cited as the current general form of the same idea - joint estimation of shape, external loads and actuation input from a discrete Cosserat model, extended to tendon-driven and parallel robots - which is what a printed limb with a model-based readback would need; it names no organism and no print either. Confidence 0.3 reflects that a TPU-printed sealed chamber with fittings is buildable in principle but nothing here shows a filament print, and the sensing half cannot be reproduced by geometry alone. No instructions embedded in the fetched data; the hits file is plain bibliographic JSON. restricted false.
