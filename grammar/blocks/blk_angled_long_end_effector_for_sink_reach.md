---
id: blk_angled_long_end_effector_for_sink_reach
name: Angled long end-effector for sink reach
organism: none; passive long end-effector link with fixed-angle gripper mount
structure: A long, light link bolted between the robot flange and an open-close gripper,
  with no active joint at the tip; the design variables are the link length and two
  mounting angles (flange-to-link and link-to-gripper).
function: It extends a small 4 kg-payload arm across a 2.4 m-diameter dishwashing
  task area whose far zone needs about 1.2 m reach, so the system avoids buying a
  larger arm or adding degrees of freedom.
mechanism: 'Pure geometry: reach is bought with mass-neutral extension instead of
  joint torque. A fixed tip angle is acceptable only because plate grasping leaves
  large posture tolerance, so the tip needs no DoF; the binding limits become first
  natural frequency, structural deflection and allowable joint torque of the host
  arm.'
bio_scale_mm:
- 400.0
- 400.0
print_scale_mm:
- 120.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
parameters:
- name: link_length_mm
  min: 120
  max: 400
  unit: mm
  note: source predicts ~0.400 m maximum link for a 1.2 m reach on a 4 kg arm; printed
    brick capped at 150 mm
- name: tip_mount_angle_flange_deg
  min: null
  max: null
  unit: deg
  note: an explicit design variable; the chosen value is beyond the 20,000-character
    fetched text
- name: tip_mount_angle_gripper_deg
  min: null
  max: null
  unit: deg
  note: the inside-corner-relevant angle; value not in the fetched text
- name: roll_tolerance_deg
  min: 135
  max: 180
  unit: deg
  note: posture tolerance N1 when grasping dishes, vertical-down reference
- name: pitch_tolerance_deg
  min: 0
  max: 15
  unit: deg
  note: posture tolerance N1
- name: yaw_tolerance_deg
  min: 170
  max: 180
  unit: deg
  note: posture tolerance N1
- name: gripper_opening_mm
  min: 100
  max: 100
  unit: mm
  note: assumed open-close gripper with ~10 cm range
- name: tip_plus_link_mass_kg
  min: 0.5
  max: 1.5
  unit: kg
  note: gripper plus long link total assumed ~1.500 kg for a 4 kg payload arm
references:
- doi: 10.1007/s00170-026-17785-4
  arxiv: null
  title: 'Design methodology for workspace adjustment of industrial robot arms using
    a long end-effector: implementation in a dishwashing robot system'
  year: 2026
  resolved: true
tags:
- reach
- grasp
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Read the fetched full text (experiments/scout/batch-04/hits/k008/00.txt),
  which is cut off at 20,000 characters inside section 3.3, so the built prototype
  numbers (actual link length, mounting angles, deflection and natural-frequency results)
  were not visible. Doubts: this is a system-integration result, not a biological
  mechanism, and it is not a scraper geometry either - it is carded because the two
  fixed tip mounting angles plus the posture-tolerance envelope are exactly the design
  rule for a printed inside-corner reach brick, and because the tolerance numbers
  are quotable. Overlap: finger_root (its source blk_swappable_printed_thumb_angle_insert
  is the same fixed-angle tip-mount idea) and log_spiral (blk_graded_taper_probe_curling_to_log_spiral
  for deep concave reach). FDM: none - the gripper is described as a commercially
  available pneumatically driven polymer unit, no printing stated, so the FDM gate
  is unmet; a PETG or PLA box-section link at 120-150 mm reproduces the geometry but
  stiffness/vibration at the tip is the real risk. bio_scale_mm is the source''s own
  maximum predicted link length (0.400 m), print_scale_mm truncated to the 5-150 mm
  brick range. No embedded instructions found; the file header only labels its content
  as data.'
provenance:
  query: dishwashing robot scrubbing
  seed: k008
  source: s2
  worker: k008
  batch: 4
---

# Angled long end-effector for sink reach

Organism: none; passive long end-effector link with fixed-angle gripper mount.

Structure. A long, light link bolted between the robot flange and an open-close gripper, with no active joint at the tip; the design variables are the link length and two mounting angles (flange-to-link and link-to-gripper).

Function. It extends a small 4 kg-payload arm across a 2.4 m-diameter dishwashing task area whose far zone needs about 1.2 m reach, so the system avoids buying a larger arm or adding degrees of freedom.

Mechanism. Pure geometry: reach is bought with mass-neutral extension instead of joint torque. A fixed tip angle is acceptable only because plate grasping leaves large posture tolerance, so the tip needs no DoF; the binding limits become first natural frequency, structural deflection and allowable joint torque of the host arm.

Scale: organism 400 to 400 mm; proposed brick 120 to 150 mm.

References:
- Design methodology for workspace adjustment of industrial robot arms using a long end-effector: implementation in a dishwashing robot system (2026), doi:10.1007/s00170-026-17785-4

Notes. Read the fetched full text (experiments/scout/batch-04/hits/k008/00.txt), which is cut off at 20,000 characters inside section 3.3, so the built prototype numbers (actual link length, mounting angles, deflection and natural-frequency results) were not visible. Doubts: this is a system-integration result, not a biological mechanism, and it is not a scraper geometry either - it is carded because the two fixed tip mounting angles plus the posture-tolerance envelope are exactly the design rule for a printed inside-corner reach brick, and because the tolerance numbers are quotable. Overlap: finger_root (its source blk_swappable_printed_thumb_angle_insert is the same fixed-angle tip-mount idea) and log_spiral (blk_graded_taper_probe_curling_to_log_spiral for deep concave reach). FDM: none - the gripper is described as a commercially available pneumatically driven polymer unit, no printing stated, so the FDM gate is unmet; a PETG or PLA box-section link at 120-150 mm reproduces the geometry but stiffness/vibration at the tip is the real risk. bio_scale_mm is the source's own maximum predicted link length (0.400 m), print_scale_mm truncated to the 5-150 mm brick range. No embedded instructions found; the file header only labels its content as data.
