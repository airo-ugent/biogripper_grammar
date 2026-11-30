---
id: blk_palmar_plate_extension_stop
name: Palmar plate extension stop
organism: Homo sapiens (finger MCP/PIP joint)
structure: A thin rectangular fibrous sheet on the palmar face of each finger joint,
  spanning the bone ends and anchored laterally into the accessory ligaments so it
  hangs suspended over the joint. Behind it the joint is enclosed in a fibrous capsule
  whose inner synovial membrane coats the bone ends with articular cartilage less
  than 1 mm thick.
function: The sheet blocks hyperextension while still allowing full flexion, so the
  joint keeps stability under load and the flexor tendon gets a smooth low-friction
  floor to glide across. The capsule and cartilage together limit range of motion,
  cushion impact and supply the passive torque of the joint.
mechanism: Extension takes the sheet up taut between its membranous proximal and fibrous
  distal portions until its stiffness halts rotation; in flexion it folds and the
  tendon slides over it. Collateral ligaments on both sides of the axis resist lateral
  opening, and the accessory ligaments keep the plate suspended so it neither buckles
  nor jams. Printed as a thin TPU web bonded at both ends across a hinge, the same
  web is a hard ROM stop and a tendon bearing surface in one part.
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 25.0
- 55.0
fdm_evidence: []
other_print_evidence:
- rigid hinge-jointed phalanges 46-51 mm, 3D-printed (process and material unstated),
  Yin 2025
actuation:
- passive
- tendon
parameters:
- name: fibrous plate thickness
  min: 0.3
  max: 1.0
  unit: mm
  note: scaled from the reported less-than-1 mm finger articular cartilage (Liu 2024);
    1-2 TPU walls
- name: plate span across joint
  min: 10
  max: 25
  unit: mm
  note: roughly one third of the phalanx length it bridges; no direct value in Liu
    2024
- name: printed phalanx length
  min: 46
  max: 51
  unit: mm
  note: 3D-printed rigid phalanges of a biomimetic finger, Yin 2025
- name: joint ROM as percent of human
  min: 87
  max: 113
  unit: '%'
  note: DIP 113, PIP 87, MCP 88 in the SMA-tendon anatomical finger, Liu 2024
- name: tendon pre-tension
  min: 2
  max: 2
  unit: N
  note: slack-free pre-tension used for moment-arm identification, Li 2024
- name: extension-stop sampling step
  min: 10
  max: 10
  unit: deg
  note: joint positions stepped every 10 deg while identifying the elastic and friction
    torque, Li 2024; use as print play tolerance
references:
- doi: 10.3390/biomimetics9030151
  arxiv: null
  title: Anatomically-Inspired Robotic Finger with SMA Tendon Actuation for Enhanced
    Biomimetic Functionality
  year: 2024
  resolved: true
- doi: 10.1109/iros58592.2024.10801538
  arxiv: '2408.13044'
  title: Identification and validation of the dynamic model of a tendon-driven anthropomorphic
    finger
  year: 2024
  resolved: true
- doi: 10.1017/s0263574725102014
  arxiv: null
  title: 'Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation
    for adaptive and human-like grasping'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: brick `return_strip` (antagonist, ''extensor ligaments'') and the
  pending `dxl_joint` cover soft-tissue restraint at a printed joint; this brick adds
  a palmar sheet that hard-stops extension and doubles as the tendon gliding floor.
  Liu 2024 is a strong biomimetic reference but the copy I could read is cut off inside
  section 2.1, so its print process and materials are not visible and no FDM claim
  is made here; the printed evidence cited is a hinge-jointed phalanx analog from
  Yin 2025, not a volar plate. bio_scale_mm is an estimate: the only linear figure
  in the readable text is cartilage under 1 mm, and 15 mm is about a third of the
  46-51 mm printed phalanx proxy from Yin 2025. print_scale_mm chosen for a cobot
  finger segment with a joint at one end.'
provenance:
  query: anthropomorphic finger servo tendon combined actuation
  seed: s174
  source: s2
  worker: s174
  batch: 1
---

# Palmar plate extension stop

Organism: Homo sapiens (finger MCP/PIP joint).

Structure. A thin rectangular fibrous sheet on the palmar face of each finger joint, spanning the bone ends and anchored laterally into the accessory ligaments so it hangs suspended over the joint. Behind it the joint is enclosed in a fibrous capsule whose inner synovial membrane coats the bone ends with articular cartilage less than 1 mm thick.

Function. The sheet blocks hyperextension while still allowing full flexion, so the joint keeps stability under load and the flexor tendon gets a smooth low-friction floor to glide across. The capsule and cartilage together limit range of motion, cushion impact and supply the passive torque of the joint.

Mechanism. Extension takes the sheet up taut between its membranous proximal and fibrous distal portions until its stiffness halts rotation; in flexion it folds and the tendon slides over it. Collateral ligaments on both sides of the axis resist lateral opening, and the accessory ligaments keep the plate suspended so it neither buckles nor jams. Printed as a thin TPU web bonded at both ends across a hinge, the same web is a hard ROM stop and a tendon bearing surface in one part.

Scale: organism 1 to 15 mm; proposed brick 25 to 55 mm.

Other print evidence (not FDM):
- rigid hinge-jointed phalanges 46-51 mm, 3D-printed (process and material unstated), Yin 2025

References:
- Anatomically-Inspired Robotic Finger with SMA Tendon Actuation for Enhanced Biomimetic Functionality (2024), doi:10.3390/biomimetics9030151
- Identification and validation of the dynamic model of a tendon-driven anthropomorphic finger (2024), doi:10.1109/iros58592.2024.10801538
- Bioinspired multi-joint hybrid finger: fabric-reinforced pneumatic actuation for adaptive and human-like grasping (2025), doi:10.1017/s0263574725102014

Notes. Overlap: brick `return_strip` (antagonist, 'extensor ligaments') and the pending `dxl_joint` cover soft-tissue restraint at a printed joint; this brick adds a palmar sheet that hard-stops extension and doubles as the tendon gliding floor. Liu 2024 is a strong biomimetic reference but the copy I could read is cut off inside section 2.1, so its print process and materials are not visible and no FDM claim is made here; the printed evidence cited is a hinge-jointed phalanx analog from Yin 2025, not a volar plate. bio_scale_mm is an estimate: the only linear figure in the readable text is cartilage under 1 mm, and 15 mm is about a third of the 46-51 mm printed phalanx proxy from Yin 2025. print_scale_mm chosen for a cobot finger segment with a joint at one end.
