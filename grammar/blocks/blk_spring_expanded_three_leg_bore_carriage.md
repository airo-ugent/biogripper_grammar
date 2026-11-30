---
id: blk_spring_expanded_three_leg_bore_carriage
name: Spring-expanded three-leg bore carriage
organism: 'none (chimney/flue cleaning robot: spring-expanded three-leg wheel carriage
  carrying an off-the-shelf cylinder brush)'
structure: Three arms spaced 120 degrees around a central body, each a slider-crank
  link pair held open by a coil spring so its wheel presses outward against the pipe
  wall. A polyethylene brush (steel brush for steel pipes) is carried coaxially and
  the whole body is aluminium profiles with plastic covers.
function: Keeps wheels and brush bristles in continuous contact with a bore whose
  diameter varies, so the robot can be lowered in by hand at the chimney mouth and
  still strip soot and creosote crust on the way down. It also removes the operator
  from the fall and soot-inhalation hazard of manual sweeping.
mechanism: The spring pushes along the crank and the wall normal force follows F_C
  = F_m tan(alpha), where alpha is the fold angle of the two links (x = -2 l cos alpha,
  z = 2 l sin alpha), so diameter adaptation is purely passive with no actuator. Because
  alpha = 0 and alpha = 90 deg are both singularities, the design is clamped to the
  30-60 deg band to keep force usable and stable. Advance is capped at 0.15 m/s precisely
  so the bristles deflect and shear stubborn encrustations instead of skimming over
  them.
bio_scale_mm:
- 300.0
- 500.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: across_body_mm
  min: 300
  max: 400
  unit: mm
  note: mandatory cross-body dimension in the product design specification, for a
    400-500 mm chimney (competitor radial size 200-250 mm)
- name: folding_allowance_mm
  min: 100
  max: 100
  unit: mm
  note: radial clearance the source reserves for the retractable leg mechanism and
    for wall asperities
- name: leg_count
  min: 3
  max: 3
  unit: count
  note: three legs oriented at 120 deg, chosen for body stability
- name: fold_angle_alpha_deg
  min: 30
  max: 60
  unit: deg
  note: working band only; 0 deg and 90 deg are singular
- name: wall_force_gain_tan_alpha
  min: 0.58
  max: 1.73
  unit: '-'
  note: F_C/F_m across the 30-60 deg band; the printable spring rate is chosen through
    this
- name: advance_speed_m_per_s
  min: 0
  max: 0.15
  unit: m/s
  note: set so the brush removes the most stubborn encrustations
- name: wheel_torque_min_Nm
  min: 0.25
  max: 0.25
  unit: Nm
  note: minimum torque for static equilibrium of a wall-pressing wheel, from the source's
    eq. 6
- name: mass_ceiling_kg
  min: 0
  max: 2.2
  unit: kg
  note: device mass target (2.5 kg in the intro); carried brush limited to 0.3 kg
references:
- doi: 10.3390/machines11111024
  arxiv: null
  title: Towards the Design of a User-Friendly Chimney-Cleaning Robot
  year: 2023
  resolved: true
tags:
- conform
- scrape
- wipe
- clean
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'No organism, so bio_scale_mm [300, 500] mm is the source''s own carriage size
  (300-400 mm body cross dimension up to the 400-500 mm bore it fills); print_scale_mm
  [40, 120] mm is my proposal - the largest printed ring that still reaches duct,
  gutter and large-flask-neck bores while leaving the crank links above ~1.2 mm wall
  in TPU/PETG. Measured values captured: F_C = F_m tan(alpha); alpha 30-60 deg; min
  wheel torque 0.25 Nm; speed <= 0.15 m/s; body 300-400 mm; <= 2.2 kg; brush <= 0.3
  kg; travel 50 m; life 1000 h; 0-50 degC; cost target EUR 250. NO printing: body
  is aluminium profile, brush is off-the-shelf polyethylene or steel, so both evidence
  lists are empty by the brief''s rule. Library overlap: closest to pad_core (blk_auxetic_rib_conforming_contact_liner)
  for passive conformal normal force, and to fin_ray (blk_angled_fin_ray_strut_friction_lock)
  for a strut that jams against a wall; it differs by being a whole-bore, foldable
  carriage rather than a pad on one jaw, and by trading a spring for the tendon. The
  authors state the design has been submitted for patenting.'
provenance:
  query: laboratory glassware cleaning robot
  seed: k009
  source: s2
  worker: k009
  batch: 4
---

# Spring-expanded three-leg bore carriage

Organism: none (chimney/flue cleaning robot: spring-expanded three-leg wheel carriage carrying an off-the-shelf cylinder brush).

Structure. Three arms spaced 120 degrees around a central body, each a slider-crank link pair held open by a coil spring so its wheel presses outward against the pipe wall. A polyethylene brush (steel brush for steel pipes) is carried coaxially and the whole body is aluminium profiles with plastic covers.

Function. Keeps wheels and brush bristles in continuous contact with a bore whose diameter varies, so the robot can be lowered in by hand at the chimney mouth and still strip soot and creosote crust on the way down. It also removes the operator from the fall and soot-inhalation hazard of manual sweeping.

Mechanism. The spring pushes along the crank and the wall normal force follows F_C = F_m tan(alpha), where alpha is the fold angle of the two links (x = -2 l cos alpha, z = 2 l sin alpha), so diameter adaptation is purely passive with no actuator. Because alpha = 0 and alpha = 90 deg are both singularities, the design is clamped to the 30-60 deg band to keep force usable and stable. Advance is capped at 0.15 m/s precisely so the bristles deflect and shear stubborn encrustations instead of skimming over them.

Scale: organism 300 to 500 mm; proposed brick 40 to 120 mm.

References:
- Towards the Design of a User-Friendly Chimney-Cleaning Robot (2023), doi:10.3390/machines11111024

Notes. No organism, so bio_scale_mm [300, 500] mm is the source's own carriage size (300-400 mm body cross dimension up to the 400-500 mm bore it fills); print_scale_mm [40, 120] mm is my proposal - the largest printed ring that still reaches duct, gutter and large-flask-neck bores while leaving the crank links above ~1.2 mm wall in TPU/PETG. Measured values captured: F_C = F_m tan(alpha); alpha 30-60 deg; min wheel torque 0.25 Nm; speed <= 0.15 m/s; body 300-400 mm; <= 2.2 kg; brush <= 0.3 kg; travel 50 m; life 1000 h; 0-50 degC; cost target EUR 250. NO printing: body is aluminium profile, brush is off-the-shelf polyethylene or steel, so both evidence lists are empty by the brief's rule. Library overlap: closest to pad_core (blk_auxetic_rib_conforming_contact_liner) for passive conformal normal force, and to fin_ray (blk_angled_fin_ray_strut_friction_lock) for a strut that jams against a wall; it differs by being a whole-bore, foldable carriage rather than a pad on one jaw, and by trading a spring for the tendon. The authors state the design has been submitted for patenting.
