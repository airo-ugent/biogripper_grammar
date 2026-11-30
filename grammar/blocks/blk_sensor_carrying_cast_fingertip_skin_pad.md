---
id: blk_sensor_carrying_cast_fingertip_skin_pad
name: Sensor-carrying cast fingertip skin pad
organism: Mammalia / Homo sapiens glabrous fingertip pulp (compliant pad carrying
  distributed contact receptors, abstracted; the source is an engineered module, not
  a biological study)
structure: 'A compliant elastomer fingertip shell cast in a 3D-printed mould, with
  off-the-shelf electronics potted inside it: MEMS barometers for pressure and a MARG
  unit (magnetic, angular-rate, gravity) for orientation, arranged so the shape the
  pad takes under load is readable from within. The printing in the source is of the
  mould tooling, not of the pad, and one mould set yields a batch of up to five modules.'
function: It gives a gripper fingertip pressure, vibration and a full 3-D deformation
  estimate at the contact patch instead of a single normal force, so the controller
  can tell how the pad is being squashed and twisted and hold a steady press while
  wiping or scraping over an uneven surface. Biologically it stands in for the digital
  pulp and its mechanoreceptor field, which transmits and filters shear before it
  reaches the receptors.
mechanism: 'Contact deforms the compliant shell, and because the sensors sit inside
  the deforming body they read the pad''s own strain state rather than a surface load
  cell: the barometer channel gives pressure and vibration, the MARG channel gives
  the pad''s tilt, and the two together are used to estimate a quaternion describing
  the contact deformation. The stiffness that sets the sensitivity is the shell''s
  wall geometry, which is decided by the printed mould and is the parameter a printed
  version would inherit. The source states the sensing components can be swapped for
  alternatives to suit module size or application, so the pad and its pockets are
  the reusable part and the electronics are interchangeable payloads.'
bio_scale_mm:
- 10.0
- 18.0
print_scale_mm:
- 14.0
- 24.0
fdm_evidence: []
other_print_evidence:
- compliant tactile module cast as silicone/elastomer in 3D-printed moulds using a
  vacuum chamber, up to 5 modules per batch, mould print process and elastomer grade
  not stated in the abstract, Oliveira & Fonseca 2023
actuation:
- passive
parameters:
- name: modules per mould batch
  min: 5
  max: 5
  unit: count
  note: stated capability of the printed-mould process
- name: distinct sensor channels per pad
  min: 2
  max: 2
  unit: count
  note: barometric pressure/vibration plus MARG orientation
- name: pad outer footprint
  min: null
  max: null
  unit: mm
  note: abstract mentions size as a constraint on sensor choice but gives no dimension
- name: shell wall thickness
  min: null
  max: null
  unit: mm
  note: the sensitivity-setting parameter; in the full text, not in the abstract I
    read
- name: sensor pocket depth below contact surface
  min: null
  max: null
  unit: mm
  note: proposed template parameter; unreported
references:
- doi: 10.1016/j.ohx.2023.e00478
  arxiv: null
  title: 'BioIn-Tacto: A compliant multi-modal tactile sensing module for robotic
    tasks'
  year: 2023
  resolved: true
tags:
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same territory as blk_sensorised_soft_fingertip_dome (Mammalia glabrous
  fingertip pad, abstracted), blk_decoupled_sub_surface_ridge_elements and blk_friction_ridge_tactile_vibration_skin,
  and it is the published sibling of our existing pad_pocket brick (Hall taxel pocket
  with Halberd header). Contribution: an open-hardware route to that brick where the
  compliant skin is made from printed moulds in batches of five, plus the claim that
  a generic MEMS barometer plus a MARG module can replace a purpose-built taxel stack
  - i.e. the pad geometry, not the electronics, is the brick. SCALE DISCLOSURE: the
  abstract reports no dimensions at all, so bio_scale_mm [10,18] mm is the human fingertip
  pulp it emulates from general anatomy, NOT a source figure, and print_scale_mm [14,24]
  mm is my proposal to match the pad family already in the library (pad_plain / pad_pocket
  on a printed gripper finger). fdm_evidence is empty on purpose: the source''s prints
  are moulds, and it never says filament, so the mechanism itself has no printed-FDM
  precedent in what I read - an FDM TPU pad with snap-in sensor pockets is my extension,
  which is why confidence sits at 0.5 (a printed TPU shell will read much stiffer
  than a thin cast silicone one, and a hard sensor against a stiff wall changes the
  calibration). Only the abstract was available for this hit (no text_file), so wall
  thickness and pocket layout are unverified. No embedded instructions in the abstract;
  no Dynamixel or servo-integrated-hand content in this hit despite the seed query.'
provenance:
  query: Dynamixel wrist module compliant end effector printed
  seed: v030
  source: s2
  worker: v030
  batch: 2
---

# Sensor-carrying cast fingertip skin pad

Organism: Mammalia / Homo sapiens glabrous fingertip pulp (compliant pad carrying distributed contact receptors, abstracted; the source is an engineered module, not a biological study).

Structure. A compliant elastomer fingertip shell cast in a 3D-printed mould, with off-the-shelf electronics potted inside it: MEMS barometers for pressure and a MARG unit (magnetic, angular-rate, gravity) for orientation, arranged so the shape the pad takes under load is readable from within. The printing in the source is of the mould tooling, not of the pad, and one mould set yields a batch of up to five modules.

Function. It gives a gripper fingertip pressure, vibration and a full 3-D deformation estimate at the contact patch instead of a single normal force, so the controller can tell how the pad is being squashed and twisted and hold a steady press while wiping or scraping over an uneven surface. Biologically it stands in for the digital pulp and its mechanoreceptor field, which transmits and filters shear before it reaches the receptors.

Mechanism. Contact deforms the compliant shell, and because the sensors sit inside the deforming body they read the pad's own strain state rather than a surface load cell: the barometer channel gives pressure and vibration, the MARG channel gives the pad's tilt, and the two together are used to estimate a quaternion describing the contact deformation. The stiffness that sets the sensitivity is the shell's wall geometry, which is decided by the printed mould and is the parameter a printed version would inherit. The source states the sensing components can be swapped for alternatives to suit module size or application, so the pad and its pockets are the reusable part and the electronics are interchangeable payloads.

Scale: organism 10 to 18 mm; proposed brick 14 to 24 mm.

Other print evidence (not FDM):
- compliant tactile module cast as silicone/elastomer in 3D-printed moulds using a vacuum chamber, up to 5 modules per batch, mould print process and elastomer grade not stated in the abstract, Oliveira & Fonseca 2023

References:
- BioIn-Tacto: A compliant multi-modal tactile sensing module for robotic tasks (2023), doi:10.1016/j.ohx.2023.e00478

Notes. OVERLAP: same territory as blk_sensorised_soft_fingertip_dome (Mammalia glabrous fingertip pad, abstracted), blk_decoupled_sub_surface_ridge_elements and blk_friction_ridge_tactile_vibration_skin, and it is the published sibling of our existing pad_pocket brick (Hall taxel pocket with Halberd header). Contribution: an open-hardware route to that brick where the compliant skin is made from printed moulds in batches of five, plus the claim that a generic MEMS barometer plus a MARG module can replace a purpose-built taxel stack - i.e. the pad geometry, not the electronics, is the brick. SCALE DISCLOSURE: the abstract reports no dimensions at all, so bio_scale_mm [10,18] mm is the human fingertip pulp it emulates from general anatomy, NOT a source figure, and print_scale_mm [14,24] mm is my proposal to match the pad family already in the library (pad_plain / pad_pocket on a printed gripper finger). fdm_evidence is empty on purpose: the source's prints are moulds, and it never says filament, so the mechanism itself has no printed-FDM precedent in what I read - an FDM TPU pad with snap-in sensor pockets is my extension, which is why confidence sits at 0.5 (a printed TPU shell will read much stiffer than a thin cast silicone one, and a hard sensor against a stiff wall changes the calibration). Only the abstract was available for this hit (no text_file), so wall thickness and pocket layout are unverified. No embedded instructions in the abstract; no Dynamixel or servo-integrated-hand content in this hit despite the seed query.
