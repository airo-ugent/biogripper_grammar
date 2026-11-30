---
id: blk_braked_mid_path_tendon_pulley
name: Braked mid-path tendon pulley
organism: None in source (vertebrate damping analogue only; Mitobe 2023 names no organism)
structure: A pulley sitting in the middle of the tendon path, between drive drum and
  finger, carrying an electromagnetic brake in its rotor; the tendon itself is an
  elastic member (natural rubber tubing) wound on a 3D-printed drum at the motor.
function: 'No organism is claimed: it lets one elastic tendon line behave soft for
  contact tasks and damped for free-space moves, killing overshoot and chatter without
  losing compliance.'
mechanism: Brake off, the series elasticity dominates and the arm is springy; brake
  on, friction torque is applied straight into the cable path, so the pair behaves
  as a parallel viscoelastic element whose damping sweeps a wide range. Because the
  viscosity is set mechanically at the pulley rather than by high-gain position feedback,
  a sliding-mode position law can be vibration-free while the arm stays soft, with
  the sliding condition written in terms of equilibrium and target arm angles.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Tendon winding drum on a one-link prototype arm, 3D printed, material and process
  not stated, Mitobe 2023
actuation:
- tendon
- servo
- passive
- other
parameters:
- name: mid_pulley_diameter
  min: 15
  max: 40
  unit: mm
  note: proposed; rotor housing of the host brake, no size reported
- name: drive_drum_diameter
  min: 12
  max: 30
  unit: mm
  note: proposed; the printed drum winds the elastic tendon, source gives no dimension
- name: brake_position_along_path
  min: 0.45
  max: 0.55
  unit: fraction of cable path
  note: source places the brake pulley at the middle of the cable path so brake force
    reaches the arm directly
- name: elastic_tendon_length
  min: 40
  max: 150
  unit: mm
  note: proposed series-elastic span between drum and finger
- name: elastic_tube_inner_diameter
  min: 2
  max: 6
  unit: mm
  note: proposed; source uses natural rubber tubing as the elastic string but gives
    no size
- name: damping_states
  min: 2
  max: 2
  unit: discrete regimes
  note: 'source: viscous-dominant with brake ON, elastic-dominant with brake OFF,
    swept between by the controller'
references:
- doi: 10.1109/rose60297.2023.10410750
  arxiv: null
  title: A soft and vibration-free positioning controller for series elastic tendon-driven
    robots by using gyro sensor and electromagnetic brakes
  year: 2023
  resolved: true
tags:
- stiffen
- scrape
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: Overlaps blk_flow_restricted_biphasic_joint_damper, blk_muscle_tendon_series_elastic_joint,
  blk_series_elastic_tendon_tension_block and the co-contraction stiffening family;
  the new content is that damping is switched at a mid-span pulley instead of at the
  joint or in software, which is a brick shape (a printed pulley body hosting a small
  brake cartridge). Directly relevant to scraping and wiping curved surfaces where
  stick-slip chatter is the failure mode. Confidence capped because the viscosity
  itself comes from a commercial electromagnetic brake - the printable part is the
  pulley/drum geometry and tendon path, not the damping - and a 5-10 mm annular tolerance
  for the cartridge must be designed in. bio_scale_mm is not an organism measurement;
  no organism or dimensions are reported.
provenance:
  query: tendon-driven hand Dynamixel spool pulley 3D printed
  seed: v023
  source: s2
  worker: v023
  batch: 2
---

# Braked mid-path tendon pulley

Organism: None in source (vertebrate damping analogue only; Mitobe 2023 names no organism).

Structure. A pulley sitting in the middle of the tendon path, between drive drum and finger, carrying an electromagnetic brake in its rotor; the tendon itself is an elastic member (natural rubber tubing) wound on a 3D-printed drum at the motor.

Function. No organism is claimed: it lets one elastic tendon line behave soft for contact tasks and damped for free-space moves, killing overshoot and chatter without losing compliance.

Mechanism. Brake off, the series elasticity dominates and the arm is springy; brake on, friction torque is applied straight into the cable path, so the pair behaves as a parallel viscoelastic element whose damping sweeps a wide range. Because the viscosity is set mechanically at the pulley rather than by high-gain position feedback, a sliding-mode position law can be vibration-free while the arm stays soft, with the sliding condition written in terms of equilibrium and target arm angles.

Scale: organism 15 to 40 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Tendon winding drum on a one-link prototype arm, 3D printed, material and process not stated, Mitobe 2023

References:
- A soft and vibration-free positioning controller for series elastic tendon-driven robots by using gyro sensor and electromagnetic brakes (2023), doi:10.1109/rose60297.2023.10410750

Notes. Overlaps blk_flow_restricted_biphasic_joint_damper, blk_muscle_tendon_series_elastic_joint, blk_series_elastic_tendon_tension_block and the co-contraction stiffening family; the new content is that damping is switched at a mid-span pulley instead of at the joint or in software, which is a brick shape (a printed pulley body hosting a small brake cartridge). Directly relevant to scraping and wiping curved surfaces where stick-slip chatter is the failure mode. Confidence capped because the viscosity itself comes from a commercial electromagnetic brake - the printable part is the pulley/drum geometry and tendon path, not the damping - and a 5-10 mm annular tolerance for the cartridge must be designed in. bio_scale_mm is not an organism measurement; no organism or dimensions are reported.
