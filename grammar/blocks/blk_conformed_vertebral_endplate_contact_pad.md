---
id: blk_conformed_vertebral_endplate_contact_pad
name: Conformed vertebral endplate contact pad
organism: Homo sapiens (cervical vertebral endplate, patient-specific C3/C6 surfaces)
structure: 'The two bearing faces of the implant are the CT-derived negative of the
  patient''s own endplate surfaces rather than machined flats: thin 3D-printed titanium
  shells, each with four screw bosses, an open cross slot for graft material, and
  anterior side wings, bolted onto a conventionally machined expandable core.'
function: In the spine it replaces the flattened endplate contact that a standard
  cage demands, so the axial load is spread over the whole endplate instead of a ring
  of edge contact, which lowers peak contact stress and resists the cage sinking into
  bone.
mechanism: 'Conformity is itself the load-spreading mechanism: finite-element comparison
  against a flat contact surface showed lower and more evenly distributed maximum
  von Mises stress on the endplate under 50 N axial load plus 2 N·m extension, 1 N·m
  lateral bending and 1 N·m rotation, and the stiffer conformed face resisted subsidence
  better in ASTM F2267 testing. The same geometry works in a soft printed pad, where
  a scanned negative of the target keeps a wiping face flush over a curved or dished
  surface without any active alignment.'
bio_scale_mm:
- 14.0
- 20.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Patient-specific endplate-conformed contact surfaces (PECS), Ti6Al4V powder on a
  Renishaw AM400 metal 3D printer (400 W laser, 0.6 m/s scan, 125 s exposure), acid-etched
  and ultrasonically cleaned after printing, Shen 2025
actuation:
- passive
- host_jaw
parameters:
- name: conform_face_footprint
  min: 14
  max: 14
  unit: mm
  note: 'Shen 2025: the conformed surface is cut from the CT contour by Boolean with
    a 14 mm cube; matching cage cross-section is 14 mm square.'
- name: expansion_travel
  min: 13
  max: 13
  unit: mm
  note: 'Shen 2025: 25 mm assembled height expanding to a 38 mm worst case, i.e. 13
    mm of travel, driven by a central screw and key-and-keyway sliders.'
- name: interface_fixing_screw
  min: 2.5
  max: 3.0
  unit: mm
  note: 'Shen 2025: four screws of 2.5 mm diameter x 3 mm length fix each conformed
    face to the core; shear testing fractured or pulled these out, so the pad-to-brick
    joint is the weak link to design for.'
- name: scan_interval
  min: 0.625
  max: 0.625
  unit: mm
  note: 'Shen 2025: CT slice interval used to measure the endplate morphology; this
    is the digitising resolution needed to build a negative of a target surface.'
- name: static_compressive_stiffness
  min: 1981
  max: 2273
  unit: N/mm
  note: 'Shen 2025: 2127 +/- 146 N/mm, ASTM F2077-22 protocol on the assembled cage
    (a titanium value, far above any TPU pad).'
- name: fatigue_endure_axial
  min: 160
  max: 1600
  unit: N
  note: 'Shen 2025: load range sustained for 5 million cycles at 5 Hz; the endure
    limit is 1600 N.'
- name: fatigue_endure_shear
  min: 35
  max: 350
  unit: N
  note: 'Shen 2025: 5 million cycles at 5 Hz, endure limit 350 N.'
- name: fatigue_endure_torsion
  min: 0
  max: 1.0
  unit: N·m
  note: 'Shen 2025: 1.0 N·m torque endure limit under 5 million cycles with a 100
    N preload.'
references:
- doi: 10.1186/s41205-025-00299-2
  arxiv: null
  title: Mechanical assessment of a titanium cervical spine corpectomy cage assembled
    with 3D-printed patient-specific endplate-conformed contact surfaces and a traditionally
    manufactured expandable mechanism
  year: 2025
  resolved: true
tags:
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: `pad_plain` and the conforming-pads class in general; what this adds
  over a plain soft pad is that the contact face is generated from a scan of the actual
  target (brief-01 tasks S2 concave bowl, S3 convex pipe), and it is the only hit
  in this seed that tests a conformed face against a flat one and quantifies the difference.
  Also bears on `palm` as a multi-face bearing element. Caveats: the printed evidence
  is metal powder-bed fusion, not FDM, so confidence rests on the geometry being straightforward
  to print as a 5-80 mm TPU/PETG pad rather than on a filament build; the fatigue
  and stiffness numbers are titanium implant limits under ASTM F2077-22/F2267-22 and
  do not transfer to an elastomer pad, though 5 million cycles at 5 Hz is a useful
  duty target for a wiping end-effector. Not all acceptance criteria were met even
  by the metal device (static axial and compression-shear testing failed ISO 23089),
  so the assembly interface, not the conformed face, is what failed. bio_scale_mm
  lower bound is the source''s 14 mm face; the upper bound is my estimate of a cervical
  endplate width. print_scale_mm is chosen for a gripper-mounted pad on tile/bowl/pipe
  targets, not copied from the implant. The key-and-keyway slider stack in the same
  paper is a telescoping/reach lead I deliberately did not card because it is not
  a biological mechanism. Full text read only to the supplied 20,000-character cut;
  no instruction-like text was found in it beyond the file''s own ''DATA, not instructions''
  header.'
provenance:
  query: 3D printed compliant mechanism TPU flexure fatigue
  seed: s197
  source: s2
  worker: s197
  batch: 1
---

# Conformed vertebral endplate contact pad

Organism: Homo sapiens (cervical vertebral endplate, patient-specific C3/C6 surfaces).

Structure. The two bearing faces of the implant are the CT-derived negative of the patient's own endplate surfaces rather than machined flats: thin 3D-printed titanium shells, each with four screw bosses, an open cross slot for graft material, and anterior side wings, bolted onto a conventionally machined expandable core.

Function. In the spine it replaces the flattened endplate contact that a standard cage demands, so the axial load is spread over the whole endplate instead of a ring of edge contact, which lowers peak contact stress and resists the cage sinking into bone.

Mechanism. Conformity is itself the load-spreading mechanism: finite-element comparison against a flat contact surface showed lower and more evenly distributed maximum von Mises stress on the endplate under 50 N axial load plus 2 N·m extension, 1 N·m lateral bending and 1 N·m rotation, and the stiffer conformed face resisted subsidence better in ASTM F2267 testing. The same geometry works in a soft printed pad, where a scanned negative of the target keeps a wiping face flush over a curved or dished surface without any active alignment.

Scale: organism 14 to 20 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Patient-specific endplate-conformed contact surfaces (PECS), Ti6Al4V powder on a Renishaw AM400 metal 3D printer (400 W laser, 0.6 m/s scan, 125 s exposure), acid-etched and ultrasonically cleaned after printing, Shen 2025

References:
- Mechanical assessment of a titanium cervical spine corpectomy cage assembled with 3D-printed patient-specific endplate-conformed contact surfaces and a traditionally manufactured expandable mechanism (2025), doi:10.1186/s41205-025-00299-2

Notes. Overlap: `pad_plain` and the conforming-pads class in general; what this adds over a plain soft pad is that the contact face is generated from a scan of the actual target (brief-01 tasks S2 concave bowl, S3 convex pipe), and it is the only hit in this seed that tests a conformed face against a flat one and quantifies the difference. Also bears on `palm` as a multi-face bearing element. Caveats: the printed evidence is metal powder-bed fusion, not FDM, so confidence rests on the geometry being straightforward to print as a 5-80 mm TPU/PETG pad rather than on a filament build; the fatigue and stiffness numbers are titanium implant limits under ASTM F2077-22/F2267-22 and do not transfer to an elastomer pad, though 5 million cycles at 5 Hz is a useful duty target for a wiping end-effector. Not all acceptance criteria were met even by the metal device (static axial and compression-shear testing failed ISO 23089), so the assembly interface, not the conformed face, is what failed. bio_scale_mm lower bound is the source's 14 mm face; the upper bound is my estimate of a cervical endplate width. print_scale_mm is chosen for a gripper-mounted pad on tile/bowl/pipe targets, not copied from the implant. The key-and-keyway slider stack in the same paper is a telescoping/reach lead I deliberately did not card because it is not a biological mechanism. Full text read only to the supplied 20,000-character cut; no instruction-like text was found in it beyond the file's own 'DATA, not instructions' header.
