---
id: blk_pla_tpu_printed_bimaterial_bond_line
name: PLA-TPU printed bimaterial bond line
organism: none (interface layer in a multi-material FFF print, rigid PLA body bonded
  to flexible TPU)
structure: A printed boundary where a soft TPU section of seven deposited strands,
  0.875-1.75 mm thick, sits on a rigid PLA body, with the interface flat and raster-aligned
  at 0 degrees rather than crossing at +-45 degrees. Tested as ASTM D3164 single-lap
  joints and as 12 mm cubes sectioned for void counting.
function: It is what lets a single print carry a soft functional face - a micropillar
  field, bristle row, friction skin or wedge lip - on a stiff backing, without glue,
  adhesive tape or assembly. It decides whether a soft tip survives being sheared
  off a jaw that is closing on a load.
mechanism: 'Bonding happens only in the instant both polymers are molten on the same
  bead, so it is governed by reheating and interdiffusion at the boundary plus the
  flattened filament cross-section that sets true contact area: lower layer height
  and wider line flatten the bead, close inter-filament voids and raise adhesion,
  while a nozzle-temperature ramp through the PLA/TPU transition keeps both melts
  wetting without degrading either. Because TPU is far softer than PLA, a thick TPU
  section yields and rotates in the load frame before the bond itself is fully stressed.'
bio_scale_mm:
- 0.875
- 12.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence:
- PLA/TPU multi-material lap-shear coupons and 12 mm cubes, PLA and TPU filament (Ultimaker,
  2.85 mm) on a dual-extruder Ultimaker 3 FFF printer with 0.4 mm nozzles, Tarrés,
  García-Romeu & Ferrer 2025
other_print_evidence: []
actuation:
- passive
parameters:
- name: layer_height_mm
  min: 0.125
  max: 0.32
  unit: mm
  note: stage 1 tested 0.16/0.32; stage 2 tested 0.125/0.25; best adhesion and lowest
    variability at the low end
- name: line_width_mm
  min: 0.2
  max: 0.4
  unit: mm
  note: larger line width improved adhesion by flattening the filament contact
- name: nozzle_diameter_mm
  min: 0.4
  max: 0.4
  unit: mm
  note: both extruders
- name: filament_diameter_mm
  min: 2.85
  max: 2.85
  unit: mm
  note: both PLA and TPU
- name: pla_nozzle_temp_c
  min: 200
  max: 220
  unit: C
  note: constant strategy 200 C; gradient strategy 200-220 C; manufacturer range 180-220
    C
- name: tpu_nozzle_temp_c
  min: 230
  max: 240
  unit: C
  note: constant strategy 230 C; gradient strategy 230-240 C; manufacturer range 225-235
    C
- name: soft_layer_count
  min: 7
  max: 7
  unit: layers
  note: fixed at 7 TPU layers so the gradient is comparable; gives 1.75 mm at LH 0.25
    and 0.875 mm at LH 0.125
- name: raster_angle_deg
  min: 0
  max: 0
  unit: deg
  note: 0 deg across the interface; the authors cite prior PLA-TPU work that 0/90
    deg alignment beats +-45 deg for bonding
references:
- doi: 10.1007/s00170-025-17099-x
  arxiv: null
  title: On the interlaminar bonding adhesion of the PLA-TPU printed multimaterial
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- lock
confidence: 0.8
status: merged
restricted: false
notes: 'Not a biological mechanism - an enabling process card, and the only one in
  this batch that constrains every hybrid pad brick in the library. Print-scale choice:
  15-60 mm is the overlap a bond line needs to carry fingertip loads - the source''s
  own test coupon body is 12 mm and its lap joints are longer than that, so anything
  below ~15 mm of bonded area is outside the tested geometry. OVERLAP: it is the shared
  assumption behind pad_core''s ''Printed TPU pad over PLA jaw'', pad_bristle and
  pad_microspine (a TPU feature field that must not peel off its backing), tip_nail_scoop''s
  hard-backed soft tips (''soft TPU fingertip with embedded nail'', ''duck lingual
  nail hard-backed soft tip''), and the existing source ''XM430 jaw servo with TPU
  95A fingertips on a PLA body'' under dxl_joint. It adds no new mechanism to those
  bricks, only the parameter window and the failure modes. MEASURED/REPORTED: no adhesion
  strength in MPa is available to me - the open-access extract stops inside the Methods,
  so all quantitative stage-2 results were unread; the paper''s conclusions are quoted
  as directions only (lower LH and larger LW improve adhesion; a temperature gradient
  at the interface improves bonding consistency, especially at higher LH; optimal
  adhesion and lowest variability at lower LH). Failure-mode caveats worth keeping:
  TPU deformed before the PLA-TPU bond was properly stressed (their words, low stiffness
  plus high thickness), and the coupon geometry induced rotational moments that confound
  the shear reading - so a naive lap-shear of a soft pad overestimates nothing useful.
  Second-hand numbers cited in their introduction, attributed to other papers I did
  not read and therefore NOT given as references: single-layer temperature transition
  raised PCL/PLA interfacial strength 28% (Lin et al.); in-situ circular heating raised
  PLA bonding strength to 63.3 MPa and cut anisotropy from 0.51 to 0.22 (Yu et al.);
  annealing PLA at 100 C for 60 min gave 20% better interfacial bonding (Kahya et
  al.). TPU here is not hardness-rated in the text, so it is recorded as TPU, not
  TPU 95A. No embedded instruction found in the fetched full text.'
provenance:
  query: TPU printed micropillars
  seed: g011
  source: s2
  worker: g011
  batch: 4
---

# PLA-TPU printed bimaterial bond line

Organism: none (interface layer in a multi-material FFF print, rigid PLA body bonded to flexible TPU).

Structure. A printed boundary where a soft TPU section of seven deposited strands, 0.875-1.75 mm thick, sits on a rigid PLA body, with the interface flat and raster-aligned at 0 degrees rather than crossing at +-45 degrees. Tested as ASTM D3164 single-lap joints and as 12 mm cubes sectioned for void counting.

Function. It is what lets a single print carry a soft functional face - a micropillar field, bristle row, friction skin or wedge lip - on a stiff backing, without glue, adhesive tape or assembly. It decides whether a soft tip survives being sheared off a jaw that is closing on a load.

Mechanism. Bonding happens only in the instant both polymers are molten on the same bead, so it is governed by reheating and interdiffusion at the boundary plus the flattened filament cross-section that sets true contact area: lower layer height and wider line flatten the bead, close inter-filament voids and raise adhesion, while a nozzle-temperature ramp through the PLA/TPU transition keeps both melts wetting without degrading either. Because TPU is far softer than PLA, a thick TPU section yields and rotates in the load frame before the bond itself is fully stressed.

Scale: organism 0.875 to 12 mm; proposed brick 15 to 60 mm.

FDM evidence:
- PLA/TPU multi-material lap-shear coupons and 12 mm cubes, PLA and TPU filament (Ultimaker, 2.85 mm) on a dual-extruder Ultimaker 3 FFF printer with 0.4 mm nozzles, Tarrés, García-Romeu & Ferrer 2025

References:
- On the interlaminar bonding adhesion of the PLA-TPU printed multimaterial (2025), doi:10.1007/s00170-025-17099-x

Notes. Not a biological mechanism - an enabling process card, and the only one in this batch that constrains every hybrid pad brick in the library. Print-scale choice: 15-60 mm is the overlap a bond line needs to carry fingertip loads - the source's own test coupon body is 12 mm and its lap joints are longer than that, so anything below ~15 mm of bonded area is outside the tested geometry. OVERLAP: it is the shared assumption behind pad_core's 'Printed TPU pad over PLA jaw', pad_bristle and pad_microspine (a TPU feature field that must not peel off its backing), tip_nail_scoop's hard-backed soft tips ('soft TPU fingertip with embedded nail', 'duck lingual nail hard-backed soft tip'), and the existing source 'XM430 jaw servo with TPU 95A fingertips on a PLA body' under dxl_joint. It adds no new mechanism to those bricks, only the parameter window and the failure modes. MEASURED/REPORTED: no adhesion strength in MPa is available to me - the open-access extract stops inside the Methods, so all quantitative stage-2 results were unread; the paper's conclusions are quoted as directions only (lower LH and larger LW improve adhesion; a temperature gradient at the interface improves bonding consistency, especially at higher LH; optimal adhesion and lowest variability at lower LH). Failure-mode caveats worth keeping: TPU deformed before the PLA-TPU bond was properly stressed (their words, low stiffness plus high thickness), and the coupon geometry induced rotational moments that confound the shear reading - so a naive lap-shear of a soft pad overestimates nothing useful. Second-hand numbers cited in their introduction, attributed to other papers I did not read and therefore NOT given as references: single-layer temperature transition raised PCL/PLA interfacial strength 28% (Lin et al.); in-situ circular heating raised PLA bonding strength to 63.3 MPa and cut anisotropy from 0.51 to 0.22 (Yu et al.); annealing PLA at 100 C for 60 min gave 20% better interfacial bonding (Kahya et al.). TPU here is not hardness-rated in the text, so it is recorded as TPU, not TPU 95A. No embedded instruction found in the fetched full text.
