---
id: blk_rubber_band_joint_regularization_to_rest
name: Rubber-band joint regularization to rest pose
organism: None reported - rubber bands and coil springs stretched across selected
  joints of a 3D-printed backdrivable arm
structure: Elastic bands or springs are stretched off-axis between the two links of
  a joint so they stay tensioned at one chosen rest pose, and only the joints that
  carry the largest gravity moment in that pose get one (joints 2 and 3 in the UR
  instantiation). The attachment points are moulded into the printed link bodies.
function: It stops a torque-off, backdrivable arm from sagging into kinematically
  valid but useless configurations, so the device holds a natural working posture
  without any controller or brake. It also keeps the operator's attention on the task
  instead of on holding the arm up, and biases the arm away from table collision.
mechanism: 'Unregularised, the operator must apply an almost configuration-independent
  force - measured at about 1.9 N - at every height just to resist gravity, which
  masks the arm''s own kinematic limits. A band converts that constant fight into
  a restoring force that varies with pose: small near the table, larger at full reach,
  so the elastic pull itself signals configuration. Because the band is monotonic
  about the rest angle, joint torque becomes a readable function of displacement,
  which the user perceives as passive force feedback near the ends of the range.'
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Printed leader-arm links and bodies that carry the band anchor points, material
  unstated, Wu et al. 2023 (arXiv 2309.13037)
actuation:
- passive
parameters:
- name: gravity-compensated holding force
  min: 1.9
  max: 1.9
  unit: N
  note: force the user must apply with no regularizer, roughly constant with height;
    the target the band should cancel near the rest pose
- name: number of regularized joints
  min: 2
  max: 3
  unit: '-'
  note: paper applies bands only to the joints with the most gravity resistance in
    the default resting posture
- name: regularized joint index
  min: 2
  max: 3
  unit: '-'
  note: for the UR-style chain, joints 2 and 3
- name: anchor separation at rest pose
  min: 20
  max: 60
  unit: mm
  note: proposal; sets band pre-tension and the width of the flat zone around the
    natural posture
- name: restoring force at max reach
  min: 1.9
  max: 6
  unit: N
  note: source states the regularized configuration gives a higher restorative force
    far from the table than near it, without giving the far value; upper bound is
    my proposal
references:
- doi: null
  arxiv: '2309.13037'
  title: 'GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot
    Manipulators'
  year: 2023
  resolved: true
tags:
- stiffen
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'Direct printed-evidence companion to the existing blk_elastic_ligament_joint_regularization
  card (mammalian accessory ligaments): this reference is a robot that reproduces
  the same trick with rubber bands and reports numbers (1.9 N unregularised holding
  force, regularization on the two gravity-dominant joints only), which the biology
  card cannot. Also overlaps the library brick return_strip / blk_graded_restoring_stiffness_along_the
  - the difference is that a band gives a pose-dependent rather than a length-graded
  restoring force. For a cleaning wrist this is the cheapest way to stop a torque-off
  printed finger from drooping under its own mass while wiping. bio_scale_mm here
  is the printed joint-plus-band span; the source reports no organism size.'
provenance:
  query: GELLO teleoperation
  seed: v007
  source: arxiv
  worker: v007
  batch: 2
---

# Rubber-band joint regularization to rest pose

Organism: None reported - rubber bands and coil springs stretched across selected joints of a 3D-printed backdrivable arm.

Structure. Elastic bands or springs are stretched off-axis between the two links of a joint so they stay tensioned at one chosen rest pose, and only the joints that carry the largest gravity moment in that pose get one (joints 2 and 3 in the UR instantiation). The attachment points are moulded into the printed link bodies.

Function. It stops a torque-off, backdrivable arm from sagging into kinematically valid but useless configurations, so the device holds a natural working posture without any controller or brake. It also keeps the operator's attention on the task instead of on holding the arm up, and biases the arm away from table collision.

Mechanism. Unregularised, the operator must apply an almost configuration-independent force - measured at about 1.9 N - at every height just to resist gravity, which masks the arm's own kinematic limits. A band converts that constant fight into a restoring force that varies with pose: small near the table, larger at full reach, so the elastic pull itself signals configuration. Because the band is monotonic about the rest angle, joint torque becomes a readable function of displacement, which the user perceives as passive force feedback near the ends of the range.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Printed leader-arm links and bodies that carry the band anchor points, material unstated, Wu et al. 2023 (arXiv 2309.13037)

References:
- GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators (2023), arXiv:2309.13037

Notes. Direct printed-evidence companion to the existing blk_elastic_ligament_joint_regularization card (mammalian accessory ligaments): this reference is a robot that reproduces the same trick with rubber bands and reports numbers (1.9 N unregularised holding force, regularization on the two gravity-dominant joints only), which the biology card cannot. Also overlaps the library brick return_strip / blk_graded_restoring_stiffness_along_the - the difference is that a band gives a pose-dependent rather than a length-graded restoring force. For a cleaning wrist this is the cheapest way to stop a torque-off printed finger from drooping under its own mass while wiping. bio_scale_mm here is the printed joint-plus-band span; the source reports no organism size.
