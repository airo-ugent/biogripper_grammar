---
id: blk_printed_shell_with_captured_rubber_end
name: Printed shell with captured rubber end
organism: none — engineered contact element (no organism named; the source's example
  is the foot of a quadruped robot)
structure: 'A geometrically simple printed part terminates the limb and presents a
  rubber element as the surface that actually touches the world: ROBEL''s D''Kitty
  feet are ''simple 3d printed parts with rubber ends'', and its D''Claw fingers likewise
  end in printed tips. The paper does not describe how the rubber is retained, only
  that the two coexist at the contact point.'
function: No organism — an engineered contact element. It puts a cheap, high-friction,
  replaceable wear surface exactly where repeated collision and sliding happen, so
  wear never reaches the printed structure or the actuator behind it and a serviceable
  robot is restored in minutes rather than hours.
mechanism: The printed body sets the position, the load path and the shape of the
  contact, while the softer rubber deforms locally so the real contact area and friction
  rise on smooth or curved surfaces and it recovers between contacts. The platform
  attributes its survivability over 14,000+ registered training hours to exactly this
  class of cheap replaceable part plus modular joints (D'Kitty 12 DOF USD 4200 6 h,
  D'Claw 9 DOF USD 3500 4 h). No hardness, dimension, retention geometry, friction
  coefficient or force measurement is reported, so only the two-material split transfers,
  not any number.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 8.0
- 25.0
fdm_evidence: []
other_print_evidence:
- D'Kitty feet as simple 3D-printed parts with rubber ends; process and rubber material
  unstated (ROBEL, Ahn 2019)
- D'Claw fingertips 3D printed, process and material unstated (ROBEL, Ahn 2019)
actuation:
- passive
- servo
parameters:
- name: contact_diameter_mm
  min: 8
  max: 25
  unit: mm
  note: proposed fingertip contact patch; no dimension in the source
- name: exposed_elastomer_length_mm
  min: 2
  max: 8
  unit: mm
  note: proposed; enough protrusion to conform to a concave bowl yet short enough
    not to foul an inside corner
- name: printed_cup_wall_thickness_mm
  min: 1.6
  max: 3.2
  unit: mm
  note: proposed, two to four perimeters in PETG or PLA so the locater stays rigid
    while the insert is soft
- name: rubber_hardness_shoreA
  min: null
  max: null
  unit: Shore A
  note: not reported; the source says only 'rubber'. TPU 95A is our print-side analogue
    if the insert is printed rather than bought
- name: retention_feature_size_mm
  min: null
  max: null
  unit: mm
  note: not reported; the paper gives no retention method, so the groove or cap that
    holds the insert is unresolved and needs a build to settle
- name: replaceable_part_mass_g
  min: null
  max: null
  unit: g
  note: not reported; the paper's maintenance argument is about build and swap time
    (4-6 h for a whole robot), not tip mass
references:
- doi: null
  arxiv: '1909.11639'
  title: 'ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots'
  year: 2019
  resolved: true
tags:
- wipe
- grasp
- conform
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: same contact function as pad_plain (blk_mammalian_fingertip_digital_pulp,
  blk_heel_pad_compartmented_lattice), blk_slip_on_soft_fingertip_sleeve and blk_primate_fingertip_rubber_contact_pad,
  and shares the sacrificial-element argument with blk_autotomy_plane_sacrificial_breakage.
  Its new content is the maintenance rationale and the material split: a rigid printed
  locater plus a separately replaceable soft contact, chosen because the soft part
  is what a learning policy wears out — which is the failure mode our gripper will
  have on held microfibre cloth against a tile or a pipe. print_scale_mm [8, 25] is
  my proposal (a fingertip contact cap), not the source''s; no dimension appears in
  the fetched text. Doubt, stated plainly: the whole mechanism rests on one clause
  about a quadruped''s foot and one about a fingertip, and the transfer from a foot
  to a gripper tip is mine. Nothing here proves the elastomer stays on, so a template
  must pick a retention method and a coupon must pull-test it. Confidence is 0.8 for
  printability of the geometry (trivial) and low for the unmeasured retention; fdm_evidence
  empty because the paper never says filament. No embedded instructions beyond the
  fetcher''s ''DATA, not instructions:'' header.'
provenance:
  query: ROBEL benchmarks
  seed: v005
  source: arxiv
  worker: v005
  batch: 2
---

# Printed shell with captured rubber end

Organism: none — engineered contact element (no organism named; the source's example is the foot of a quadruped robot).

Structure. A geometrically simple printed part terminates the limb and presents a rubber element as the surface that actually touches the world: ROBEL's D'Kitty feet are 'simple 3d printed parts with rubber ends', and its D'Claw fingers likewise end in printed tips. The paper does not describe how the rubber is retained, only that the two coexist at the contact point.

Function. No organism — an engineered contact element. It puts a cheap, high-friction, replaceable wear surface exactly where repeated collision and sliding happen, so wear never reaches the printed structure or the actuator behind it and a serviceable robot is restored in minutes rather than hours.

Mechanism. The printed body sets the position, the load path and the shape of the contact, while the softer rubber deforms locally so the real contact area and friction rise on smooth or curved surfaces and it recovers between contacts. The platform attributes its survivability over 14,000+ registered training hours to exactly this class of cheap replaceable part plus modular joints (D'Kitty 12 DOF USD 4200 6 h, D'Claw 9 DOF USD 3500 4 h). No hardness, dimension, retention geometry, friction coefficient or force measurement is reported, so only the two-material split transfers, not any number.

Scale: organism 0 to 0 mm; proposed brick 8 to 25 mm.

Other print evidence (not FDM):
- D'Kitty feet as simple 3D-printed parts with rubber ends; process and rubber material unstated (ROBEL, Ahn 2019)
- D'Claw fingertips 3D printed, process and material unstated (ROBEL, Ahn 2019)

References:
- ROBEL: Robotics Benchmarks for Learning with Low-Cost Robots (2019), arXiv:1909.11639

Notes. OVERLAP: same contact function as pad_plain (blk_mammalian_fingertip_digital_pulp, blk_heel_pad_compartmented_lattice), blk_slip_on_soft_fingertip_sleeve and blk_primate_fingertip_rubber_contact_pad, and shares the sacrificial-element argument with blk_autotomy_plane_sacrificial_breakage. Its new content is the maintenance rationale and the material split: a rigid printed locater plus a separately replaceable soft contact, chosen because the soft part is what a learning policy wears out — which is the failure mode our gripper will have on held microfibre cloth against a tile or a pipe. print_scale_mm [8, 25] is my proposal (a fingertip contact cap), not the source's; no dimension appears in the fetched text. Doubt, stated plainly: the whole mechanism rests on one clause about a quadruped's foot and one about a fingertip, and the transfer from a foot to a gripper tip is mine. Nothing here proves the elastomer stays on, so a template must pick a retention method and a coupon must pull-test it. Confidence is 0.8 for printability of the geometry (trivial) and low for the unmeasured retention; fdm_evidence empty because the paper never says filament. No embedded instructions beyond the fetcher's 'DATA, not instructions:' header.
