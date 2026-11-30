---
id: blk_fingertip_rubbing_layer_count
name: Fingertip rubbing layer-count exploratory procedure
organism: Homo sapiens (manual exploration by dynamic rubbing)
structure: After a pinch, the two fingerpads rub the held sheet back and forth over
  itself while a compliant optical tactile skin reads the contact, the anthropomorphic
  rubbing of Dhawan et al. over DenseTact 2.0 sensors on a custom gripper.
function: Tells the handler how many layers of thin material are actually in the grasp,
  the preliminary step that fixes the crumpled-corner and wrong-layer failures in
  folding and smoothing.
mechanism: Rubbing shears the pinched layers against one another, and the resulting
  slip, stick-slip and stretch appear as elastomer deformation (optical flow), 6-axis
  wrench and joint-state signals, which a transformer maps to a layer count at 98.21%
  on cloth and 81.25% on paper. What transfers to a printed brick is the surface that
  turns a sliding stroke into repeated small shears of the media, which is also what
  a wiping stroke needs. A 568-trial labelled dataset (368 cloth, 200 paper) was released
  with the method.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: rub ridge pitch
  min: 1
  max: 4
  unit: mm
  note: proposed; spacing of ridges that grip and release the media each stroke
- name: rub ridge height
  min: 0.4
  max: 2
  unit: mm
  note: proposed; free deflection over a single fabric layer
- name: rub stroke length
  min: 5
  max: 20
  unit: mm
  note: proposed; rubbing amplitude the host jaw must supply
- name: pad backing thickness
  min: 2
  max: 8
  unit: mm
  note: proposed; compliance so the ridges follow a curved surface
- name: ridge array length
  min: 10
  max: 35
  unit: mm
  note: proposed; contact patch along the stroke direction
references:
- doi: null
  arxiv: '2409.09849'
  title: Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile
    Sensors
  year: 2024
  resolved: true
tags:
- grasp
- brush
- wipe
- capture
confidence: 0.7
status: verified
restricted: false
notes: Abstract only, and no printing is claimed, so both evidence lists are empty
  and all mm values are proposed rather than reported. bio_scale_mm [15,25] is a typical
  human fingertip-pad contact patch, not a figure from the source. Overlaps pad_bristle
  (insect grooming setae) but the ridges here shear a pinch rather than trap debris,
  so it is a separate tip texture worth keeping; it is also the state-observable half
  of a wiping brick, since the same rub that moves media can report how much media
  is held. The sensing itself needs elastomer optics, so a brick delivers only the
  mechanical part.
provenance:
  query: cloth grasping gripper
  seed: s177
  source: arxiv
  worker: s177
  batch: 1
---

# Fingertip rubbing layer-count exploratory procedure

Organism: Homo sapiens (manual exploration by dynamic rubbing).

Structure. After a pinch, the two fingerpads rub the held sheet back and forth over itself while a compliant optical tactile skin reads the contact, the anthropomorphic rubbing of Dhawan et al. over DenseTact 2.0 sensors on a custom gripper.

Function. Tells the handler how many layers of thin material are actually in the grasp, the preliminary step that fixes the crumpled-corner and wrong-layer failures in folding and smoothing.

Mechanism. Rubbing shears the pinched layers against one another, and the resulting slip, stick-slip and stretch appear as elastomer deformation (optical flow), 6-axis wrench and joint-state signals, which a transformer maps to a layer count at 98.21% on cloth and 81.25% on paper. What transfers to a printed brick is the surface that turns a sliding stroke into repeated small shears of the media, which is also what a wiping stroke needs. A 568-trial labelled dataset (368 cloth, 200 paper) was released with the method.

Scale: organism 15 to 25 mm; proposed brick 20 to 40 mm.

References:
- Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile Sensors (2024), arXiv:2409.09849

Notes. Abstract only, and no printing is claimed, so both evidence lists are empty and all mm values are proposed rather than reported. bio_scale_mm [15,25] is a typical human fingertip-pad contact patch, not a figure from the source. Overlaps pad_bristle (insect grooming setae) but the ridges here shear a pinch rather than trap debris, so it is a separate tip texture worth keeping; it is also the state-observable half of a wiping brick, since the same rub that moves media can report how much media is held. The sensing itself needs elastomer optics, so a brick delivers only the mechanical part.
