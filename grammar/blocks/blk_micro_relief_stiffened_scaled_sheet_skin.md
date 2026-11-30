---
id: blk_micro_relief_stiffened_scaled_sheet_skin
name: Micro-relief stiffened scaled sheet skin
organism: Selachimorpha (sharks), denticle-decorated skin imitated as a sheet; functional
  comparator is swimwear film
structure: A thin smooth film whose one face carries an ordered relief of denticle
  crowns, so the skin is a sheet plus a moulded micro-rib layer rather than a solid
  thicker sheet. Printed versions decorate a smooth film with 0.65 to 1.30 mm crowns.
function: 'For the animal the denticle field is structural as well as hydrodynamic:
  its density governs the tensile and stress-strain behaviour of the hide. For a tool
  it means you can dial bending stiffness into a conforming pad without thickening
  it, and keep a surface that resists fouling.'
mechanism: 'The crowns act as closely spaced stiffening ribs on the tension face of
  the sheet, so shrinking them and packing them closer raises stiffness while the
  un-relieved film between them still conforms; the same relief leaves less attached
  bacteria. Reported behaviour: stiffness rose as denticle size fell, and the 1.04
  mm field beat commercial swimwear film in tensile strength and breaking elongation,
  with 0.65 and 1.04 mm the least fouled.'
bio_scale_mm:
- 0.1
- 0.5
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Biomimetic shark skin fabrics, denticles of 0.65, 1.04 and 1.30 mm decorated onto
  a smooth film, Form 3 SLA resin printer, Wen Prawel Li 2023
actuation:
- passive
- host_jaw
parameters:
- name: printed_denticle_size
  min: 0.65
  max: 1.3
  unit: mm
  note: Three sizes; stiffness increased as size decreased, tensile strength and elongation
    peaked at 1.04 mm, Wen et al. 2023
- name: natural_denticle_size
  min: 0.1
  max: 0.5
  unit: mm
  note: Real shark range quoted by Wen et al. 2023, which had not been matched by
    printing before that work
- name: tensile_optimum_size
  min: 1.04
  max: 1.04
  unit: mm
  note: Size whose fabric tensile strength and breaking elongation exceeded commercial
    swimwear materials, Wen et al. 2023
- name: fouling_resistant_size
  min: 0.65
  max: 1.04
  unit: mm
  note: The two sizes found less susceptible to bacterial attachment, Wen et al. 2023
- name: film_substrate_thickness
  min: null
  max: null
  unit: mm
  note: Not reported; must be read from the paper before a template is cut
- name: relief_areal_fraction
  min: null
  max: null
  unit: ratio
  note: Not reported; governs the stiffness-versus-conformity trade and is the natural
    sweep variable for a brick family
- name: denticle_areal_density
  min: 118.8
  max: 125.35
  unit: per_mm2
  note: Real mako density, which sets the upper end of the rib packing a printed skin
    could chase, Gunawardhane 2025
references:
- doi: 10.1088/1402-4896/acbc58
  arxiv: null
  title: A study on the mechanical and antimicrobial properties of biomimetic shark
    skin fabrics with different denticle size via 3D printing technology
  year: 2023
  resolved: true
- doi: 10.1088/1748-3190/ad5c25
  arxiv: null
  title: Characterization of shark skin properties and biomimetic replication
  year: 2024
  resolved: true
- doi: 10.31705/ters2025.7
  arxiv: null
  title: Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: This is the solid-mechanics card of the seed and the only one where a printed
  specimen's stiffness and tensile behaviour were measured, so it is the most transferable
  to a gripper pad even though nothing here is about gripping. Overlaps the pad_plain
  family (blk_infill_graded_tpu_friction_face, blk_spring_array_tpu_fingertip_pad,
  blk_auxetic_rib_conforming_contact_liner) in claiming texture or internal geometry
  as the stiffness knob, and blk_fingertip_friction_ridge_grip_skin_2 in using surface
  ridges; it adds a measured monotonic size-to-stiffness trend plus a fouling result,
  which suits a cleaning tool. Print scale 40-100 mm is our choice for a wipe-pad
  insert. Evidence is SLA resin (Form 3), so the class requirement of FDM evidence
  is NOT met; re-measuring the same relief in PETG or TPU is the obvious experiment,
  and 0.65 mm teeth should print on a 0.2 mm nozzle where PLA or PETG, not TPU, holds
  the shape.
provenance:
  query: printed shark skin denticles friction
  seed: g033
  source: s2
  worker: g033
  batch: 3
---

# Micro-relief stiffened scaled sheet skin

Organism: Selachimorpha (sharks), denticle-decorated skin imitated as a sheet; functional comparator is swimwear film.

Structure. A thin smooth film whose one face carries an ordered relief of denticle crowns, so the skin is a sheet plus a moulded micro-rib layer rather than a solid thicker sheet. Printed versions decorate a smooth film with 0.65 to 1.30 mm crowns.

Function. For the animal the denticle field is structural as well as hydrodynamic: its density governs the tensile and stress-strain behaviour of the hide. For a tool it means you can dial bending stiffness into a conforming pad without thickening it, and keep a surface that resists fouling.

Mechanism. The crowns act as closely spaced stiffening ribs on the tension face of the sheet, so shrinking them and packing them closer raises stiffness while the un-relieved film between them still conforms; the same relief leaves less attached bacteria. Reported behaviour: stiffness rose as denticle size fell, and the 1.04 mm field beat commercial swimwear film in tensile strength and breaking elongation, with 0.65 and 1.04 mm the least fouled.

Scale: organism 0.1 to 0.5 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- Biomimetic shark skin fabrics, denticles of 0.65, 1.04 and 1.30 mm decorated onto a smooth film, Form 3 SLA resin printer, Wen Prawel Li 2023

References:
- A study on the mechanical and antimicrobial properties of biomimetic shark skin fabrics with different denticle size via 3D printing technology (2023), doi:10.1088/1402-4896/acbc58
- Characterization of shark skin properties and biomimetic replication (2024), doi:10.1088/1748-3190/ad5c25
- Biomimetic shark skin textile design for enhanced hydrodynamic drag reduction (2025), doi:10.31705/ters2025.7

Notes. This is the solid-mechanics card of the seed and the only one where a printed specimen's stiffness and tensile behaviour were measured, so it is the most transferable to a gripper pad even though nothing here is about gripping. Overlaps the pad_plain family (blk_infill_graded_tpu_friction_face, blk_spring_array_tpu_fingertip_pad, blk_auxetic_rib_conforming_contact_liner) in claiming texture or internal geometry as the stiffness knob, and blk_fingertip_friction_ridge_grip_skin_2 in using surface ridges; it adds a measured monotonic size-to-stiffness trend plus a fouling result, which suits a cleaning tool. Print scale 40-100 mm is our choice for a wipe-pad insert. Evidence is SLA resin (Form 3), so the class requirement of FDM evidence is NOT met; re-measuring the same relief in PETG or TPU is the obvious experiment, and 0.65 mm teeth should print on a 0.2 mm nozzle where PLA or PETG, not TPU, holds the shape.
