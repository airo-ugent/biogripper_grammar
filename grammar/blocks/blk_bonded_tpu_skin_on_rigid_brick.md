---
id: blk_bonded_tpu_skin_on_rigid_brick
name: Bonded TPU skin on rigid brick
organism: none (joint between a printed soft friction skin and a rigid printed structural
  backing of a fingertip)
structure: 'Two ways to keep a soft high-friction layer on a hard brick: bond an FDM-printed
  TPU skin to a rigid printed body with a thin adhesive line, or print the two materials
  in one part with a dual extruder, a PLA shell about 0.8 to 1 mm thick around a TPU
  honeycomb, grid or parallel infill core.'
function: Decides whether a worn friction facing can be peeled off and replaced without
  throwing away the finger, and whether that joint survives shear and peel at the
  fingertip. The tested bond reached the strength of the printed adherend itself in
  shear, so the skin, not the glue, becomes the consumable.
mechanism: 'Bond strength is set by the adhesive and primer pair and by the failure
  mode: cohesive tearing inside the adhesive versus release at the adherend face.
  Cyanoacrylate with primer on untreated FDM TPU and powder-bed PA12 gave the highest
  and tightest spread of results and occasionally failed on the adherend side, meaning
  the joint was approaching the substrate limit. The co-printed route skips adhesive
  entirely, but then the interface is a weld between two melts whose stiffness mismatch
  (a PLA glass transition near 60 C against TPU near -50 C) carries the load.'
bio_scale_mm:
- 0.8
- 80.0
print_scale_mm:
- 10.0
- 35.0
fdm_evidence:
- FDM-printed TPU adherend strips bonded to rigid printed bodies and tested to ASTM
  D903 (180 deg peel), D2095 (butt tensile) and D3163/D3164 (lap shear) with five
  structural adhesives, Weerasinghe 2025
- PLA shell with Extrudr TPU Medium core printed in one go on a Prusa MK3 multi-extruder,
  8 series at 10/25/50% honeycomb, 10/25/50% grid and 100% parallel/perpendicular
  infill, 80 x 4 x 10 mm ISO 178 bars, 0.8 mm outer layer, plus bushings with 1 mm
  or 2 mm V-shaped TPU infill, Żur 2022
other_print_evidence:
- PA12 (nylon) rigid parts made by powder bed fusion, used as the counter-adherend,
  Weerasinghe 2025
actuation:
- passive
- host_jaw
parameters:
- name: peel_strength_180deg
  min: 2.6
  max: 2.6
  unit: N/mm
  note: Loctite 401 with 770 primer, best of five adhesives on FDM TPU to PBF PA12
    without plasma or flame pretreatment, COV <= 15% (Weerasinghe 2025)
- name: lap_shear_strength
  min: 3.0
  max: 3.0
  unit: MPa
  note: same adhesive pair; occasional adherend-side failure so the joint approached
    the substrate limit (Weerasinghe 2025)
- name: butt_joint_tensile
  min: 2.7
  max: 2.7
  unit: MPa
  note: same adhesive pair, 5 samples per test (Weerasinghe 2025)
- name: bond_line_thickness
  min: null
  max: null
  unit: mm
  note: authors recommend the route only where thin bond lines are acceptable; absolute
    value not in the abstract read (Weerasinghe 2025)
- name: hard_shell_thickness
  min: 0.8
  max: 2.0
  unit: mm
  note: 0.8 mm outer PLA layer assumed for the bending bars; 1 mm and 2 mm V-shaped
    infill variants for the co-printed bushings (Żur 2022)
- name: core_infill_density
  min: 10
  max: 100
  unit: '%'
  note: honeycomb, grid, parallel and perpendicular patterns in the TPU core; stiffness
    was the target, not friction (Żur 2022)
- name: glass_transition
  min: -50
  max: 60
  unit: C
  note: TPU core -50 C against PLA shell 60 C by DSC, so hot-surface wiping near 60
    C softens the shell and a bond or weld there creeps (Żur 2022)
references:
- doi: 10.1038/s41598-025-32559-w
  arxiv: null
  title: Benchmarking adhesive performance in bonding FDM TPU to PBF PA12 3D-printed
    parts
  year: 2025
  resolved: true
- doi: 10.3390/ma15072364
  arxiv: null
  title: Preliminary Study on Mechanical Aspects of 3D-Printed PLA-TPU Composites
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
confidence: 0.75
status: merged
restricted: false
notes: 'OVERLAP: this is the joining side of pad_core blk_printed_tpu_pad_over_pla_jaw,
  of pad_plain (skin: none|tape, blk_printed_foam_tpu_pad_with_taped_friction, blk_tpu_fingertip_cap_over_rigid_link)
  and of flexure blk_tpu_pin_push_fit_finger_mount; no new biological mechanism, and
  no new brick geometry. Its use is the numbers a pad template needs before choosing
  glue, tape, push-fit or dual-extrusion: measured 180 deg peel 2.6 N/mm, lap shear
  3.0 MPa, butt tensile 2.7 MPa for Loctite 401 + 770 primer on untreated FDM TPU,
  with Loctite HY4070 and Permatex Plastic Welder acceptable, and 3M DP8010 and Mannol
  9904 underperforming especially in peel. Failure surfaces were mostly cohesive in
  the adhesive. SCALES: bio_scale_mm is the reported size of the functional unit in
  the sources (0.8 mm shell layer up to the 80 mm ISO 178 bar), not an organism; print_scale_mm
  10-35 mm is a fingertip pad footprint. Doubt: Weerasinghe bonds TPU to PA12, a nylon
  that is unusually hard to glue, not to PLA or PETG, which are the library''s structural
  materials, so the N/mm figures are indicative of the method and not transferable
  without re-testing; and neither source measures peel of a pad under shear in a grip,
  only under ASTM loading.'
provenance:
  query: TPU friction coefficient 3D printed
  seed: rg031a
  source: openalex
  worker: rg031a
  batch: 4
---

# Bonded TPU skin on rigid brick

Organism: none (joint between a printed soft friction skin and a rigid printed structural backing of a fingertip).

Structure. Two ways to keep a soft high-friction layer on a hard brick: bond an FDM-printed TPU skin to a rigid printed body with a thin adhesive line, or print the two materials in one part with a dual extruder, a PLA shell about 0.8 to 1 mm thick around a TPU honeycomb, grid or parallel infill core.

Function. Decides whether a worn friction facing can be peeled off and replaced without throwing away the finger, and whether that joint survives shear and peel at the fingertip. The tested bond reached the strength of the printed adherend itself in shear, so the skin, not the glue, becomes the consumable.

Mechanism. Bond strength is set by the adhesive and primer pair and by the failure mode: cohesive tearing inside the adhesive versus release at the adherend face. Cyanoacrylate with primer on untreated FDM TPU and powder-bed PA12 gave the highest and tightest spread of results and occasionally failed on the adherend side, meaning the joint was approaching the substrate limit. The co-printed route skips adhesive entirely, but then the interface is a weld between two melts whose stiffness mismatch (a PLA glass transition near 60 C against TPU near -50 C) carries the load.

Scale: organism 0.8 to 80 mm; proposed brick 10 to 35 mm.

FDM evidence:
- FDM-printed TPU adherend strips bonded to rigid printed bodies and tested to ASTM D903 (180 deg peel), D2095 (butt tensile) and D3163/D3164 (lap shear) with five structural adhesives, Weerasinghe 2025
- PLA shell with Extrudr TPU Medium core printed in one go on a Prusa MK3 multi-extruder, 8 series at 10/25/50% honeycomb, 10/25/50% grid and 100% parallel/perpendicular infill, 80 x 4 x 10 mm ISO 178 bars, 0.8 mm outer layer, plus bushings with 1 mm or 2 mm V-shaped TPU infill, Żur 2022

Other print evidence (not FDM):
- PA12 (nylon) rigid parts made by powder bed fusion, used as the counter-adherend, Weerasinghe 2025

References:
- Benchmarking adhesive performance in bonding FDM TPU to PBF PA12 3D-printed parts (2025), doi:10.1038/s41598-025-32559-w
- Preliminary Study on Mechanical Aspects of 3D-Printed PLA-TPU Composites (2022), doi:10.3390/ma15072364

Notes. OVERLAP: this is the joining side of pad_core blk_printed_tpu_pad_over_pla_jaw, of pad_plain (skin: none|tape, blk_printed_foam_tpu_pad_with_taped_friction, blk_tpu_fingertip_cap_over_rigid_link) and of flexure blk_tpu_pin_push_fit_finger_mount; no new biological mechanism, and no new brick geometry. Its use is the numbers a pad template needs before choosing glue, tape, push-fit or dual-extrusion: measured 180 deg peel 2.6 N/mm, lap shear 3.0 MPa, butt tensile 2.7 MPa for Loctite 401 + 770 primer on untreated FDM TPU, with Loctite HY4070 and Permatex Plastic Welder acceptable, and 3M DP8010 and Mannol 9904 underperforming especially in peel. Failure surfaces were mostly cohesive in the adhesive. SCALES: bio_scale_mm is the reported size of the functional unit in the sources (0.8 mm shell layer up to the 80 mm ISO 178 bar), not an organism; print_scale_mm 10-35 mm is a fingertip pad footprint. Doubt: Weerasinghe bonds TPU to PA12, a nylon that is unusually hard to glue, not to PLA or PETG, which are the library's structural materials, so the N/mm figures are indicative of the method and not transferable without re-testing; and neither source measures peel of a pad under shear in a grip, only under ASTM loading.
