---
id: blk_single_dof_four_bar_finger_linkage
name: Single-DOF four-bar finger linkage
organism: Homo sapiens (metacarpophalangeal-interphalangeal chain of the finger, replaced
  by rigid bars)
structure: Rigid printed phalanges joined by revolute or living-hinge joints, with
  one bar of each joint pair pulled by a single tether, so the finger has one degree
  of freedom and the distal segments follow the proximal one by geometry instead of
  by a routed tendon.
function: Restores a curl from extended to flexed with one pull and no palmar line
  along the finger, in a device sized to the user's own hand and intended to recover
  basic grasp after trans-phalangeal amputation; a parametric body-powered hand makes
  the same substitution to get rid of cable flexors altogether.
mechanism: 'Each joint pair forms a four-bar, so an input rotation is mapped onto
  a fixed flexion path for the two distal segments; a tool-free cable adjuster sets
  the tether pretension that fixes the rest pose. The trade is the loss of the passive
  give that a routed tendon has: the finger traces one curve whatever the object,
  and overload shows up as mechanical slip at the tether rather than as a soft deflection.'
bio_scale_mm:
- 40.0
- 140.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- body-powered finger prosthesis with a single-DOF connection mechanism, PLA by fused
  deposition modelling, load and range-of-motion tested, Ramadani 2026
other_print_evidence:
- parametric body-powered hand whose finger flexors are linkages rather than cables,
  3D printed, process not stated, Bustamante 2018
actuation:
- tendon
- servo
- passive
parameters:
- name: finger_dof
  min: 1
  max: 1
  unit: count
  note: 'uniaxial joints only: no abduction, adduction or thumb circumduction, by
    design'
- name: mcp_flexion
  min: 33.0
  max: 73.0
  unit: deg
  note: reported metacarpophalangeal flexion envelope used as the printed joint limit
- name: pip_flexion
  min: 36.0
  max: 86.0
  unit: deg
  note: proximal interphalangeal limit, largest of the chain, so the linkage input
    bar sweeps furthest here
- name: dip_flexion
  min: 20.0
  max: 61.0
  unit: deg
  note: distal interphalangeal limit
- name: thumb_mcp_flexion
  min: 10.0
  max: 32.0
  unit: deg
  note: thumb ray, fixed in opposition in the resting build
- name: thumb_ip_flexion
  min: 2.0
  max: 43.0
  unit: deg
  note: widest proportional range in the chain
- name: grasp_force
  min: 2.8
  max: 2.8
  unit: kgf
  note: force of the tethered printed-hand equivalent (three DC motors, 6 V at 600
    mA, with locking and pretension systems), Răduică 2024
- name: load_to_slip
  min: null
  max: null
  unit: kg
  note: abstract says only 'on the order of a few kilograms' before mechanical slip;
    not quantified
references:
- doi: 10.51510/siest.v1i2.3059
  arxiv: null
  title: Design and Fabrication of a Body-Powered 3D-Printed Finger Prosthesis for
    Trans-Phalangeal Amputation
  year: 2026
  resolved: true
- doi: 10.1109/bibe.2018.00022
  arxiv: null
  title: A Parametric 3D-Printed Body-Powered Hand Prosthesis Based on the Four-Bar
    Linkage Mechanism
  year: 2018
  resolved: true
- doi: 10.25214/25907816.1967
  arxiv: null
  title: Functionality and occupational analysis of a 3D-printed body-powered upper-limb
    prosthesis prototype for children and adolescents
  year: 2025
  resolved: true
- doi: 10.3390/app14198929
  arxiv: null
  title: Development of a Low-Cost 3D-Printed Upper Limb Prosthetic Device with Hybrid
    Actuation for Partial Hand Amputees
  year: 2024
  resolved: true
tags:
- grasp
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Fills gaps: this is the clearest dynamixel-integrated-joints candidate in
  the batch - one bar, one rotation, so a servo sits directly at the base with no
  tendon - and it is a source card for the flexure brick (rigid printed links joined
  by a thin compliant member). Print scale 30-90 mm is one finger of a gripper, taken
  from the human flexion chain the linkage replaces, which the Wiesner 2025 prototype
  states segment for segment (three phalanges per finger, two in the thumb, 14 mobile
  finger joints, no carpometacarpal joints). The per-joint degree ranges are the most
  useful numbers here for a build123d template, and they come from a paper I read
  in full even though the linkage papers are cited at abstract level. Load-to-slip
  is deliberately null: the abstract gives only a qualitative few kilograms, so no
  fabricated number. FDM is explicit here (''fused deposition modelling ... PLA''),
  which is the only such statement in this seed''s hits. Doubt: a rigid linkage traces
  one curve and will not conform over a curved or concave target on its own, so it
  should be specified as a load-bearing spine paired with a tip pad brick, and PLA
  joints are the wear point under repeated scraping. Overlap with the existing generic
  finger_root, dxl_joint and rq85_finger mounts: adds the joint-angle envelope and
  the printed-linkage evidence they lack.'
provenance:
  query: 3D printed prosthetic hand body-powered
  seed: s201
  source: s2
  worker: s201
  batch: 1
---

# Single-DOF four-bar finger linkage

Organism: Homo sapiens (metacarpophalangeal-interphalangeal chain of the finger, replaced by rigid bars).

Structure. Rigid printed phalanges joined by revolute or living-hinge joints, with one bar of each joint pair pulled by a single tether, so the finger has one degree of freedom and the distal segments follow the proximal one by geometry instead of by a routed tendon.

Function. Restores a curl from extended to flexed with one pull and no palmar line along the finger, in a device sized to the user's own hand and intended to recover basic grasp after trans-phalangeal amputation; a parametric body-powered hand makes the same substitution to get rid of cable flexors altogether.

Mechanism. Each joint pair forms a four-bar, so an input rotation is mapped onto a fixed flexion path for the two distal segments; a tool-free cable adjuster sets the tether pretension that fixes the rest pose. The trade is the loss of the passive give that a routed tendon has: the finger traces one curve whatever the object, and overload shows up as mechanical slip at the tether rather than as a soft deflection.

Scale: organism 40 to 140 mm; proposed brick 30 to 90 mm.

FDM evidence:
- body-powered finger prosthesis with a single-DOF connection mechanism, PLA by fused deposition modelling, load and range-of-motion tested, Ramadani 2026

Other print evidence (not FDM):
- parametric body-powered hand whose finger flexors are linkages rather than cables, 3D printed, process not stated, Bustamante 2018

References:
- Design and Fabrication of a Body-Powered 3D-Printed Finger Prosthesis for Trans-Phalangeal Amputation (2026), doi:10.51510/siest.v1i2.3059
- A Parametric 3D-Printed Body-Powered Hand Prosthesis Based on the Four-Bar Linkage Mechanism (2018), doi:10.1109/bibe.2018.00022
- Functionality and occupational analysis of a 3D-printed body-powered upper-limb prosthesis prototype for children and adolescents (2025), doi:10.25214/25907816.1967
- Development of a Low-Cost 3D-Printed Upper Limb Prosthetic Device with Hybrid Actuation for Partial Hand Amputees (2024), doi:10.3390/app14198929

Notes. Fills gaps: this is the clearest dynamixel-integrated-joints candidate in the batch - one bar, one rotation, so a servo sits directly at the base with no tendon - and it is a source card for the flexure brick (rigid printed links joined by a thin compliant member). Print scale 30-90 mm is one finger of a gripper, taken from the human flexion chain the linkage replaces, which the Wiesner 2025 prototype states segment for segment (three phalanges per finger, two in the thumb, 14 mobile finger joints, no carpometacarpal joints). The per-joint degree ranges are the most useful numbers here for a build123d template, and they come from a paper I read in full even though the linkage papers are cited at abstract level. Load-to-slip is deliberately null: the abstract gives only a qualitative few kilograms, so no fabricated number. FDM is explicit here ('fused deposition modelling ... PLA'), which is the only such statement in this seed's hits. Doubt: a rigid linkage traces one curve and will not conform over a curved or concave target on its own, so it should be specified as a load-bearing spine paired with a tip pad brick, and PLA joints are the wear point under repeated scraping. Overlap with the existing generic finger_root, dxl_joint and rq85_finger mounts: adds the joint-angle envelope and the printed-linkage evidence they lack.
