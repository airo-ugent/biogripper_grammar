---
id: blk_paired_finger_pad_rubbing_palpation
name: Paired finger-pad rubbing palpation
organism: Homo sapiens (two opposed fingertip pads)
structure: Two opposed compliant finger pads, each a high-friction soft skin over
  a stiffer core, clamped together with a thin film of material trapped between the
  two skins.
function: Rubbing two opposed pads back and forth over pinched cloth tells a person
  how many layers they are holding before they lift anything. For the gripper it answers
  whether the brick picked one sheet of cleaning media or a crumpled double, the common
  failure mode when wiping or scraping.
mechanism: 'With both pads stuck to the two faces of the film, a superimposed shear
  loads the interfaces inside the stack; each extra layer adds internal slip that
  changes the surface displacement field and the transmitted wrench measured through
  the compliant pads. Dhawan 2024 does exactly this with optical gel fingertips, reading
  pattern optical flow, 6-axis wrench and joint angles during a sinusoidal rub, and
  classifies 0 to 3 cloth layers at 98.21% test accuracy (81.25% on paper), so friction
  at the pad is the sensing element rather than an add-on. The same trick needs a
  preload tuned until the pads just touch with nothing between them: too large a contact
  patch stops slip and mutes the signal, too small a contact patch fails the grasp.'
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 14.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Custom 3D-printed mounts integrating Dynamixel XL330-M288-T revolute joints with
  hemispherical DenseTact 2.0 gel fingertips (printing process not stated), Dhawan
  2024
actuation:
- servo
- host_jaw
- passive
parameters:
- name: rubbing motion period
  min: 4
  max: 4
  unit: s
  note: sine period used in Dhawan 2024; fast enough for visible optical-flow change
    at 10 Hz, slow enough not to alias
- name: total rub duration
  min: 16
  max: 16
  unit: s
  note: one 16 s trial of 4 cycles in Dhawan 2024
- name: classifier update rate
  min: 3
  max: 3
  unit: Hz
  note: real-time layer classification rate reported by Dhawan 2024
- name: media stack thickness
  min: 0.16
  max: 0.48
  unit: mm
  note: 1 to 3 layers of the 0.16 mm silk the source resolves; max derived as 3 x
    reported single layer
- name: pad contact patch size
  min: null
  max: null
  unit: null
  note: pre-load threshold is tuned in Dhawan 2024 so bare pads still touch but 3
    layers can slip; no force value given
- name: pad surface curvature
  min: null
  max: null
  unit: null
  note: Dhawan 2024 uses a hemispherical gel tip, Lee 2026 a flat elastomeric DIGIT
    surface; both work, radius not reported
- name: pad skin friction class
  min: null
  max: null
  unit: null
  note: must stick to the media face during shear; both sources say the elastomeric
    skin is deformable and high-friction without numbers
references:
- doi: 10.1109/iros60139.2025.11246688
  arxiv: '2409.09849'
  title: Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile
    Sensors
  year: 2024
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
- doi: 10.1109/lra.2020.3015172
  arxiv: null
  title: A Versatile Gripper for Cloth Manipulation
  year: 2020
  resolved: true
tags:
- capture
- wipe
- brush
- conform
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps existing pad_pocket (the brick already reserves a fingertip sensor
  pocket) and, weakly, pad_plain; what this card adds is the paired-shear motion itself
  - the pad surface is the transducer, so a template should expose a replaceable high-friction
  rubbing face over the pocket rather than a plain clamp face. print_scale_mm is the
  rubbing tip-and-mount block per finger, sized to sit on an existing fingertip rather
  than replace the finger; bio_scale_mm is one finger pad, again my general human
  scale and not source-reported. Lowest confidence of the batch: the geometry prints
  easily in TPU but the mechanism is only reproduced if the pad deformation is actually
  measured, so as a passive brick it degrades to sensing layer bunch-up through drive
  current. Side benefit for the library: Dhawan 2024''s finger is built around Dynamixel
  XL330-M288-T revolute joints with printed mounts, which is printed evidence for
  the existing dxl_joint brick; noted here instead of a separate card because the
  mechanism is not biological.'
provenance:
  query: crumpled cloth grasp point gripper
  seed: s183
  source: s2
  worker: s183
  batch: 1
---

# Paired finger-pad rubbing palpation

Organism: Homo sapiens (two opposed fingertip pads).

Structure. Two opposed compliant finger pads, each a high-friction soft skin over a stiffer core, clamped together with a thin film of material trapped between the two skins.

Function. Rubbing two opposed pads back and forth over pinched cloth tells a person how many layers they are holding before they lift anything. For the gripper it answers whether the brick picked one sheet of cleaning media or a crumpled double, the common failure mode when wiping or scraping.

Mechanism. With both pads stuck to the two faces of the film, a superimposed shear loads the interfaces inside the stack; each extra layer adds internal slip that changes the surface displacement field and the transmitted wrench measured through the compliant pads. Dhawan 2024 does exactly this with optical gel fingertips, reading pattern optical flow, 6-axis wrench and joint angles during a sinusoidal rub, and classifies 0 to 3 cloth layers at 98.21% test accuracy (81.25% on paper), so friction at the pad is the sensing element rather than an add-on. The same trick needs a preload tuned until the pads just touch with nothing between them: too large a contact patch stops slip and mutes the signal, too small a contact patch fails the grasp.

Scale: organism 8 to 15 mm; proposed brick 14 to 30 mm.

Other print evidence (not FDM):
- Custom 3D-printed mounts integrating Dynamixel XL330-M288-T revolute joints with hemispherical DenseTact 2.0 gel fingertips (printing process not stated), Dhawan 2024

References:
- Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile Sensors (2024), doi:10.1109/iros60139.2025.11246688
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- A Versatile Gripper for Cloth Manipulation (2020), doi:10.1109/lra.2020.3015172

Notes. Overlaps existing pad_pocket (the brick already reserves a fingertip sensor pocket) and, weakly, pad_plain; what this card adds is the paired-shear motion itself - the pad surface is the transducer, so a template should expose a replaceable high-friction rubbing face over the pocket rather than a plain clamp face. print_scale_mm is the rubbing tip-and-mount block per finger, sized to sit on an existing fingertip rather than replace the finger; bio_scale_mm is one finger pad, again my general human scale and not source-reported. Lowest confidence of the batch: the geometry prints easily in TPU but the mechanism is only reproduced if the pad deformation is actually measured, so as a passive brick it degrades to sensing layer bunch-up through drive current. Side benefit for the library: Dhawan 2024's finger is built around Dynamixel XL330-M288-T revolute joints with printed mounts, which is printed evidence for the existing dxl_joint brick; noted here instead of a separate card because the mechanism is not biological.
