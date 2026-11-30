---
id: blk_marker_embedded_disposable_flexure
name: Marker-embedded disposable flexure finger
organism: None claimed by source (printed compliant finger with optical read-out;
  the mammalian fingertip pad sensing its own deformation under load is the functional
  analogue, my analogy not the paper's claim)
structure: A monolithic finger part with integrated fiducial markers, flexure joints
  and a mechanical end stop, manufactured in a single 3D-printing step on a low-cost
  consumer-grade printer and plugged into a base that carries a hollow-shaft stepper,
  its worm gear, and a miniature camera with lighting looking at the markers; finger
  parts vary in contact section, tip stiffness and finger count and are disposable.
function: It measures its own gripping force and the six-axis force/torque on the
  gripper from finger deformation seen by the internal camera, so fragile things -
  a miniature gear, a berry - can be held at a chosen force without an external or
  wrist-mounted force sensor, with visual servoing from the same image.
mechanism: Contact with an object deforms the compliant fingertip; the camera tracks
  the marker positions and radii, and a fitted model maps marker motion plus motor
  shaft angle to gripping force and six-axis F/T, trained on only 31-141 data points.
  The flexure joints keep the rotation centre almost still, which is what makes the
  deformation reading clean, and the worm gear both couples the hollow-shaft stepper
  to the fingers and holds the pose. The coarse version estimated gripping force with
  0.09-0.19 N absolute error up to 1.11 N, at up to 30 Hz with 60 ms worst-case delay.
bio_scale_mm:
- 15.0
- 35.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Seezer disposable monolithic finger part with integrated fiducial markers, flexure
  joints and end stop, printed in a single 3D printing step on a low-cost consumer-grade
  printer (material and process not stated in the readable text), Duverney et al.
  2026
actuation:
- servo
- passive
parameters:
- name: maximum tested gripping force
  min: 1.11
  max: 1.11
  unit: N
  note: coarse finger part version
- name: gripping force absolute error
  min: 0.09
  max: 0.19
  unit: N
  note: average over the tested range
- name: relative F/T error
  min: 8
  max: 29
  unit: '%'
  note: 8-24% coarse, 10-29% fine version
- name: estimation update rate
  min: 30
  max: 30
  unit: Hz
  note: camera-framerate limited; worst-case delay 60 ms
- name: calibration data points
  min: 31
  max: 141
  unit: count
  note: marker positions, tip forces and motor angle only
- name: tip stiffness versions
  min: 2
  max: 2
  unit: count
  note: coarse (medium tip stiffness) and fine (soft tip stiffness) printed variants
- name: fingers per gripper
  min: null
  max: null
  unit: count
  note: finger count is a stated design variable of the family; no counts given
- name: flexure hinge thickness
  min: null
  max: null
  unit: mm
  note: not in the readable text; this is the dimension that sets both the hinge and
    the force reading, a template must expose it
references:
- doi: 10.1038/s44182-026-00075-2
  arxiv: null
  title: Affordable 3D-printed miniature robotic gripper with integrated camera for
    vision-based force and torque sensing
  year: 2026
  resolved: true
tags:
- grasp
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: mechanistically the sensing sibling of blk_self_sensing_monolithic_flexure_finger
  and blk_sensorised_soft_fingertip_dome; new content is a single-step disposable
  printed finger whose own embedded markers are the sensor, the worm-gear-and-hollow-shaft
  drive, and a 31-141-point calibration procedure a brick could inherit. The one-part-swap
  idea also matches a cleaning gripper that wears its tips out. Only the first ~20,000
  characters of the open-access text were available (through the Discussion); the
  Methods section naming material and printer was never seen, so under the no-inference
  rule nothing goes in fdm_evidence although ''low-cost consumer-grade printer'' and
  a printed-in marker strongly suggest filament. bio_scale_mm 15-35 mm and the finger-part
  sizes are my estimates from the berry and miniature-gear tasks, not source-reported;
  the camera and light sources are bought, not printed.'
provenance:
  query: single servo linkage finger 3D printed gripper
  seed: k006
  source: s2
  worker: k006
  batch: 2
---

# Marker-embedded disposable flexure finger

Organism: None claimed by source (printed compliant finger with optical read-out; the mammalian fingertip pad sensing its own deformation under load is the functional analogue, my analogy not the paper's claim).

Structure. A monolithic finger part with integrated fiducial markers, flexure joints and a mechanical end stop, manufactured in a single 3D-printing step on a low-cost consumer-grade printer and plugged into a base that carries a hollow-shaft stepper, its worm gear, and a miniature camera with lighting looking at the markers; finger parts vary in contact section, tip stiffness and finger count and are disposable.

Function. It measures its own gripping force and the six-axis force/torque on the gripper from finger deformation seen by the internal camera, so fragile things - a miniature gear, a berry - can be held at a chosen force without an external or wrist-mounted force sensor, with visual servoing from the same image.

Mechanism. Contact with an object deforms the compliant fingertip; the camera tracks the marker positions and radii, and a fitted model maps marker motion plus motor shaft angle to gripping force and six-axis F/T, trained on only 31-141 data points. The flexure joints keep the rotation centre almost still, which is what makes the deformation reading clean, and the worm gear both couples the hollow-shaft stepper to the fingers and holds the pose. The coarse version estimated gripping force with 0.09-0.19 N absolute error up to 1.11 N, at up to 30 Hz with 60 ms worst-case delay.

Scale: organism 15 to 35 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Seezer disposable monolithic finger part with integrated fiducial markers, flexure joints and end stop, printed in a single 3D printing step on a low-cost consumer-grade printer (material and process not stated in the readable text), Duverney et al. 2026

References:
- Affordable 3D-printed miniature robotic gripper with integrated camera for vision-based force and torque sensing (2026), doi:10.1038/s44182-026-00075-2

Notes. OVERLAP: mechanistically the sensing sibling of blk_self_sensing_monolithic_flexure_finger and blk_sensorised_soft_fingertip_dome; new content is a single-step disposable printed finger whose own embedded markers are the sensor, the worm-gear-and-hollow-shaft drive, and a 31-141-point calibration procedure a brick could inherit. The one-part-swap idea also matches a cleaning gripper that wears its tips out. Only the first ~20,000 characters of the open-access text were available (through the Discussion); the Methods section naming material and printer was never seen, so under the no-inference rule nothing goes in fdm_evidence although 'low-cost consumer-grade printer' and a printed-in marker strongly suggest filament. bio_scale_mm 15-35 mm and the finger-part sizes are my estimates from the berry and miniature-gear tasks, not source-reported; the camera and light sources are bought, not printed.
