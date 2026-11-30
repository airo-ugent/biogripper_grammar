---
id: blk_buckling_free_low_density_gyroid_tpu
name: Buckling-free low-density gyroid TPU core
organism: None (printed-TPU infill study; Nace et al. 2021 reports no organism, only
  3D printed TPU coupons benchmarked against viscoelastic polyurethane foam)
structure: A TPU element printed as thin outer skins over a mostly-void interior whose
  slicer infill is a three-dimensional gyroid at a low percentage, so the normal load
  path is a continuous doubly curved wall instead of stacked straight raster beads.
  As a brick it is the compliant core of a fingertip pad, a midsole-like cushion,
  or the shear block behind a compliant wrist mount.
function: There is no animal function; the source's target is a pressure-relieving
  support surface that behaves like viscoelastic foam without foam's thermal insulation
  and loss of postural support, produced as an end-use printed part. Read for the
  gripper, it is a washable printed cushion that conforms to a curved or concave target
  under the host jaw's normal load and recovers rather than taking a set.
mechanism: Compressive strength of the printed TPU rises with increasing infill percentage.
  The two-dimensional infill patterns respond by elasto-plastic buckling of the cell
  walls at a load that depends on infill percentage, a knee the authors judge undesirable
  for comfort use, which is why they recommend a low-density three-dimensional infill
  such as 5% gyroid. So infill percentage is the stiffness dial and pattern dimensionality
  decides whether that stiffness is carried elastically or lost to wall buckling.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- TPU compression samples printed in four infill patterns at varying infill percentage
  and compared with a viscoelastic polyurethane foam; the abstract says additive manufacturing
  / 3D printing of TPU and uses slicer infill terminology but does not name fused
  filament, so it is not placed in fdm_evidence - Nace et al. 2021
actuation:
- passive
- host_jaw
parameters:
- name: infill percentage
  min: 5.0
  max: 100.0
  unit: '%'
  note: 5% gyroid is the source's explicit recommendation for a comfort surface; the
    abstract states strength and stiffness increase with infill percentage but does
    not list the other percentages tested
- name: infill pattern dimensionality
  min: null
  max: null
  unit: class
  note: 2D pattern (four were tested) vs 3D gyroid; only the 3D family avoids the
    cell-wall buckling knee. A template switch, not a numeric span
- name: gyroid cell size
  min: null
  max: null
  unit: mm
  note: not reported; propose at least three cells across the loaded face so the compression
    response is uniform
- name: cushion thickness (skin to skin)
  min: 5.0
  max: 15.0
  unit: mm
  note: my proposal, not from the source, chosen to fit a 5-150 mm brick and still
    give several printed cells through the thickness
- name: face skin / perimeter wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; the skins carry contact and abrasion while the infill carries
    normal load, so this is the second dial a template needs
- name: TPU Shore hardness
  min: null
  max: null
  unit: Shore A
  note: not reported in the abstract; batch 2 targets TPU 95A, so confirm the buckling
    knee still disappears at that durometer
- name: plateau stress or stiffness target
  min: null
  max: null
  unit: MPa
  note: no force, modulus or plateau values in the abstract; the full text (or a coupon
    of our own) must supply them before the template is bounded
references:
- doi: 10.1108/rpj-07-2020-0155
  arxiv: null
  title: A comparative analysis of the compression characteristics of a thermoplastic
    polyurethane 3D printed in four infill patterns for comfort applications
  year: 2021
  resolved: true
tags:
- conform
- grasp
- wipe
- stiffen
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: this is the missing process/material evidence under pad_plain''s
  lattice cores and under blk_heel_pad_compartmented_lattice, blk_cat_paw_pad_two_layer_lattice_cushion
  and blk_interlacing_lattice_with_viscoelastic; those tune lattice topology or fluid
  filling, this one tunes a slicer parameter on a monolithic TPU print, so it is an
  addition, not a duplicate. It is also TPU evidence of the kind batch-2 gap 5 asks
  for (batch 1 mostly proved PLA or unstated processes). SCALES: the abstract reports
  no coupon dimensions, so bio_scale_mm has no source basis - it mirrors the print
  scale I propose and both numbers are mine; 20-60 mm across by 5-15 mm thick is a
  fingertip cushion that can still bridge a 63 mm pipe and a bowl wall. DOUBT: only
  the abstract was available (no text_file for this seed), so there are no modulus,
  force, density or pattern-name values, and the claim that a 3D infill avoids the
  knee is the authors'' recommendation inferred from the pattern comparison, not a
  stated measured result. Worth a bench coupon either way, and the inversion is also
  mine, not the source''s: the buckling knee of a 2D pattern is a candidate designed
  load threshold for a soft-then-stiff pad (cf. blk_buckling_planta_adaptive_finger,
  blk_gear_shifted_stepped_stiffness). No embedded instruction was present in the
  fetched hits file.'
provenance:
  query: thermoplastic polyurethane infill compression stiffness lattice
  seed: t026
  source: crossref
  worker: t026
  batch: 2
---

# Buckling-free low-density gyroid TPU core

Organism: None (printed-TPU infill study; Nace et al. 2021 reports no organism, only 3D printed TPU coupons benchmarked against viscoelastic polyurethane foam).

Structure. A TPU element printed as thin outer skins over a mostly-void interior whose slicer infill is a three-dimensional gyroid at a low percentage, so the normal load path is a continuous doubly curved wall instead of stacked straight raster beads. As a brick it is the compliant core of a fingertip pad, a midsole-like cushion, or the shear block behind a compliant wrist mount.

Function. There is no animal function; the source's target is a pressure-relieving support surface that behaves like viscoelastic foam without foam's thermal insulation and loss of postural support, produced as an end-use printed part. Read for the gripper, it is a washable printed cushion that conforms to a curved or concave target under the host jaw's normal load and recovers rather than taking a set.

Mechanism. Compressive strength of the printed TPU rises with increasing infill percentage. The two-dimensional infill patterns respond by elasto-plastic buckling of the cell walls at a load that depends on infill percentage, a knee the authors judge undesirable for comfort use, which is why they recommend a low-density three-dimensional infill such as 5% gyroid. So infill percentage is the stiffness dial and pattern dimensionality decides whether that stiffness is carried elastically or lost to wall buckling.

Scale: organism 10 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- TPU compression samples printed in four infill patterns at varying infill percentage and compared with a viscoelastic polyurethane foam; the abstract says additive manufacturing / 3D printing of TPU and uses slicer infill terminology but does not name fused filament, so it is not placed in fdm_evidence - Nace et al. 2021

References:
- A comparative analysis of the compression characteristics of a thermoplastic polyurethane 3D printed in four infill patterns for comfort applications (2021), doi:10.1108/rpj-07-2020-0155

Notes. OVERLAP: this is the missing process/material evidence under pad_plain's lattice cores and under blk_heel_pad_compartmented_lattice, blk_cat_paw_pad_two_layer_lattice_cushion and blk_interlacing_lattice_with_viscoelastic; those tune lattice topology or fluid filling, this one tunes a slicer parameter on a monolithic TPU print, so it is an addition, not a duplicate. It is also TPU evidence of the kind batch-2 gap 5 asks for (batch 1 mostly proved PLA or unstated processes). SCALES: the abstract reports no coupon dimensions, so bio_scale_mm has no source basis - it mirrors the print scale I propose and both numbers are mine; 20-60 mm across by 5-15 mm thick is a fingertip cushion that can still bridge a 63 mm pipe and a bowl wall. DOUBT: only the abstract was available (no text_file for this seed), so there are no modulus, force, density or pattern-name values, and the claim that a 3D infill avoids the knee is the authors' recommendation inferred from the pattern comparison, not a stated measured result. Worth a bench coupon either way, and the inversion is also mine, not the source's: the buckling knee of a 2D pattern is a candidate designed load threshold for a soft-then-stiff pad (cf. blk_buckling_planta_adaptive_finger, blk_gear_shifted_stepped_stiffness). No embedded instruction was present in the fetched hits file.
