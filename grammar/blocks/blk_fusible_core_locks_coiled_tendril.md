---
id: blk_fusible_core_locks_coiled_tendril
name: Fusible core locks coiled tendril
organism: Lagenaria siceraria (bottle gourd) tendril
structure: A slender axial climbing organ whose wall carries asymmetrically contracting
  fibre columns, so that after it wraps a support the tissue lignifies and the resulting
  helix behaves as a stiff spring. The robotic mimic is a 5 mm-wide, 120 mm-long bilayer
  of one pre-stretched and one relaxed elastomer sheet with a 2 x 2 mm square thermoplastic
  core running down its middle.
function: 'Lets the plant anchor to a support with very little material: it wraps
  in a soft coilable state and then woody-fies, so the attachment keeps carrying load
  after growth stops, while the coil buffers wind and dissipates energy.'
mechanism: Bonding a stretched layer to a relaxed one stores elastic energy and puts
  the helical configuration at the strip's energy minimum, so the strip coils the
  moment it is free. A core that is stiff in bending overpowers that coiling moment
  and holds the strip straight; resistive heating past the core's melt (~60 C for
  polycaprolactone) collapses its flexural modulus, the bilayer snaps into its helix,
  and on cooling the core re-solidifies and locks the coiled shape - an electrically
  triggered analogue of lignification that acts far faster than the plant.
bio_scale_mm:
- 5.0
- 120.0
print_scale_mm:
- 5.0
- 120.0
fdm_evidence:
- rectangular core 2 x 2 x 120 mm at 30% infill, PCL filament printed on a Prusa MK3
  fused-filament printer, Meder 2022
other_print_evidence:
- 3D-printed rectangular prism mould 4 x 4 x 120 mm around which the silicone relaxed
  layer was cast, Meder 2022
- silicone elastomer bilayer (Ecoflex 0030, ~0.5 mm cast layers) bonded over the printed
  core, not printed, Meder 2022
actuation:
- other
- passive
parameters:
- name: pre-stretch of the extended layer
  min: 100
  max: 200
  unit: '%'
  note: 200% is the case plotted against length and merge angle; higher pre-stretch
    raises the coiling force but did not change the turn count at 5 x 120 mm
- name: merge angle between stretched and relaxed layer
  min: 0
  max: 90
  unit: deg
  note: 0 deg (uniaxial) gives a helical coil; coiling is completely lost at 90 deg,
    which instead gives a bistable matrix
- name: strip width
  min: 5
  max: 5
  unit: mm
  note: width is short relative to length, so during roll-up the layers slide off
    and the strip forms a helix rather than a flat spiral
- name: strip length
  min: 5
  max: 120
  unit: mm
  note: number of helical turns increases with total length in the equilibrium coil
- name: core cross-section
  min: 2
  max: 4
  unit: mm
  note: square rod; must be stiff enough in bending to keep the strip straight while
    cold
- name: core infill density
  min: 30
  max: 100
  unit: '%'
  note: 30% printed infill used, which keeps the cold stiffness adequate while cutting
    material and heat capacity
- name: heater winding angle
  min: 0
  max: 76
  unit: deg
  note: 76 deg was the highest tested winding density and gave the most homogeneous
    heating of the core at 30 V for 15 s
- name: phase-change trigger temperature
  min: 55
  max: 65
  unit: degC
  note: PCL melt ~60 C; with a printed filament substitute keep the trigger below
    that elastomer's damage limit
references:
- doi: 10.1109/lra.2022.3153713
  arxiv: null
  title: A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its
    Material Arrangement
  year: 2022
  resolved: true
- doi: 10.3390/s18092973
  arxiv: null
  title: Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling
  year: 2018
  resolved: true
tags:
- wrap
- lock
- stiffen
- grasp
confidence: 0.7
status: rejected
restricted: false
notes: 'Overlaps blk_pre_stretched_bilayer_self_coiling (same organism family, same
  stretched/relaxed elastomer bilayer idea). Justification for a new card: this reference
  is the only one in the seed with real FDM evidence (a fused-filament PCL core, printed
  geometry and infill stated) and it contributes a parameter set the casting-based
  card does not carry - merge angle 0 vs 90 deg as an on/off switch for coiling, pre-stretch
  ratio, core cross-section and infill, and heater winding angle. Doubt: the fetched
  full text stops at ~20k characters, before the results on attachment force and the
  stiffness ratio across the phase transition, so I can quote fabrication geometry
  and Fig. 3/Fig. 4 parameter trends only, not the gripping performance. bio_scale_mm
  is the device band the paper reports for its bottle-gourd mimic (5 mm coil diameter,
  120 mm length); the paper gives no measured tendril diameter, so treat the lower
  end as the printed strip width rather than a plant measurement. For FDM without
  PCL the obvious substitution is a low-heat-setting insert (PCL or a waxy filament)
  inside a TPU strip; printing the pre-stretched bilayer monolithically is the open
  risk in the 0.7 confidence.'
provenance:
  query: plant tendril coiling mechanics
  seed: b014
  source: openalex
  worker: b014
  batch: 3
---

# Fusible core locks coiled tendril

Organism: Lagenaria siceraria (bottle gourd) tendril.

Structure. A slender axial climbing organ whose wall carries asymmetrically contracting fibre columns, so that after it wraps a support the tissue lignifies and the resulting helix behaves as a stiff spring. The robotic mimic is a 5 mm-wide, 120 mm-long bilayer of one pre-stretched and one relaxed elastomer sheet with a 2 x 2 mm square thermoplastic core running down its middle.

Function. Lets the plant anchor to a support with very little material: it wraps in a soft coilable state and then woody-fies, so the attachment keeps carrying load after growth stops, while the coil buffers wind and dissipates energy.

Mechanism. Bonding a stretched layer to a relaxed one stores elastic energy and puts the helical configuration at the strip's energy minimum, so the strip coils the moment it is free. A core that is stiff in bending overpowers that coiling moment and holds the strip straight; resistive heating past the core's melt (~60 C for polycaprolactone) collapses its flexural modulus, the bilayer snaps into its helix, and on cooling the core re-solidifies and locks the coiled shape - an electrically triggered analogue of lignification that acts far faster than the plant.

Scale: organism 5 to 120 mm; proposed brick 5 to 120 mm.

FDM evidence:
- rectangular core 2 x 2 x 120 mm at 30% infill, PCL filament printed on a Prusa MK3 fused-filament printer, Meder 2022

Other print evidence (not FDM):
- 3D-printed rectangular prism mould 4 x 4 x 120 mm around which the silicone relaxed layer was cast, Meder 2022
- silicone elastomer bilayer (Ecoflex 0030, ~0.5 mm cast layers) bonded over the printed core, not printed, Meder 2022

References:
- A Plant Tendril-Like Soft Robot That Grasps and Anchors by Exploiting its Material Arrangement (2022), doi:10.1109/lra.2022.3153713
- Helical Structures Mimicking Chiral Seedpod Opening and Tendril Coiling (2018), doi:10.3390/s18092973

Notes. Overlaps blk_pre_stretched_bilayer_self_coiling (same organism family, same stretched/relaxed elastomer bilayer idea). Justification for a new card: this reference is the only one in the seed with real FDM evidence (a fused-filament PCL core, printed geometry and infill stated) and it contributes a parameter set the casting-based card does not carry - merge angle 0 vs 90 deg as an on/off switch for coiling, pre-stretch ratio, core cross-section and infill, and heater winding angle. Doubt: the fetched full text stops at ~20k characters, before the results on attachment force and the stiffness ratio across the phase transition, so I can quote fabrication geometry and Fig. 3/Fig. 4 parameter trends only, not the gripping performance. bio_scale_mm is the device band the paper reports for its bottle-gourd mimic (5 mm coil diameter, 120 mm length); the paper gives no measured tendril diameter, so treat the lower end as the printed strip width rather than a plant measurement. For FDM without PCL the obvious substitution is a low-heat-setting insert (PCL or a waxy filament) inside a TPU strip; printing the pre-stretched bilayer monolithically is the open risk in the 0.7 confidence.
