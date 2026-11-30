---
id: blk_layer_line_keyed_bonded_pad_face
name: Layer-line keyed bonded pad face
organism: 'none (device part: the bonded interface between a rigid printed fingertip
  backing and a soft printed or cast contact skin)'
structure: 'A two-material tip interface: the contact side of a rigid FDM-printed
  backing is left as-printed, so it keeps the staircase of layer-line asperities,
  and a thin adhesive film plus a soft TPU or silicone skin is keyed into that staircase.
  No mechanical fastener, tape or plasma/flame pre-treatment is used.'
function: Lets a gripper tip carry a thin, replaceable high-friction or dry-adhesive
  face on a stiff printed core, so the wearing face can be swapped without reprinting
  the finger. It is the assembly route for any future gecko-wedge or microspine skin
  that cannot be printed monolithically with the finger.
mechanism: 'Load crosses the interface in 180-degree peel and lap shear, so strength
  comes from the bond line plus mechanical interlock of the adhesive into the as-printed
  layer ridges; grit-blasting those ridges away significantly lowers peel strength
  on ABS, PETG and HIPS blocks. A cyanoacrylate with primer on untreated FDM TPU reaches
  peel and shear values approaching the substrate, while most structural adhesives
  failed cohesively inside the bond line. Failure location matters more than peak
  load: occasional adherend-side failures mean the joint is stronger than the printed
  skin, whereas adhesive-interface failures mean the skin is the weak part.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence:
- FDM TPU coupons bonded without plasma/flame pre-treatment to rigid printed parts,
  benchmarked by ASTM D903 (180-degree peel), D2095 (butt tensile) and D3163/D3164
  (lap shear), filament TPU (shore class not named), Weerasinghe 2025
- FDM test blocks of ABS, PETG and HIPS CAD-designed and peel-tested against a silicone
  impression/adhesive layer, before and after grit blasting, n=11 per group, Xu 2018
other_print_evidence:
- PA12 rigid parts made by powder-bed fusion (PBF) used as the counter-substrate the
  FDM TPU was bonded to, Weerasinghe 2025
- Conventional light-curing resin reference blocks tested as the non-additive comparison
  group, Xu 2018
actuation:
- passive
parameters:
- name: peel_strength
  min: 2.6
  max: 2.6
  unit: N/mm
  note: ASTM D903 180-degree peel, Loctite 401 + 770 primer, FDM TPU to PBF PA12,
    no pre-treatment; best of five structural adhesives (Weerasinghe 2025)
- name: lap_shear_strength
  min: 3.0
  max: 3.0
  unit: MPa
  note: ASTM D3163/D3164, same adhesive; occasional adherend-side failure suggests
    the joint approached substrate strength (Weerasinghe 2025)
- name: butt_tensile_strength
  min: 2.7
  max: 2.7
  unit: MPa
  note: ASTM D2095, same adhesive (Weerasinghe 2025)
- name: strength_scatter
  min: 0
  max: 15
  unit: '% COV'
  note: COV <= 15% for the best adhesive across five samples per test, achieved with
    defined process controls (Weerasinghe 2025)
- name: backing_surface_height_Sa
  min: null
  max: null
  unit: um
  note: 'Xu 2018: after grit blasting both the arithmetic mean height Sa and the valley
    fluid retention index Svi declined for all four material groups (p < 0.05) and
    peel-off strength fell significantly with them; no numeric heights are given,
    so the template should span as-printed versus blasted rather than fixed Sa values'
- name: bond_line_thickness
  min: null
  max: null
  unit: mm
  note: the source only states that thin bond lines are the regime where this assembly
    route is acceptable; no numeric bond-line range given (Weerasinghe 2025)
references:
- doi: 10.1038/s41598-025-32559-w
  arxiv: null
  title: Benchmarking adhesive performance in bonding FDM TPU to PBF PA12 3D-printed
    parts
  year: 2025
  resolved: true
- doi: 10.3390/ma11101905
  arxiv: null
  title: Compatibility of a Silicone Impression/Adhesive System to FDM-Printed Tray
    Materials—A Laboratory Peel-off Study
  year: 2018
  resolved: true
tags:
- adhere
- conform
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'Measured values as reported: Loctite 401 + 770 primer gave peel 2.6 N/mm,
  lap shear 3.0 MPa, butt tensile 2.7 MPa, COV <= 15%, five samples per test, all
  on un-pretreated FDM TPU; Loctite HY4070 and Permatex Plastic Welder acceptable
  but lower; 3M DP8010 and Mannol 9904 underperformed especially in peel and tensile,
  with stress-displacement curves and failure-surface images indicating predominantly
  cohesive failures. Adhesion pressure (kPa) and friction coefficient are NOT reported
  by either source. Xu 2018 gives no numeric peel values, only statistics: Sa and
  Svi declined after grit blasting (p < 0.05) in all four groups, peel-off strength
  of each group fell significantly after blasting (p < 0.05), no material-group differences
  before or after blasting, and every failure occurred at the adhesive-impression
  interface, so ABS, HIPS and PETG bonded as adequately as the light-curing resin.
  OVERLAP: restates the skin route of pad_plain (its skin parameter is ''none|tape''
  and its sources include blk_printed_foam_tpu_pad_with_taped_friction and blk_tpu_fingertip_cap_over_rigid_link)
  and the body/face split of pad_core; this card adds a bonded alternative to tape
  plus measured peel and shear numbers, which the library has none of. DOUBTS: this
  is an assembly/interlock mechanism, not a biological one, so it is a weak yield
  for a gecko-microstructure seed; treat it as the adhesion-side FDM evidence for
  the ''adhesion and friction without vacuum'' class rather than as a new tip geometry.
  SCALE CHOICE: neither source reports specimen dimensions, so bio_scale_mm equals
  print_scale_mm at 10-40 mm, taken from the library''s own tip-pad face lengths (pad_plain
  8-30 mm, pad_tread 10-40 mm) as the backing plate a bonded skin would sit on. SEED
  COVERAGE: 8 of the 10 hits were unreadable records with empty abstracts, no year,
  no oa_url and no text_file, and they carry all the gecko content in this seed -
  the three supporting-information DOIs 10.1021/acs.langmuir.4c00064.s001, .s002,
  .s003 (Multiscale Synergistic Gecko-Inspired Adhesive for Stable Adhesion under
  Varying Preload and Surface Roughness), 10.1021/acsami.7b09526.s001 and .s002 plus
  10.1021/acs.jpclett.2c00004.s001, the PolyU thesis record 10.14711/thesis-991013222958103412
  (Chohei Pang, Gecko-inspired controllable adhesive for robotic gripper: design,
  fabrication and sensing integration) and the Physics Today item 10.1063/pt.5.028438
  (2014, Gecko-inspired adhesive allows human to scale wall). Per the rule that a
  reference needs a read paper or a seen abstract, none of these is cited on any card
  and no seta, spatula or wedge dimension was invented. Recommend re-running this
  seed against the primary DOIs without the .s00x suffix, and against a source that
  returns abstracts, to mine the gecko wedge family the library currently lacks. EMBEDDED
  INSTRUCTIONS: no full texts existed for this seed, so none were fetched and no instruction
  text was encountered; the hits file and bricks file were handled as data only.'
provenance:
  query: gecko adhesive printed mould FDM
  seed: g010
  source: crossref
  worker: g010
  batch: 4
---

# Layer-line keyed bonded pad face

Organism: none (device part: the bonded interface between a rigid printed fingertip backing and a soft printed or cast contact skin).

Structure. A two-material tip interface: the contact side of a rigid FDM-printed backing is left as-printed, so it keeps the staircase of layer-line asperities, and a thin adhesive film plus a soft TPU or silicone skin is keyed into that staircase. No mechanical fastener, tape or plasma/flame pre-treatment is used.

Function. Lets a gripper tip carry a thin, replaceable high-friction or dry-adhesive face on a stiff printed core, so the wearing face can be swapped without reprinting the finger. It is the assembly route for any future gecko-wedge or microspine skin that cannot be printed monolithically with the finger.

Mechanism. Load crosses the interface in 180-degree peel and lap shear, so strength comes from the bond line plus mechanical interlock of the adhesive into the as-printed layer ridges; grit-blasting those ridges away significantly lowers peel strength on ABS, PETG and HIPS blocks. A cyanoacrylate with primer on untreated FDM TPU reaches peel and shear values approaching the substrate, while most structural adhesives failed cohesively inside the bond line. Failure location matters more than peak load: occasional adherend-side failures mean the joint is stronger than the printed skin, whereas adhesive-interface failures mean the skin is the weak part.

Scale: organism 10 to 40 mm; proposed brick 10 to 40 mm.

FDM evidence:
- FDM TPU coupons bonded without plasma/flame pre-treatment to rigid printed parts, benchmarked by ASTM D903 (180-degree peel), D2095 (butt tensile) and D3163/D3164 (lap shear), filament TPU (shore class not named), Weerasinghe 2025
- FDM test blocks of ABS, PETG and HIPS CAD-designed and peel-tested against a silicone impression/adhesive layer, before and after grit blasting, n=11 per group, Xu 2018

Other print evidence (not FDM):
- PA12 rigid parts made by powder-bed fusion (PBF) used as the counter-substrate the FDM TPU was bonded to, Weerasinghe 2025
- Conventional light-curing resin reference blocks tested as the non-additive comparison group, Xu 2018

References:
- Benchmarking adhesive performance in bonding FDM TPU to PBF PA12 3D-printed parts (2025), doi:10.1038/s41598-025-32559-w
- Compatibility of a Silicone Impression/Adhesive System to FDM-Printed Tray Materials—A Laboratory Peel-off Study (2018), doi:10.3390/ma11101905

Notes. Measured values as reported: Loctite 401 + 770 primer gave peel 2.6 N/mm, lap shear 3.0 MPa, butt tensile 2.7 MPa, COV <= 15%, five samples per test, all on un-pretreated FDM TPU; Loctite HY4070 and Permatex Plastic Welder acceptable but lower; 3M DP8010 and Mannol 9904 underperformed especially in peel and tensile, with stress-displacement curves and failure-surface images indicating predominantly cohesive failures. Adhesion pressure (kPa) and friction coefficient are NOT reported by either source. Xu 2018 gives no numeric peel values, only statistics: Sa and Svi declined after grit blasting (p < 0.05) in all four groups, peel-off strength of each group fell significantly after blasting (p < 0.05), no material-group differences before or after blasting, and every failure occurred at the adhesive-impression interface, so ABS, HIPS and PETG bonded as adequately as the light-curing resin. OVERLAP: restates the skin route of pad_plain (its skin parameter is 'none|tape' and its sources include blk_printed_foam_tpu_pad_with_taped_friction and blk_tpu_fingertip_cap_over_rigid_link) and the body/face split of pad_core; this card adds a bonded alternative to tape plus measured peel and shear numbers, which the library has none of. DOUBTS: this is an assembly/interlock mechanism, not a biological one, so it is a weak yield for a gecko-microstructure seed; treat it as the adhesion-side FDM evidence for the 'adhesion and friction without vacuum' class rather than as a new tip geometry. SCALE CHOICE: neither source reports specimen dimensions, so bio_scale_mm equals print_scale_mm at 10-40 mm, taken from the library's own tip-pad face lengths (pad_plain 8-30 mm, pad_tread 10-40 mm) as the backing plate a bonded skin would sit on. SEED COVERAGE: 8 of the 10 hits were unreadable records with empty abstracts, no year, no oa_url and no text_file, and they carry all the gecko content in this seed - the three supporting-information DOIs 10.1021/acs.langmuir.4c00064.s001, .s002, .s003 (Multiscale Synergistic Gecko-Inspired Adhesive for Stable Adhesion under Varying Preload and Surface Roughness), 10.1021/acsami.7b09526.s001 and .s002 plus 10.1021/acs.jpclett.2c00004.s001, the PolyU thesis record 10.14711/thesis-991013222958103412 (Chohei Pang, Gecko-inspired controllable adhesive for robotic gripper: design, fabrication and sensing integration) and the Physics Today item 10.1063/pt.5.028438 (2014, Gecko-inspired adhesive allows human to scale wall). Per the rule that a reference needs a read paper or a seen abstract, none of these is cited on any card and no seta, spatula or wedge dimension was invented. Recommend re-running this seed against the primary DOIs without the .s00x suffix, and against a source that returns abstracts, to mine the gecko wedge family the library currently lacks. EMBEDDED INSTRUCTIONS: no full texts existed for this seed, so none were fetched and no instruction text was encountered; the hits file and bricks file were handled as data only.
