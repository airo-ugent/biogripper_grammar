---
id: blk_shear_soft_axially_stiff_remote_center
name: Shear-soft axially-stiff remote-center wrist
organism: None - engineered elastic-shear-pad RCC (pad/bar ring between two flanges;
  this seed returned no biological hits)
structure: A short two-flange disc in which the top plate hangs from three or more
  elastomer shear pads or angled compliance bars set at 120 degrees apart; the elements
  are stiff along the tool axis and soft in transverse shear. A printed version is
  one monolithic web with a short soft shear path and a long stiff axial path.
function: It takes up parallel and angular misalignment passively so a tool pressed
  onto a curved or concave surface holds its normal force instead of scrubbing sideways.
  The compensation needs no sensor and no feedback loop.
mechanism: Lateral error loads the pads or bars in shear while the pressing force
  loads them in compression, giving a large stiffness ratio between the two directions.
  The tool therefore tilts about a remote center near the contact rather than about
  the mounting flange, so an angular error does not build up a lateral force. Optimizing
  the pad geometry for that ratio under a travel limit is what cut the measured peak
  contact force.
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Compliant RCC body prototype fabricated by 3D printing, process and material not
  stated - Liu & Huang 2026
actuation:
- passive
parameters:
- name: Lateral compensation travel
  min: 1
  max: 6
  unit: mm
  note: offsets up to +/-6 mm compensated in the printed optimized prototype (Liu
    & Huang 2026)
- name: Angular compensation
  min: 1
  max: 4
  unit: deg
  note: +/-4 deg for the shear-pad device; the mixed-flexure variant reached 9 deg
    (Liu & Hung 2025, separate card)
- name: Ring diameter
  min: 60
  max: 80
  unit: mm
  note: the read three-bar RCC body is 80 mm in diameter (Kim 2021)
- name: Working deflection of one compliance element
  min: 1
  max: 2
  unit: mm
  note: '''typical deformations requiring RCC are around 2 mm'' (Kim 2021)'
- name: Inclination of pad or bar from the axis
  min: 0
  max: 4
  unit: deg
  note: compliance bars assembled at 4 degrees between top and bottom plates (Kim
    2021)
- name: Number of pads or bars in the ring
  min: 3
  max: 6
  unit: count
  note: three-fold in both read devices; an n-fold circular-periodic layout is what
    makes the lateral stiffness isotropic in any radial error direction (Liu & Wang
    2014)
- name: Axial-to-lateral stiffness ratio
  min: null
  max: null
  unit: null
  note: the soft-shear / stiff-axial requirement is stated but no ratio is reported;
    this is the dial a printed template should span
- name: Remote-center standoff below the flange
  min: null
  max: null
  unit: mm
  note: not reported; for wiping set it at the pad-to-surface contact distance so
    tilt does not drag the cloth
references:
- doi: 10.1109/tmech.2026.3694352
  arxiv: null
  title: Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly
    Using a Novel Multistrategy Whale Optimization Algorithm
  year: 2026
  resolved: true
- doi: 10.1109/access.2021.3066280
  arxiv: null
  title: Displacement Sensor Integrated Into a Remote Center Compliance Device for
    a Robotic Assembly
  year: 2021
  resolved: true
- doi: 10.1007/978-3-662-45586-9_20
  arxiv: null
  title: Optimal Design of Remote Center Compliance Devices of Rotational Symmetry
  year: 2014
  resolved: true
tags:
- conform
- wipe
- scrape
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: blk_shear_loaded_elastomer_pad_rcc_mount, blk_printed_shear_pad_compliant_wrist_disc,
  blk_alternating_elastomer_washer_shear, blk_adjustable_radius_pad_ring and blk_hinged_end_bonded_pad_mount
  already cover the rubber-metal shear-pad lineage. What this seed adds is a printed
  (not bonded) prototype with a measured envelope, +/-6 mm and +/-4 deg, and force
  reduction of 76/68% against a commercial unit and 93/70% against no RCC at -2 mm
  and -2 deg. Liu & Wang 2014 is carried here as the isotropy argument rather than
  as its own card because an n-fold periodic compliance ring duplicates the verified
  blk_isotropic_circular_periodic_rcc_ring and it reports numerical simulation only,
  no build. bio_scale_mm is the engineering functional unit, not an organism: 40 mm
  is a downsized three-pad ring, 80 mm the device read in Kim 2021; print_scale_mm
  is the wrist envelope between the library''s iso50/rm49 mounts. The source says
  only ''three-dimensional (3D) printing'' with no process or filament, so the entry
  sits in other_print_evidence and fdm_evidence stays empty per the rules. The single-material
  monolithic TPU/PETG web replacing bonded laminate pads is my proposal, not the paper''s.'
provenance:
  query: remote center compliance device
  seed: rt023
  source: s2
  worker: rt023
  batch: 3
---

# Shear-soft axially-stiff remote-center wrist

Organism: None - engineered elastic-shear-pad RCC (pad/bar ring between two flanges; this seed returned no biological hits).

Structure. A short two-flange disc in which the top plate hangs from three or more elastomer shear pads or angled compliance bars set at 120 degrees apart; the elements are stiff along the tool axis and soft in transverse shear. A printed version is one monolithic web with a short soft shear path and a long stiff axial path.

Function. It takes up parallel and angular misalignment passively so a tool pressed onto a curved or concave surface holds its normal force instead of scrubbing sideways. The compensation needs no sensor and no feedback loop.

Mechanism. Lateral error loads the pads or bars in shear while the pressing force loads them in compression, giving a large stiffness ratio between the two directions. The tool therefore tilts about a remote center near the contact rather than about the mounting flange, so an angular error does not build up a lateral force. Optimizing the pad geometry for that ratio under a travel limit is what cut the measured peak contact force.

Scale: organism 40 to 80 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Compliant RCC body prototype fabricated by 3D printing, process and material not stated - Liu & Huang 2026

References:
- Optimal Design of a Remote Center Compliance Device for Peg-in-Hole Assembly Using a Novel Multistrategy Whale Optimization Algorithm (2026), doi:10.1109/tmech.2026.3694352
- Displacement Sensor Integrated Into a Remote Center Compliance Device for a Robotic Assembly (2021), doi:10.1109/access.2021.3066280
- Optimal Design of Remote Center Compliance Devices of Rotational Symmetry (2014), doi:10.1007/978-3-662-45586-9_20

Notes. Overlap: blk_shear_loaded_elastomer_pad_rcc_mount, blk_printed_shear_pad_compliant_wrist_disc, blk_alternating_elastomer_washer_shear, blk_adjustable_radius_pad_ring and blk_hinged_end_bonded_pad_mount already cover the rubber-metal shear-pad lineage. What this seed adds is a printed (not bonded) prototype with a measured envelope, +/-6 mm and +/-4 deg, and force reduction of 76/68% against a commercial unit and 93/70% against no RCC at -2 mm and -2 deg. Liu & Wang 2014 is carried here as the isotropy argument rather than as its own card because an n-fold periodic compliance ring duplicates the verified blk_isotropic_circular_periodic_rcc_ring and it reports numerical simulation only, no build. bio_scale_mm is the engineering functional unit, not an organism: 40 mm is a downsized three-pad ring, 80 mm the device read in Kim 2021; print_scale_mm is the wrist envelope between the library's iso50/rm49 mounts. The source says only 'three-dimensional (3D) printing' with no process or filament, so the entry sits in other_print_evidence and fdm_evidence stays empty per the rules. The single-material monolithic TPU/PETG web replacing bonded laminate pads is my proposal, not the paper's.
