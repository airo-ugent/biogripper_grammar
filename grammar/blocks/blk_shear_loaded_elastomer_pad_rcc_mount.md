---
id: blk_shear_loaded_elastomer_pad_rcc_mount
name: Shear-loaded elastomer pad RCC mount
organism: none — engineered passive mount (seed s146 returned no biological hits)
structure: A mount that joins a tool-carrying member to an arm-side flange through
  blocks of elastic material laid out so a lateral error deforms them in shear rather
  than in compression. The design variables are the pad geometry and the resulting
  stiffness distribution, chosen to satisfy a required compliance under a fixed envelope.
function: It corrects position and angle error between the arm and the part with no
  sensors and no feedback control, so contact force during insertion or wiping stays
  low. The reported prototype absorbed offsets up to ±6 mm and angular deviations
  up to ±4°.
mechanism: Shear is the elastic element's soft mode, so a sideways error costs little
  force while the same stack still resists axial load and torsion; the deflection
  centre sits inside the elastic layer, so the tool tips about a fixed remote centre
  instead of binding at the flange. Optimising the pad geometry against a finite-element
  surrogate cut peak assembly force by 76% and 68% versus a commercial device, and
  by 93% and 70% versus running with no device at all, at −2 mm and −2° error respectively.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- RCC device prototype 'fabricated using 3D printing' — filament/resin process and
  material not stated, Liu & Huang 2026
actuation:
- passive
parameters:
- name: lateral_travel_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: source reports compensation of offsets up to ±6 mm
- name: angular_travel_deg
  min: 1.0
  max: 4.0
  unit: deg
  note: ±4° angular deviation for the optimised shear-pad device
- name: mount_outer_diameter_mm
  min: 45.0
  max: 90.0
  unit: mm
  note: proposed print envelope for a wrist puck; the source reports no device dimensions
- name: pad_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported; the soft dimension sets shear deflection, so a template needs
    it as a knob
- name: pad_count
  min: null
  max: null
  unit: null
  note: not reported; a symmetric layout is what keeps radial compliance isotropic
    (see the circular-periodic card)
- name: peak_force_reduction_percent
  min: 68.0
  max: 93.0
  unit: '%'
  note: reported at −2 mm and −2° error against a commercial device (76%, 68%) and
    against no device (93%, 70%)
references:
- doi: 10.1109/tmech.2026.3694352
  arxiv: null
  title: Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly
    Using a Novel Multistrategy Whale Optimization Algorithm
  year: 2026
  resolved: true
tags:
- conform
- wipe
- clean
confidence: 0.65
status: parked
restricted: false
notes: 'No organism: this is an engineered mount, so bio_scale_mm is 0 by convention
  and print_scale_mm is my proposal (a 45-90 mm puck that clears the ±6 mm shear travel
  within the 5-150 mm FDM envelope and matches the library''s rm49/iso50/dg2f_tip
  mount footprint; the source gives no dimensions). fdm_evidence is empty on purpose
  — the abstract says only ''3D printing'', and I will not infer filament. Overlap:
  functionally redundant with brick `flexure` at segment level, but `flexure` has
  no source card and no mount-scale reference, so this is the better donor for a wrist-family
  brick (merge candidate with the flexure-hinge card rather than two new bricks).
  Residual risk if promoted: printed TPU 95A shear pads are layer-bonded, so their
  in-plane shear stiffness will not match moulded elastomer — a two-layer build (TPU
  pad printed between PETG sleeves) is the coupon to test. Lead not citable here:
  ''Shear Control of Elastomer Shear Pads for Variable Remote Center Compliance'',
  Lee 2009, doi:10.1163/156855308x392753, arrived with an empty abstract, so its variable-compliance
  claim (pre-load the pads to retune lateral stiffness) is unverified and is not in
  the references.'
provenance:
  query: remote center compliance device design
  seed: s146
  source: s2
  worker: s146
  batch: 1
---

# Shear-loaded elastomer pad RCC mount

Organism: none — engineered passive mount (seed s146 returned no biological hits).

Structure. A mount that joins a tool-carrying member to an arm-side flange through blocks of elastic material laid out so a lateral error deforms them in shear rather than in compression. The design variables are the pad geometry and the resulting stiffness distribution, chosen to satisfy a required compliance under a fixed envelope.

Function. It corrects position and angle error between the arm and the part with no sensors and no feedback control, so contact force during insertion or wiping stays low. The reported prototype absorbed offsets up to ±6 mm and angular deviations up to ±4°.

Mechanism. Shear is the elastic element's soft mode, so a sideways error costs little force while the same stack still resists axial load and torsion; the deflection centre sits inside the elastic layer, so the tool tips about a fixed remote centre instead of binding at the flange. Optimising the pad geometry against a finite-element surrogate cut peak assembly force by 76% and 68% versus a commercial device, and by 93% and 70% versus running with no device at all, at −2 mm and −2° error respectively.

Scale: organism 0 to 0 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- RCC device prototype 'fabricated using 3D printing' — filament/resin process and material not stated, Liu & Huang 2026

References:
- Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly Using a Novel Multistrategy Whale Optimization Algorithm (2026), doi:10.1109/tmech.2026.3694352

Notes. No organism: this is an engineered mount, so bio_scale_mm is 0 by convention and print_scale_mm is my proposal (a 45-90 mm puck that clears the ±6 mm shear travel within the 5-150 mm FDM envelope and matches the library's rm49/iso50/dg2f_tip mount footprint; the source gives no dimensions). fdm_evidence is empty on purpose — the abstract says only '3D printing', and I will not infer filament. Overlap: functionally redundant with brick `flexure` at segment level, but `flexure` has no source card and no mount-scale reference, so this is the better donor for a wrist-family brick (merge candidate with the flexure-hinge card rather than two new bricks). Residual risk if promoted: printed TPU 95A shear pads are layer-bonded, so their in-plane shear stiffness will not match moulded elastomer — a two-layer build (TPU pad printed between PETG sleeves) is the coupon to test. Lead not citable here: 'Shear Control of Elastomer Shear Pads for Variable Remote Center Compliance', Lee 2009, doi:10.1163/156855308x392753, arrived with an empty abstract, so its variable-compliance claim (pre-load the pads to retune lateral stiffness) is unverified and is not in the references.
