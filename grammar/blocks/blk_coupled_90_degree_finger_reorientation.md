---
id: blk_coupled_90_degree_finger_reorientation
name: Coupled 90-degree finger reorientation
organism: Primates incl. Homo sapiens (thumb-to-finger opposition and grasp posture
  switching); engineered counterpart in the OpenHand Model O
structure: Two of the three finger bases sit on rotation mounts that each turn through
  90 degrees, from facing the fixed thumb to facing one another, and the two mounts
  are mechanically linked so the pair counts as a single degree of freedom; the third
  finger is fixed to the palm.
function: It reconfigures the whole hand between an opposed posture and a side-by-side
  posture without spending an actuator, which is how one underactuated hand covers
  both pinch-type and wrap-type contacts across a wide object set. The cost is that
  the two swinging fingers can never be set independently.
mechanism: One drive motion is split to the two rotating carriers by the coupling,
  so they swing together to the same angle. The fingers themselves stay single-DoF
  and tendon-driven, so they conform within whichever posture the coupling has just
  set. Keeping two physical rotations behind one DoF is what holds the hand at four
  DoF for four servos.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- The coupling and rotating finger bases are part of the ABS 3D-printed Model O structure,
  process not stated in the source - James et al. 2019 (arXiv 1907.07535)
actuation:
- servo
parameters:
- name: finger rotation range
  min: 90
  max: 90
  unit: deg
  note: from facing the thumb to facing each other
- name: coupled rotating fingers
  min: 2
  max: 2
  unit: count
  note: the third finger is fixed to the palm
- name: degrees of freedom of the coupling
  min: 1
  max: 1
  unit: count
  note: two rotations, one input
- name: fixed fingers
  min: 1
  max: 1
  unit: count
  note: the thumb, bolted to the palm
- name: servos driving the rotation
  min: null
  max: null
  unit: count
  note: not stated; 4 DoF with 4 MX-28T servos implies one servo for this coupled
    rotation
- name: mount pitch diameter
  min: null
  max: null
  unit: mm
  note: no dimensions reported in this source
references:
- doi: null
  arxiv: '1907.07535'
  title: 'Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered
    tactile robot hand'
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.75
status: parked
restricted: false
notes: 'Overlap: closest existing cards are blk_coaxial_direct_driven_thumb_cmc (already
  a source of the dxl_wrist brick), blk_thumb_saddle_cmc_opposition_joint (source
  of finger_root) and blk_saddle_thumb_with_cable_crossed_abduction. The distinct
  piece is that two rotating finger bases are driven as ONE degree of freedom by a
  printed linkage, i.e. a posture-select brick at the finger_root/palm interface rather
  than an opposition joint. print_scale_mm 25-70 mm is my proposal for a mount pair
  plus coupling link on a cobot palm; the source gives no dimensions, and bio_scale_mm
  is a human palm breadth I supplied. Confidence is lower than the tendon finger because
  the source never states how the rotation is driven or coupled, so the linkage geometry
  is inference from ''mechanically coupled''.'
provenance:
  query: OpenHand underactuated
  seed: v017
  source: arxiv
  worker: v017
  batch: 2
---

# Coupled 90-degree finger reorientation

Organism: Primates incl. Homo sapiens (thumb-to-finger opposition and grasp posture switching); engineered counterpart in the OpenHand Model O.

Structure. Two of the three finger bases sit on rotation mounts that each turn through 90 degrees, from facing the fixed thumb to facing one another, and the two mounts are mechanically linked so the pair counts as a single degree of freedom; the third finger is fixed to the palm.

Function. It reconfigures the whole hand between an opposed posture and a side-by-side posture without spending an actuator, which is how one underactuated hand covers both pinch-type and wrap-type contacts across a wide object set. The cost is that the two swinging fingers can never be set independently.

Mechanism. One drive motion is split to the two rotating carriers by the coupling, so they swing together to the same angle. The fingers themselves stay single-DoF and tendon-driven, so they conform within whichever posture the coupling has just set. Keeping two physical rotations behind one DoF is what holds the hand at four DoF for four servos.

Scale: organism 70 to 100 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- The coupling and rotating finger bases are part of the ABS 3D-printed Model O structure, process not stated in the source - James et al. 2019 (arXiv 1907.07535)

References:
- Tactile Model O: Fabrication and testing of a 3D-printed, three-fingered tactile robot hand (2019), arXiv:1907.07535

Notes. Overlap: closest existing cards are blk_coaxial_direct_driven_thumb_cmc (already a source of the dxl_wrist brick), blk_thumb_saddle_cmc_opposition_joint (source of finger_root) and blk_saddle_thumb_with_cable_crossed_abduction. The distinct piece is that two rotating finger bases are driven as ONE degree of freedom by a printed linkage, i.e. a posture-select brick at the finger_root/palm interface rather than an opposition joint. print_scale_mm 25-70 mm is my proposal for a mount pair plus coupling link on a cobot palm; the source gives no dimensions, and bio_scale_mm is a human palm breadth I supplied. Confidence is lower than the tendon finger because the source never states how the rotation is driven or coupled, so the linkage geometry is inference from 'mechanically coupled'.
