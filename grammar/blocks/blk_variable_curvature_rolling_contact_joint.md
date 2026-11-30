---
id: blk_variable_curvature_rolling_contact_joint
name: Variable-curvature rolling-contact joint column
organism: None named by the sources - a tendon-driven rolling-contact continuum for
  minimally invasive surgery; the digit/vertebral rolling articulation is the anatomical
  analogue
structure: 'A chain of rigid links whose neighbouring end faces are shaped as rolling
  surfaces, with two tendon channels entering and leaving every link at fixed left
  and right points. The contact surfaces are not restricted to equal circular arcs:
  each parent and child surface is described by its own profile along its arc length,
  so its curvature can vary along the face.'
function: Rolling rather than elastic bending is what flexes the column, so the same
  mechanism can be made safe enough to work inside anatomy and stiff enough to carry
  a payload, and its shape can be predicted while it is loaded. For us the transferable
  claim is that the bend line, the moment-arm schedule and the load-dependent shape
  are cut into the cam profile instead of being delegated to a compliant material.
mechanism: 'No-slip rolling between link pairs collapses every joint to one degree
  of freedom located at a migrating contact line, so the unknown link poses satisfy
  as many recursive closure and static-equilibrium equations as there are unknowns.
  Solving that root-finding problem Newton-Raphson-wise, with one matrix inversion
  per link, gives the configuration for either tendon tensions or tendon displacements
  as input and an arbitrary external force and moment on the tip - which is exactly
  what lets a designer iterate a non-circular printed profile before cutting it. Where
  slip is the failure mode the source''s own review names three fixes: gear teeth
  on the rolling faces (hard to make small), pulley-less elastic fixtures that align
  the links, and flexure straps that force the relative contact points to coincide;
  stiffness is raised separately by moving the neutral line to change pre-load and
  by routing the wire on a non-parallel path.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: links_per_column
  min: 2
  max: 6
  unit: null
  note: Proposed band for a printed finger or wrist chain; the model is written for
    an arbitrary link count n and was validated on a single prototype whose link count
    the extraction drops.
- name: tendon_channels_per_column
  min: 2
  max: 2
  unit: null
  note: 'Source-reported: a left and a right tension channel routed through every
    link, driven by tendon force or tendon displacement.'
- name: contact_profile_curvature_schedule
  min: null
  max: null
  unit: 1/mm
  note: 'The design knob: curvature of the parent and child surfaces varies along
    arc length to program a non-constant-curvature bend shape. No numeric profile
    is recoverable from the retrieved text.'
- name: tendon_entry_point_offset
  min: null
  max: null
  unit: mm
  note: Parent and child entry points of each tendon are link design parameters in
    the model, so the moment arm is settable per link; values not reported.
- name: slip_control_feature
  min: null
  max: null
  unit: null
  note: 'Three named routes: gear teeth cut on the rolling surfaces, elastic fixtures
    in a pulley-less joint, flexure straps on each rolling face. A printed PETG tooth
    on the cam is the cheapest of the three at our scale.'
- name: neutral_line_preload
  min: null
  max: null
  unit: N
  note: A variable neutral-line mechanism changes pre-load to control stiffness; this
    is the source's route to stiffness switching without a jamming or granular element.
- name: wire_path_shape
  min: null
  max: null
  unit: null
  note: An omega-shaped wire path instead of the conventional parallel path buys higher
    stiffness against lateral external loads; the glyph is dropped in the retrieved
    text, so the shape is from the surrounding wording only.
- name: tip_external_load
  min: null
  max: null
  unit: N and N.mm
  note: Force and moment at the tip are first-class inputs of the model, which is
    what makes a loaded printed finger predictable rather than only measurable.
references:
- doi: null
  arxiv: '2409.00616'
  title: Incorporating General Contact Surfaces in the Kinematics of Tendon-Driven
    Rolling-Contact Joint Mechanisms
  year: 2024
  resolved: true
tags:
- conform
- stiffen
- grasp
- reach
confidence: 0.68
status: verified
restricted: false
notes: 'OVERLAP: sits with blk_curvature_matched_tendon_finger_chain (which already
  carries the idea that surface curvature along a tendon finger chain is matched,
  not uniform), blk_rolling_contact_joint_with_posture (posture-dependent stiffness)
  and blk_bend_and_shorten_cable_joint_column (cable-driven column). Its distinct
  contribution is a solver, not a shape: published recursive kinematics with released
  MATLAB code (the paper''s repository, hjhdog1/RollingJoint, as printed in the abstract)
  that will take an arbitrary printed cam profile plus an external tip load and return
  the configuration, which is the tool a template generator needs to sweep cam curvature
  as a parameter. It also consolidates four secondary mechanisms - neutral-line pre-load
  for stiffness, non-parallel wire path for lateral stiffness, toothed or strap-guided
  faces for no-slip - each attributed in the source to earlier work that I did not
  retrieve, so they are recorded here as claims of this paper''s review rather than
  as separate references. NO PRINT EVIDENCE: the prototype''s fabrication is not stated
  anywhere in the retrieved 20k characters, and nothing says filament, so both evidence
  lists are empty. SCALE: bio_scale_mm [10, 40] is NOT an organism measurement - the
  source reports no dimensions (the arXiv HTML drops essentially all numerals, including
  the prototype figures), so this band is my estimate of a surgical-instrument-class
  rolling pair; print_scale_mm [30, 120] is my proposal for the assembled printed
  column, 30 mm for a two-link finger segment and 120 mm for a wrist link chain that
  still clears a concave surface being wiped. Confidence 0.68 reflects that cam-profile
  geometry prints trivially in PETG or PLA while the no-slip requirement and tendon
  friction hysteresis are the real risks, and that the model''s accuracy claim rests
  on a prototype I could not dimension from the text.'
provenance:
  query: rolling contact joint
  seed: t003
  source: arxiv
  worker: t003
  batch: 2
---

# Variable-curvature rolling-contact joint column

Organism: None named by the sources - a tendon-driven rolling-contact continuum for minimally invasive surgery; the digit/vertebral rolling articulation is the anatomical analogue.

Structure. A chain of rigid links whose neighbouring end faces are shaped as rolling surfaces, with two tendon channels entering and leaving every link at fixed left and right points. The contact surfaces are not restricted to equal circular arcs: each parent and child surface is described by its own profile along its arc length, so its curvature can vary along the face.

Function. Rolling rather than elastic bending is what flexes the column, so the same mechanism can be made safe enough to work inside anatomy and stiff enough to carry a payload, and its shape can be predicted while it is loaded. For us the transferable claim is that the bend line, the moment-arm schedule and the load-dependent shape are cut into the cam profile instead of being delegated to a compliant material.

Mechanism. No-slip rolling between link pairs collapses every joint to one degree of freedom located at a migrating contact line, so the unknown link poses satisfy as many recursive closure and static-equilibrium equations as there are unknowns. Solving that root-finding problem Newton-Raphson-wise, with one matrix inversion per link, gives the configuration for either tendon tensions or tendon displacements as input and an arbitrary external force and moment on the tip - which is exactly what lets a designer iterate a non-circular printed profile before cutting it. Where slip is the failure mode the source's own review names three fixes: gear teeth on the rolling faces (hard to make small), pulley-less elastic fixtures that align the links, and flexure straps that force the relative contact points to coincide; stiffness is raised separately by moving the neutral line to change pre-load and by routing the wire on a non-parallel path.

Scale: organism 10 to 40 mm; proposed brick 30 to 120 mm.

References:
- Incorporating General Contact Surfaces in the Kinematics of Tendon-Driven Rolling-Contact Joint Mechanisms (2024), arXiv:2409.00616

Notes. OVERLAP: sits with blk_curvature_matched_tendon_finger_chain (which already carries the idea that surface curvature along a tendon finger chain is matched, not uniform), blk_rolling_contact_joint_with_posture (posture-dependent stiffness) and blk_bend_and_shorten_cable_joint_column (cable-driven column). Its distinct contribution is a solver, not a shape: published recursive kinematics with released MATLAB code (the paper's repository, hjhdog1/RollingJoint, as printed in the abstract) that will take an arbitrary printed cam profile plus an external tip load and return the configuration, which is the tool a template generator needs to sweep cam curvature as a parameter. It also consolidates four secondary mechanisms - neutral-line pre-load for stiffness, non-parallel wire path for lateral stiffness, toothed or strap-guided faces for no-slip - each attributed in the source to earlier work that I did not retrieve, so they are recorded here as claims of this paper's review rather than as separate references. NO PRINT EVIDENCE: the prototype's fabrication is not stated anywhere in the retrieved 20k characters, and nothing says filament, so both evidence lists are empty. SCALE: bio_scale_mm [10, 40] is NOT an organism measurement - the source reports no dimensions (the arXiv HTML drops essentially all numerals, including the prototype figures), so this band is my estimate of a surgical-instrument-class rolling pair; print_scale_mm [30, 120] is my proposal for the assembled printed column, 30 mm for a two-link finger segment and 120 mm for a wrist link chain that still clears a concave surface being wiped. Confidence 0.68 reflects that cam-profile geometry prints trivially in PETG or PLA while the no-slip requirement and tendon friction hysteresis are the real risks, and that the model's accuracy claim rests on a prototype I could not dimension from the text.
