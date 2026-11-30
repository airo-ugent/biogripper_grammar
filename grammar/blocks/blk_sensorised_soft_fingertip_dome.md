---
id: blk_sensorised_soft_fingertip_dome
name: Sensorised soft fingertip dome
organism: Mammalia glabrous fingertip pad (mechanoreceptors, abstracted)
structure: A shallow polyurethane dome over eight barometric pressure sensors, each
  element 20 mm in diameter, mounted at the tip of each gripper finger. The skin over
  the dome is continuous and contact is reported as two angles plus a 3-axis force
  in the local contact frame.
function: Tells the animal or the hand where it touches, how hard, and in which tangential
  direction the load is drifting, which is what lets a grip tighten before the object
  slips away. In the published system it drives an anti-slip normal-force increase
  and a 150 ms re-grasp that walks the contacts to antipodal points.
mechanism: 'A local load deflects the compliant dome and redistributes pressure across
  the eight elements, and a trained network maps that pattern to contact location
  plus normal and shear force. The controller raises normal force in proportion to
  measured shear so the resultant stays inside an assumed friction cone, and if the
  contact normals fall outside the antipodal threshold it re-plans from the estimated
  object centre. Envelope: saturation near 25 N normal, resolution better than 0.5
  N, 200 Hz per element.'
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: dome_diameter_mm
  min: 20
  max: 45
  unit: mm
  note: upper bound inferred from eight 20 mm elements under one dome, not stated
- name: element_diameter_mm
  min: 20
  max: 20
  unit: mm
  note: stated sensor diameter
- name: element_count
  min: 8
  max: 8
  unit: null
  note: pressure elements per fingertip
- name: normal_force_saturation_n
  min: 25
  max: 25
  unit: N
  note: keep below the finger's 50 N maximum grasp force
- name: force_resolution_n
  min: 0.5
  max: 0.5
  unit: N
  note: reported as better than 0.5 N
- name: sample_rate_hz
  min: 200
  max: 200
  unit: Hz
  note: per element; sets the reflex latency budget
- name: pad_thickness_mm
  min: null
  max: null
  unit: mm
  note: dome thickness not reported in the extracted text
references:
- doi: null
  arxiv: '2208.04487'
  title: Fast Reflexive Grasping with a Proprioceptive Teleoperation Platform
  year: 2022
  resolved: true
tags:
- conform
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: a reference for pad_pocket (Hall taxel pocket), same architecture
  of embedded transducers under a continuous compliant skin but a different modality,
  and the only batch-01 source closing a grip reflex from pad data, which bears on
  holding media under contact disturbance (I1-I4). Not a print at all: the dome is
  polyurethane with unstated process, so it goes in neither evidence list rather than
  being mislabelled; the printable part is a TPU shell over a sensor board. The mechanoreceptor
  biology is textbook framing, not from this source. Confidence 0.5 because the load-spreading
  dome prints but the eight-channel readout and calibration are electronics outside
  a build123d template.'
provenance:
  query: quasi-direct drive gripper
  seed: s172
  source: arxiv
  worker: s172
  batch: 1
---

# Sensorised soft fingertip dome

Organism: Mammalia glabrous fingertip pad (mechanoreceptors, abstracted).

Structure. A shallow polyurethane dome over eight barometric pressure sensors, each element 20 mm in diameter, mounted at the tip of each gripper finger. The skin over the dome is continuous and contact is reported as two angles plus a 3-axis force in the local contact frame.

Function. Tells the animal or the hand where it touches, how hard, and in which tangential direction the load is drifting, which is what lets a grip tighten before the object slips away. In the published system it drives an anti-slip normal-force increase and a 150 ms re-grasp that walks the contacts to antipodal points.

Mechanism. A local load deflects the compliant dome and redistributes pressure across the eight elements, and a trained network maps that pattern to contact location plus normal and shear force. The controller raises normal force in proportion to measured shear so the resultant stays inside an assumed friction cone, and if the contact normals fall outside the antipodal threshold it re-plans from the estimated object centre. Envelope: saturation near 25 N normal, resolution better than 0.5 N, 200 Hz per element.

Scale: organism 20 to 45 mm; proposed brick 20 to 45 mm.

References:
- Fast Reflexive Grasping with a Proprioceptive Teleoperation Platform (2022), arXiv:2208.04487

Notes. Overlap: a reference for pad_pocket (Hall taxel pocket), same architecture of embedded transducers under a continuous compliant skin but a different modality, and the only batch-01 source closing a grip reflex from pad data, which bears on holding media under contact disturbance (I1-I4). Not a print at all: the dome is polyurethane with unstated process, so it goes in neither evidence list rather than being mislabelled; the printable part is a TPU shell over a sensor board. The mechanoreceptor biology is textbook framing, not from this source. Confidence 0.5 because the load-spreading dome prints but the eight-channel readout and calibration are electronics outside a build123d template.
