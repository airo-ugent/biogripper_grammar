---
id: blk_joint_capsule_ligament_yield_mount
name: Joint-capsule ligament yield mount
organism: Mammalia (limb joint capsule with collateral ligaments)
structure: A mammalian limb joint is enclosed by a fibrous capsule that sleeves the
  whole articulation, reinforced by collateral and accessorial ligaments that run
  from slack to taut as the joint moves. Fluid and soft pulpy tissue inside the sleeve
  spread local contact load over a wider patch of cartilage.
function: The sleeve keeps the two bones located while allowing an unexpected off-axis
  push to be yielded to instead of transmitted up the limb, then draws the joint back
  toward neutral as the ligaments tension. It gives passive centring with stiffness
  that rises progressively, protecting the contact surfaces during stance and unpredictable
  loading.
mechanism: Crimped collagen recruits its fibres gradually, so the mount has a soft
  toe region for small deflections and a steep stiffness rise well before any hard
  limit. The continuous sleeve also resists torsion and translation about the loading
  axis, so an oblique force tilts the tool and it is recentred passively with no actuator
  involved. The internal fluid layer adds gentle damping so the tilt does not ring.
bio_scale_mm:
- 8.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- other
parameters:
- name: mount_outer_diameter
  min: 40
  max: 90
  unit: mm
  note: proposed; a wrist disc sized to sit between the existing iso50 and rm49 mounts
    and the tool
- name: elastomer_wall_thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; sets sleeve compliance, no source value
- name: free_tilt_range
  min: 2
  max: 15
  unit: deg
  note: proposed; must exceed the alignment authority the control papers ask for
- name: rated_normal_force
  min: 2
  max: 28
  unit: N
  note: 'upper bound from AEROBULL: a compliant end-effector held stable contact while
    the platform pushed above 28 N'
- name: achieved_alignment_tolerance
  min: 0.25
  max: 0.25
  unit: mm
  note: 'source: compliance-enabled contact formations completed insertions of tolerances
    below 0.25 mm'
- name: achieved_orientation_error
  min: 0.4
  max: 0.4
  unit: deg
  note: 'source: admittance surface-alignment loop reached 0.4 deg mean orientation
    error'
- name: toe_region_strain
  min: 0
  max: 15
  unit: percent
  note: proposed; gradual fibre recruitment printed as a progressive wall profile
references:
- doi: null
  arxiv: '2202.02900'
  title: A Passivity Based Framework for Safe Physical Human Robot Interaction
  year: 2022
  resolved: true
- doi: null
  arxiv: '2606.18601'
  title: Admittance-Based Surface Alignment for Human-in-the-Loop Robotic Visual Inspection
  year: 2026
  resolved: true
- doi: 10.1109/icra48891.2023.10161073
  arxiv: '2303.05565'
  title: Towards Generalized Robot Assembly through Compliance-Enabled Contact Formations
  year: 2023
  resolved: true
- doi: null
  arxiv: '2408.15008'
  title: 'AEROBULL: A Center-of-Mass Displacing Aerial Vehicle Enabling Efficient
    High-Force Interaction'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2507.10961'
  title: 'EquiContact: A Hierarchical SE(3) Vision-to-Force Equivariant Policy for
    Spatially Generalizable Contact-rich Tasks'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2610.05678'
  title: Dataset-Free Compliant Humanoid Loco-Manipulation with Dynamic Online Posture
  year: 2026
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: competes with wrist and dxl_wrist (seahorse-tail base plus a Dynamixel
  joint), and with flexure and return_strip; it differs by being an unsensored passive
  sleeve that a wiping head is bolted through, which no library brick covers. Sources
  are specification, not proof: all six are software or active compliance. Ding 2022
  aligns the end-effector surface with an unknown surface from a wrist 6-axis force/torque
  sensor while holding normal force and commanding tangential velocity, a wiping primitive;
  Banerjee 2026 models the end-effector as a virtual sphere in a viscous medium to
  0.4 deg orientation error; Morgan 2023 reaches below 0.25 mm insertions from compliance
  plus force history instead of contact estimation; Seo 2025 lists compliance as one
  of three requirements for wiping and insertion generalisation; Yeom 2026 yields
  end-effector references through a spring-damper so the body absorbs contact load;
  Hui 2024 puts a compliant end-effector on a pushing UAV for smooth contact on non-horizontal
  surfaces. No source states a printed mount, so both evidence lists are empty; the
  capsule and ligament description and bio_scale_mm are my own general knowledge.'
provenance:
  query: compliant end effector surface
  seed: s156
  source: arxiv
  worker: s156
  batch: 1
---

# Joint-capsule ligament yield mount

Organism: Mammalia (limb joint capsule with collateral ligaments).

Structure. A mammalian limb joint is enclosed by a fibrous capsule that sleeves the whole articulation, reinforced by collateral and accessorial ligaments that run from slack to taut as the joint moves. Fluid and soft pulpy tissue inside the sleeve spread local contact load over a wider patch of cartilage.

Function. The sleeve keeps the two bones located while allowing an unexpected off-axis push to be yielded to instead of transmitted up the limb, then draws the joint back toward neutral as the ligaments tension. It gives passive centring with stiffness that rises progressively, protecting the contact surfaces during stance and unpredictable loading.

Mechanism. Crimped collagen recruits its fibres gradually, so the mount has a soft toe region for small deflections and a steep stiffness rise well before any hard limit. The continuous sleeve also resists torsion and translation about the loading axis, so an oblique force tilts the tool and it is recentred passively with no actuator involved. The internal fluid layer adds gentle damping so the tilt does not ring.

Scale: organism 8 to 60 mm; proposed brick 40 to 90 mm.

References:
- A Passivity Based Framework for Safe Physical Human Robot Interaction (2022), arXiv:2202.02900
- Admittance-Based Surface Alignment for Human-in-the-Loop Robotic Visual Inspection (2026), arXiv:2606.18601
- Towards Generalized Robot Assembly through Compliance-Enabled Contact Formations (2023), doi:10.1109/icra48891.2023.10161073
- AEROBULL: A Center-of-Mass Displacing Aerial Vehicle Enabling Efficient High-Force Interaction (2024), arXiv:2408.15008
- EquiContact: A Hierarchical SE(3) Vision-to-Force Equivariant Policy for Spatially Generalizable Contact-rich Tasks (2025), arXiv:2507.10961
- Dataset-Free Compliant Humanoid Loco-Manipulation with Dynamic Online Posture (2026), arXiv:2610.05678

Notes. Overlap: competes with wrist and dxl_wrist (seahorse-tail base plus a Dynamixel joint), and with flexure and return_strip; it differs by being an unsensored passive sleeve that a wiping head is bolted through, which no library brick covers. Sources are specification, not proof: all six are software or active compliance. Ding 2022 aligns the end-effector surface with an unknown surface from a wrist 6-axis force/torque sensor while holding normal force and commanding tangential velocity, a wiping primitive; Banerjee 2026 models the end-effector as a virtual sphere in a viscous medium to 0.4 deg orientation error; Morgan 2023 reaches below 0.25 mm insertions from compliance plus force history instead of contact estimation; Seo 2025 lists compliance as one of three requirements for wiping and insertion generalisation; Yeom 2026 yields end-effector references through a spring-damper so the body absorbs contact load; Hui 2024 puts a compliant end-effector on a pushing UAV for smooth contact on non-horizontal surfaces. No source states a printed mount, so both evidence lists are empty; the capsule and ligament description and bio_scale_mm are my own general knowledge.
