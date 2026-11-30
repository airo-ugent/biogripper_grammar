---
id: blk_regional_stiffening_patches_select
name: Regional stiffening patches select joints
organism: Lumbricus terrestris (earthworm) peristaltic body wall
structure: A chain of fluid-filled chambers inside one continuous body wall, each
  chamber able to go short-and-fat or long-and-thin under its own muscle layers, with
  setae that press out to bite the burrow wall. There are no joints, only regions
  that are momentarily soft and regions that are momentarily anchored.
function: Only the anchored regions transmit force, so a single pressure wave propagates
  the whole animal through soil without a proximal joint doing the steering. Regional
  stiffening is how a soft body gets discrete, switchable joints out of one actuator.
mechanism: 'arXiv 2307.03247 shows the machine version: dynamically changing the stiffness
  of sections along a compliant continuum selectively activates discrete joints, and
  choosing which sections stiffen re-addresses the output of a single actuator to
  many joints, decoupling controllable DOFs from degrees of actuation; they characterise
  embedded positive-pressure layer jamming, keep it working through tip-eversion growth,
  and report a larger workspace plus actuation patterns impossible without stiffening.
  arXiv 2407.02374 does the same at arm scale, changing a 2-DOF malleable robot''s
  morphology instead of adding joints, and arXiv 2608.03677 notes that passive stiffness
  of a continuum arm is fixed by its mechanical configuration. For a brick the patch
  is a local laminate window printed over one flexure, cinched by cord or host-jaw
  compression instead of the air pressure the sources use.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
- tendon
- host_jaw
- servo
parameters:
- name: patch length
  min: 10
  max: 40
  unit: mm
  note: my range; one window per flexure so a single patch covers one hinge, no dimension
    in the abstract
- name: patches per finger
  min: 1
  max: 4
  unit: count
  note: 2307.03247 uses multiple segments, each with its own stiffness control
- name: spacing between patches
  min: 5
  max: 40
  unit: mm
  note: my range; soft hinges must sit between anchored patches
- name: laminate layers inside patch
  min: 3
  max: 15
  unit: count
  note: carried from arXiv 2309.04154's layer-count parameter
- name: chamber over-pressure
  min: 0
  max: 120
  unit: kPa
  note: positive pressure not vacuum in 2307.03247; gauge value my range, not in the
    abstract
- name: patch skin wall thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: TPU 95A airtight window; my range
- name: segment outer width
  min: 12
  max: 30
  unit: mm
  note: my range, to clear a flexure segment of the same family
references:
- doi: null
  arxiv: '2307.03247'
  title: Stiffness Change for Reconfiguration of Inflated Beam Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2407.02374'
  title: 'Malleable Robots: Reconfigurable Robotic Arms with Continuum Links of Variable
    Stiffness'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2608.03677'
  title: Active Stiffness Control of a Supportive Continuum Robot
  year: 2026
  resolved: true
- doi: null
  arxiv: '2309.04154'
  title: Modeling, control, and stiffness regulation of layer jamming-based continuum
    robots
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- reach
- conform
confidence: 0.4
status: verified
restricted: false
notes: 'Different brick role from the laminate sheath card: this patch switches a
  named hinge, so a wiping pad can stay flush while its neighbour moves. Overlap:
  shares the flexure and segment templates with jamming_string and the lock role of
  intervertebral and ratchet - merge with whichever jamming card survives. Criterion
  2 is not met as published (positive-pressure air); the cord or host-jaw substitution
  is my unverified proposal. No FDM claim: 2307.03247''s beams are inflatable and
  no fabrication detail appears in the abstract, so both evidence lists are empty
  and print_scale_mm 15-50 mm is my choice for a patch over one fingertip hinge. The
  earthworm anchor is my abstraction for regional anchoring and no source here studies
  annelid mechanics, so bio_scale_mm 5-40 mm is an estimated worm segment. arXiv 2209.05095
  (FBG shape sensing of unmodelled variable-stiffness robots) has no printable structure
  and is left out of every card.'
provenance:
  query: variable stiffness continuum robot
  seed: s040
  source: arxiv
  worker: s040
  batch: 1
---

# Regional stiffening patches select joints

Organism: Lumbricus terrestris (earthworm) peristaltic body wall.

Structure. A chain of fluid-filled chambers inside one continuous body wall, each chamber able to go short-and-fat or long-and-thin under its own muscle layers, with setae that press out to bite the burrow wall. There are no joints, only regions that are momentarily soft and regions that are momentarily anchored.

Function. Only the anchored regions transmit force, so a single pressure wave propagates the whole animal through soil without a proximal joint doing the steering. Regional stiffening is how a soft body gets discrete, switchable joints out of one actuator.

Mechanism. arXiv 2307.03247 shows the machine version: dynamically changing the stiffness of sections along a compliant continuum selectively activates discrete joints, and choosing which sections stiffen re-addresses the output of a single actuator to many joints, decoupling controllable DOFs from degrees of actuation; they characterise embedded positive-pressure layer jamming, keep it working through tip-eversion growth, and report a larger workspace plus actuation patterns impossible without stiffening. arXiv 2407.02374 does the same at arm scale, changing a 2-DOF malleable robot's morphology instead of adding joints, and arXiv 2608.03677 notes that passive stiffness of a continuum arm is fixed by its mechanical configuration. For a brick the patch is a local laminate window printed over one flexure, cinched by cord or host-jaw compression instead of the air pressure the sources use.

Scale: organism 5 to 40 mm; proposed brick 15 to 50 mm.

References:
- Stiffness Change for Reconfiguration of Inflated Beam Robots (2023), arXiv:2307.03247
- Malleable Robots: Reconfigurable Robotic Arms with Continuum Links of Variable Stiffness (2024), arXiv:2407.02374
- Active Stiffness Control of a Supportive Continuum Robot (2026), arXiv:2608.03677
- Modeling, control, and stiffness regulation of layer jamming-based continuum robots (2023), arXiv:2309.04154

Notes. Different brick role from the laminate sheath card: this patch switches a named hinge, so a wiping pad can stay flush while its neighbour moves. Overlap: shares the flexure and segment templates with jamming_string and the lock role of intervertebral and ratchet - merge with whichever jamming card survives. Criterion 2 is not met as published (positive-pressure air); the cord or host-jaw substitution is my unverified proposal. No FDM claim: 2307.03247's beams are inflatable and no fabrication detail appears in the abstract, so both evidence lists are empty and print_scale_mm 15-50 mm is my choice for a patch over one fingertip hinge. The earthworm anchor is my abstraction for regional anchoring and no source here studies annelid mechanics, so bio_scale_mm 5-40 mm is an estimated worm segment. arXiv 2209.05095 (FBG shape sensing of unmodelled variable-stiffness robots) has no printable structure and is left out of every card.
