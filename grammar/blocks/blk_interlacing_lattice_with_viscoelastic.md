---
id: blk_interlacing_lattice_with_viscoelastic
name: Interlacing lattice with viscoelastic infill
organism: Felis catus paw pad tissue (interpenetrating dermis and adipose, abstracted)
structure: 'Cat-paw-pad-inspired hybrid lattice made by topological discretisation:
  several Gyroid lattices shifted so that 1 to 8 cells interlace inside one another
  at constant volume fraction, with the interpenetrating void phase infiltrated with
  silicone rubber.'
function: Carries a static load while isolating low-frequency vibration, which TPMS
  lattices alone cannot do; demonstrated as a bearing in a ship propulsion shaft system,
  reaching 39 dB vibration level difference at 55 Hz and up to 1201% higher attenuation
  than solid bearings under realistic axial displacement.
mechanism: Interlacing creates multiple parallel load paths, so stress distributes
  uniformly instead of concentrating in the vertical struts. The elastomer phase restrains
  strut deformation and dissipates by interfacial friction plus viscoelastic loss,
  which lowers the natural frequency and raises the damping ratio without giving up
  load-bearing capacity - a stiffness-damping combination that is normally volume-fraction
  limited.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- TPMS-Gyroid lattice coupons with 1-8 interlacing cells fabricated by laser powder
  bed fusion and infiltrated with silicone rubber (metal powder-bed process, not filament),
  Yang 2026
actuation:
- passive
parameters:
- name: interlacing cells per unit cell
  min: 1
  max: 8
  unit: count
  note: source-reported design variable of the discretisation strategy
- name: volume fraction
  min: null
  max: null
  unit: percent
  note: held constant in the study; value not in the abstract
- name: unit cell size
  min: null
  max: null
  unit: mm
  note: not reported; a 25-80 mm brick would take 5-15 mm cells
- name: coupon footprint
  min: 25
  max: 80
  unit: mm
  note: proposed brick scale for a damped pad or mount block
- name: elastomer phase fraction
  min: null
  max: null
  unit: percent
  note: infiltrated void; not quantified in the abstract
- name: tested excitation frequency
  min: 55
  max: 55
  unit: Hz
  note: the frequency at which 39 dB VLD was measured in shaker tests
references:
- doi: 10.2139/ssrn.6579402
  arxiv: null
  title: Achieving Synergistic Vibration Isolation and Load-Bearing Performances via
    Cat Paw Pad-Inspired Discrete Interlocking Design
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: same family as the two-layer lattice cushion card (both take the
  pad''s interpenetrating phases), and relevant to the wrist and compliant-mount class
  as a damped interface rather than as a tip. Best brick use here is a damped pad
  backing or wrist mount that kills the stick-slip of wiping on a curved surface.
  Doubts: SSRN preprint with cited_by 0, so possibly not peer reviewed, and no geometry
  table in the abstract. FDM route is not demonstrated: interlacing struts must print
  as one connected TPU body with the elastomer inserted after, or by dual-extrusion
  with a breakaway second material, hence confidence 0.55 rather than the 0.75 of
  the plain TPMS pad.'
provenance:
  query: cat paw pad mechanics
  seed: s054
  source: crossref
  worker: s054
  batch: 1
---

# Interlacing lattice with viscoelastic infill

Organism: Felis catus paw pad tissue (interpenetrating dermis and adipose, abstracted).

Structure. Cat-paw-pad-inspired hybrid lattice made by topological discretisation: several Gyroid lattices shifted so that 1 to 8 cells interlace inside one another at constant volume fraction, with the interpenetrating void phase infiltrated with silicone rubber.

Function. Carries a static load while isolating low-frequency vibration, which TPMS lattices alone cannot do; demonstrated as a bearing in a ship propulsion shaft system, reaching 39 dB vibration level difference at 55 Hz and up to 1201% higher attenuation than solid bearings under realistic axial displacement.

Mechanism. Interlacing creates multiple parallel load paths, so stress distributes uniformly instead of concentrating in the vertical struts. The elastomer phase restrains strut deformation and dissipates by interfacial friction plus viscoelastic loss, which lowers the natural frequency and raises the damping ratio without giving up load-bearing capacity - a stiffness-damping combination that is normally volume-fraction limited.

Scale: organism 20 to 60 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- TPMS-Gyroid lattice coupons with 1-8 interlacing cells fabricated by laser powder bed fusion and infiltrated with silicone rubber (metal powder-bed process, not filament), Yang 2026

References:
- Achieving Synergistic Vibration Isolation and Load-Bearing Performances via Cat Paw Pad-Inspired Discrete Interlocking Design (2026), doi:10.2139/ssrn.6579402

Notes. Overlap: same family as the two-layer lattice cushion card (both take the pad's interpenetrating phases), and relevant to the wrist and compliant-mount class as a damped interface rather than as a tip. Best brick use here is a damped pad backing or wrist mount that kills the stick-slip of wiping on a curved surface. Doubts: SSRN preprint with cited_by 0, so possibly not peer reviewed, and no geometry table in the abstract. FDM route is not demonstrated: interlacing struts must print as one connected TPU body with the elastomer inserted after, or by dual-extrusion with a breakaway second material, hence confidence 0.55 rather than the 0.75 of the plain TPMS pad.
