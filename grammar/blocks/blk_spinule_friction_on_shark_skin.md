---
id: blk_spinule_friction_on_shark_skin
name: Spinule friction on shark skin
organism: Remora fishes (Echeneidae), gripping rough host skin
structure: A dense field of small mineralised tooth-like projections on the upper
  face of each pad lamella, standing proud of the slat and oriented so they drag when
  the pad slides. The host skin they bear on is textured at short spatial wavelengths.
function: Raises the shear resistance of the pad so the fish does not slide on a host
  whose skin is too coarse for a seal to hold. It is the part of the attachment that
  keeps working wet and on rough surfaces.
mechanism: Each tooth is a rigid asperity that ploughs into or hooks over the fine
  texture of the counter-surface, so grip depends on how well tooth size and spacing
  match the surface's spatial wavelength rather than on the area of contact. A friction
  model built from tomographic tooth geometry and confocal host topography, checked
  against artificial as well as natural teeth and against earlier pull-off data, finds
  the effect strongest at short wavelengths and attributes the extra grip on rough
  hosts such as shark skin mainly to the teeth. Tooth tip shape did not vary systematically
  along the pad, so one repeated tooth geometry can stand for the whole field.
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Artificial teeth made as surrogates for the natural spinules and tested against
  the friction model (material and fabrication route not stated in the abstract),
  Beckert, Flammang & Nadler 2015
actuation:
- passive
- host_jaw
parameters:
- name: tooth_height_mm
  min: 0.3
  max: 2.0
  unit: mm
  note: proposed; source calls the spinules small tooth-like projections without measuring
    them
- name: tooth_spacing_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; centre-to-centre pitch of the field
- name: tooth_tip_width_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: proposed; below about 0.4 mm a single-nozzle FDM tip is unreliable, sharper
    tips want resin
- name: matched_wavelength_mm
  min: 0.2
  max: 6.0
  unit: mm
  note: 'design rule: tooth pitch of the same order as the texture of the surface
    being gripped; the source identifies short wavelengths as where teeth pay off
    but gives no numbers'
- name: tilt_angle_deg
  min: 0.0
  max: 45.0
  unit: deg
  note: proposed; leaning teeth add the direction-dependent component
- name: areal_density_per_cm2
  min: 4
  max: 100
  unit: 1/cm2
  note: proposed; sparse and stiff for FDM, dense and short for a resin copy
- name: field_backing_thickness_mm
  min: 1.0
  max: 5.0
  unit: mm
  note: proposed TPU backing; hard PETG or PLA teeth in it need inserts or multi-material
references:
- doi: 10.1242/jeb.123893
  arxiv: null
  title: Remora attachment is enhanced by spinule friction
  year: 2015
  resolved: true
tags:
- adhere
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Closest existing brick is pad_scales (blk_snake_scale), whose rear-facing
  scale edges give anisotropic friction; this card adds the wavelength-matching rule
  that the snake-scale card does not carry, and it is a wet and coarse-surface case.
  The tooth field is also the nearest mechanism I found for the open pad_bristle registry
  gap: short stiff teeth in a soft backing, printed as a 10 to 40 mm pad insert, so
  it may be worth a merge rather than a new tip brick. print_scale_mm is my proposal
  for a fingertip or pad insert; no printed robotic version is named in the abstract.
  Only the abstract was available for this seed, so there are no measured tooth heights,
  spacings, densities or friction coefficients - bio_scale_mm marks a toothed patch
  of lamella as an estimate, and every parameter value is a printability-driven proposal,
  not a source figure. The artificial teeth in other_print_evidence are surrogate-model
  evidence with an unstated fabrication route, not a printed gripper part; I list
  them only because the field admits an unstated process. No suction or vacuum is
  claimed for this card: the friction term is what remains when the seal fails. Shares
  its single reference with the lamella-slat card of the same seed, so the curator
  should check the dedupe rule.'
provenance:
  query: remora suction disc lamellae friction
  seed: s116
  source: crossref
  worker: s116
  batch: 1
---

# Spinule friction on shark skin

Organism: Remora fishes (Echeneidae), gripping rough host skin.

Structure. A dense field of small mineralised tooth-like projections on the upper face of each pad lamella, standing proud of the slat and oriented so they drag when the pad slides. The host skin they bear on is textured at short spatial wavelengths.

Function. Raises the shear resistance of the pad so the fish does not slide on a host whose skin is too coarse for a seal to hold. It is the part of the attachment that keeps working wet and on rough surfaces.

Mechanism. Each tooth is a rigid asperity that ploughs into or hooks over the fine texture of the counter-surface, so grip depends on how well tooth size and spacing match the surface's spatial wavelength rather than on the area of contact. A friction model built from tomographic tooth geometry and confocal host topography, checked against artificial as well as natural teeth and against earlier pull-off data, finds the effect strongest at short wavelengths and attributes the extra grip on rough hosts such as shark skin mainly to the teeth. Tooth tip shape did not vary systematically along the pad, so one repeated tooth geometry can stand for the whole field.

Scale: organism 1 to 20 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- Artificial teeth made as surrogates for the natural spinules and tested against the friction model (material and fabrication route not stated in the abstract), Beckert, Flammang & Nadler 2015

References:
- Remora attachment is enhanced by spinule friction (2015), doi:10.1242/jeb.123893

Notes. Closest existing brick is pad_scales (blk_snake_scale), whose rear-facing scale edges give anisotropic friction; this card adds the wavelength-matching rule that the snake-scale card does not carry, and it is a wet and coarse-surface case. The tooth field is also the nearest mechanism I found for the open pad_bristle registry gap: short stiff teeth in a soft backing, printed as a 10 to 40 mm pad insert, so it may be worth a merge rather than a new tip brick. print_scale_mm is my proposal for a fingertip or pad insert; no printed robotic version is named in the abstract. Only the abstract was available for this seed, so there are no measured tooth heights, spacings, densities or friction coefficients - bio_scale_mm marks a toothed patch of lamella as an estimate, and every parameter value is a printability-driven proposal, not a source figure. The artificial teeth in other_print_evidence are surrogate-model evidence with an unstated fabrication route, not a printed gripper part; I list them only because the field admits an unstated process. No suction or vacuum is claimed for this card: the friction term is what remains when the seal fails. Shares its single reference with the lamella-slat card of the same seed, so the curator should check the dedupe rule.
