---
id: blk_cleavers_ratchet_hook_array
name: Cleavers ratchet hook array
organism: Galium aparine (cleavers, goosegrass; Rubiaceae), stem and fruit surface
  hooks
structure: Sparse field of slender, sharply curved J-hooks rising from a flexible
  backing; the artificial array reproduces the natural hook profile from a morphometric
  study, with a hooked tip that presents a steep leading face and a shallow trailing
  face.
function: The plant uses the ratchet-like hooks to climb and stay anchored on other
  vegetation and on fur; the printed array gives a directional, residue-free attachment
  that holds under shear and pulls off on demand.
mechanism: Each hook catches on a fibre, loop or asperity when loaded in the resisting
  direction and slides over it in the easy direction, so holding capacity is set by
  anisotropy rather than by surface energy. Engagement needs only a light normal press;
  load in the shear direction is carried by many hooks in parallel, and pull-off happens
  by hook disengagement, not by debonding.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Microhook array of directional ratchet hooks printed by 3D direct laser lithography
  (photopolymer process, resin not named), Fiorello 2020, tested on abrasive papers,
  fabrics and artificial skin
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed; the source prints sub-mm microhooks, this range is the FDM-scaled
    version
- name: hook_pitch_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: proposed; sparse pitch keeps compliance and lets fibres enter
- name: hook_tip_radius_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed lower bound at 0.4 mm nozzle/line resolution; sharpening raises penetration
    into fabric
- name: backing_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; source stresses a flexible backing so hooks conform to rough countersurfaces
- name: array_area_cm2
  min: 1
  max: 16
  unit: cm^2
  note: source reports forces normalised per cm^2 and characterised single hooks as
    well as arrays
- name: hook_orientation_deg
  min: 0
  max: 90
  unit: deg
  note: directional alignment of the hooks relative to the wiping stroke; source measured
    pull-off at different load orientations
- name: counterface_roughness_um
  min: 50
  max: 2000
  unit: um
  note: tested countersurfaces span abrasive paper, fabrics and artificial skin, i.e.
    coarse fibres to fine loops
references:
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
tags:
- adhere
- lock
- capture
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Measured values from the abstract (full text was not provided for this hit):
  pull-off up to F_perp ≈ 0.4 N cm⁻²; shear up to F_par ≈ 13.8 N cm⁻² on abrasive
  materials, fabrics and artificial skin; individual artificial hook contact-separation
  force up to F ≈ 0.26 N depending on load orientation; a directional-microhook patterned
  tape on a mobile platform climbed inclined surfaces up to 45°. Design target: shear-to-pull-off
  holding ratio ≈ 35:1, i.e. press on cheaply, drag (wipe) hard, peel off in the easy
  direction. Fabrication is direct laser lithography, explicitly not a filament process,
  so it is listed under other_print_evidence and fdm_evidence stays empty - there
  is NO FDM hook print anywhere in this seed''s hits. bio_scale_mm [1, 10] is a proposed
  span from individual hook to the whole hooked stem/fruit segment: the abstract reports
  only per-area forces (per cm²) and single-hook forces, no hook dimensions. print_scale_mm
  [15, 40] mm is a fingertip patch sized for an FDM line width of ~0.4-0.8 mm, i.e.
  2-3 orders coarser than the printed microhooks, so expect the absolute 13.8 N cm⁻²
  only on terry/foam with many hooks engaged, not on skin-like surfaces. Overlap:
  pad_microspine (hinged microspine/hook array in a soft pad) - this card adds a print
  reference and quantified pull-off, shear and climb angle for a hook field, and the
  directionality is the new parameter. The same anisotropy appears in beetle wing-lock
  microtrichia (Promethis valgipes, Coleoptera: high in-plane friction, near-free
  normal release, Șan 2025 review, no DOI so uncited here); if a hook patch slips
  during a wipe stroke, that ratchet geometry is the fix. Confidence 0.7 refers to
  the macro hook-patch brick, not to printing the microhook geometry itself.'
provenance:
  query: burr-inspired hooks attachment fabric
  seed: h008
  source: openalex
  worker: h008
  batch: 4
---

# Cleavers ratchet hook array

Organism: Galium aparine (cleavers, goosegrass; Rubiaceae), stem and fruit surface hooks.

Structure. Sparse field of slender, sharply curved J-hooks rising from a flexible backing; the artificial array reproduces the natural hook profile from a morphometric study, with a hooked tip that presents a steep leading face and a shallow trailing face.

Function. The plant uses the ratchet-like hooks to climb and stay anchored on other vegetation and on fur; the printed array gives a directional, residue-free attachment that holds under shear and pulls off on demand.

Mechanism. Each hook catches on a fibre, loop or asperity when loaded in the resisting direction and slides over it in the easy direction, so holding capacity is set by anisotropy rather than by surface energy. Engagement needs only a light normal press; load in the shear direction is carried by many hooks in parallel, and pull-off happens by hook disengagement, not by debonding.

Scale: organism 1 to 10 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Microhook array of directional ratchet hooks printed by 3D direct laser lithography (photopolymer process, resin not named), Fiorello 2020, tested on abrasive papers, fabrics and artificial skin

References:
- Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380

Notes. Measured values from the abstract (full text was not provided for this hit): pull-off up to F_perp ≈ 0.4 N cm⁻²; shear up to F_par ≈ 13.8 N cm⁻² on abrasive materials, fabrics and artificial skin; individual artificial hook contact-separation force up to F ≈ 0.26 N depending on load orientation; a directional-microhook patterned tape on a mobile platform climbed inclined surfaces up to 45°. Design target: shear-to-pull-off holding ratio ≈ 35:1, i.e. press on cheaply, drag (wipe) hard, peel off in the easy direction. Fabrication is direct laser lithography, explicitly not a filament process, so it is listed under other_print_evidence and fdm_evidence stays empty - there is NO FDM hook print anywhere in this seed's hits. bio_scale_mm [1, 10] is a proposed span from individual hook to the whole hooked stem/fruit segment: the abstract reports only per-area forces (per cm²) and single-hook forces, no hook dimensions. print_scale_mm [15, 40] mm is a fingertip patch sized for an FDM line width of ~0.4-0.8 mm, i.e. 2-3 orders coarser than the printed microhooks, so expect the absolute 13.8 N cm⁻² only on terry/foam with many hooks engaged, not on skin-like surfaces. Overlap: pad_microspine (hinged microspine/hook array in a soft pad) - this card adds a print reference and quantified pull-off, shear and climb angle for a hook field, and the directionality is the new parameter. The same anisotropy appears in beetle wing-lock microtrichia (Promethis valgipes, Coleoptera: high in-plane friction, near-free normal release, Șan 2025 review, no DOI so uncited here); if a hook patch slips during a wipe stroke, that ratchet geometry is the fix. Confidence 0.7 refers to the macro hook-patch brick, not to printing the microhook geometry itself.
