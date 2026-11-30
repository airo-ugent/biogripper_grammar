---
id: blk_human_finger_anisotropic_tendon_joint
name: Human finger anisotropic tendon joint
organism: Homo sapiens (finger interphalangeal joints and their tendons)
structure: A finger hinge printed as one monolithic body that is soft in the flexion
  plane and stiff in the other five motions, with a tendon running along it like a
  rack gear past a small motor. Restraint sits only on the palm side of the finger
  and palm, leaving the fingertip skin in contact with the object.
function: Flexes the finger from a single tendon pull while the printed body itself
  resists sideways play and returns the finger on release. In the source it let healthy
  wearers assist power and pincer grasps and move objects under 200 g at 177 g total
  mass (73 g for the exoskeleton alone).
mechanism: Anisotropic flexibility is built into the printed geometry, so the tendon's
  tension is spent on flexion instead of bleeding into lateral or twist deflection.
  Treating the tendon as a rack driven by a pinion makes pull displacement linear
  in motor angle, and tip displacement came out proportional to applied load in the
  compliant designs. The stored elastic energy in the soft hinge is the return stroke,
  so no second actuator or spring is needed.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- 3D-printed compliant finger-joint mechanism with anisotropic flexibility in a tendon-driven
  hand exoskeleton (73 g mechanism, 177 g with motor), process and material not stated,
  Minamii & Yoshikawa 2024
- one-shot printed tendon-based underactuated multi-fingered hand (Print-N-Grip),
  scalable finger count and size, disposable base, process and material not stated
  in the abstract, Laron 2024
actuation:
- tendon
- servo
- passive
parameters:
- name: power_grip_force_N
  min: 2.39
  max: 2.39
  unit: N
  note: grip force measured with the printed compliant joint worn
- name: pincer_grip_force_N
  min: 1.8
  max: 1.8
  unit: N
  note: pincer (tip) grip with the same joint
- name: assistable_object_mass_g
  min: 0
  max: 200
  unit: g
  note: pick-and-place validated below 200 g on bottle, ball, plate
- name: mechanism_mass_g
  min: 73
  max: 177
  unit: g
  note: exoskeleton alone / full system with motor
- name: hinge_anisotropy_ratio
  min: null
  max: null
  unit: '-'
  note: stated qualitatively only; template knobs are web thickness in the flexion
    plane vs out-of-plane bridge width and count
- name: tendon_rack_pitch_mm
  min: null
  max: null
  unit: mm
  note: tendon as rack gear on a motor pinion; set from the chosen servo horn in hardware/servos.yaml
- name: restraint_coverage
  min: null
  max: null
  unit: '%'
  note: ventral restraint only, dorsal and pulp faces left free to keep tactile friction
    - relevant for cloth separation (M1-M4)
- name: finger_segments
  min: 2
  max: 3
  unit: count
  note: the one-shot printed hand is explicitly scalable in finger count and size
references:
- doi: 10.1109/embc53108.2024.10782652
  arxiv: null
  title: A Hand Exoskeleton With 3D-Printed Compliant Mechanisms to Assist Grasping
  year: 2024
  resolved: true
- doi: null
  arxiv: '2401.16463'
  title: 'Print-N-Grip: A Disposable, Compliant, Scalable and One-Shot 3D-Printed
    Multi-Fingered Robotic Hand'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Both sources say ''3D printed'' without naming filament or resin, so I left
  fdm_evidence empty rather than infer the process; that is the main thing a re-scrape
  of the full texts could fix. Overlap: candidate source card for the registry gaps
  `route` (tendon routing, biology intersegmental muscle bands) and `return_strip`
  (passive extensor-ligament return), and a printed-joint reference for `flexure`;
  it duplicates `ratchet` in nothing (that is a lock, this is a hinge). Biology caveat:
  no cited paper measures human finger anatomy, the joint here is engineered, so bio_scale_mm
  [15, 45] is the ordinary human phalanx range and is NOT source-reported; the source
  gives forces and masses only. Class drift: this is a finger-segment joint rather
  than a wrist/mount, kept because the mechanism class list also covers compliant
  mechanisms and it fills two gaps.'
provenance:
  query: spherical compliant mechanism 3D printed
  seed: s158
  source: s2
  worker: s158
  batch: 1
---

# Human finger anisotropic tendon joint

Organism: Homo sapiens (finger interphalangeal joints and their tendons).

Structure. A finger hinge printed as one monolithic body that is soft in the flexion plane and stiff in the other five motions, with a tendon running along it like a rack gear past a small motor. Restraint sits only on the palm side of the finger and palm, leaving the fingertip skin in contact with the object.

Function. Flexes the finger from a single tendon pull while the printed body itself resists sideways play and returns the finger on release. In the source it let healthy wearers assist power and pincer grasps and move objects under 200 g at 177 g total mass (73 g for the exoskeleton alone).

Mechanism. Anisotropic flexibility is built into the printed geometry, so the tendon's tension is spent on flexion instead of bleeding into lateral or twist deflection. Treating the tendon as a rack driven by a pinion makes pull displacement linear in motor angle, and tip displacement came out proportional to applied load in the compliant designs. The stored elastic energy in the soft hinge is the return stroke, so no second actuator or spring is needed.

Scale: organism 15 to 45 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- 3D-printed compliant finger-joint mechanism with anisotropic flexibility in a tendon-driven hand exoskeleton (73 g mechanism, 177 g with motor), process and material not stated, Minamii & Yoshikawa 2024
- one-shot printed tendon-based underactuated multi-fingered hand (Print-N-Grip), scalable finger count and size, disposable base, process and material not stated in the abstract, Laron 2024

References:
- A Hand Exoskeleton With 3D-Printed Compliant Mechanisms to Assist Grasping (2024), doi:10.1109/embc53108.2024.10782652
- Print-N-Grip: A Disposable, Compliant, Scalable and One-Shot 3D-Printed Multi-Fingered Robotic Hand (2024), arXiv:2401.16463

Notes. Both sources say '3D printed' without naming filament or resin, so I left fdm_evidence empty rather than infer the process; that is the main thing a re-scrape of the full texts could fix. Overlap: candidate source card for the registry gaps `route` (tendon routing, biology intersegmental muscle bands) and `return_strip` (passive extensor-ligament return), and a printed-joint reference for `flexure`; it duplicates `ratchet` in nothing (that is a lock, this is a hinge). Biology caveat: no cited paper measures human finger anatomy, the joint here is engineered, so bio_scale_mm [15, 45] is the ordinary human phalanx range and is NOT source-reported; the source gives forces and masses only. Class drift: this is a finger-segment joint rather than a wrist/mount, kept because the mechanism class list also covers compliant mechanisms and it fills two gaps.
