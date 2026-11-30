---
id: blk_buckling_honeycomb_bimodal_stiffness
name: Buckling honeycomb bimodal-stiffness wrist
organism: Homo sapiens (human wrist; stiffness set by flexor-extensor co-contraction)
structure: A short annular column of twelve identical V-shaped honeycomb beam modules
  arranged with rotational symmetry around a crossed-hinge core, capped by a base
  plate that bolts to the arm and a top plate that bolts to the gripper. Only the
  diagonal and centre beams flex; the two plates stay rigid.
function: 'Humans hold a stiff wrist to place a tool accurately and then let the wrist
  flex as soon as the hand touches the environment, so the surface itself becomes
  an extra constraint (grasping a flat object, wiping an unknown contour). BiFlex
  reproduces that two-state behaviour with no actuator and no sensor: stiff in free
  space, abruptly compliant past a designed load, springing back for the next contact.'
mechanism: Each module carries the contact load axially until one diagonal beam reaches
  its Euler buckling load, at which point the ring snaps through into a much lower
  stiffness. The beam tilt angle and the beam width set where that threshold sits,
  because both enter the effective stiffness and the critical load with a cubic dependence,
  so a printed ring can be re-tuned per gripper by changing two numbers. The central
  crossed hinge turns off-centre pressing into pure compression and removes yaw, so
  the ring bends in two axes only and self-recovers on unloading.
bio_scale_mm:
- 4.0
- 23.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- honeycomb wrist module printed in TPU-95A with PLA base and top plates on a Raise3D
  Pro3, 10 h for the whole wrist and 4 h for the honeycomb alone, made in three tunings
  for Franka Hand, Robotiq 2F-85 and BaRiFlex grippers; Jeong et al. 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: diagonal beam tilt angle
  min: 5
  max: 50
  unit: deg
  note: Franka 50, Robotiq 20, BaRiFlex 5; the light/short gripper takes the large
    angle, the long one the small angle
- name: diagonal beam width
  min: 0.9
  max: 1.2
  unit: mm
  note: Franka 0.90, Robotiq 1.00, BaRiFlex 1.20; enters stiffness and critical buckling
    load cubically
- name: buckling modules per ring
  min: 12
  max: 12
  unit: count
  note: rotational symmetry so no module takes disproportionate stress and the radial
    response is isotropic
- name: target buckling torque
  min: 0.96
  max: 1.378
  unit: N m
  note: Franka 0.96, Robotiq 1.325, BaRiFlex 1.378; design window kept within a 10
    percent torque tolerance
- name: angular deflection at the buckling point
  min: 2.8
  max: 4.2
  unit: deg
  note: Table I angle column; the tilt angle and beam width are chosen so the ring
    gives at this tilt
- name: rated payload at limiting deflection
  min: 500
  max: 500
  unit: g
  note: 'design criterion: fingertip deflection stays under 10 mm while supporting
    500 g in precision mode'
- name: central crossed-hinge core height
  min: 23
  max: 23
  unit: mm
  note: inner diameter 4 mm, outer diameter 9 mm, height 23 mm; keeps the ring in
    compression and blocks yaw
- name: positional error the mount can absorb
  min: 20
  max: 20
  unit: mm
  note: insertion with a passively compliant soft wrist tolerates 20 mm hole-pose
    error and 5 degree grasp misalignment without force sensing (Shirasaka et al.
    2025, abstract only)
references:
- doi: 10.1109/lra.2025.3605095
  arxiv: '2504.08706'
  title: 'BiFlex: A Passive Bimodal Stiffness Flexible Wrist for Manipulation in Unstructured
    Environments'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2509.17666'
  title: Robust and Resilient Soft Robotic Object Insertion with Compliance-Enabled
    Contact Formation and Failure Recovery
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
- wipe
confidence: 0.85
status: promoted
restricted: false
notes: 'Direct FDM precedent: two materials in one part (TPU-95A flexures, PLA plates),
  a 4 h print for the functional element, and a closed-form rule for tuning the switch
  point, which is exactly what a brick template family needs. Overlaps: blk_antagonist_muscle_co_contraction
  and blk_human_limb_antagonistic_biarticular_stiffness_control share the biology
  (a human sets wrist stiffness by co-contraction) but drive it with actuators, and
  no existing brick is a load-threshold buckling ring; blk_sector_angle_tuned_buckling_cascade
  and blk_buckling_planta_adaptive_finger are the same buckling physics on a finger,
  not on a wrist mount; blk_isotropic_circular_periodic_rcc_ring and blk_shear_loaded_elastomer_pad_rcc_mount
  are the same isotropic compliant-mount role but at one fixed stiffness, so this
  brick''s added value is the two modes and the tunable threshold. bio_scale_mm caveat:
  the source reports no anatomical dimensions, so [4, 23] mm are the only complete
  functional-unit dimensions it gives (the central joint it substitutes for), not
  a measured wrist. print_scale_mm 45-90 mm is my proposal, a Franka/Robotiq-class
  wrist envelope; the paper''s own ring diameter is a dropped inline value, and it
  keeps the stack short on purpose to limit the torque lever arm, so height should
  stay near or below 30 mm. The honeycomb itself is stated as corrugated-cardboard-inspired,
  so the biological claim is only the stiffen-then-flex strategy, not the lattice.
  2509.17666 seen as abstract only.'
provenance:
  query: wrist compliance
  seed: r145
  source: arxiv
  worker: r145
  batch: 2
---

# Buckling honeycomb bimodal-stiffness wrist

Organism: Homo sapiens (human wrist; stiffness set by flexor-extensor co-contraction).

Structure. A short annular column of twelve identical V-shaped honeycomb beam modules arranged with rotational symmetry around a crossed-hinge core, capped by a base plate that bolts to the arm and a top plate that bolts to the gripper. Only the diagonal and centre beams flex; the two plates stay rigid.

Function. Humans hold a stiff wrist to place a tool accurately and then let the wrist flex as soon as the hand touches the environment, so the surface itself becomes an extra constraint (grasping a flat object, wiping an unknown contour). BiFlex reproduces that two-state behaviour with no actuator and no sensor: stiff in free space, abruptly compliant past a designed load, springing back for the next contact.

Mechanism. Each module carries the contact load axially until one diagonal beam reaches its Euler buckling load, at which point the ring snaps through into a much lower stiffness. The beam tilt angle and the beam width set where that threshold sits, because both enter the effective stiffness and the critical load with a cubic dependence, so a printed ring can be re-tuned per gripper by changing two numbers. The central crossed hinge turns off-centre pressing into pure compression and removes yaw, so the ring bends in two axes only and self-recovers on unloading.

Scale: organism 4 to 23 mm; proposed brick 45 to 90 mm.

FDM evidence:
- honeycomb wrist module printed in TPU-95A with PLA base and top plates on a Raise3D Pro3, 10 h for the whole wrist and 4 h for the honeycomb alone, made in three tunings for Franka Hand, Robotiq 2F-85 and BaRiFlex grippers; Jeong et al. 2025

References:
- BiFlex: A Passive Bimodal Stiffness Flexible Wrist for Manipulation in Unstructured Environments (2025), doi:10.1109/lra.2025.3605095
- Robust and Resilient Soft Robotic Object Insertion with Compliance-Enabled Contact Formation and Failure Recovery (2025), arXiv:2509.17666

Notes. Direct FDM precedent: two materials in one part (TPU-95A flexures, PLA plates), a 4 h print for the functional element, and a closed-form rule for tuning the switch point, which is exactly what a brick template family needs. Overlaps: blk_antagonist_muscle_co_contraction and blk_human_limb_antagonistic_biarticular_stiffness_control share the biology (a human sets wrist stiffness by co-contraction) but drive it with actuators, and no existing brick is a load-threshold buckling ring; blk_sector_angle_tuned_buckling_cascade and blk_buckling_planta_adaptive_finger are the same buckling physics on a finger, not on a wrist mount; blk_isotropic_circular_periodic_rcc_ring and blk_shear_loaded_elastomer_pad_rcc_mount are the same isotropic compliant-mount role but at one fixed stiffness, so this brick's added value is the two modes and the tunable threshold. bio_scale_mm caveat: the source reports no anatomical dimensions, so [4, 23] mm are the only complete functional-unit dimensions it gives (the central joint it substitutes for), not a measured wrist. print_scale_mm 45-90 mm is my proposal, a Franka/Robotiq-class wrist envelope; the paper's own ring diameter is a dropped inline value, and it keeps the stack short on purpose to limit the torque lever arm, so height should stay near or below 30 mm. The honeycomb itself is stated as corrugated-cardboard-inspired, so the biological claim is only the stiffen-then-flex strategy, not the lattice. 2509.17666 seen as abstract only.
