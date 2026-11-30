---
id: blk_sliding_rack_gear_repositionable_joint
name: Sliding rack-gear repositionable joint units
organism: Serpentes (snake), flexible trunk with distributed intervertebral bending
  (engineered rack-and-pinion abstraction)
structure: An exoskeleton of serially connected 3D-printed flexible passive links
  carrying grooves and passive two-way wheels; two flexible rack gears thread through
  the grooves, fixed at their front ends to the first link and free at the rear. Motor-driven
  joint units with pinion gears ride along the racks, three units in all, one of them
  fixed at the rear.
function: Produces multi-joint-like serpentine and obstacle-aided locomotion from
  very few motors, so a 1.3 kg untethered body gets over 20 degrees of freedom instead
  of the dozens of motor modules a conventional snake robot needs.
mechanism: When a unit's two motors turn the same way, one rack is driven forward
  and the other backward, bending that span into an arc; when they turn oppositely
  the whole unit translates along the body, so joint positions become a control variable
  that can be re-spaced to fit a C-shaped obstacle. Power reaches the sliding units
  through a continuous soft skin holding an inductive transmitter coil (liquid-metal
  Galinstan tube threaded into a knitted textile) with receiver coils at the units,
  which avoids cable tangling.
bio_scale_mm:
- 100.0
- 1200.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Series of flexible passive links with rack grooves and wheel mounts, 3D-printed,
  process and filament unstated, Kanada 2024
actuation:
- servo
- other
parameters:
- name: min_joint_spacing_mm
  min: 20
  max: 20
  unit: mm
  note: closest achievable spacing between joint units; joint count rises as spacing
    falls
- name: rack_gears
  min: 2
  max: 2
  unit: count
  note: two flexible racks threaded through every link, front ends fixed, rear ends
    free
- name: joint_units
  min: 1
  max: 3
  unit: count
  note: two repositionable two-motor units plus one fixed rear unit
- name: robot_mass_kg
  min: 1.3
  max: 1.3
  unit: kg
  note: whole robot, motors plus battery
- name: wireless_power_w
  min: 7.6
  max: 7.6
  unit: W
  note: DC power delivered through the skin to the three joint units
- name: rack_tooth_module
  min: null
  max: null
  unit: mm
  note: not reported; a printed rack pitch of 1-2 mm keeps the link groove under 4
    mm wide
- name: link_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported numerically; governs how finely the bend can be resolved
references:
- doi: 10.1109/lra.2025.3555394
  arxiv: '2411.13916'
  title: Joint-repositionable Inner-wireless Planar Snake Robot
  year: 2024
  resolved: true
tags:
- wrap
- reach
- conform
confidence: 0.5
status: verified
restricted: false
notes: Overlaps vertebra and jamming_string (link chains) and the dxl_joint family,
  but the transferable idea for a gripper is a drive unit that slides along two internal
  racks so one servo can move its own moment arm and choose which joints of a finger
  or wrist bend, with the racks' front ends anchored and rear ends free. 3D-printing
  is stated only as '3D-printed passive links' with no filament or process named,
  so it is in other_print_evidence, not fdm_evidence; the wireless skin is knitted
  textile plus Galinstan tubing and is not printable at all. Most design numbers in
  the text are stripped (link length, wheel diameter, coil geometry, motor mass),
  so parameters are limited to the four values that survive. print_scale_mm is a finger/wrist
  link chain I sized to the 20 mm minimum joint spacing, scaled up to cobot proportions;
  confidence is moderate because the printed part of the mechanism (links, grooves,
  racks) is easy in PETG while the sliding motor carriage and inductive skin are not.
provenance:
  query: snake robot skin
  seed: c013
  source: arxiv
  worker: c013
  batch: 4
---

# Sliding rack-gear repositionable joint units

Organism: Serpentes (snake), flexible trunk with distributed intervertebral bending (engineered rack-and-pinion abstraction).

Structure. An exoskeleton of serially connected 3D-printed flexible passive links carrying grooves and passive two-way wheels; two flexible rack gears thread through the grooves, fixed at their front ends to the first link and free at the rear. Motor-driven joint units with pinion gears ride along the racks, three units in all, one of them fixed at the rear.

Function. Produces multi-joint-like serpentine and obstacle-aided locomotion from very few motors, so a 1.3 kg untethered body gets over 20 degrees of freedom instead of the dozens of motor modules a conventional snake robot needs.

Mechanism. When a unit's two motors turn the same way, one rack is driven forward and the other backward, bending that span into an arc; when they turn oppositely the whole unit translates along the body, so joint positions become a control variable that can be re-spaced to fit a C-shaped obstacle. Power reaches the sliding units through a continuous soft skin holding an inductive transmitter coil (liquid-metal Galinstan tube threaded into a knitted textile) with receiver coils at the units, which avoids cable tangling.

Scale: organism 100 to 1200 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Series of flexible passive links with rack grooves and wheel mounts, 3D-printed, process and filament unstated, Kanada 2024

References:
- Joint-repositionable Inner-wireless Planar Snake Robot (2024), doi:10.1109/lra.2025.3555394

Notes. Overlaps vertebra and jamming_string (link chains) and the dxl_joint family, but the transferable idea for a gripper is a drive unit that slides along two internal racks so one servo can move its own moment arm and choose which joints of a finger or wrist bend, with the racks' front ends anchored and rear ends free. 3D-printing is stated only as '3D-printed passive links' with no filament or process named, so it is in other_print_evidence, not fdm_evidence; the wireless skin is knitted textile plus Galinstan tubing and is not printable at all. Most design numbers in the text are stripped (link length, wheel diameter, coil geometry, motor mass), so parameters are limited to the four values that survive. print_scale_mm is a finger/wrist link chain I sized to the 20 mm minimum joint spacing, scaled up to cobot proportions; confidence is moderate because the printed part of the mechanism (links, grooves, racks) is easy in PETG while the sliding motor carriage and inductive skin are not.
