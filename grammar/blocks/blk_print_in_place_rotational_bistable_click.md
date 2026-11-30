---
id: blk_print_in_place_rotational_bistable_click
name: Print-in-place rotational bistable click-stop ring
organism: none (PolyJet bistable beam ring with print-in-place pin and ball joints)
structure: An inner cross held concentric in an outer ring by four pre-curved beams
  whose second stable shape is solved from the nonlinear beam equations before printing.
  Twisting variants join two bars with two 0.8 mm beams and a central rod; ball and
  pin joints are printed in place using dissolvable supporter material, so there is
  no assembly.
function: Click-stops a rotation between two defined angles and holds either one with
  zero power, flipping fast when pushed past the threshold; an indexable wrist or
  switch brick.
mechanism: The applied load takes the pre-buckled beams up the energy barrier, and
  past the peak the stored energy drives the inner part rapidly into the mirrored
  stable state without further input. Fixed-pinned ends give an asymmetric diagram
  because state B stays stressed, pinned-pinned ends a symmetric one. Shape-memory-polymer
  segments in the rod or in one arm are shortened by bending their half rings above
  the glass transition and cooling, which separates the two minima and raises the
  barrier, so the trigger force is tunable after printing.
bio_scale_mm:
- 43.75
- 75.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Twisting and rotational bistable structures with print-in-place ball and pin joints,
  PolyJet on a Stratasys J750, rigid bodies digital ABS / VeroWhite, tuning half-rings
  RGD8630-DM shape memory polymer, Jeong 2019
actuation:
- passive
- other
parameters:
- name: beam_thickness
  min: 0.5
  max: 0.8
  unit: mm
  note: 0.8 mm twisting beams, 0.5 mm rotational ring beams; the source's stated lever
    on barrier height.
- name: rotation_between_stable_states
  min: 79
  max: 87
  unit: deg
  note: Measured 79 deg fixed-pinned, 87 deg pinned-pinned.
- name: central_rod_length
  min: 31.75
  max: 43.75
  unit: mm
  note: Printed at 43.75 mm and heat-set down to 31.75 mm; shorter rod gives larger
    twist angle and higher barrier.
- name: centre_to_ball_joint_distance
  min: 37.5
  max: 37.5
  unit: mm
  note: Held fixed while rod length varied.
- name: beams_per_ring
  min: 2
  max: 4
  unit: count
  note: Two in the twisting version, four in the rotational ring.
- name: smp_tuning_temperature
  min: 50
  max: 70
  unit: degC
  note: Shape-recovery ratio measured at 50, 60 and 70 degC, rising with temperature.
- name: boundary_condition
  min: null
  max: null
  unit: fixed_pinned|pinned_pinned
  note: Selects asymmetric versus symmetric energy diagram; an equal-length flat layout
    has no bistability.
references:
- doi: 10.1038/s41598-018-36936-6
  arxiv: null
  title: 3D printing of twisting and rotational bistable structures with tuning elements
  year: 2019
  resolved: true
- doi: 10.1073/pnas.1800386115
  arxiv: null
  title: Harnessing bistability for directional propulsion of soft, untethered robots
  year: 2018
  resolved: true
- doi: 10.3390/ma15072397
  arxiv: null
  title: 'Programming Soft Shape-Morphing Systems by Harnessing Strain Mismatch and
    Snap-Through Bistability: A Review'
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'All numbers are geometric (0.5 and 0.8 mm beams, 79 and 87 deg between stable
  states, rod 43.75 to 31.75 mm, 37.5 mm joint distance, PolyJet resolution about
  50 um in plane and 15 um in thickness, SMP tested at 50/60/70 degC); barrier heights
  appear only as FE elastic-potential-energy diagrams, never as a snap force in newtons
  or a snap time in ms. No FDM print in this source, so fdm_evidence is empty: the
  joints rely on water-jetted supporter material, and an FDM version must reuse the
  library flexure hinge and check layer-adhesion shear because 0.5 mm is near the
  FDM floor. Chen 2018 shows a bistable fin plus shape-memory-polymer muscle built
  in one commercial 3D print with no onboard power, but the abstract names no process,
  so it is not FDM evidence. Overlap: relates to flexure and wrist_cross_flexure as
  a compliant joint, and unlike the four existing snap bricks and tip_bistable (translational
  flytrap pinch) it is a rotational click-stop.'
provenance:
  query: 3D printed bistable curved beam snap-through force
  seed: s010
  source: openalex
  worker: s010
  batch: 4
---

# Print-in-place rotational bistable click-stop ring

Organism: none (PolyJet bistable beam ring with print-in-place pin and ball joints).

Structure. An inner cross held concentric in an outer ring by four pre-curved beams whose second stable shape is solved from the nonlinear beam equations before printing. Twisting variants join two bars with two 0.8 mm beams and a central rod; ball and pin joints are printed in place using dissolvable supporter material, so there is no assembly.

Function. Click-stops a rotation between two defined angles and holds either one with zero power, flipping fast when pushed past the threshold; an indexable wrist or switch brick.

Mechanism. The applied load takes the pre-buckled beams up the energy barrier, and past the peak the stored energy drives the inner part rapidly into the mirrored stable state without further input. Fixed-pinned ends give an asymmetric diagram because state B stays stressed, pinned-pinned ends a symmetric one. Shape-memory-polymer segments in the rod or in one arm are shortened by bending their half rings above the glass transition and cooling, which separates the two minima and raises the barrier, so the trigger force is tunable after printing.

Scale: organism 43.75 to 75 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Twisting and rotational bistable structures with print-in-place ball and pin joints, PolyJet on a Stratasys J750, rigid bodies digital ABS / VeroWhite, tuning half-rings RGD8630-DM shape memory polymer, Jeong 2019

References:
- 3D printing of twisting and rotational bistable structures with tuning elements (2019), doi:10.1038/s41598-018-36936-6
- Harnessing bistability for directional propulsion of soft, untethered robots (2018), doi:10.1073/pnas.1800386115
- Programming Soft Shape-Morphing Systems by Harnessing Strain Mismatch and Snap-Through Bistability: A Review (2022), doi:10.3390/ma15072397

Notes. All numbers are geometric (0.5 and 0.8 mm beams, 79 and 87 deg between stable states, rod 43.75 to 31.75 mm, 37.5 mm joint distance, PolyJet resolution about 50 um in plane and 15 um in thickness, SMP tested at 50/60/70 degC); barrier heights appear only as FE elastic-potential-energy diagrams, never as a snap force in newtons or a snap time in ms. No FDM print in this source, so fdm_evidence is empty: the joints rely on water-jetted supporter material, and an FDM version must reuse the library flexure hinge and check layer-adhesion shear because 0.5 mm is near the FDM floor. Chen 2018 shows a bistable fin plus shape-memory-polymer muscle built in one commercial 3D print with no onboard power, but the abstract names no process, so it is not FDM evidence. Overlap: relates to flexure and wrist_cross_flexure as a compliant joint, and unlike the four existing snap bricks and tip_bistable (translational flytrap pinch) it is a rotational click-stop.
