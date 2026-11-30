---
id: blk_balanced_n_1_tendon_routing_bounds
name: Balanced n+1 tendon routing bounds
organism: None reported (Robonaut-2 humanoid finger, three joints and four tendons;
  the loose analogue is the extrinsic flexor and extensor tendon set of a human hand)
structure: n joints served by n+1 tendons, each tendon crossing each joint with a
  signed routing radius, so the tendon map R is full row rank and has an all-positive
  null space. A balanced layout makes the signed radii of each joint sum to zero,
  meaning equal tensions produce no net torque at all.
function: Keeps every cable in tension at all times with the fewest winches, so a
  finger can drive and resist in both directions and never goes slack when the joint
  is disturbed - the minimum-actuator arrangement for a fully determined torque-controlled
  finger.
mechanism: The internal tension t is solved in closed form, t = max over i of (f_min
  - A_i tau)/a_i, which sets the lowest tendon exactly at its anti-slack floor and
  therefore minimises the internal force. If a tendon would exceed f_max, the commanded
  torques are scaled by a factor alpha between 0 and 1, which caps cable load and
  prevents saturation-induced coupling between joints; the scaled solution only rarely
  needs one re-indexing iteration, observed on fewer than 2 percent of three million
  tested torque triples, and never at all when f_min = 0 or the routing is balanced.
  Raising that internal tension stiffens the joints without moving them, so t doubles
  as the stiffness command.
bio_scale_mm:
- 15.0
- 90.0
print_scale_mm:
- 80.0
- 170.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: joints per finger
  min: 3
  max: 3
  unit: count
  note: Robonaut-2 index finger
- name: tendons per finger
  min: 4
  max: 4
  unit: count
  note: n+1; only one tendon beyond the DOF count is needed
- name: anti-slack lower tension f_min
  min: 8.9
  max: 8.9
  unit: N
  note: 2 lbf in the paper, chosen conservatively; lower floors reduce the need for
    iteration
- name: upper tension ceiling f_max
  min: 178
  max: 178
  unit: N
  note: 40 lbf, below the 50 lbf (222 N) actuator limit; a solution needs f_max >=
    (max_i a_i/a_l) f_min
- name: peak joint torque
  min: 2.9
  max: 2.9
  unit: N.m
  note: 26 in-lbf from the 50 lbf winches on that finger
- name: signed routing radii per joint
  min: 2
  max: 9
  unit: mm
  note: my mm reading of tendon-map entries 0-0.367 in the source's inch-based units;
    signs must alternate across each joint
- name: routing balance tolerance
  min: 0
  max: 0.05
  unit: ratio of summed radii
  note: 'my proposal: keep |sum of signed radii| near zero per joint so no iteration
    and no parasitic torque at equal tension'
references:
- doi: 10.1109/ichr.2010.5686289
  arxiv: null
  title: Applied joint-space torque and stiffness control of tendon-driven fingers
  year: 2010
  resolved: true
tags:
- stiffen
- lock
- grasp
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'Overlap: geometric routing belongs to the blk_route family (blk_balanced_two_tendon_stiffness_control,
  blk_annular_pulley_tendon_trochlea, blk_cable_wraps_over_phalangeal_pulley) and
  the winch side to blk_spool (blk_two_motor_pretensioned_tpu_finger, blk_two_servo_tendon_gripper_with_pulley);
  the anti-slack floor is the engineering twin of blk_tendon_slack_take_up_strain_stiffening.
  New and worth keeping: the balance condition sum of signed routing radii = 0 as
  a printable design check (a 3D-printed finger can set its routing radii exactly,
  which is how you get equal-tension stiffening with no parasitic torque), plus the
  paired floor/ceiling tensions and the joint torque. WARNINGS: the paper states ''Patents
  are pending on this work'' (GM R&D / NASA Johnson), so the tension-distribution
  CONTROL LAW may be encumbered - the routing geometry and the tension numbers are
  the safe parts to carry into a brick. The paper''s units mix inches and pounds;
  I converted forces to newtons and read the matrix entries as inch-based radii, which
  is my inference, so treat the mm radii as indicative. No print disclosure anywhere.'
provenance:
  query: antagonistic stiffness control tendon-driven joint
  seed: j024
  source: openalex
  worker: j024
  batch: 3
---

# Balanced n+1 tendon routing bounds

Organism: None reported (Robonaut-2 humanoid finger, three joints and four tendons; the loose analogue is the extrinsic flexor and extensor tendon set of a human hand).

Structure. n joints served by n+1 tendons, each tendon crossing each joint with a signed routing radius, so the tendon map R is full row rank and has an all-positive null space. A balanced layout makes the signed radii of each joint sum to zero, meaning equal tensions produce no net torque at all.

Function. Keeps every cable in tension at all times with the fewest winches, so a finger can drive and resist in both directions and never goes slack when the joint is disturbed - the minimum-actuator arrangement for a fully determined torque-controlled finger.

Mechanism. The internal tension t is solved in closed form, t = max over i of (f_min - A_i tau)/a_i, which sets the lowest tendon exactly at its anti-slack floor and therefore minimises the internal force. If a tendon would exceed f_max, the commanded torques are scaled by a factor alpha between 0 and 1, which caps cable load and prevents saturation-induced coupling between joints; the scaled solution only rarely needs one re-indexing iteration, observed on fewer than 2 percent of three million tested torque triples, and never at all when f_min = 0 or the routing is balanced. Raising that internal tension stiffens the joints without moving them, so t doubles as the stiffness command.

Scale: organism 15 to 90 mm; proposed brick 80 to 170 mm.

References:
- Applied joint-space torque and stiffness control of tendon-driven fingers (2010), doi:10.1109/ichr.2010.5686289

Notes. Overlap: geometric routing belongs to the blk_route family (blk_balanced_two_tendon_stiffness_control, blk_annular_pulley_tendon_trochlea, blk_cable_wraps_over_phalangeal_pulley) and the winch side to blk_spool (blk_two_motor_pretensioned_tpu_finger, blk_two_servo_tendon_gripper_with_pulley); the anti-slack floor is the engineering twin of blk_tendon_slack_take_up_strain_stiffening. New and worth keeping: the balance condition sum of signed routing radii = 0 as a printable design check (a 3D-printed finger can set its routing radii exactly, which is how you get equal-tension stiffening with no parasitic torque), plus the paired floor/ceiling tensions and the joint torque. WARNINGS: the paper states 'Patents are pending on this work' (GM R&D / NASA Johnson), so the tension-distribution CONTROL LAW may be encumbered - the routing geometry and the tension numbers are the safe parts to carry into a brick. The paper's units mix inches and pounds; I converted forces to newtons and read the matrix entries as inch-based radii, which is my inference, so treat the mm radii as indicative. No print disclosure anywhere.
