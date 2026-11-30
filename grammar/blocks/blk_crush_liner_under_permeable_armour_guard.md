---
id: blk_crush_liner_under_permeable_armour_guard
name: Crush liner under permeable armour guard
organism: None named in the source - the two armour layers of an unbonded flexible
  pipe, read as a gripper shell
structure: 'Two concentric non-bonded layers: an inner hoop chain that is the load
  path, and an outer layer that is deliberately weak in tension but permeable and
  radially flexible, standing proud of the load path.'
function: The inner layer takes the crushing, clamping and external-pressure loads
  and the axial compression; the outer layer takes abrasion and lets fluid and fines
  pass through it without restraining the bend. For a cleaning finger this is a shell
  that survives being pressed edge-on into a groove while draining wash water and
  grit away from its own sliding contacts.
mechanism: 'Separating the two jobs by layer rather than grading one wall means each
  is tuned alone: hoop stiffness in the inner ring chain for crush, low radial stiffness
  and open area in the guard so it conforms instead of springing back. Grit that is
  allowed into a sliding armour contact is what turns a reversible friction stiffener
  into a jammed one, so the guard''s open area is part of the stiffness specification,
  not a cosmetics layer - it is the dry-annulus half of the pipe people''s annulus-state
  problem.'
bio_scale_mm:
- 178.0
- 229.0
print_scale_mm:
- 16.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: guard_aperture_mm
  min: 0.5
  max: 3
  unit: mm
  note: proposed; passes water and fibres, holds the cleaning media
- name: guard_open_area_fraction
  min: 0.1
  max: 0.4
  unit: fraction
  note: proposed; trade permeability against radial stiffness
- name: guard_wall_mm
  min: 0.6
  max: 1.6
  unit: mm
  note: sacrificial abrasion allowance
- name: liner_ring_pitch_mm
  min: 2
  max: 6
  unit: mm
  note: inner hoop-chain period; sets crush-buckling wavelength
- name: liner_to_guard_clearance_mm
  min: 0.3
  max: 1.2
  unit: mm
  note: keeps the guard off the load path so it never carries tension
- name: crush_load_N
  min: 20
  max: 150
  unit: N
  note: proposed design target for a scraping pass, not from the source
references:
- doi: 10.1115/omae2004-51175
  arxiv: null
  title: Qualification Approach to Unbonded Flexible Pipes With Fibre Reinforced Armour
    Layer
  year: 2004
  resolved: true
tags:
- clean
- conform
- wipe
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: no existing card separates a crush-carrying liner from a permeable
  sacrificial guard, though the drain-and-screen function exists as ''Corbicula fringe
  as drain and size screen'' and the pad-liner function as the pad_plain family (blk_tpu_fingertip_cap_over_rigid_link,
  blk_lateral_confinement_ring_for_soft_pad); the crush liner is also a cousin of
  blk_crossed_helical_fibre_expansion_sleeve run the other way. This is the weakest
  biological card of the batch - the load split is quoted straight from the pipe abstract
  and the armadillo connection (an outer scale layer over a load-bearing band) is
  my reading, not the source''s. DOUBT: I kept it because the gripper brief needs
  a wiping shell that drains and resists crush, but the curator may fold it into the
  friction-sleeve card as a layer detail. No numeric value in the abstract, so all
  parameters are print proposals and bio_scale_mm is again the 7 and 9 inch riser
  scale of the source.'
provenance:
  query: armadillo osteoderm flexible armour mechanics
  seed: j034
  source: crossref
  worker: j034
  batch: 3
---

# Crush liner under permeable armour guard

Organism: None named in the source - the two armour layers of an unbonded flexible pipe, read as a gripper shell.

Structure. Two concentric non-bonded layers: an inner hoop chain that is the load path, and an outer layer that is deliberately weak in tension but permeable and radially flexible, standing proud of the load path.

Function. The inner layer takes the crushing, clamping and external-pressure loads and the axial compression; the outer layer takes abrasion and lets fluid and fines pass through it without restraining the bend. For a cleaning finger this is a shell that survives being pressed edge-on into a groove while draining wash water and grit away from its own sliding contacts.

Mechanism. Separating the two jobs by layer rather than grading one wall means each is tuned alone: hoop stiffness in the inner ring chain for crush, low radial stiffness and open area in the guard so it conforms instead of springing back. Grit that is allowed into a sliding armour contact is what turns a reversible friction stiffener into a jammed one, so the guard's open area is part of the stiffness specification, not a cosmetics layer - it is the dry-annulus half of the pipe people's annulus-state problem.

Scale: organism 178 to 229 mm; proposed brick 16 to 40 mm.

References:
- Qualification Approach to Unbonded Flexible Pipes With Fibre Reinforced Armour Layer (2004), doi:10.1115/omae2004-51175

Notes. OVERLAP: no existing card separates a crush-carrying liner from a permeable sacrificial guard, though the drain-and-screen function exists as 'Corbicula fringe as drain and size screen' and the pad-liner function as the pad_plain family (blk_tpu_fingertip_cap_over_rigid_link, blk_lateral_confinement_ring_for_soft_pad); the crush liner is also a cousin of blk_crossed_helical_fibre_expansion_sleeve run the other way. This is the weakest biological card of the batch - the load split is quoted straight from the pipe abstract and the armadillo connection (an outer scale layer over a load-bearing band) is my reading, not the source's. DOUBT: I kept it because the gripper brief needs a wiping shell that drains and resists crush, but the curator may fold it into the friction-sleeve card as a layer detail. No numeric value in the abstract, so all parameters are print proposals and bio_scale_mm is again the 7 and 9 inch riser scale of the source.
