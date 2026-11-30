---
id: blk_primate_fingertip_rubber_contact_pad
name: Primate fingertip rubber contact pad
organism: Homo sapiens (fingertip digital pulp)
structure: 'A soft viscoelastic cone ending in a broad rounded bearing surface: a
  thin cornified epidermis over a dermis of closely packed collagen and elastin fibres
  that behaves as a fluid-filled soaked sponge, anchored to the subcutis. Its surface
  relief is first-order furrows 70 to 200 um deep-spaced over polygonal fields, with
  second-order furrows 20 to 70 um.'
function: Applies controlled normal and tangential load to an object and grips it
  by adhesion rather than interlocking. The pulp flows so the contact patch grows
  when the finger is laid flatter against a wider surface.
mechanism: 'The pad behaves as a rubber and not as a hard solid: coefficient of friction
  falls as normal force rises, and friction is higher where contact area is greater,
  so Amontons'' law does not apply and conformity rather than hardness buys grip.
  Shear stress rising with pressure points to a biofilm in the interface. Dry skin
  sits above 0.2 and typically near 0.5 and is pressure-independent, while moist or
  wet skin typically exceeds 1 and rises steeply as pressure falls, a 1.5 to 7 times
  wet-to-dry swing.'
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_footprint_mm
  min: 12
  max: 30
  unit: mm
  note: diameter of the single contact patch on one fingertip; proposed
- name: pad_thickness_mm
  min: 3
  max: 15
  unit: mm
  note: compliant depth that lets the face find the surface; the pulp-sponge analog,
    proposed
- name: surface_roughness_Ra_um
  min: 10
  max: 30
  unit: um
  note: skin Ra 10 to 30 um, index finger 26.1 um; plain FDM layer lines already land
    in this band
- name: surface_roughness_Rz_um
  min: 30
  max: 140
  unit: um
  note: skin Rz 30 to 140 um, index finger 87.3 um (Derler and Gerhardt, Table 1)
- name: first_order_furrow_relief_um
  min: 70
  max: 200
  unit: um
  note: relief of the first-order furrows that delimit the polygonal skin fields
- name: contact_area_fraction
  min: 0.33
  max: 1.0
  unit: fraction
  note: keep at 1.0 for dry smooth targets; ridging a face drops it toward 0.33 and
    costs friction
- name: face_curvature_mm
  min: 8
  max: 25
  unit: mm
  note: radius of the bearing dome, so one pad geometry still conforms to a bowl and
    a pipe; proposed
references:
- doi: 10.1242/jeb.028977
  arxiv: null
  title: Fingerprints are unlikely to increase the friction of primate fingerpads
  year: 2009
  resolved: true
- doi: 10.1007/s11249-011-9854-y
  arxiv: null
  title: 'Tribology of Skin: Review and Analysis of Experimental Results for the Friction
    Coefficient of Human Skin'
  year: 2011
  resolved: true
tags:
- conform
- adhere
- grasp
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Direct fit as the source card for pad_plain, which the registry lists as available
  with no biology and no source; promote as a merge into pad_plain rather than a new
  tip brick. This is the counterweight to the ridged-pad card: same contact mechanics,
  opposite design conclusion, and the division of labour is dry versus wet targets.
  TPU reproduces the relevant physics well (rubbery, contact-area-limited friction),
  so confidence is high even though no consulted source printed it. The wet-mu rise
  in skin comes from a sheared water film plus hydration of the stratum corneum, which
  TPU does not do, so expect a smaller wet-to-dry swing from a printed pad. bio_scale_mm
  is my estimate for a finger-pad contact patch; Derler and Gerhardt report roughness
  and contact pressures but no pad area. print_scale_mm chosen for a cobot fingertip
  pad.'
provenance:
  query: primate palm friction ridged skin
  seed: s057
  source: openalex
  worker: s057
  batch: 1
---

# Primate fingertip rubber contact pad

Organism: Homo sapiens (fingertip digital pulp).

Structure. A soft viscoelastic cone ending in a broad rounded bearing surface: a thin cornified epidermis over a dermis of closely packed collagen and elastin fibres that behaves as a fluid-filled soaked sponge, anchored to the subcutis. Its surface relief is first-order furrows 70 to 200 um deep-spaced over polygonal fields, with second-order furrows 20 to 70 um.

Function. Applies controlled normal and tangential load to an object and grips it by adhesion rather than interlocking. The pulp flows so the contact patch grows when the finger is laid flatter against a wider surface.

Mechanism. The pad behaves as a rubber and not as a hard solid: coefficient of friction falls as normal force rises, and friction is higher where contact area is greater, so Amontons' law does not apply and conformity rather than hardness buys grip. Shear stress rising with pressure points to a biofilm in the interface. Dry skin sits above 0.2 and typically near 0.5 and is pressure-independent, while moist or wet skin typically exceeds 1 and rises steeply as pressure falls, a 1.5 to 7 times wet-to-dry swing.

Scale: organism 10 to 20 mm; proposed brick 15 to 30 mm.

References:
- Fingerprints are unlikely to increase the friction of primate fingerpads (2009), doi:10.1242/jeb.028977
- Tribology of Skin: Review and Analysis of Experimental Results for the Friction Coefficient of Human Skin (2011), doi:10.1007/s11249-011-9854-y

Notes. Direct fit as the source card for pad_plain, which the registry lists as available with no biology and no source; promote as a merge into pad_plain rather than a new tip brick. This is the counterweight to the ridged-pad card: same contact mechanics, opposite design conclusion, and the division of labour is dry versus wet targets. TPU reproduces the relevant physics well (rubbery, contact-area-limited friction), so confidence is high even though no consulted source printed it. The wet-mu rise in skin comes from a sheared water film plus hydration of the stratum corneum, which TPU does not do, so expect a smaller wet-to-dry swing from a printed pad. bio_scale_mm is my estimate for a finger-pad contact patch; Derler and Gerhardt report roughness and contact pressures but no pad area. print_scale_mm chosen for a cobot fingertip pad.
