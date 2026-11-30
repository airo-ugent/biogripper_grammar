---
id: blk_raster_steered_printed_tpu_bristle
name: Raster-steered printed TPU bristle
organism: None reported (Box-Behnken characterisation of FDM-printed TPU flexible
  joints; no organism in any hit of this seed)
structure: 'A rectangular-section TPU cantilever 18-30 mm long with a 2-7 mm by 4-14
  mm cross-section, printed on an Ender 3 V2 in commercial 95A TPU, with rasters laid
  at 0 or 45 degrees, print density 20-100%, layer height 0.12-0.20 mm and 0.8 mm
  shells. It is the stubby parent of a bristle: the same single-clamped bending element
  at far lower slenderness.'
function: 'In the source it is a robot joint whose spring and damping coefficients
  set how much energy is stored and returned under a combined flexural-torsional cycle
  swept from 0.2 to 1.85 Hz. For a brush brick it is the calibration table: which
  print knob moves bristle stiffness and which moves hysteresis.'
mechanism: Across 44 analysed parameter combinations the raster angle dominated the
  spring (stiffness) coefficient, while print density, layer thickness and section
  width dominated damping, so a bristle's bending direction relative to the deposited
  rasters is the first-order stiffness control and infill is the first-order loss
  control. Rasters along the stroke keep the load in the strong filament direction
  and the bristle springs back; rasters across it load the interlayer bond, which
  is where a companion FDM study finds TPU failing early in transverse layups while
  its hyperelastic response fits an Ogden model. Density and layer height then trim
  the absolute level, so one filament and one nozzle give a usable bristle-stiffness
  ladder instead of one fixed stiffness.
bio_scale_mm:
- 18.0
- 30.0
print_scale_mm:
- 5.0
- 50.0
fdm_evidence:
- Rectangular cantilever flexure specimens, TPU 95A (Creality) on a Creality Ender
  3 V2, 160 printed and 44 usable parameter combinations under combined torsional
  and flexural load, Rodriguez-Flores 2025
- Uniaxial tensile specimens in four raster layups [0], [90], (+/-45) and quasi-isotropic,
  PLA, TPU and nylon, TPU fitted with an Ogden hyperelastic law and failing early
  in transverse layups, Benabou 2026
- 50 x 50 x 50 mm damping blocks, TPU versus rubber and PLA carbon-fibre, FDM, TPU
  giving the lowest displacement and acceleration and Ra 1.63 um, Yokeswaran 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: raster angle to the stroke direction
  min: 0.0
  max: 90.0
  unit: deg
  note: source levels 0 and 45; the companion layup study adds 90 and quasi-isotropic;
    strongest single factor on spring coefficient
- name: print density (infill)
  min: 20.0
  max: 100.0
  unit: '%'
  note: source levels 20/60/100 with cubic infill; strongest factor group on damping
    together with layer thickness and width
- name: layer thickness
  min: 0.12
  max: 0.2
  unit: mm
  note: source levels; also a damping-dominant factor
- name: cantilever length
  min: 18.0
  max: 30.0
  unit: mm
  note: source specimen lengths; a bristle needs the low end or below
- name: section width
  min: 2.0
  max: 7.0
  unit: mm
  note: source levels 2/4.5/7 mm; at 2 mm the 1 mm wall made density 100% equivalent,
    so thin sections are effectively solid
- name: section height
  min: 4.0
  max: 14.0
  unit: mm
  note: source levels 4/9/14 mm; the bending-direction dimension
- name: shell thickness
  min: 0.8
  max: 1.0
  unit: mm
  note: 0.8 mm in the process table, 1 mm wall in the data-cleaning note
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: fixed in the source, and it is what sets the minimum bristle wall
references:
- doi: 10.1371/journal.pone.0336401
  arxiv: null
  title: Flexible joints performance assessment of additive manufacturing FDM 3D printed
    TPU
  year: 2025
  resolved: true
- doi: 10.1177/02670836261477552
  arxiv: null
  title: 'Mechanical behavior and constitutive modeling of 3D-printed PLA, TPU, and
    nylon: Influence of raster layup configurations'
  year: 2026
  resolved: true
- doi: 10.1177/08927057261447766
  arxiv: null
  title: Experimental evaluation of vibration damping performance of 3D-Printed TPU,
    rubber, and PLA carbon fiber layers for additive manufacturing applications
  year: 2026
  resolved: true
- doi: 10.1002/pen.70480
  arxiv: null
  title: Effects of UV-Thermal Exposure Sequence on the Compressive Performance of
    FDM-Printed Polymers
  year: 2026
  resolved: true
tags:
- brush
- wipe
- conform
- clean
confidence: 0.65
status: merged
restricted: false
notes: 'This is the seed''s real answer to the query ''FDM printed TPU bristle brush
  stiffness'', but the returned literature is process mechanics, not bristles: no
  source in this hit list printed or studied a brush. OVERLAP: pad_bristle family
  - blk_thin_wall_pla_bristle_beats_soft_resin (which argues thin-wall PLA over soft
  resin for bristles), blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft,
  blk_continuous_disc_bristle_friction_field. What is new here is the ranked knob
  set for one TPU filament (raster angle for stiffness, density and layer height for
  damping) plus the failure warning that transverse rasters fail early, which is exactly
  the load case of a bristle brushed across its print direction. HONEST GAPS: the
  specimens are 4-14 mm thick, far stockier than a 1-3 mm bristle, so the ranking
  transfers qualitatively and a bristle coupon is still needed; I read only the first
  20,000 characters (through Section 4), so none of the numeric spring or damping
  coefficients (Table 3) were reachable - the full dataset is public at https://simtk.org/projects/flex-tpu
  and the curator should pull the fitted K values from there rather than from this
  card. bio_scale_mm [18, 30] is the printed specimen length, not an organism size,
  flagged as a placeholder. print_scale_mm [5, 50] is my proposal: 5-30 mm bristles
  on a 30-50 mm interchangeable tip, inside the 5-150 mm FDM envelope. Durability
  caveat from the fourth reference (FDM TPU): compressive performance degraded under
  both UV and heat sequences, worst when UV preceded heat, which matters for a gripper
  left in sunlight before a hot-water wipe. The third reference is cited for material
  damping (TPU better than PLA-CF and rubber), which is the bristle-chatter argument.'
provenance:
  query: FDM printed TPU bristle brush stiffness
  seed: p007
  source: s2
  worker: p007
  batch: 3
---

# Raster-steered printed TPU bristle

Organism: None reported (Box-Behnken characterisation of FDM-printed TPU flexible joints; no organism in any hit of this seed).

Structure. A rectangular-section TPU cantilever 18-30 mm long with a 2-7 mm by 4-14 mm cross-section, printed on an Ender 3 V2 in commercial 95A TPU, with rasters laid at 0 or 45 degrees, print density 20-100%, layer height 0.12-0.20 mm and 0.8 mm shells. It is the stubby parent of a bristle: the same single-clamped bending element at far lower slenderness.

Function. In the source it is a robot joint whose spring and damping coefficients set how much energy is stored and returned under a combined flexural-torsional cycle swept from 0.2 to 1.85 Hz. For a brush brick it is the calibration table: which print knob moves bristle stiffness and which moves hysteresis.

Mechanism. Across 44 analysed parameter combinations the raster angle dominated the spring (stiffness) coefficient, while print density, layer thickness and section width dominated damping, so a bristle's bending direction relative to the deposited rasters is the first-order stiffness control and infill is the first-order loss control. Rasters along the stroke keep the load in the strong filament direction and the bristle springs back; rasters across it load the interlayer bond, which is where a companion FDM study finds TPU failing early in transverse layups while its hyperelastic response fits an Ogden model. Density and layer height then trim the absolute level, so one filament and one nozzle give a usable bristle-stiffness ladder instead of one fixed stiffness.

Scale: organism 18 to 30 mm; proposed brick 5 to 50 mm.

FDM evidence:
- Rectangular cantilever flexure specimens, TPU 95A (Creality) on a Creality Ender 3 V2, 160 printed and 44 usable parameter combinations under combined torsional and flexural load, Rodriguez-Flores 2025
- Uniaxial tensile specimens in four raster layups [0], [90], (+/-45) and quasi-isotropic, PLA, TPU and nylon, TPU fitted with an Ogden hyperelastic law and failing early in transverse layups, Benabou 2026
- 50 x 50 x 50 mm damping blocks, TPU versus rubber and PLA carbon-fibre, FDM, TPU giving the lowest displacement and acceleration and Ra 1.63 um, Yokeswaran 2026

References:
- Flexible joints performance assessment of additive manufacturing FDM 3D printed TPU (2025), doi:10.1371/journal.pone.0336401
- Mechanical behavior and constitutive modeling of 3D-printed PLA, TPU, and nylon: Influence of raster layup configurations (2026), doi:10.1177/02670836261477552
- Experimental evaluation of vibration damping performance of 3D-Printed TPU, rubber, and PLA carbon fiber layers for additive manufacturing applications (2026), doi:10.1177/08927057261447766
- Effects of UV-Thermal Exposure Sequence on the Compressive Performance of FDM-Printed Polymers (2026), doi:10.1002/pen.70480

Notes. This is the seed's real answer to the query 'FDM printed TPU bristle brush stiffness', but the returned literature is process mechanics, not bristles: no source in this hit list printed or studied a brush. OVERLAP: pad_bristle family - blk_thin_wall_pla_bristle_beats_soft_resin (which argues thin-wall PLA over soft resin for bristles), blk_tapered_rooted_hair_bristle_array, blk_long_span_bridged_brush_tuft, blk_continuous_disc_bristle_friction_field. What is new here is the ranked knob set for one TPU filament (raster angle for stiffness, density and layer height for damping) plus the failure warning that transverse rasters fail early, which is exactly the load case of a bristle brushed across its print direction. HONEST GAPS: the specimens are 4-14 mm thick, far stockier than a 1-3 mm bristle, so the ranking transfers qualitatively and a bristle coupon is still needed; I read only the first 20,000 characters (through Section 4), so none of the numeric spring or damping coefficients (Table 3) were reachable - the full dataset is public at https://simtk.org/projects/flex-tpu and the curator should pull the fitted K values from there rather than from this card. bio_scale_mm [18, 30] is the printed specimen length, not an organism size, flagged as a placeholder. print_scale_mm [5, 50] is my proposal: 5-30 mm bristles on a 30-50 mm interchangeable tip, inside the 5-150 mm FDM envelope. Durability caveat from the fourth reference (FDM TPU): compressive performance degraded under both UV and heat sequences, worst when UV preceded heat, which matters for a gripper left in sunlight before a hot-water wipe. The third reference is cited for material damping (TPU better than PLA-CF and rubber), which is the bristle-chatter argument.
