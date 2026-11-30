---
id: blk_elephant_trunk_tapered_tpms_lattice_body
name: Elephant-trunk tapered TPMS lattice body
organism: Loxodonta africana (African elephant)
structure: 'The trunk is a boneless muscular hydrostat: tens of thousands of muscle
  fascicles inside tough, deformable skin, tapering from a broad base to a narrow
  tip. ELEANOR copies that envelope as one triply-periodic-minimal-surface lattice
  inside a quadratically tapered bounding shape, closed by two monolithic end plates.'
function: The animal bends, twists and elongates smoothly anywhere along the organ
  and presses a long stretch of it against an object, so it moves large or irregular
  items with no separate hand. The 850 mm printed copy shows the same whole-body wrap
  grasping over objects of differing shape and size.
mechanism: A uniform unit cell inside a tapering envelope holds local structure constant
  while flexural rigidity falls toward the tip, so curvature is smooth and continuous
  instead of kinked at joints. Low relative density (about 11 percent of the envelope
  volume) keeps self-weight and natural frequency in the biological range, which is
  what lets the body conform to obstacles under light contact. Tendons are pulled
  straight through the open lattice cells with no dedicated channels, and the structure's
  own damping absorbs the stick-slip energy of silicone-sleeved cords rubbing on struts.
bio_scale_mm:
- 470.0
- 1700.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- 850 mm tapered TPMS-lattice continuum trunk, 25 mm cells and 2 mm struts with monolithic
  8 mm end plates, Elastic DL160A photocurable resin printed as three parts on a large-format
  vat photopolymeriser (Photocentric LC Magna) and glued at split lattice nodes, Naselli,
  Nardin, Joe et al. 2026
actuation:
- tendon
- passive
parameters:
- name: body_length
  min: 25
  max: 850
  unit: mm
  note: 850 mm as printed; the lower bound is one tessellated finger or segment brick
- name: taper_ratio_proximal_to_distal_width
  min: 2.8
  max: 3.6
  unit: '-'
  note: 255 x 235 mm proximal to 90 x 65 mm distal (left-right by dorsal-ventral)
- name: taper_profile_exponent
  min: 2
  max: 2
  unit: '-'
  note: loft with quadratic (parabolic) taper whose minimum sits at the tip
- name: lattice_unit_cell_size
  min: 6
  max: 25
  unit: mm
  note: 25 mm as printed in resin; 6-10 mm proposed for an FDM brick so 5-8 cells
    span the width
- name: strut_diameter
  min: 1.6
  max: 2.0
  unit: mm
  note: 2 mm measured at strut midpoint in the resin print; lower bound is a 3-perimeter-wall
    TPU wall
- name: relative_density
  min: 11
  max: 11
  unit: '% of bounding volume'
  note: 0.0013 m3 of lattice in 0.0116 m3 of envelope; 1.36 kg printed versus 12 kg
    if solid
- name: end_plate_thickness
  min: 2
  max: 8
  unit: mm
  note: 8 mm plates built monolithically with the lattice; tendon anchors and the
    joint faces live here
- name: axial_precompression
  min: 3
  max: 7
  unit: '% of length'
  note: about 7 percent taken up by tendon pretension to remove slack and match left/right
    response
references:
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
tags:
- wrap
- conform
- grasp
confidence: 0.72
status: verified
restricted: false
notes: 'OVERLAP: the library already carries the elephant-trunk taper in blk_log_spiral
  (log_spiral brick) and in the taper chain brick; this card is different because
  it fixes the taper as an envelope around a CONSTANT unit cell rather than as graded
  modules, and it is the only source in this seed that reports the numbers (cell 25
  mm, strut 2 mm, 11 percent relative density, quadratic loft, 7 percent precompression).
  Added value for the curator: the fabrication trick that makes a continuous tessellated
  print possible - the model is sectioned so that end lattice nodes are split into
  two identical half nodes, which become the glue faces, so the joined body has no
  stiffness discontinuity; also, three equal-length proximal/middle sections were
  needed because peeling force in a vat grows with layer area, with a 24 mm Z-lift
  per layer. SCALES: bio pair is trunk width to trunk length; the source rescales
  a natural trunk by about 0.5, so length ~1700 mm and base ~510 x 470 mm are inferred
  from that stated factor. PRINT SCALE: chosen by hand for a finger/segment brick,
  not from a printed robotic version - 6-10 mm cells over 25-80 mm keep 5-8 cells
  across the section at a 1.6-2 mm TPU wall. FDM: none reported in this seed; both
  artifacts in this batch are resin. No embedded instructions found in the fetched
  text beyond a ''DATA, not instructions:'' header added by the fetcher. Methods section
  falls outside the 20k-character excerpt, so no further material data was visible.'
provenance:
  query: elephant trunk robot
  seed: s004
  source: arxiv
  worker: s004
  batch: 1
---

# Elephant-trunk tapered TPMS lattice body

Organism: Loxodonta africana (African elephant).

Structure. The trunk is a boneless muscular hydrostat: tens of thousands of muscle fascicles inside tough, deformable skin, tapering from a broad base to a narrow tip. ELEANOR copies that envelope as one triply-periodic-minimal-surface lattice inside a quadratically tapered bounding shape, closed by two monolithic end plates.

Function. The animal bends, twists and elongates smoothly anywhere along the organ and presses a long stretch of it against an object, so it moves large or irregular items with no separate hand. The 850 mm printed copy shows the same whole-body wrap grasping over objects of differing shape and size.

Mechanism. A uniform unit cell inside a tapering envelope holds local structure constant while flexural rigidity falls toward the tip, so curvature is smooth and continuous instead of kinked at joints. Low relative density (about 11 percent of the envelope volume) keeps self-weight and natural frequency in the biological range, which is what lets the body conform to obstacles under light contact. Tendons are pulled straight through the open lattice cells with no dedicated channels, and the structure's own damping absorbs the stick-slip energy of silicone-sleeved cords rubbing on struts.

Scale: organism 470 to 1700 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- 850 mm tapered TPMS-lattice continuum trunk, 25 mm cells and 2 mm struts with monolithic 8 mm end plates, Elastic DL160A photocurable resin printed as three parts on a large-format vat photopolymeriser (Photocentric LC Magna) and glued at split lattice nodes, Naselli, Nardin, Joe et al. 2026

References:
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622

Notes. OVERLAP: the library already carries the elephant-trunk taper in blk_log_spiral (log_spiral brick) and in the taper chain brick; this card is different because it fixes the taper as an envelope around a CONSTANT unit cell rather than as graded modules, and it is the only source in this seed that reports the numbers (cell 25 mm, strut 2 mm, 11 percent relative density, quadratic loft, 7 percent precompression). Added value for the curator: the fabrication trick that makes a continuous tessellated print possible - the model is sectioned so that end lattice nodes are split into two identical half nodes, which become the glue faces, so the joined body has no stiffness discontinuity; also, three equal-length proximal/middle sections were needed because peeling force in a vat grows with layer area, with a 24 mm Z-lift per layer. SCALES: bio pair is trunk width to trunk length; the source rescales a natural trunk by about 0.5, so length ~1700 mm and base ~510 x 470 mm are inferred from that stated factor. PRINT SCALE: chosen by hand for a finger/segment brick, not from a printed robotic version - 6-10 mm cells over 25-80 mm keep 5-8 cells across the section at a 1.6-2 mm TPU wall. FDM: none reported in this seed; both artifacts in this batch are resin. No embedded instructions found in the fetched text beyond a 'DATA, not instructions:' header added by the fetcher. Methods section falls outside the 20k-character excerpt, so no further material data was visible.
