---
id: blk_optical_tactile_fingertip_on_servo
name: Optical tactile fingertip on servo gripper
organism: Homo sapiens (the glabrous tactile fingertip is the functional counterpart;
  neither abstract states the biological inspiration explicitly)
structure: A printed fingertip-scale optical tactile sensor replaces the thumb of
  a Yale OpenHand Model M2 servo gripper (TacThumb) or fits a GR2 two-finger gripper
  platform; contact on its surface is read out optically, and both grippers perform
  the reported manipulation with printed fingers.
function: It localises a test cylinder along the thumb to sub-millimetre accuracy
  while the finger rolls it, and the GR2 TacTip gripper reorients 20, 25, 30 and 35
  mm cylinders in-hand through 42 to 67 degrees with average orientation error below
  5 degrees, using tactile feedback alone.
mechanism: Sliding and rolling contact deforms the compliant tip and the optical readout
  maps that deformation to contact position along the sensing surface; a model-free
  Bayesian active-perception controller then drives the servo joints to move the object
  toward a target pose from tactile signals only.
bio_scale_mm:
- 20.0
- 35.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence:
- TacThumb optical tactile thumb integrated on the Yale OpenHand M2 gripper, 3-D printed,
  process unstated, Ward-Cherrier 2016
- GR2 TacTip tactile gripper, 3D-printed tactile gripper per title, process unstated
  in the abstract, Ward-Cherrier 2017
actuation:
- servo
- host_jaw
parameters:
- name: reoriented cylinder diameter
  min: 20
  max: 35
  unit: mm
  note: the in-hand manipulation object sizes demonstrated
- name: reorientation range
  min: 42
  max: 67
  unit: deg
  note: achieved ranges per cylinder
- name: orientation error
  min: 0
  max: 5
  unit: deg
  note: average error along manipulation trajectories
- name: contact localisation accuracy
  min: 0
  max: 1
  unit: mm
  note: submillimetre localisation along the TacThumb
references:
- doi: 10.1109/lra.2016.2514420
  arxiv: null
  title: Tactile Manipulation With a TacThumb Integrated on the Open-Hand M2 Gripper
  year: 2016
  resolved: true
- doi: 10.1109/lra.2017.2719761
  arxiv: null
  title: Model-Free Precise in-Hand Manipulation with a 3D-Printed Tactile Gripper
  year: 2017
  resolved: true
tags:
- grasp
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps the pad_pocket brick (Hall taxel fingertip) and blk_monolithic_lattice_gripper_with_embedded
  (embedded optical waveguides); it adds the servo-gripper integration route for a
  tactile fingertip and quantitative in-hand manipulation targets (20-35 mm cylinders,
  sub-mm localisation) a sensing pad template could be sized against. Important limitation:
  the downloaded full text for the 2017 paper was only the institutional landing page,
  so the sensor''s internal structure (membrane, pins or markers) is not evidenced
  here and is deliberately not described; both abstracts say printed without naming
  filament, so the evidence lists are in other_print_evidence, which caps confidence
  at 0.55. bio_scale_mm uses the demonstrated cylinder diameters, the only sizes stated;
  print_scale_mm 15-30 mm is my proposed fingertip replacement pad sized to grip them.'
provenance:
  query: Dynamixel 3D printed gripper
  seed: v041
  source: openalex
  worker: v041
  batch: 2
---

# Optical tactile fingertip on servo gripper

Organism: Homo sapiens (the glabrous tactile fingertip is the functional counterpart; neither abstract states the biological inspiration explicitly).

Structure. A printed fingertip-scale optical tactile sensor replaces the thumb of a Yale OpenHand Model M2 servo gripper (TacThumb) or fits a GR2 two-finger gripper platform; contact on its surface is read out optically, and both grippers perform the reported manipulation with printed fingers.

Function. It localises a test cylinder along the thumb to sub-millimetre accuracy while the finger rolls it, and the GR2 TacTip gripper reorients 20, 25, 30 and 35 mm cylinders in-hand through 42 to 67 degrees with average orientation error below 5 degrees, using tactile feedback alone.

Mechanism. Sliding and rolling contact deforms the compliant tip and the optical readout maps that deformation to contact position along the sensing surface; a model-free Bayesian active-perception controller then drives the servo joints to move the object toward a target pose from tactile signals only.

Scale: organism 20 to 35 mm; proposed brick 15 to 30 mm.

Other print evidence (not FDM):
- TacThumb optical tactile thumb integrated on the Yale OpenHand M2 gripper, 3-D printed, process unstated, Ward-Cherrier 2016
- GR2 TacTip tactile gripper, 3D-printed tactile gripper per title, process unstated in the abstract, Ward-Cherrier 2017

References:
- Tactile Manipulation With a TacThumb Integrated on the Open-Hand M2 Gripper (2016), doi:10.1109/lra.2016.2514420
- Model-Free Precise in-Hand Manipulation with a 3D-Printed Tactile Gripper (2017), doi:10.1109/lra.2017.2719761

Notes. Overlaps the pad_pocket brick (Hall taxel fingertip) and blk_monolithic_lattice_gripper_with_embedded (embedded optical waveguides); it adds the servo-gripper integration route for a tactile fingertip and quantitative in-hand manipulation targets (20-35 mm cylinders, sub-mm localisation) a sensing pad template could be sized against. Important limitation: the downloaded full text for the 2017 paper was only the institutional landing page, so the sensor's internal structure (membrane, pins or markers) is not evidenced here and is deliberately not described; both abstracts say printed without naming filament, so the evidence lists are in other_print_evidence, which caps confidence at 0.55. bio_scale_mm uses the demonstrated cylinder diameters, the only sizes stated; print_scale_mm 15-30 mm is my proposed fingertip replacement pad sized to grip them.
