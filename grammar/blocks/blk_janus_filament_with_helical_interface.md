---
id: blk_janus_filament_with_helical_interface
name: Janus filament with helical interface
organism: Plant tendrils, Octopoda arms and Elephantidae trunks cited as inspiration;
  the tested structure is a synthetic two-material filament
structure: 'A circular filament (printed through a 1 mm nozzle split into two semi-circular
  channels) of two bonded halves: an active liquid-crystal-elastomer half that shortens
  when heated and a passive acrylate-elastomer half that does not. The interface between
  the halves can be rotated continuously along the filament, which lays the active
  mesogens along a helix.'
function: Heating makes the filament bend, twist or coil to a prescribed shape, emulating
  the way a tendril helically coils for support or an octopus arm and elephant trunk
  bend and twist while manipulating. The authors show active filters and grippers
  that manipulate several objects at once.
mechanism: 'Above its nematic-to-isotropic transition the active half contracts along
  its local director (normalized length 0.67 at 150 C against 1.03 for the passive
  half), and a roughly 50-fold modulus mismatch (29.7 MPa active, 0.57 MPa passive)
  amplifies the resulting curvature. With no interfacial rotation the filament is
  a plain Janus bilayer that only bends, its curvature set by print speed from 0.13
  to 0.59 mm^-1, i.e. curl radii of 1.7 to 7.7 mm. Rotating the interface imposes
  a helical director: twist peaks where the helix angle approaches 45 deg, shallow
  angles give bending-dominated coils with end-to-end shortening to 0.22 and steep
  angles bring bending back, and the whole response is modelled as a discrete elastic
  rod with a programmed natural curvature-twist vector.'
bio_scale_mm:
- 1.0
- 100.0
print_scale_mm:
- 8.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Janus active-passive LCE/acrylate elastomer filaments and sinusoidal-filament architected
  lattices, printed by rotational multimaterial 3D printing (direct ink writing) through
  a 1 mm nozzle with two semi-circular channels, nozzle rotated on the fly, Abdelrahman
  2026
actuation:
- other
parameters:
- name: dimensionless rotation rate
  min: 0.0
  max: 2.0
  unit: '-'
  note: ratio of nozzle rotation to translation speed; 0 = pure bending bilayer, 1
    = 45 deg helix and maximum twist
- name: helical fibre angle
  min: 0
  max: 90
  unit: deg
  note: 45 deg optimally converts uniaxial contraction into torsional strain
- name: active-to-passive modulus ratio
  min: 1
  max: 52
  unit: '-'
  note: 29.67 vs 0.57 MPa; larger ratio gives larger bending response
- name: actuated curvature
  min: 0.13
  max: 0.59
  unit: mm^-1
  note: tuned by print speed 0.25-3.0 mm/s, i.e. curl radius 1.7-7.7 mm
- name: end-to-end shortening
  min: 0.22
  max: 1.0
  unit: '-'
  note: 0.22 for composite filaments at low rotation rate, 0.86-0.91 near the twist
    optimum, 0.87 again at rate 2
- name: filament diameter
  min: 1
  max: 16
  unit: mm
  note: 1 mm printed in the source; 8-16 mm is my gripper-finger proposal at the same
    relative wall
- name: thermal cycling range
  min: 25
  max: 175
  unit: degC
  note: no observable degradation over 100 cycles; LCE networks cited reversible for
    at least 1e6 cycles
- name: two-material interface peel strength
  min: 955
  max: 1623
  unit: N/m
  note: 1289 +/- 334 N/m, 90 deg peel; cohesive failure of the softer phase means
    the bond is not the weak point
references:
- doi: null
  arxiv: '2603.04694'
  title: Rotational 3D printing of active-passive filaments and lattices with programmable
    shape morphing
  year: 2026
  resolved: true
tags:
- wrap
- grasp
- conform
- reach
confidence: 0.35
status: verified
restricted: false
notes: 'Overlaps blk_janus_lce_coiling_filament (same synthetic Janus/LCE coiling
  filament inspired by tendrils, tentacles and trunks) and blk_counter_handed_oblique_helix_twist
  (parked, Octopus rubescens). It earns its place because it is the only hit in this
  seed with quantitative numbers that transfer to a printed finger: curvature 0.13-0.59
  mm^-1, the 45 deg helix-angle torsion optimum, the ~50:1 stiffness rule for active
  vs passive phase, and the fact that bending and twist can be set independently at
  every cross-section. fdm_evidence is deliberately empty - the source prints by rotational
  direct ink writing of uncured acrylate inks, never by fused filament, so per the
  rules it goes only to other_print_evidence. Low confidence because the actuation
  (thermally contracting aligned LCE, 150-175 C) is not available in plain TPU/PETG/PLA
  FDM; what is reproducible on a multi-material filament machine is the geometry,
  a helically rotating boundary between a stiff and a soft phase, driven by tendon
  or by print-programmed pre-strain instead of heat. print_scale_mm [8, 150] mm is
  my scaling of a 1 mm printed filament up to finger size; bio_scale_mm [1, 100] mm
  spans unit filament diameter to coil/tendril span and is not a size the source reports.
  Also relevant but not carded separately: the same paper builds lattices of sinusoidal
  active-passive filaments that reversibly contract, expand or deform out of plane,
  which is a candidate compliant-wrist mechanism. No embedded instructions in the
  fetched text.'
provenance:
  query: tendril robot
  seed: b022
  source: arxiv
  worker: b022
  batch: 3
---

# Janus filament with helical interface

Organism: Plant tendrils, Octopoda arms and Elephantidae trunks cited as inspiration; the tested structure is a synthetic two-material filament.

Structure. A circular filament (printed through a 1 mm nozzle split into two semi-circular channels) of two bonded halves: an active liquid-crystal-elastomer half that shortens when heated and a passive acrylate-elastomer half that does not. The interface between the halves can be rotated continuously along the filament, which lays the active mesogens along a helix.

Function. Heating makes the filament bend, twist or coil to a prescribed shape, emulating the way a tendril helically coils for support or an octopus arm and elephant trunk bend and twist while manipulating. The authors show active filters and grippers that manipulate several objects at once.

Mechanism. Above its nematic-to-isotropic transition the active half contracts along its local director (normalized length 0.67 at 150 C against 1.03 for the passive half), and a roughly 50-fold modulus mismatch (29.7 MPa active, 0.57 MPa passive) amplifies the resulting curvature. With no interfacial rotation the filament is a plain Janus bilayer that only bends, its curvature set by print speed from 0.13 to 0.59 mm^-1, i.e. curl radii of 1.7 to 7.7 mm. Rotating the interface imposes a helical director: twist peaks where the helix angle approaches 45 deg, shallow angles give bending-dominated coils with end-to-end shortening to 0.22 and steep angles bring bending back, and the whole response is modelled as a discrete elastic rod with a programmed natural curvature-twist vector.

Scale: organism 1 to 100 mm; proposed brick 8 to 150 mm.

Other print evidence (not FDM):
- Janus active-passive LCE/acrylate elastomer filaments and sinusoidal-filament architected lattices, printed by rotational multimaterial 3D printing (direct ink writing) through a 1 mm nozzle with two semi-circular channels, nozzle rotated on the fly, Abdelrahman 2026

References:
- Rotational 3D printing of active-passive filaments and lattices with programmable shape morphing (2026), arXiv:2603.04694

Notes. Overlaps blk_janus_lce_coiling_filament (same synthetic Janus/LCE coiling filament inspired by tendrils, tentacles and trunks) and blk_counter_handed_oblique_helix_twist (parked, Octopus rubescens). It earns its place because it is the only hit in this seed with quantitative numbers that transfer to a printed finger: curvature 0.13-0.59 mm^-1, the 45 deg helix-angle torsion optimum, the ~50:1 stiffness rule for active vs passive phase, and the fact that bending and twist can be set independently at every cross-section. fdm_evidence is deliberately empty - the source prints by rotational direct ink writing of uncured acrylate inks, never by fused filament, so per the rules it goes only to other_print_evidence. Low confidence because the actuation (thermally contracting aligned LCE, 150-175 C) is not available in plain TPU/PETG/PLA FDM; what is reproducible on a multi-material filament machine is the geometry, a helically rotating boundary between a stiff and a soft phase, driven by tendon or by print-programmed pre-strain instead of heat. print_scale_mm [8, 150] mm is my scaling of a 1 mm printed filament up to finger size; bio_scale_mm [1, 100] mm spans unit filament diameter to coil/tendril span and is not a size the source reports. Also relevant but not carded separately: the same paper builds lattices of sinusoidal active-passive filaments that reversibly contract, expand or deform out of plane, which is a candidate compliant-wrist mechanism. No embedded instructions in the fetched text.
