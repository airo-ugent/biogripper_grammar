---
id: blk_laser_roughened_graphene_tpu_friction
name: Laser-roughened graphene TPU friction skin
organism: none - FDM TPU panel with a laser-written porous graphene surface layer
structure: A double-layer printed TPU panel, graphene-filled TPU under a plainer skin,
  whose top polymer is driven off by laser so a porous graphene-flake micro- and nanostructure
  stands on the surviving layer with the two-layer bond intact.
function: Raises surface friction while making the face water-repellent and electrically
  heatable, so a pressed face can be cleared of ice or a thick water film by Joule
  heating instead of by more normal force.
mechanism: The porous flake layer combined with high-friction polymer residue gives
  a noticeably higher coefficient of friction than the untreated printed face. The
  same flake network is strongly anisotropic - through-plane to in-plane resistance
  ratio 2.47e7 and in-plane to through-plane thermal conductivity ratio 9.1 - so current
  heats the surface while through-plane loss is held low; reported tensile strength
  and elastic modulus survive at 63.3% and 72.2%, photothermal ice melting is about
  20% faster and electrothermal operation is safe at 20 V.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- graphene-enhanced TPU substrate printed by FDM as a double-layer structure before
  laser treatment, Kang 2025 (the laser step itself is not FDM)
other_print_evidence:
- laser-induced decomposition of the printed polymer matrix to grow the porous graphene
  flake surface, a process outside FDM, Kang 2025
actuation:
- passive
- other
parameters:
- name: tensile_strength_retained_pct
  min: 63.3
  max: 63.3
  unit: '%'
  note: mechanical survival after the laser pass - a printed face that stays usable,
    not just textured
- name: elastic_modulus_retained_pct
  min: 72.2
  max: 72.2
  unit: '%'
  note: same laser pass
- name: thermal_anisotropy_ratio
  min: 9.1
  max: 9.1
  unit: '-'
  note: in-plane to through-plane thermal conductivity, so heat stays in the contact
    skin
- name: electrical_anisotropy_ratio
  min: 24700000
  max: 24700000
  unit: '-'
  note: through-plane to in-plane resistance ratio 2.47 x 10^7
- name: drive_voltage_V
  min: 20
  max: 20
  unit: V
  note: reported effective and safe electrothermal operating voltage
- name: ice_melt_time_reduction_pct
  min: 20
  max: 20
  unit: '%'
  note: photothermal deicing improvement; the closest thing in this seed to breaking
    a frozen bond without vacuum
references:
- doi: 10.1016/j.cej.2025.162399
  arxiv: null
  title: Laser induced 3D printed graphene enhanced thermoplastic polyurethane structure
    for improved anisotropy and Photo-/Electro-thermal deicing performance
  year: 2025
  resolved: true
tags:
- wipe
- adhere
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'Weakest card here and filed as a lead, not a template. No friction coefficient
  value is published in the abstract - only ''a noticeable increase'', attributed
  to low-COF porous graphene plus high-COF polymer residue - and no gripper, fabric
  or cleaning test exists. The roughness that raises the friction is laser-induced
  graphene, which a plain TPU/PETG/PLA machine cannot reproduce, hence confidence
  0.35 for a 5-150 mm FDM brick; the printable-without-a-laser fallback would be a
  moulded or abraded micro-rough TPU skin, which this seed does not evidence. Neither
  reported size is a functional-unit size: no specimen dimensions appear in the abstract,
  so bio_scale_mm 20-100 mm is assumed panel scale and print_scale_mm 30-80 mm was
  picked as a heated fingertip pad large enough to hold wiring. Overlap: none of the
  library''s pad_tread, pad_plain or pad_core entries is heated or laser-textured,
  so no restatement claim. No embedded instructions found in this source.'
provenance:
  query: printed TPU surface friction
  seed: rg031b
  source: s2
  worker: rg031b
  batch: 4
---

# Laser-roughened graphene TPU friction skin

Organism: none - FDM TPU panel with a laser-written porous graphene surface layer.

Structure. A double-layer printed TPU panel, graphene-filled TPU under a plainer skin, whose top polymer is driven off by laser so a porous graphene-flake micro- and nanostructure stands on the surviving layer with the two-layer bond intact.

Function. Raises surface friction while making the face water-repellent and electrically heatable, so a pressed face can be cleared of ice or a thick water film by Joule heating instead of by more normal force.

Mechanism. The porous flake layer combined with high-friction polymer residue gives a noticeably higher coefficient of friction than the untreated printed face. The same flake network is strongly anisotropic - through-plane to in-plane resistance ratio 2.47e7 and in-plane to through-plane thermal conductivity ratio 9.1 - so current heats the surface while through-plane loss is held low; reported tensile strength and elastic modulus survive at 63.3% and 72.2%, photothermal ice melting is about 20% faster and electrothermal operation is safe at 20 V.

Scale: organism 20 to 100 mm; proposed brick 30 to 80 mm.

FDM evidence:
- graphene-enhanced TPU substrate printed by FDM as a double-layer structure before laser treatment, Kang 2025 (the laser step itself is not FDM)

Other print evidence (not FDM):
- laser-induced decomposition of the printed polymer matrix to grow the porous graphene flake surface, a process outside FDM, Kang 2025

References:
- Laser induced 3D printed graphene enhanced thermoplastic polyurethane structure for improved anisotropy and Photo-/Electro-thermal deicing performance (2025), doi:10.1016/j.cej.2025.162399

Notes. Weakest card here and filed as a lead, not a template. No friction coefficient value is published in the abstract - only 'a noticeable increase', attributed to low-COF porous graphene plus high-COF polymer residue - and no gripper, fabric or cleaning test exists. The roughness that raises the friction is laser-induced graphene, which a plain TPU/PETG/PLA machine cannot reproduce, hence confidence 0.35 for a 5-150 mm FDM brick; the printable-without-a-laser fallback would be a moulded or abraded micro-rough TPU skin, which this seed does not evidence. Neither reported size is a functional-unit size: no specimen dimensions appear in the abstract, so bio_scale_mm 20-100 mm is assumed panel scale and print_scale_mm 30-80 mm was picked as a heated fingertip pad large enough to hold wiring. Overlap: none of the library's pad_tread, pad_plain or pad_core entries is heated or laser-textured, so no restatement claim. No embedded instructions found in this source.
