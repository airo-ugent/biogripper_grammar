---
id: blk_load_cell_tripod_friction_pad
name: Load-cell tripod friction pad
organism: Not biological - engineered force-sensing gripping pad on a NAO humanoid
  (Han et al. 2024)
structure: A circular plate with a bonded flat rubber friction face stands on the
  tips of three one-axis load cells, which bolt to a printed support and base plate;
  the plate carries a ring of holes used as loading points for calibration and the
  head weighs 35 g.
function: Reads the normal grip force and the centre of pressure of the contact patch,
  so the controller sizes the squeeze from a friction limit before slip and does not
  have to catch slip after it starts. Two orthogonal holes in the parts form a universal
  joint that lets the pad seat itself on the box face.
mechanism: The three normal readings sum to the grip force, and the point where their
  moments cancel is the centre of pressure. CoP sitting near a pad edge says the face
  is misaligned or about to pivot, and the alignment loop rotates the wrist until
  it recentres; limit-surface theory then sums friction over the whole contact patch
  to set the force needed to hold, using a hemisphere-shaped limit surface for full
  contact and a flat circle for edge contact.
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- PLA support, base plate, circular plate and NAO glove, all described as 3-D printed
  with no process stated, Han et al. 2024
- Friction face is a separate bonded rubber pad, not printed, Han et al. 2024
actuation:
- host_jaw
- passive
- servo
parameters:
- name: load_cell_count
  min: 3
  max: 3
  unit: cells
  note: tripod of BF-02088 1-D cells under a common plate
- name: universal_joint_travel
  min: 25
  max: 25
  unit: deg
  note: printed two-hole joint, limited by the parts themselves
- name: calibration_holes
  min: 19
  max: 19
  unit: holes
  note: circular-patterned holes drilled into the printed plate
- name: normal_force_mae
  min: 0.013
  max: 0.017
  unit: N
  note: left and right pad after weight calibration
- name: cop_error_uncalibrated
  min: 4.75
  max: 5.0
  unit: mm
  note: raw CoP is pulled toward the nearest sensor
- name: cop_error_calibrated
  min: 0.99
  max: 1.0
  unit: mm
  note: after a third-order polynomial correction on sensor-relative position
- name: update_rate
  min: 85
  max: 85
  unit: Hz
  note: median-filtered wireless stream per pad
- name: head_mass
  min: 35
  max: 35
  unit: g
  note: per pad including electronics, under 45 US dollars in parts
references:
- doi: null
  arxiv: '2405.20969'
  title: Design, Calibration, and Control of Compliant Force-sensing Gripping Pads
    for Humanoid Robots
  year: 2024
  resolved: true
tags:
- grasp
- conform
confidence: 0.72
status: verified
restricted: false
notes: 'Contribution is a printable fingertip spec for friction-limited gripping:
  three normal-force points under one pad, CoP as an alignment signal, and published
  error bars (1 mm CoP, 0.017 N normal force) that a template can be checked against.
  Overlaps pad_pocket (Hall taxel pocket with Halberd header), blk_bump_and_uvula_printed_force_pocket,
  blk_shear_reading_elastomeric_skin_pad, blk_human_palm_shear_sensing_wipe_pad, blk_fingertip_friction_ridge_grip_skin
  and blk_primate_friction_ridge_moisture_pad on the pad side, and blk_passive_self_aligning_wiper_wrist_pad
  on the joint side. bio_scale_mm [30,60] is my inference of the plate size from the
  19-hole calibration ring and NAO scale - the paper states no pad diameter. print_scale_mm
  40-80 mm for a cobot fingertip head, deliberately above the source''s 35 g humanoid
  scale. The paper''s friction face is rubber sheet, so a TPU printed face is my substitution
  and untested for the calibration numbers. No FDM process stated, so fdm_evidence
  is empty against the class requirement. No embedded instructions found.'
provenance:
  query: friction pad gripper
  seed: g003
  source: arxiv
  worker: g003
  batch: 3
---

# Load-cell tripod friction pad

Organism: Not biological - engineered force-sensing gripping pad on a NAO humanoid (Han et al. 2024).

Structure. A circular plate with a bonded flat rubber friction face stands on the tips of three one-axis load cells, which bolt to a printed support and base plate; the plate carries a ring of holes used as loading points for calibration and the head weighs 35 g.

Function. Reads the normal grip force and the centre of pressure of the contact patch, so the controller sizes the squeeze from a friction limit before slip and does not have to catch slip after it starts. Two orthogonal holes in the parts form a universal joint that lets the pad seat itself on the box face.

Mechanism. The three normal readings sum to the grip force, and the point where their moments cancel is the centre of pressure. CoP sitting near a pad edge says the face is misaligned or about to pivot, and the alignment loop rotates the wrist until it recentres; limit-surface theory then sums friction over the whole contact patch to set the force needed to hold, using a hemisphere-shaped limit surface for full contact and a flat circle for edge contact.

Scale: organism 30 to 60 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- PLA support, base plate, circular plate and NAO glove, all described as 3-D printed with no process stated, Han et al. 2024
- Friction face is a separate bonded rubber pad, not printed, Han et al. 2024

References:
- Design, Calibration, and Control of Compliant Force-sensing Gripping Pads for Humanoid Robots (2024), arXiv:2405.20969

Notes. Contribution is a printable fingertip spec for friction-limited gripping: three normal-force points under one pad, CoP as an alignment signal, and published error bars (1 mm CoP, 0.017 N normal force) that a template can be checked against. Overlaps pad_pocket (Hall taxel pocket with Halberd header), blk_bump_and_uvula_printed_force_pocket, blk_shear_reading_elastomeric_skin_pad, blk_human_palm_shear_sensing_wipe_pad, blk_fingertip_friction_ridge_grip_skin and blk_primate_friction_ridge_moisture_pad on the pad side, and blk_passive_self_aligning_wiper_wrist_pad on the joint side. bio_scale_mm [30,60] is my inference of the plate size from the 19-hole calibration ring and NAO scale - the paper states no pad diameter. print_scale_mm 40-80 mm for a cobot fingertip head, deliberately above the source's 35 g humanoid scale. The paper's friction face is rubber sheet, so a TPU printed face is my substitution and untested for the calibration numbers. No FDM process stated, so fdm_evidence is empty against the class requirement. No embedded instructions found.
