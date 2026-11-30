---
id: blk_rhombus_mesh_worm_skin_with_printed
name: Rhombus mesh worm skin with printed joints
organism: Lumbricus terrestris (earthworm, family Lumbricidae), body-wall helical
  fibre and muscle layers, copied as a rhombic tube lattice tied at every crossing
structure: A sleeve of slender flexible tubes crossing in a repeating rhombus pattern,
  pinned at the crossings by small printed joint pieces and encased in two layers
  of stretchable knit whose stiff direction runs circumferentially. The rhombus included
  angle is the single feature that ties a change of diameter to a change of length.
function: 'It is the transmission of a worm robot: it converts a circumferential pull
  into axial length change, keeps the tubes rotating in place instead of sliding,
  and returns the segment to full diameter from stored elastic energy with no springs.'
mechanism: One servo spools a cable around the segment, tilting the rhombuses so the
  sleeve narrows and lengthens together; as the cable pays out the fabric's stiff
  knit direction (8.9 N/cm versus 1 N/cm across it) pushes the diameter back open,
  replacing the 0.9-3.8 N/cm longitudinal springs of the earlier build. Because the
  two orthogonal stiffnesses act differently, greater circumferential stiffness speeds
  straight locomotion while greater bending stiffness improves turning, so the same
  sleeve is tuned soft or stiff by swapping tubes and joint pieces (Kandhari 2019,
  Kandhari 2017). A braided version of the same anisotropic sleeve produces smooth
  continuous peristaltic waves instead of discrete ones (Boxerbaum 2012).
bio_scale_mm:
- 112.0
- 210.0
print_scale_mm:
- 25.0
- 110.0
fdm_evidence:
- mesh joint (vertex) pieces and actuator mounts, ABS on a Stratasys Fortus 400mc
  FDM (fused deposition modeling) machine at 0.245 mm slice height, Kandhari 2019
other_print_evidence:
- rigid mesh vertex pieces, 3D printed, filament and process not stated, Horchler
  2015
- 3D printed rigid pieces plus flexible tubes of CMMWorm-S, process not stated, Kandhari
  2017
actuation:
- tendon
- servo
- passive
parameters:
- name: mesh_cell_tube_length_mm
  min: 185
  max: 185
  unit: mm
  note: length of the flexible tubes the FabricWorm mesh is built from
- name: tube_wall_mm
  min: 0.4
  max: 0.66
  unit: mm
  note: soft tube 0.4 mm (kb 2.8 N·cm^2), stiff tube 0.66 mm (kb 14.4 N·cm^2); MiniFabricWorm
    spiralled tube 0.635 mm (kb 32.64 N·cm^2)
- name: skin_stiffness_Ncm
  min: 1
  max: 8.9
  unit: N/cm
  note: 'the anisotropy to reproduce in a printed lattice: 1 N/cm soft direction versus
    8.9 N/cm stiff direction of two stitched knit layers'
- name: radial_strain_pct
  min: 40
  max: 40
  unit: '%'
  note: segment squeezes to 60% of its maximum diameter
- name: printed_layer_height_mm
  min: 0.245
  max: 0.245
  unit: mm
  note: the layer height the ABS joint pieces were actually built at
- name: rigid_parts_per_segment
  min: 5
  max: 22
  unit: count
  note: FabricWorm uses 5 vertex pieces plus 1 actuator mount per segment (48 printed
    components over 6 segments) versus 22 printed rigid components per CMMWorm-S segment
- name: rhombus_included_angle_deg
  min: null
  max: null
  unit: deg
  note: the sewing angle of the mesh sets the diameter-length coupling; no value inside
    the 20k-character text cut - print it as the swept parameter
- name: coupling_ratio_length_to_diameter
  min: null
  max: null
  unit: '-'
  note: Kandhari 2019 states it measures a diameter-length coupling ratio but the
    number falls past the readable text
references:
- doi: 10.3390/biomimetics4010013
  arxiv: null
  title: Design and Actuation of a Fabric-Based Worm-Like Robot
  year: 2019
  resolved: true
- doi: 10.1088/1748-3190/aaa342
  arxiv: null
  title: Body stiffness in orthogonal directions oppositely affects worm-like robot
    turning and straight-line locomotion
  year: 2017
  resolved: true
- doi: 10.1089/soro.2015.0010
  arxiv: null
  title: 'Peristaltic Locomotion of a Modular Mesh-Based Worm Robot: Precision, Compliance,
    and Friction'
  year: 2015
  resolved: true
- doi: 10.1177/0278364911432486
  arxiv: null
  title: Continuous wave peristaltic motion in a robot
  year: 2012
  resolved: true
tags:
- conform
- wrap
- stiffen
- reach
confidence: 0.7
status: rejected
restricted: false
notes: 'The only explicit FDM statement in this seed: ABS vertex pieces on a Stratasys
  Fortus 400mc FDM machine at 0.245 mm slice height (Kandhari 2019, read in the full
  text file 02.txt). ABS is a filament material but is not TPU, PETG or PLA, so the
  proposed brick is a material transfer - a one-piece TPU rhombus mesh with thicker
  printed bosses at the crossings replacing fabric plus nylon tubing - which is why
  confidence is 0.7. Other numbers worth carrying: FabricWorm 33 cm/min (0.49 body-lengths/min)
  and MiniFabricWorm 13.8 cm/min (0.25 body-lengths/min) on linoleum at static friction
  0.43 and 0.36; Horchler 2015''s six-segment mesh worm reaches 25.8 cm/min on plywood
  and is faster where friction is greater, with residual slip attributed to coordination
  imprecision exceeding the friction and compliance tolerance, and the explicit lesson
  that advancing segments must be lifted clear of the surface. bio_scale_mm 112-210
  mm is one FabricWorm mesh segment (670 mm rest length over 6 segments) by its 210
  mm maximum diameter, i.e. the biomimetic unit the builders copied, since no source
  reports the worm''s anatomy. print_scale_mm 25-110 mm gives a 3-6 cell sleeve long
  enough to be a finger segment or wrist link yet short enough to print without supports
  inside the lattice. Overlap: no existing brick is an anisotropic braid sleeve; nearest
  are flexure (pitch 10-16 mm chains, hinge 0.4-1.2 mm) and route (tendon channels
  1-5 mm), and this card''s transferable content is the 8.9:1 directional stiffness
  ratio as a printed-lattice target.'
provenance:
  query: peristaltic worm robot 3D printed
  seed: c017
  source: openalex
  worker: c017
  batch: 4
---

# Rhombus mesh worm skin with printed joints

Organism: Lumbricus terrestris (earthworm, family Lumbricidae), body-wall helical fibre and muscle layers, copied as a rhombic tube lattice tied at every crossing.

Structure. A sleeve of slender flexible tubes crossing in a repeating rhombus pattern, pinned at the crossings by small printed joint pieces and encased in two layers of stretchable knit whose stiff direction runs circumferentially. The rhombus included angle is the single feature that ties a change of diameter to a change of length.

Function. It is the transmission of a worm robot: it converts a circumferential pull into axial length change, keeps the tubes rotating in place instead of sliding, and returns the segment to full diameter from stored elastic energy with no springs.

Mechanism. One servo spools a cable around the segment, tilting the rhombuses so the sleeve narrows and lengthens together; as the cable pays out the fabric's stiff knit direction (8.9 N/cm versus 1 N/cm across it) pushes the diameter back open, replacing the 0.9-3.8 N/cm longitudinal springs of the earlier build. Because the two orthogonal stiffnesses act differently, greater circumferential stiffness speeds straight locomotion while greater bending stiffness improves turning, so the same sleeve is tuned soft or stiff by swapping tubes and joint pieces (Kandhari 2019, Kandhari 2017). A braided version of the same anisotropic sleeve produces smooth continuous peristaltic waves instead of discrete ones (Boxerbaum 2012).

Scale: organism 112 to 210 mm; proposed brick 25 to 110 mm.

FDM evidence:
- mesh joint (vertex) pieces and actuator mounts, ABS on a Stratasys Fortus 400mc FDM (fused deposition modeling) machine at 0.245 mm slice height, Kandhari 2019

Other print evidence (not FDM):
- rigid mesh vertex pieces, 3D printed, filament and process not stated, Horchler 2015
- 3D printed rigid pieces plus flexible tubes of CMMWorm-S, process not stated, Kandhari 2017

References:
- Design and Actuation of a Fabric-Based Worm-Like Robot (2019), doi:10.3390/biomimetics4010013
- Body stiffness in orthogonal directions oppositely affects worm-like robot turning and straight-line locomotion (2017), doi:10.1088/1748-3190/aaa342
- Peristaltic Locomotion of a Modular Mesh-Based Worm Robot: Precision, Compliance, and Friction (2015), doi:10.1089/soro.2015.0010
- Continuous wave peristaltic motion in a robot (2012), doi:10.1177/0278364911432486

Notes. The only explicit FDM statement in this seed: ABS vertex pieces on a Stratasys Fortus 400mc FDM machine at 0.245 mm slice height (Kandhari 2019, read in the full text file 02.txt). ABS is a filament material but is not TPU, PETG or PLA, so the proposed brick is a material transfer - a one-piece TPU rhombus mesh with thicker printed bosses at the crossings replacing fabric plus nylon tubing - which is why confidence is 0.7. Other numbers worth carrying: FabricWorm 33 cm/min (0.49 body-lengths/min) and MiniFabricWorm 13.8 cm/min (0.25 body-lengths/min) on linoleum at static friction 0.43 and 0.36; Horchler 2015's six-segment mesh worm reaches 25.8 cm/min on plywood and is faster where friction is greater, with residual slip attributed to coordination imprecision exceeding the friction and compliance tolerance, and the explicit lesson that advancing segments must be lifted clear of the surface. bio_scale_mm 112-210 mm is one FabricWorm mesh segment (670 mm rest length over 6 segments) by its 210 mm maximum diameter, i.e. the biomimetic unit the builders copied, since no source reports the worm's anatomy. print_scale_mm 25-110 mm gives a 3-6 cell sleeve long enough to be a finger segment or wrist link yet short enough to print without supports inside the lattice. Overlap: no existing brick is an anisotropic braid sleeve; nearest are flexure (pitch 10-16 mm chains, hinge 0.4-1.2 mm) and route (tendon channels 1-5 mm), and this card's transferable content is the 8.9:1 directional stiffness ratio as a printed-lattice target.
