---
id: blk_water_plasticized_brittle_to_ductile
name: Water-plasticized brittle-to-ductile tooth network
organism: Dosidicus gigas (jumbo squid) sucker ring teeth, tested as reconstituted
  suckerin protein film
structure: 'A block-copolymer-like protein network: β-sheet crystallites as physical
  cross-links bridged by amorphous protein chains, with water molecules able to enter
  and sit between the amorphous chains without dissolving the crystallites.'
function: It lets a tooth that is hard and brittle when dry become ductile in the
  wet sea environment while keeping its load-bearing stiffness, which is what an animal
  needs for teeth that grip prey underwater.
mechanism: Water acts as a plasticiser on the amorphous phase only, so going from
  low to high humidity moves the material from brittle to ductile with a large increase
  in plastic deformation, while the modulus stays high in both dry and wet states
  because the β-sheet cross-links survive. Synchrotron scattering showed the change
  is mostly at the nanoscale, not the molecular level. Under load the amorphous domains
  progressively align with the strain direction, which spreads the deformation along
  the network instead of localising it into a crack.
bio_scale_mm:
- 1.0
- 30.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: relative-humidity swing driving the switch
  min: null
  max: null
  unit: '%RH'
  note: source says low-to-high humidity flips brittle to ductile but gives no boundary
    values
- name: processing temperature
  min: null
  max: 100
  unit: degC
  note: 'source: reshaped in water below 100 C'
- name: modulus retention after wetting
  min: null
  max: null
  unit: GPa
  note: 'source: modulus stays in the GPa range both dry and wet'
- name: plastic strain available when wet
  min: null
  max: null
  unit: '%'
  note: source reports an increase in plastic deformation without a number
- name: soft-layer thickness for a printed wet/dry face
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed only, so a wetted skin can bend while a dry core holds shape
references:
- doi: 10.1088/1748-3190/11/5/055003
  arxiv: null
  title: The role of water on the structure and mechanical properties of a thermoplastic
    natural block co-polymer from squid sucker ring teeth
  year: 2016
  resolved: true
- doi: 10.1021/nn502149u
  arxiv: null
  title: Nanoconfined β-Sheets Mechanically Reinforce the Supra-Biomolecular Network
    of Robust Squid Sucker Ring Teeth
  year: 2014
  resolved: true
- doi: 10.1021/acsbiomaterials.6b00284
  arxiv: null
  title: 'Squid Sucker Ring Teeth: Multiscale Structure-Property Relationships, Sequencing,
    and Protein Engineering of a Thermoplastic Biopolymer'
  year: 2016
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Honest weakness: TPU, PETG and PLA take up very little water, so the plasticisation
  effect will be small in an FDM brick - this card is offered as the mechanism-of-record
  for a wet/dry stiffness change, not as a ready geometry. The realistic printed route
  is a water-holding skin (sponge or hydrogel) laminated onto a printed compliant
  element, which already exists in this library: blk_solid_hydrogel_skin_on_printed_pad,
  blk_fingerprint_ridge_moisture_softened_skin and blk_primate_friction_ridge_moisture_pad
  (moisture softening of contact skin), plus blk_water_swollen_angled_fibre_helical_coil
  for the swelling-driven actuation family; and the strain-alignment/toughening side
  overlaps blk_strain_stiffening_series_elastic_tendon. Overlap with my own card 2
  is by design and they are separable switches (heat vs water) - if the curator keeps
  only one, keep card 2, which has harder numbers. bio_scale_mm inferred, not source-reported.
  No FDM or any other print reported by these sources.'
provenance:
  query: squid sucker ring teeth
  seed: b034
  source: openalex
  worker: b034
  batch: 3
---

# Water-plasticized brittle-to-ductile tooth network

Organism: Dosidicus gigas (jumbo squid) sucker ring teeth, tested as reconstituted suckerin protein film.

Structure. A block-copolymer-like protein network: β-sheet crystallites as physical cross-links bridged by amorphous protein chains, with water molecules able to enter and sit between the amorphous chains without dissolving the crystallites.

Function. It lets a tooth that is hard and brittle when dry become ductile in the wet sea environment while keeping its load-bearing stiffness, which is what an animal needs for teeth that grip prey underwater.

Mechanism. Water acts as a plasticiser on the amorphous phase only, so going from low to high humidity moves the material from brittle to ductile with a large increase in plastic deformation, while the modulus stays high in both dry and wet states because the β-sheet cross-links survive. Synchrotron scattering showed the change is mostly at the nanoscale, not the molecular level. Under load the amorphous domains progressively align with the strain direction, which spreads the deformation along the network instead of localising it into a crack.

Scale: organism 1 to 30 mm; proposed brick 20 to 60 mm.

References:
- The role of water on the structure and mechanical properties of a thermoplastic natural block co-polymer from squid sucker ring teeth (2016), doi:10.1088/1748-3190/11/5/055003
- Nanoconfined β-Sheets Mechanically Reinforce the Supra-Biomolecular Network of Robust Squid Sucker Ring Teeth (2014), doi:10.1021/nn502149u
- Squid Sucker Ring Teeth: Multiscale Structure-Property Relationships, Sequencing, and Protein Engineering of a Thermoplastic Biopolymer (2016), doi:10.1021/acsbiomaterials.6b00284

Notes. Honest weakness: TPU, PETG and PLA take up very little water, so the plasticisation effect will be small in an FDM brick - this card is offered as the mechanism-of-record for a wet/dry stiffness change, not as a ready geometry. The realistic printed route is a water-holding skin (sponge or hydrogel) laminated onto a printed compliant element, which already exists in this library: blk_solid_hydrogel_skin_on_printed_pad, blk_fingerprint_ridge_moisture_softened_skin and blk_primate_friction_ridge_moisture_pad (moisture softening of contact skin), plus blk_water_swollen_angled_fibre_helical_coil for the swelling-driven actuation family; and the strain-alignment/toughening side overlaps blk_strain_stiffening_series_elastic_tendon. Overlap with my own card 2 is by design and they are separable switches (heat vs water) - if the curator keeps only one, keep card 2, which has harder numbers. bio_scale_mm inferred, not source-reported. No FDM or any other print reported by these sources.
