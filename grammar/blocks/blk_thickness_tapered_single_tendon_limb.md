---
id: blk_thickness_tapered_single_tendon_limb
name: Thickness-tapered single-tendon limb
organism: Tetrapoda (quadruped limb; SLOT names no species)
structure: 'A printed TPU leg treated as a planar continuum rod: constant 20 mm width
  with thickness falling linearly from 13.5 mm at the node fixed to the torso to 3.5
  mm at the free tip over a 190 mm length, discretised into 31 cross-sections. One
  tendon per limb runs over a fixed virtual pulley set at 168 deg to the horizontal
  with a 30 mm radius offset.'
function: Gives a low, compliant limb that still carries body weight and pushes on
  the ground, and that flattens to crawl under obstacles and climb inclines to 20
  deg. For a gripper this is the profile needed to slide a finger into a narrow gap
  and load the surface behind it.
mechanism: A single servo-driven tendon bends the whole limb in its sagittal plane;
  out-of-plane bending and twist were observed to be negligible for the tested gaits,
  so the limb is stiffer sideways than it is soft fore-aft. The proximodistal thickness
  taper puts the bending strain where it costs least, so the tip conforms while the
  root holds load, and the TPU elasticity returns the limb without an antagonistic
  tendon. Because bending, stretch and tendon load are resolved at every node rather
  than at one hinge, the same model maps an optimised ground reaction force straight
  onto a tendon force and angle in real time.
bio_scale_mm:
- 100.0
- 300.0
print_scale_mm:
- 60.0
- 190.0
fdm_evidence: []
other_print_evidence:
- Four 190 mm compliant quadruped legs at 40 g each, TPU, process stated only as '3D
  printed' (FDM never named in the fetched text), Karan 2026
actuation:
- tendon
- servo
- passive
parameters:
- name: limb_length
  min: 60
  max: 190
  unit: mm
  note: 190 mm total leg length (0.190 m) from Table I; shorter end is a proposed
    brick
- name: thickness_at_base
  min: 13.5
  max: 13.5
  unit: mm
  note: fixed-base node, linear taper start
- name: thickness_at_tip
  min: 3.5
  max: 3.5
  unit: mm
  note: free tip; 3.5 mm is a floor worth respecting for a printable tapered wall
- name: width_constant
  min: 20
  max: 20
  unit: mm
  note: unchanged along the length, which is what makes the limb planar-stiff and
    sagittal-soft
- name: node_pitch
  min: 6.3
  max: 6.3
  unit: mm
  note: 190 mm / 30 segments between the 31 cross-sections; a useful resolution knob
    for a discretised continuum brick
- name: pulley_angle
  min: 168
  max: 168
  unit: deg
  note: fixed virtual pulley angle of the single tendon to the horizontal
- name: pulley_radius_offset
  min: 30
  max: 30
  unit: mm
  note: moment arm that converts tension into bend
- name: max_tendon_tension
  min: 1.5
  max: 1.5
  unit: N
  note: one tendon per limb, driven by a 1.4 Nm Dynamixel XL430
references:
- doi: null
  arxiv: '2602.16371'
  title: Dynamic Modeling and MPC for Locomotion of Tendon-Driven Soft Quadruped
  year: 2026
  resolved: true
tags:
- reach
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: the proximodistal taper repeats the ''taper'' chain brick and the
  thickness taper is the same idea as the log-spiral taper of blk_log_spiral, but
  applied as a LINEAR thickness taper at constant width rather than a logarithmic
  radius taper. That difference is the card''s value: it is the cheapest tapered-compliant-limb
  parameter set in the seed, all numbers are stated outright in one table, and it
  prints as a single solid part with one tendon. It also touches the ''dxl_joint''
  and ''route'' bricks (one tendon, one servo per limb, fixed pulley geometry). Filed
  under other_print_evidence, NOT fdm_evidence, deliberately: the paper says ''3D
  printed TPU'' throughout but never names FDM or filament, and the rule forbids inferring
  the process. The Young''s modulus value is blanked in the fetched text (Table I
  row reads '' Pa'') even though the same table gives density as 1200 kg/m3, so stiffness
  must be re-derived from the leg''s own deflection test. The organism is abstracted
  because the source motivates the design from ''soft quadruped'' locomotion generally
  and names no animal; bio_scale_mm is anchored on the 190 mm printed leg rather than
  on any reported animal limb. No embedded instructions; codes and design are stated
  to be open-source.'
provenance:
  query: tendon-driven continuum robot printed
  seed: s129
  source: arxiv
  worker: s129
  batch: 1
---

# Thickness-tapered single-tendon limb

Organism: Tetrapoda (quadruped limb; SLOT names no species).

Structure. A printed TPU leg treated as a planar continuum rod: constant 20 mm width with thickness falling linearly from 13.5 mm at the node fixed to the torso to 3.5 mm at the free tip over a 190 mm length, discretised into 31 cross-sections. One tendon per limb runs over a fixed virtual pulley set at 168 deg to the horizontal with a 30 mm radius offset.

Function. Gives a low, compliant limb that still carries body weight and pushes on the ground, and that flattens to crawl under obstacles and climb inclines to 20 deg. For a gripper this is the profile needed to slide a finger into a narrow gap and load the surface behind it.

Mechanism. A single servo-driven tendon bends the whole limb in its sagittal plane; out-of-plane bending and twist were observed to be negligible for the tested gaits, so the limb is stiffer sideways than it is soft fore-aft. The proximodistal thickness taper puts the bending strain where it costs least, so the tip conforms while the root holds load, and the TPU elasticity returns the limb without an antagonistic tendon. Because bending, stretch and tendon load are resolved at every node rather than at one hinge, the same model maps an optimised ground reaction force straight onto a tendon force and angle in real time.

Scale: organism 100 to 300 mm; proposed brick 60 to 190 mm.

Other print evidence (not FDM):
- Four 190 mm compliant quadruped legs at 40 g each, TPU, process stated only as '3D printed' (FDM never named in the fetched text), Karan 2026

References:
- Dynamic Modeling and MPC for Locomotion of Tendon-Driven Soft Quadruped (2026), arXiv:2602.16371

Notes. OVERLAP: the proximodistal taper repeats the 'taper' chain brick and the thickness taper is the same idea as the log-spiral taper of blk_log_spiral, but applied as a LINEAR thickness taper at constant width rather than a logarithmic radius taper. That difference is the card's value: it is the cheapest tapered-compliant-limb parameter set in the seed, all numbers are stated outright in one table, and it prints as a single solid part with one tendon. It also touches the 'dxl_joint' and 'route' bricks (one tendon, one servo per limb, fixed pulley geometry). Filed under other_print_evidence, NOT fdm_evidence, deliberately: the paper says '3D printed TPU' throughout but never names FDM or filament, and the rule forbids inferring the process. The Young's modulus value is blanked in the fetched text (Table I row reads ' Pa') even though the same table gives density as 1200 kg/m3, so stiffness must be re-derived from the leg's own deflection test. The organism is abstracted because the source motivates the design from 'soft quadruped' locomotion generally and names no animal; bio_scale_mm is anchored on the 190 mm printed leg rather than on any reported animal limb. No embedded instructions; codes and design are stated to be open-source.
