---
id: blk_corner_fillet_compliant_flexure_hinge
name: Corner-fillet compliant flexure hinge
organism: none (engineered monolithic flexure; Lobontiu compliant-mechanism hinge
  design)
structure: A flexure hinge is a short thin neck of one continuous piece of material
  between two effectively rigid segments, its compliance coming only from the neck,
  whose outline is constant-thickness, corner-fillet, circular or elliptical. Several
  necks in a line give a serial hinge mechanism; two or more necks side by side give
  a parallel layout that constrains the undesired degrees of freedom.
function: It provides an essentially frictionless, backlash-free rotation or small
  translation carried by the elastic deformation of the material itself, with no bearings,
  no assembly and no wear. The joint returns to its rest angle by itself, so it doubles
  as the antagonistic spring of a tendon-driven finger.
mechanism: Bending concentrates in the thin neck, whose rotational stiffness rises
  steeply with neck thickness and with the out-of-plane height, so a sub-millimetre
  PETG or TPU neck articulates while the thick ends stay rigid. In a monolithic FDM
  print the neck also sits between deposited beads, so the neck should be loaded across
  the layer bonds rather than being peeled apart along them, and the joint axis should
  not run parallel to the bed on a tall neck. Repeated folding is the failure mode
  to design against, because the neck sees fully reversed strain every actuation cycle.
bio_scale_mm:
- 0.2
- 100.0
print_scale_mm:
- 15.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
- servo
parameters:
- name: neck_thickness
  min: 0.2
  max: 2.0
  unit: mm
  note: dominant stiffness parameter; proposed print range, source chapters not readable
    here
- name: corner_fillet_radius
  min: 0.5
  max: 15
  unit: mm
  note: 'the corner-fillet hinge family: larger radius moves peak stress off the shoulder'
- name: neck_length
  min: 2
  max: 20
  unit: mm
  note: axial length of the compliant zone
- name: segment_to_neck_height_ratio
  min: 5
  max: 50
  unit: ratio
  note: rigid segment over neck, keeps the segments rigid as assumed
- name: necks_in_series
  min: 1
  max: 6
  unit: count
  note: 'serial hinge chain: multi-axis rotation, no constraint on the off axes'
- name: necks_in_parallel
  min: 1
  max: 3
  unit: count
  note: 'parallel layout: constrains undesired motion, raises off-axis stiffness'
- name: neck_width_out_of_plane
  min: 3
  max: 40
  unit: mm
  note: brick width for a fingertip or wrist hinge
- name: print_orientation_angle
  min: 0
  max: 90
  unit: deg from bed
  note: orientation control for inter-bead strength at the neck; proposed, not source-extracted
references:
- doi: 10.1201/9780429184666-2
  arxiv: null
  title: Compliances of Basic Flexible-Hinge Segments
  year: 2020
  resolved: true
- doi: 10.1201/9780429184666-5
  arxiv: null
  title: Quasi-Static Response of Serial Flexible-Hinge Mechanisms
  year: 2020
  resolved: true
- doi: 10.1201/9780429184666-6
  arxiv: null
  title: Quasi-Static Response of Parallel Flexible-Hinge Mechanisms
  year: 2020
  resolved: true
- doi: 10.1201/9780429184666-7
  arxiv: null
  title: Dynamics of Flexible-Hinge Mechanisms
  year: 2020
  resolved: true
- doi: 10.1201/9780429184666-8
  arxiv: null
  title: Finite Element Analysis of Flexible-Hinge Mechanisms
  year: 2020
  resolved: true
tags:
- conform
- stiffen
- wrap
confidence: 0.9
status: verified
restricted: false
notes: 'PURPOSE: fills the flexure registry gap named in the brief (flexure has no
  source card), and supplies the closed-form hinge geometry (constant-thickness, corner-fillet,
  serial vs parallel) as template parameters. OVERLAP: partially overlaps return_strip
  (the hinge is also the return spring) and would be the joint geometry inside dxl_joint
  and dxl_wrist; overlaps nothing biological in batch 0. Non-biological by design,
  matching the flexure brick whose registry biology field is ''none''. EVIDENCE LIMIT:
  all five hits are book chapters with empty abstract fields and no text_file, so
  I have titles only and could not extract the compliance equations or any numeric
  example; bio_scale_mm here is the engineered design span (neck thickness to mechanism
  size), not an organism, and all parameters are proposed print ranges a 5-150 mm
  TPU/PETG/PLA brick can actually hold. The plain mechanical argument for printability
  (a thin monolithic neck in one piece, no assembly) is what criterion 1 accepts in
  the absence of a resolved printed reference. Living-hinge fatigue in PP/PETG is
  seed s208, deliberately not covered. No FDM or other print evidence reported by
  these hits.'
provenance:
  query: leaf hinge plant movement compliant
  seed: s204
  source: crossref
  worker: s204
  batch: 1
---

# Corner-fillet compliant flexure hinge

Organism: none (engineered monolithic flexure; Lobontiu compliant-mechanism hinge design).

Structure. A flexure hinge is a short thin neck of one continuous piece of material between two effectively rigid segments, its compliance coming only from the neck, whose outline is constant-thickness, corner-fillet, circular or elliptical. Several necks in a line give a serial hinge mechanism; two or more necks side by side give a parallel layout that constrains the undesired degrees of freedom.

Function. It provides an essentially frictionless, backlash-free rotation or small translation carried by the elastic deformation of the material itself, with no bearings, no assembly and no wear. The joint returns to its rest angle by itself, so it doubles as the antagonistic spring of a tendon-driven finger.

Mechanism. Bending concentrates in the thin neck, whose rotational stiffness rises steeply with neck thickness and with the out-of-plane height, so a sub-millimetre PETG or TPU neck articulates while the thick ends stay rigid. In a monolithic FDM print the neck also sits between deposited beads, so the neck should be loaded across the layer bonds rather than being peeled apart along them, and the joint axis should not run parallel to the bed on a tall neck. Repeated folding is the failure mode to design against, because the neck sees fully reversed strain every actuation cycle.

Scale: organism 0.2 to 100 mm; proposed brick 15 to 120 mm.

References:
- Compliances of Basic Flexible-Hinge Segments (2020), doi:10.1201/9780429184666-2
- Quasi-Static Response of Serial Flexible-Hinge Mechanisms (2020), doi:10.1201/9780429184666-5
- Quasi-Static Response of Parallel Flexible-Hinge Mechanisms (2020), doi:10.1201/9780429184666-6
- Dynamics of Flexible-Hinge Mechanisms (2020), doi:10.1201/9780429184666-7
- Finite Element Analysis of Flexible-Hinge Mechanisms (2020), doi:10.1201/9780429184666-8

Notes. PURPOSE: fills the flexure registry gap named in the brief (flexure has no source card), and supplies the closed-form hinge geometry (constant-thickness, corner-fillet, serial vs parallel) as template parameters. OVERLAP: partially overlaps return_strip (the hinge is also the return spring) and would be the joint geometry inside dxl_joint and dxl_wrist; overlaps nothing biological in batch 0. Non-biological by design, matching the flexure brick whose registry biology field is 'none'. EVIDENCE LIMIT: all five hits are book chapters with empty abstract fields and no text_file, so I have titles only and could not extract the compliance equations or any numeric example; bio_scale_mm here is the engineered design span (neck thickness to mechanism size), not an organism, and all parameters are proposed print ranges a 5-150 mm TPU/PETG/PLA brick can actually hold. The plain mechanical argument for printability (a thin monolithic neck in one piece, no assembly) is what criterion 1 accepts in the absence of a resolved printed reference. Living-hinge fatigue in PP/PETG is seed s208, deliberately not covered. No FDM or other print evidence reported by these hits.
