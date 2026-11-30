---
id: blk_dermis_to_bone_tethered_piston_columns
name: Dermis-to-bone tethered piston columns
organism: Homo sapiens (human calcaneal heel fat pad)
structure: Vertical columns of fat separated by U-shaped fibrous septa, each septum
  running from the reticular dermis down to the periosteum of the calcaneus, so the
  two faces are tied together across the pad. Dissection of heel pads en bloc (4 specimens,
  with 17 arterial and 12 venous injection studies) found the septa carrying vessels
  between a subdermal and a periosteal plexus, and thereby walling off compartments
  of relatively avascular fat.
function: The tethers keep the columns in a piston-like arrangement so that body weight
  is carried as axial compression of sealed columns instead of the soft fat squeezing
  out sideways, which is what protects the bone and, when the pad is loaded for long,
  keeps the avascular fat from being the tissue that starves. Friction and shear are
  named as additional factors in skin breakdown, so the same tethers also have to
  carry the drag of a step.
mechanism: 'Compression of an untethered soft layer makes it bulge and shear off its
  bond line; here the through-thickness walls convert that bulge into membrane tension
  in walls that are anchored on both faces, so the soft layer stays dimensionally
  stable in-plane while remaining compliant normally. The same arrangement is what
  makes the pad''s response stiff in shear and soft in compression - the property
  a wiping brick needs, since drag is the working load. It works only while the compartments
  stay sealed: focal rupture of the septae with fluid in the spaces is exactly what
  abolishes the lobular structure and the cushion.'
bio_scale_mm:
- 11.8
- 20.5
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_thickness
  min: 11.8
  max: 20.5
  unit: mm
  note: 'bio: loaded (11.81 mm healthy, 14.02 mm with heel fat pad syndrome) to unloaded
    (19.55-20.45 mm) radiographic means, Chang 2022'
- name: print_pad_height
  min: 6
  max: 12
  unit: mm
  note: print proposal for a fingertip inlay of the same aspect
- name: print_tether_wall_thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: 'print proposal: 1-3 wall lines in TPU; below about two extrusion widths a
    tether wall buckles instead of carrying tension, which is the whole function'
- name: print_tether_spacing
  min: 4
  max: 12
  mm-unit: mm
  unit: mm
  note: 'print proposal: spacing sets which bulge wavelength is suppressed - close
    spacing stiffens shear a lot and costs conformability'
- name: print_anchor_bond_width
  min: 2
  max: 6
  unit: mm
  note: 'print proposal: the wall must be fused into BOTH the backing plate and the
    contact skin (the bio U-shape). A tether that meets only one face is filler, not
    a tether'
- name: print_column_tilt
  min: 0
  max: 30
  unit: deg
  note: bio columns are near-vertical; tilting the printed columns the same way gives
    direction-dependent drag, useful for one-way scraping
- name: septal_tether_density
  min: null
  max: null
  unit: per mm2
  note: 'NOT REPORTED: the sources describe septa qualitatively (echoic lines on ultrasound,
    vessels running inside them) and give no count per area; must be swept'
references:
- doi: 10.1097/sap.0b013e3181851b55
  arxiv: null
  title: The Heel
  year: 2009
  resolved: true
- doi: 10.1177/107110079201300202
  arxiv: null
  title: Magnetic Resonance Imaging Evaluation of Calcaneal Fat Pads in Patients with
    Os Calcis Fractures
  year: 1992
  resolved: true
- doi: 10.1080/03009740600905398
  arxiv: null
  title: Ultrasonography and magnetic resonance imaging of heel fat pad inflammatory‐oedematous
    lesions in rheumatoid arthritis
  year: 2006
  resolved: true
- doi: 10.1186/1757-1146-4-s1-i14
  arxiv: null
  title: 'The heel fat pad: mechanical properties and clinical applications'
  year: 2011
  resolved: true
tags:
- conform
- wipe
- scrape
- stiffen
- grasp
confidence: 0.7
status: merged
restricted: false
notes: 'OVERLAP: the tethered-compartment idea is already in blk_cat_paw_pad_tendon_tethered_compartments
  (verified), and the same pad is in blk_heel_pad_compartmented_lattice (merged) and
  pad_plain''s source list; blk_dermal_papilla_interlocking_pad_skin covers the skin-side
  interlock, blk_shear_loaded_elastomer_pad_rcc_mount the engineering version. This
  card''s delta: explicit through-thickness anchors on BOTH faces (dermis and periosteum),
  which is what makes the compliant layer survive a dragging shear load without rolling
  up or delaminating from its backing - the dominant failure of a printed soft skin
  glued to a rigid fingertip - plus the sealed-compartment requirement, since ruptured
  septae with fluid are the clinical proof that leaks kill the mechanism. Also note
  the vascular angle as a design hint, not a print claim: the septa are where the
  vessels are, and the fat between them is relatively avascular, so in the biology
  the walls carry both the tension and the supply; a printed version has neither constraint
  but can reuse the wall layout for a sensor channel. PRINT SCALE: no printed or robotic
  version in these hits; 20-40 mm is my proposal, a fingertip inlay sized to a 40
  x 20 mm contact face on a cobot finger, with the wall geometry above that face rather
  than on it. DOUBT: the U-shape is from an MRI paper''s phrasing (''U-shaped fibrous
  septa that maintain the piston-like organization of the fat columns''); I have read
  only its abstract, so treat the U as reported morphology, not as verified geometry.'
provenance:
  query: heel fat pad septa structure
  seed: z001
  source: openalex
  worker: z001
  batch: 2
---

# Dermis-to-bone tethered piston columns

Organism: Homo sapiens (human calcaneal heel fat pad).

Structure. Vertical columns of fat separated by U-shaped fibrous septa, each septum running from the reticular dermis down to the periosteum of the calcaneus, so the two faces are tied together across the pad. Dissection of heel pads en bloc (4 specimens, with 17 arterial and 12 venous injection studies) found the septa carrying vessels between a subdermal and a periosteal plexus, and thereby walling off compartments of relatively avascular fat.

Function. The tethers keep the columns in a piston-like arrangement so that body weight is carried as axial compression of sealed columns instead of the soft fat squeezing out sideways, which is what protects the bone and, when the pad is loaded for long, keeps the avascular fat from being the tissue that starves. Friction and shear are named as additional factors in skin breakdown, so the same tethers also have to carry the drag of a step.

Mechanism. Compression of an untethered soft layer makes it bulge and shear off its bond line; here the through-thickness walls convert that bulge into membrane tension in walls that are anchored on both faces, so the soft layer stays dimensionally stable in-plane while remaining compliant normally. The same arrangement is what makes the pad's response stiff in shear and soft in compression - the property a wiping brick needs, since drag is the working load. It works only while the compartments stay sealed: focal rupture of the septae with fluid in the spaces is exactly what abolishes the lobular structure and the cushion.

Scale: organism 11.8 to 20.5 mm; proposed brick 20 to 40 mm.

References:
- The Heel (2009), doi:10.1097/sap.0b013e3181851b55
- Magnetic Resonance Imaging Evaluation of Calcaneal Fat Pads in Patients with Os Calcis Fractures (1992), doi:10.1177/107110079201300202
- Ultrasonography and magnetic resonance imaging of heel fat pad inflammatory‐oedematous lesions in rheumatoid arthritis (2006), doi:10.1080/03009740600905398
- The heel fat pad: mechanical properties and clinical applications (2011), doi:10.1186/1757-1146-4-s1-i14

Notes. OVERLAP: the tethered-compartment idea is already in blk_cat_paw_pad_tendon_tethered_compartments (verified), and the same pad is in blk_heel_pad_compartmented_lattice (merged) and pad_plain's source list; blk_dermal_papilla_interlocking_pad_skin covers the skin-side interlock, blk_shear_loaded_elastomer_pad_rcc_mount the engineering version. This card's delta: explicit through-thickness anchors on BOTH faces (dermis and periosteum), which is what makes the compliant layer survive a dragging shear load without rolling up or delaminating from its backing - the dominant failure of a printed soft skin glued to a rigid fingertip - plus the sealed-compartment requirement, since ruptured septae with fluid are the clinical proof that leaks kill the mechanism. Also note the vascular angle as a design hint, not a print claim: the septa are where the vessels are, and the fat between them is relatively avascular, so in the biology the walls carry both the tension and the supply; a printed version has neither constraint but can reuse the wall layout for a sensor channel. PRINT SCALE: no printed or robotic version in these hits; 20-40 mm is my proposal, a fingertip inlay sized to a 40 x 20 mm contact face on a cobot finger, with the wall geometry above that face rather than on it. DOUBT: the U-shape is from an MRI paper's phrasing ('U-shaped fibrous septa that maintain the piston-like organization of the fat columns'); I have read only its abstract, so treat the U as reported morphology, not as verified geometry.
