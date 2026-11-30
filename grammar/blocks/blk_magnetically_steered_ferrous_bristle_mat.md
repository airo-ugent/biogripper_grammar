---
id: blk_magnetically_steered_ferrous_bristle_mat
name: Magnetically steered ferrous bristle mat
organism: Lumbricidae chaetae (earthworm setae) as the anchoring analogue; the printed
  version is a robot skin, not an organism
structure: A mat of printed hairs made from iron-particle-filled ferromagnetic filament,
  so every bristle is itself a soft magnetic element; a permanent-magnet array attracts
  the mat and can swing the hairs between an erect brushing pose and a flattened,
  matted pose with no wiring, tendon or embedding of discrete magnets.
function: Earthworms protract or retract their chaetae to choose the direction in
  which the body slips or anchors while peristalsis moves them. The printed version
  lets one face serve as an erect brush for wiping and as a pressed, high-contact-area
  mat that is held onto a surface by magnetic normal load rather than by suction or
  press-in force.
mechanism: The magnetic body force acts along the whole shaft, distributed like a
  drag load on a compliant cantilever, so a modest field gradient lays a long soft
  bristle down while a short stiff one stays erect — pose selection by bristle compliance
  within one print. In the flattened state the normal load is supplied by the magnet
  array, so real contact area and friction scale with the magnetic pull instead of
  with the gripper squeeze, which is the adhesion-without-vacuum route.
bio_scale_mm:
- 2.0
- 15.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- hair printed by FDM from conductive and ferromagnetic iron-filled filaments and
  demonstrated as brushes attracted by magnet arrays, and as hairy devices that detect
  when a human touches the hair, Kamata 2023
other_print_evidence:
- the same printed hair planted in soft craft resin, so the magnetically steered mat
  can sit on a compliant backing (cast resin step), Kamata 2023
actuation:
- other
- passive
parameters:
- name: bristle length
  min: 3
  max: 15
  unit: mm
  note: long soft bristles are laid down by the field, short stiff ones stay erect
- name: bristle diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: estimate; the magnetic-versus-elastic load ratio goes as length over diameter
- name: iron filler fraction
  min: null
  max: null
  unit: vol percent
  note: not reported in the abstract; this is the parameter that decides the magnet
    size needed
- name: magnet-to-bristle gap
  min: 2
  max: 20
  unit: mm
  note: estimate; the force falls steeply with gap, so the array has to ride inside
    the pad or on the back of the finger
- name: bristle areal density
  min: 4
  max: 40
  unit: per cm^2
  note: estimate; total magnetic pull is proportional to the number of ferrous shafts
references:
- doi: 10.1145/3586182.3615823
  arxiv: null
  title: 'Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive
    Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair'
  year: 2023
  resolved: true
tags:
- brush
- adhere
- lock
- clean
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_actively_retractable_setae_friction_gate (same switching function,
  actuated by tendons there and by a magnet array here), blk_stiffness_switchable_hooked_skin,
  blk_bristled_magnetic_fibre_probe_tip and blk_magnetic_interrupted_duty_finger_pose;
  it adds FDM-printed ferrous bristles as a working route, which none of those bricks
  cite. Doubt: Kamata 2023 give no filler loading, modulus or magnet strength, so
  whether the pull overcomes a gripper-scale wiping load is unverified; treat as a
  pose/friction switch on light loads, not as the grip-force mechanism. Also relevant
  to the adhesion-without-vacuum class because the normal load comes from the magnet.
  print_scale_mm [25, 60] sized to a fingertip pad; no printed size in the source.'
provenance:
  query: 3D printed hair fused deposition modeling soft strands bristles
  seed: p006
  source: s2
  worker: p006
  batch: 3
---

# Magnetically steered ferrous bristle mat

Organism: Lumbricidae chaetae (earthworm setae) as the anchoring analogue; the printed version is a robot skin, not an organism.

Structure. A mat of printed hairs made from iron-particle-filled ferromagnetic filament, so every bristle is itself a soft magnetic element; a permanent-magnet array attracts the mat and can swing the hairs between an erect brushing pose and a flattened, matted pose with no wiring, tendon or embedding of discrete magnets.

Function. Earthworms protract or retract their chaetae to choose the direction in which the body slips or anchors while peristalsis moves them. The printed version lets one face serve as an erect brush for wiping and as a pressed, high-contact-area mat that is held onto a surface by magnetic normal load rather than by suction or press-in force.

Mechanism. The magnetic body force acts along the whole shaft, distributed like a drag load on a compliant cantilever, so a modest field gradient lays a long soft bristle down while a short stiff one stays erect — pose selection by bristle compliance within one print. In the flattened state the normal load is supplied by the magnet array, so real contact area and friction scale with the magnetic pull instead of with the gripper squeeze, which is the adhesion-without-vacuum route.

Scale: organism 2 to 15 mm; proposed brick 25 to 60 mm.

FDM evidence:
- hair printed by FDM from conductive and ferromagnetic iron-filled filaments and demonstrated as brushes attracted by magnet arrays, and as hairy devices that detect when a human touches the hair, Kamata 2023

Other print evidence (not FDM):
- the same printed hair planted in soft craft resin, so the magnetically steered mat can sit on a compliant backing (cast resin step), Kamata 2023

References:
- Conductive,Ferromagnetic and Bendable 3D Printed Hair for Designing Interactive Objects: Conductive,Ferromagnetic and Bendable 3D Printed Hair (2023), doi:10.1145/3586182.3615823

Notes. Overlaps blk_actively_retractable_setae_friction_gate (same switching function, actuated by tendons there and by a magnet array here), blk_stiffness_switchable_hooked_skin, blk_bristled_magnetic_fibre_probe_tip and blk_magnetic_interrupted_duty_finger_pose; it adds FDM-printed ferrous bristles as a working route, which none of those bricks cite. Doubt: Kamata 2023 give no filler loading, modulus or magnet strength, so whether the pull overcomes a gripper-scale wiping load is unverified; treat as a pose/friction switch on light loads, not as the grip-force mechanism. Also relevant to the adhesion-without-vacuum class because the normal load comes from the magnet. print_scale_mm [25, 60] sized to a fingertip pad; no printed size in the source.
