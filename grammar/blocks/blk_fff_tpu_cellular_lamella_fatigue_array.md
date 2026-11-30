---
id: blk_fff_tpu_cellular_lamella_fatigue_array
name: FFF TPU cellular lamella fatigue array
organism: none; fused-filament-fabricated TPU cellular lattice (hexagonal, re-entrant,
  square topologies) as a compliant wiping-pad backing
structure: Thermoplastic polyurethane cellular lattices built by fused filament fabrication
  in three topologies - hexagonal, re-entrant and square - at the same volume fraction,
  with the printed cell walls acting as the only compliant element; the source also
  performs a geometrical accuracy check of the chosen fabrication process on the specimens.
function: Provides a soft face that deflects onto a curved surface and springs back,
  absorbing energy cycle after cycle; for a gripper it ranks which lattice topology
  keeps its compliance longest under repeated pressing, which is the wear mode of
  a wipe or brush pad.
mechanism: 'Load is carried by bending and progressive buckling of the cell walls,
  so stiffness and hysteretic energy absorption come from topology rather than material.
  Under compression-compression cycling the walls degrade measurably: samples lost
  30% of their original rigidity and 50% of their normalized absorbed energy after
  100,000 loading cycles at 2 Hz with stress ratio R = 0.1, and the three topologies
  differed in fatigue life at fixed volume fraction.'
bio_scale_mm:
- 2.0
- 6.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- TPU (thermoplastic polyurethane) cellular specimens, hexagonal / re-entrant / square
  topology at equal volume fraction, fused filament fabrication with static and compression-compression
  fatigue testing, Chapa 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cell_pitch_mm
  min: 2
  max: 6
  unit: mm
  note: PROPOSED - the abstract gives no specimen dimensions; range copied from library
    pad_core cell_mm
- name: wall_thickness_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: PROPOSED - not in source; library pad_core wall_mm for TPU 95A
- name: lattice_thickness_mm
  min: 4
  max: 10
  unit: mm
  note: PROPOSED backing depth for a pad, not in source
- name: volume_fraction
  min: null
  max: null
  unit: relative
  note: source holds volume fraction equal across the three topologies but does not
    report the value in the abstract
- name: topology_count
  min: 3
  max: 3
  unit: types
  note: hexagonal, re-entrant, square, same volume fraction
- name: cycles_to_30pct_rigidity_loss
  min: 100000
  max: 100000
  unit: cycles
  note: measured; the same 100,000-cycle point gives 50% of normalized absorbed energy
    lost
- name: cycling_frequency_hz
  min: 2
  max: 2
  unit: Hz
  note: measured test condition
- name: stress_ratio_R
  min: 0.1
  max: 0.1
  unit: '-'
  note: measured compression-compression fatigue ratio R = min/max load
references:
- doi: 10.1088/2053-1591/add4ce
  arxiv: null
  title: Experimental characterization of the compression-compression fatigue performance
    in 3D printed flexible honeycombs
  year: 2025
  resolved: true
tags:
- conform
- wipe
- clean
- stiffen
confidence: 0.7
status: merged
restricted: false
notes: 'Overlap: pad_core (blk_spring_lamella_tpu_fingertip_pad / blk_spring_array_tpu_fingertip_pad
  / blk_auxetic_rib_conforming_contact_liner) - it is the same structural idea, the
  re-entrant lattice, but this is the only hit in the seed that prices durability:
  existing pad_core sources report static compliance, none report a cycle count. Also
  relevant to wrist_buckle_ring (buckling honeycomb TPU, same 0.8-1.6 mm beam width
  family). LIMITS: the class wants a brushing or wiping measurement; this source measures
  none - only compression-compression fatigue - so the 100,000-cycle figure is a proxy
  for stroke life, not a cleaning test. Only the abstract was available (no text_file
  for this hit), so every geometric parameter above is either ''equal volume fraction''
  or explicitly PROPOSED from library pad_core; cell size, wall thickness and specimen
  dimensions are NOT reported and must not be attributed to the paper. A brushing
  stroke is largely shear and oblique while this test is pure compression, so treat
  the fatigue number as an upper-bound ranking, not a design life. print_scale_mm
  [20,60] chosen as a lattice-backed wipe pad plate that fits a cobot fingertip pad
  (library pad faces run 8-40 mm; a lattice needs a wider seat), with the pitch values
  above governing the cells inside it.'
provenance:
  query: flexible filament printed brush
  seed: w006
  source: s2
  worker: w006
  batch: 4
---

# FFF TPU cellular lamella fatigue array

Organism: none; fused-filament-fabricated TPU cellular lattice (hexagonal, re-entrant, square topologies) as a compliant wiping-pad backing.

Structure. Thermoplastic polyurethane cellular lattices built by fused filament fabrication in three topologies - hexagonal, re-entrant and square - at the same volume fraction, with the printed cell walls acting as the only compliant element; the source also performs a geometrical accuracy check of the chosen fabrication process on the specimens.

Function. Provides a soft face that deflects onto a curved surface and springs back, absorbing energy cycle after cycle; for a gripper it ranks which lattice topology keeps its compliance longest under repeated pressing, which is the wear mode of a wipe or brush pad.

Mechanism. Load is carried by bending and progressive buckling of the cell walls, so stiffness and hysteretic energy absorption come from topology rather than material. Under compression-compression cycling the walls degrade measurably: samples lost 30% of their original rigidity and 50% of their normalized absorbed energy after 100,000 loading cycles at 2 Hz with stress ratio R = 0.1, and the three topologies differed in fatigue life at fixed volume fraction.

Scale: organism 2 to 6 mm; proposed brick 20 to 60 mm.

FDM evidence:
- TPU (thermoplastic polyurethane) cellular specimens, hexagonal / re-entrant / square topology at equal volume fraction, fused filament fabrication with static and compression-compression fatigue testing, Chapa 2025

References:
- Experimental characterization of the compression-compression fatigue performance in 3D printed flexible honeycombs (2025), doi:10.1088/2053-1591/add4ce

Notes. Overlap: pad_core (blk_spring_lamella_tpu_fingertip_pad / blk_spring_array_tpu_fingertip_pad / blk_auxetic_rib_conforming_contact_liner) - it is the same structural idea, the re-entrant lattice, but this is the only hit in the seed that prices durability: existing pad_core sources report static compliance, none report a cycle count. Also relevant to wrist_buckle_ring (buckling honeycomb TPU, same 0.8-1.6 mm beam width family). LIMITS: the class wants a brushing or wiping measurement; this source measures none - only compression-compression fatigue - so the 100,000-cycle figure is a proxy for stroke life, not a cleaning test. Only the abstract was available (no text_file for this hit), so every geometric parameter above is either 'equal volume fraction' or explicitly PROPOSED from library pad_core; cell size, wall thickness and specimen dimensions are NOT reported and must not be attributed to the paper. A brushing stroke is largely shear and oblique while this test is pure compression, so treat the fatigue number as an upper-bound ranking, not a design life. print_scale_mm [20,60] chosen as a lattice-backed wipe pad plate that fits a cobot fingertip pad (library pad faces run 8-40 mm; a lattice needs a wider seat), with the pitch values above governing the cells inside it.
