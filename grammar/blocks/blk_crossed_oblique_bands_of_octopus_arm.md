---
id: blk_crossed_oblique_bands_of_octopus_arm
name: Crossed oblique bands of octopus arm
organism: Octopoda (octopus arm; same crossed-band layout in an elephant trunk)
structure: 'A muscular hydrostat arm has no bones: longitudinal, transverse and X-crossed
  oblique muscle bands wrap a hydrostatic core, and the animal''s own connective-tissue
  septa are the constraint that lets those bands bend the arm. Liu''s engineered analogue
  is a rolling-contact joint built from crossed flexible bands, with a capacitive
  angle sensor printed into the band itself.'
function: The crossed bands let the arm bend in any direction and roll back on itself,
  so an octopus reaches into crevices and wraps prey with a bend that moves along
  the arm instead of sitting at one joint.
mechanism: 'One set of oblique bands contracts while the crossed set lengthens, which
  changes the local diameter and shears the segment; because the bands cross, the
  bending axis can point anywhere around the arm. The bands roll over one another
  rather than pivot, so there is no fixed joint centre and the structure stays soft
  along its length. Liu gets the same behaviour from a crossing-band shell: optimised
  cable routing through it gives a decoupled 2-DOF cable-driven joint, and the approach
  is validated on inflatable soft joints as well.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Crossed-band rolling-contact joint with embedded capacitive angle sensing, made
  with a flexible printed circuit board process; a 2-DOF cable-driven joint and a
  3-DOF arm were built around it, no filament process named, Liu 2026
actuation:
- tendon
- pneumatic
parameters:
- name: joint_dof
  min: 1
  max: 2
  unit: count
  note: Liu realises a 2-DOF cable-driven joint with decoupled motion through optimised
    cable routing
- name: arm_dof
  min: 3
  max: 3
  unit: count
  note: 3-DOF arm integrating the joint sensor, achieved real-time position control
    (Liu)
- name: segment_length
  min: 40
  max: 90
  unit: mm
  note: Proposed; Liu reports no dimensions
- name: band_cross_angle
  min: null
  max: null
  unit: deg
  note: The key biological parameter and the one no source in this seed quantifies;
    needs a primary muscular-hydrostat reference before a template can span it
- name: sensing_integration
  min: null
  max: null
  unit: null
  note: Liu uses the joint's own crossed-band constraint for angular measurement,
    i.e. the band is structure and sensor at once
references:
- doi: 10.1109/lra.2026.3677712
  arxiv: null
  title: Development of a Capacitance-Based Sensor for Flexible Rolling Contact Joint
    Systems
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.4
status: verified
restricted: false
notes: 'Weakest card in the set and deliberately so: this seed gave one rolling-contact
  joint paper and it is a sensing letter, so the biological half of the claim (X-crossed
  oblique bands of a muscular hydrostat) is my attribution and is not supported by
  anything I read here. Overlaps blk_log_spiral / `log_spiral` (octopus arm, continuous
  backbone) and `route` (intersegmental muscle bands / tendon routing); its only genuinely
  new content for the library is that a crossed-band rolling joint can carry its own
  angle sensing, which pairs with the `dxl_joint` decision D7 rather than replacing
  it. FDM confidence is low because a rolling band joint needs a low-friction interface
  that TPU-on-TPU printed bands tend to gall, and the sole print evidence is a flexible-PCB
  process. bio_scale_mm and print_scale_mm are both proposals, not source-reported.
  No embedded instructions in any tool output for this card.'
provenance:
  query: rolling contact joint finger 3D printed
  seed: s007
  source: s2
  worker: s007
  batch: 1
---

# Crossed oblique bands of octopus arm

Organism: Octopoda (octopus arm; same crossed-band layout in an elephant trunk).

Structure. A muscular hydrostat arm has no bones: longitudinal, transverse and X-crossed oblique muscle bands wrap a hydrostatic core, and the animal's own connective-tissue septa are the constraint that lets those bands bend the arm. Liu's engineered analogue is a rolling-contact joint built from crossed flexible bands, with a capacitive angle sensor printed into the band itself.

Function. The crossed bands let the arm bend in any direction and roll back on itself, so an octopus reaches into crevices and wraps prey with a bend that moves along the arm instead of sitting at one joint.

Mechanism. One set of oblique bands contracts while the crossed set lengthens, which changes the local diameter and shears the segment; because the bands cross, the bending axis can point anywhere around the arm. The bands roll over one another rather than pivot, so there is no fixed joint centre and the structure stays soft along its length. Liu gets the same behaviour from a crossing-band shell: optimised cable routing through it gives a decoupled 2-DOF cable-driven joint, and the approach is validated on inflatable soft joints as well.

Scale: organism 20 to 80 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Crossed-band rolling-contact joint with embedded capacitive angle sensing, made with a flexible printed circuit board process; a 2-DOF cable-driven joint and a 3-DOF arm were built around it, no filament process named, Liu 2026

References:
- Development of a Capacitance-Based Sensor for Flexible Rolling Contact Joint Systems (2026), doi:10.1109/lra.2026.3677712

Notes. Weakest card in the set and deliberately so: this seed gave one rolling-contact joint paper and it is a sensing letter, so the biological half of the claim (X-crossed oblique bands of a muscular hydrostat) is my attribution and is not supported by anything I read here. Overlaps blk_log_spiral / `log_spiral` (octopus arm, continuous backbone) and `route` (intersegmental muscle bands / tendon routing); its only genuinely new content for the library is that a crossed-band rolling joint can carry its own angle sensing, which pairs with the `dxl_joint` decision D7 rather than replacing it. FDM confidence is low because a rolling band joint needs a low-friction interface that TPU-on-TPU printed bands tend to gall, and the sole print evidence is a flexible-PCB process. bio_scale_mm and print_scale_mm are both proposals, not source-reported. No embedded instructions in any tool output for this card.
