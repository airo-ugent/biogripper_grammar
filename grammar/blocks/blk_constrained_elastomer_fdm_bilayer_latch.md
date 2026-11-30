---
id: blk_constrained_elastomer_fdm_bilayer_latch
name: Constrained-elastomer FDM bilayer latch strip
organism: none (FDM two-layer thermoplastic/elastomer shape-lock strip)
structure: 'A two-layer printed strip: an elastomer ply (TPU) bonded to a stiffer
  thermoplastic ply that acts as the constraint. ABS, PCL and TPU commercial filaments
  were used as the pairs, and a related PETG build prints the same idea as an auxetic
  lattice.'
function: Latches a deformed shape with no power and springs back to its permanent
  shape on warming, so it can hold a jaw open, store the stroke of a snap, or self-deploy
  a printed element.
mechanism: 'The thermoplastic ply switches at its rubber-to-glass transition: glassy
  and stiff below the transition it constrains the elastomer, fixes the temporary
  shape and holds the deformation stress; heated through the transition it softens
  and releases the stored stress so the elastomer recovers the permanent shape. ABS-TPU
  gave shape fixity and recovery ratios above 90%; PCL-TPU recovered completely but
  fixed only 77.42%, and both showed declining performance in the early cycles that
  had almost stabilised by the fourth and fifth cycle. SEM of the interfaces showed
  good interfacial bonding and part integrity for the multi-material print.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- Two-layer shape-memory strips printed by FDM from commercial ABS, PCL and TPU filaments
  in an ABS-TPU and a PCL-TPU pair, Rahmatabadi 2022
- Auxetic cellular structures printed by the FDM method from PETG and cold-programmed
  at ambient temperature, PETG, Shadman 2025
other_print_evidence:
- Self-deployable reentrant honeycomb 4D-printed from shape memory polymer with switching
  stiffness and energy absorption, printing process not stated in the abstract, Ji
  2020
actuation:
- other
- passive
parameters:
- name: shape_fixity
  min: 77.42
  max: 95
  unit: '%'
  note: PCL-TPU 77.42%; ABS-TPU above 90%; PETG raised by 16-21% by the two strategies
    below
- name: shape_recovery
  min: 90
  max: 100
  unit: '%'
  note: ABS-TPU above 90% fixity and recovery; PETG above 95%; PCL-TPU complete recovery
- name: applied_strain
  min: 30
  max: 70
  unit: '%'
  note: 'PETG cold programming: raising the applied strain to 70% was one of the two
    effective fixity strategies'
- name: load_holding_time
  min: null
  max: null
  unit: s
  note: holding the load during programming is the second effective fixity strategy;
    the duration is not in the abstract
- name: programming_temperature
  min: 40
  max: 90
  unit: degC
  note: must sit above the constraining ply's transition; per-filament value not given
    in the abstract, range is my proposal
- name: stabilising_cycles
  min: 4
  max: 5
  unit: cycles
  note: performance drops in early cycles then almost stabilises
- name: elastomer_ply_fraction
  min: 0.3
  max: 0.7
  unit: '-'
  note: proposed thickness share of the TPU ply; the abstracts give two-layer structures
    without a ratio
- name: ply_thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed per-ply FFF thickness for a 40-120 mm strip
references:
- doi: 10.3390/polym14245446
  arxiv: null
  title: A New Strategy for Achieving Shape Memory Effects in 4D Printed Two-Layer
    Composite Structures
  year: 2022
  resolved: true
- doi: 10.1002/mame.202500320
  arxiv: null
  title: Study on the Shape Memory Performance of 4D‐Printed Auxetic Cellular Structures
    with Energy Absorption Application
  year: 2025
  resolved: true
- doi: 10.1088/1361-665x/ababe4
  arxiv: null
  title: 'Compression behavior of the 4D printed reentrant honeycomb: experiment and
    ﬁnite element analysis'
  year: 2020
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.65
status: rejected
restricted: false
notes: 'The only card in this seed with FDM evidence in named filaments AND percentage
  measurements, so it is the practical route to a printed latch strip even though
  it is a shape-memory latch, not a snap. ABS and PCL are outside our filament list;
  the transferable pair is PETG (constraining ply) with TPU 95A (elastomer ply), which
  Shadman 2025 shows prints and cold-programs at ambient temperature. PETG measurements
  recorded: 70% applied strain and a load-holding time each raised shape fixity by
  16-21% while recovery stayed above 95%, and the lattice almost fully recovered its
  mechanical properties over multiple loading cycles. Rahmatabadi 2022 measurements
  recorded: fixity and recovery above 90% for ABS-TPU, fixity 77.42% for PCL-TPU with
  complete recovery, stabilisation by the fourth to fifth cycle. No snap force in
  N and no snap time reported in either abstract. Overlap: it does what return_strip
  does but latches instead of pulling, and its 4th-5th-cycle settling is the same
  fatigue caveat as the FFF PLA bilayer card; it also overlaps the power-off holding
  role of ratchet and jamming_string without their friction cost. bio_scale_mm 20-80
  mm is an assumption for specimen scale (no size in the abstracts); print_scale_mm
  40-120 mm is a finger-length strip.'
provenance:
  query: 4D printed bistable shell PLA
  seed: s009
  source: openalex
  worker: s009
  batch: 4
---

# Constrained-elastomer FDM bilayer latch strip

Organism: none (FDM two-layer thermoplastic/elastomer shape-lock strip).

Structure. A two-layer printed strip: an elastomer ply (TPU) bonded to a stiffer thermoplastic ply that acts as the constraint. ABS, PCL and TPU commercial filaments were used as the pairs, and a related PETG build prints the same idea as an auxetic lattice.

Function. Latches a deformed shape with no power and springs back to its permanent shape on warming, so it can hold a jaw open, store the stroke of a snap, or self-deploy a printed element.

Mechanism. The thermoplastic ply switches at its rubber-to-glass transition: glassy and stiff below the transition it constrains the elastomer, fixes the temporary shape and holds the deformation stress; heated through the transition it softens and releases the stored stress so the elastomer recovers the permanent shape. ABS-TPU gave shape fixity and recovery ratios above 90%; PCL-TPU recovered completely but fixed only 77.42%, and both showed declining performance in the early cycles that had almost stabilised by the fourth and fifth cycle. SEM of the interfaces showed good interfacial bonding and part integrity for the multi-material print.

Scale: organism 20 to 80 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Two-layer shape-memory strips printed by FDM from commercial ABS, PCL and TPU filaments in an ABS-TPU and a PCL-TPU pair, Rahmatabadi 2022
- Auxetic cellular structures printed by the FDM method from PETG and cold-programmed at ambient temperature, PETG, Shadman 2025

Other print evidence (not FDM):
- Self-deployable reentrant honeycomb 4D-printed from shape memory polymer with switching stiffness and energy absorption, printing process not stated in the abstract, Ji 2020

References:
- A New Strategy for Achieving Shape Memory Effects in 4D Printed Two-Layer Composite Structures (2022), doi:10.3390/polym14245446
- Study on the Shape Memory Performance of 4D‐Printed Auxetic Cellular Structures with Energy Absorption Application (2025), doi:10.1002/mame.202500320
- Compression behavior of the 4D printed reentrant honeycomb: experiment and ﬁnite element analysis (2020), doi:10.1088/1361-665x/ababe4

Notes. The only card in this seed with FDM evidence in named filaments AND percentage measurements, so it is the practical route to a printed latch strip even though it is a shape-memory latch, not a snap. ABS and PCL are outside our filament list; the transferable pair is PETG (constraining ply) with TPU 95A (elastomer ply), which Shadman 2025 shows prints and cold-programs at ambient temperature. PETG measurements recorded: 70% applied strain and a load-holding time each raised shape fixity by 16-21% while recovery stayed above 95%, and the lattice almost fully recovered its mechanical properties over multiple loading cycles. Rahmatabadi 2022 measurements recorded: fixity and recovery above 90% for ABS-TPU, fixity 77.42% for PCL-TPU with complete recovery, stabilisation by the fourth to fifth cycle. No snap force in N and no snap time reported in either abstract. Overlap: it does what return_strip does but latches instead of pulling, and its 4th-5th-cycle settling is the same fatigue caveat as the FFF PLA bilayer card; it also overlaps the power-off holding role of ratchet and jamming_string without their friction cost. bio_scale_mm 20-80 mm is an assumption for specimen scale (no size in the abstracts); print_scale_mm 40-120 mm is a finger-length strip.
