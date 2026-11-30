---
id: blk_magnetically_latched_pla_bistable_strip
name: Magnetically latched PLA bistable strip
organism: none (FDM-printed PLA bistable curved beam and lattice strut with printed
  pockets holding NdFeB magnets)
structure: A slender curved PLA strip, also built as the strut of square, triangular
  or hexagonal lattices, with permanent magnets seated in printed pockets at its vertices
  or edges. The same strip is printed at several slenderness ratios, and in the graded
  version at thicknesses 0.5, 0.8 and 1.1 mm on a fixed 10 mm cell.
function: It snaps between two stable C-shapes, and with asymmetric magnetisation
  between two further S-shapes, then holds the new shape with no power at all. Cooling
  below the glass transition freezes the deformed state so the part carries load stiffly
  in either latched geometry.
mechanism: Cold PLA is stiff (E about 2.4 GPa) so the magnetic torque prestresses
  the strip without moving it; heating past Tg (about 60 C) drops the modulus roughly
  800-fold to about 3 MPa and the same torque bends the strut through to the other
  stable curvature. Removing the heat locks that shape by molecular freeze-in even
  after the field is withdrawn, and reheating without the field recovers the original
  shape by the shape-memory effect. Below a critical slenderness the strip cannot
  hold its prestress even cold, since w/L 0.02 already deflects up to 12 percent in
  80 mT.
bio_scale_mm:
- 0.5
- 50.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- square, triangular and hexagonal lattices plus bistable curved beams, PLA fused
  deposition modeling filament with printed magnet pockets, Zou 2022
- snap-strip specimens printed at four slenderness ratios w/L = 0.04, 0.06, 0.08 and
  0.10, PLA FDM, Zou 2022
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: beam_length_mm
  min: 50
  max: 50
  unit: mm
  note: beam length used both in the analytic bending model and in the printed beams
- name: slenderness_w_over_L
  min: 0.04
  max: 0.1
  unit: ratio
  note: four printed values, 0.01-0.10 modelled; below about 0.02 the cold strip cannot
    resist the magnetic prestress (12 percent deflection)
- name: layer_thickness_mm
  min: 0.5
  max: 1.1
  unit: mm
  note: three graded strut thicknesses used to build a functionally graded lattice
- name: lattice_cell_mm
  min: 10
  max: 10
  unit: mm
  note: cell size held constant while strut thickness was graded
- name: actuation_temperature_C
  min: 60
  max: 80
  unit: C
  note: Tg of the PLA is about 60 C; capped at 80 C to keep NdFeB magnetisation loss
    under 20 percent
- name: full_deformation_time_s
  min: 5
  max: 30
  unit: s
  note: 30 s at 60 C, 10 s at 70 C, 5 s at 80 C. These are thermal actuation times,
    not snap times
- name: magnetic_flux_density_mT
  min: 20
  max: 80
  unit: mT
  note: Halbach array carried over a thermal bath; torque is m B sin(pi/2 - theta)
- name: modulus_drop_ratio
  min: 800
  max: 800
  unit: x
  note: 'E from about 2.4 GPa at 25 C to about 3 MPa at 70 C. This swing is the latch:
    hinge when hot, spar when cold'
references:
- doi: 10.1002/adma.202207349
  arxiv: null
  title: Magneto‐Thermomechanically Reprogrammable Mechanical Metamaterials
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.75
status: rejected
restricted: false
notes: 'Measured values: PLA E about 2.4 GPa at 25 C falling to about 3 MPa at 70
  C with Tg about 60 C; beams 50 mm long; printed slenderness 0.04, 0.06, 0.08, 0.10;
  graded thickness 0.5, 0.8, 1.1 mm on 10 mm cells; full deformation in 30 s at 60
  C, 10 s at 70 C and 5 s at 80 C under 20-80 mT; maximum magnetic deflection 12 percent
  at w/L 0.02; 10 reversible cycles. NO snap force in newtons and NO snap time in
  milliseconds appears in the accessible text, so this card carries thermal times
  instead. bio_scale_mm [0.5, 50] is the printed device, since organism is none: graded
  thickness through beam length. print_scale_mm [30, 60] keeps the strip at the source''s
  own 50 mm beam length, already a finger-segment size, with thickness 2-5 mm from
  w/L 0.04-0.10. OVERLAP: extends tip_bistable (flytrap snap, snap_n 1..10) with a
  PLA FDM build and a zero-power latch that can be re-set off-tool, and is adjacent
  to wrist_buckle_ring, whose bimodality comes from which buckled branch you occupy
  rather than from temperature. Not one of the four excluded snap mechanisms. Doubt:
  the flip is magnet-driven, so a magnet-free brick must be snapped by a probe or
  by the host jaw, and re-setting needs a 60-80 C bath that a working gripper cannot
  sit in. The cached text ends at Figure 4a, so bistable designs 3 and 4 and any later
  force data were unreadable.'
provenance:
  query: multistable mechanical metamaterial fused deposition modeling
  seed: s013
  source: openalex
  worker: s013
  batch: 4
---

# Magnetically latched PLA bistable strip

Organism: none (FDM-printed PLA bistable curved beam and lattice strut with printed pockets holding NdFeB magnets).

Structure. A slender curved PLA strip, also built as the strut of square, triangular or hexagonal lattices, with permanent magnets seated in printed pockets at its vertices or edges. The same strip is printed at several slenderness ratios, and in the graded version at thicknesses 0.5, 0.8 and 1.1 mm on a fixed 10 mm cell.

Function. It snaps between two stable C-shapes, and with asymmetric magnetisation between two further S-shapes, then holds the new shape with no power at all. Cooling below the glass transition freezes the deformed state so the part carries load stiffly in either latched geometry.

Mechanism. Cold PLA is stiff (E about 2.4 GPa) so the magnetic torque prestresses the strip without moving it; heating past Tg (about 60 C) drops the modulus roughly 800-fold to about 3 MPa and the same torque bends the strut through to the other stable curvature. Removing the heat locks that shape by molecular freeze-in even after the field is withdrawn, and reheating without the field recovers the original shape by the shape-memory effect. Below a critical slenderness the strip cannot hold its prestress even cold, since w/L 0.02 already deflects up to 12 percent in 80 mT.

Scale: organism 0.5 to 50 mm; proposed brick 30 to 60 mm.

FDM evidence:
- square, triangular and hexagonal lattices plus bistable curved beams, PLA fused deposition modeling filament with printed magnet pockets, Zou 2022
- snap-strip specimens printed at four slenderness ratios w/L = 0.04, 0.06, 0.08 and 0.10, PLA FDM, Zou 2022

References:
- Magneto‐Thermomechanically Reprogrammable Mechanical Metamaterials (2022), doi:10.1002/adma.202207349

Notes. Measured values: PLA E about 2.4 GPa at 25 C falling to about 3 MPa at 70 C with Tg about 60 C; beams 50 mm long; printed slenderness 0.04, 0.06, 0.08, 0.10; graded thickness 0.5, 0.8, 1.1 mm on 10 mm cells; full deformation in 30 s at 60 C, 10 s at 70 C and 5 s at 80 C under 20-80 mT; maximum magnetic deflection 12 percent at w/L 0.02; 10 reversible cycles. NO snap force in newtons and NO snap time in milliseconds appears in the accessible text, so this card carries thermal times instead. bio_scale_mm [0.5, 50] is the printed device, since organism is none: graded thickness through beam length. print_scale_mm [30, 60] keeps the strip at the source's own 50 mm beam length, already a finger-segment size, with thickness 2-5 mm from w/L 0.04-0.10. OVERLAP: extends tip_bistable (flytrap snap, snap_n 1..10) with a PLA FDM build and a zero-power latch that can be re-set off-tool, and is adjacent to wrist_buckle_ring, whose bimodality comes from which buckled branch you occupy rather than from temperature. Not one of the four excluded snap mechanisms. Doubt: the flip is magnet-driven, so a magnet-free brick must be snapped by a probe or by the host jaw, and re-setting needs a 60-80 C bath that a working gripper cannot sit in. The cached text ends at Figure 4a, so bistable designs 3 and 4 and any later force data were unreadable.
