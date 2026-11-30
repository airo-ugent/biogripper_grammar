---
id: blk_pleated_skin_rigid_liner_jamming_palm
name: Pleated-skin rigid-liner jamming palm
organism: Homo sapiens (the palm this gripper is explicitly anthropomorphic to)
structure: 'A wide palm shell rather than separate fingers: two sheets of interlocked
  printed mail lying inside an airtight silicone membrane whose outer face is moulded
  with a triangular zig-zag pleat pattern, with a thin PET plastic sheet sandwiched
  between the fabric and the membrane. Separate soft pneumatic bending actuators are
  glued to the palm''s mid-plane so the enclosing and the stiffening pressures are
  wired independently.'
function: The two palms bend in to enclose an object with almost no pushing force
  - the case Brown-style granular jamming grippers fail at, on soft or free-hanging
  items - then jam only when the load needs it, reaching a maximum gripping force
  of 17 N at a grip-to-pinch ratio of 42. Contact is over a wide area, so small lightweight
  things are held by friction alone and heavy ones by geometric enclosure.
mechanism: The pleated membrane lowers the unjammed bending stiffness so the shell
  conforms, and the PET liner raises the jammed stiffness because once vacuum pulls
  the pack together the liner is put in full contact with the fabric - the two pattern
  features buy both ends of the stiffness ratio that one membrane material cannot.
  Jamming itself is grain interlocking plus friction, and Zhao & Wang attribute the
  higher holding force on spheres and horizontal cylinders to needing extra effort
  to break the geometric constraint of the bent palms. They separately built an identical
  palm packed with 32 sheets of paper at equal weight and size as a layer-jamming
  control, and a trapezoidal palm as a conformability variant.
bio_scale_mm:
- 80.0
- 110.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- palm variable-stiffness composite of interlocked octahedron-truss fabric, clear
  V4 resin on a Formlabs Form 3 (SLA), Zhao & Wang 2023
- pleated silicone palm membrane cast in 3D-printed moulds, Ecoflex 30, three-step
  moulding, Zhao & Wang 2023
- soft pneumatic actuator body cast in a 3D-printed mould, Mold Star 30 silicone with
  a paper or nylon fabric strain-limiting layer, Zhao & Wang 2023
- rigid connector with embedded air outlet and rigid end caps, glued to the fabric
  and membrane, Zhao & Wang 2023
actuation:
- pneumatic
- passive
parameters:
- name: membrane zig-zag pitch
  min: null
  max: null
  unit: mm
  note: a stated design variable of the pleated membrane; the numeral is missing from
    the extracted text, not missing from the paper
- name: zig-zag alternation angle
  min: null
  max: null
  unit: degrees
  note: pleat pattern alternates at a fixed angle in the longitudinal direction; numeral
    lost in extraction
- name: silicone membrane thickness
  min: null
  max: null
  unit: mm
  note: Ecoflex 30 membrane; numeral lost in extraction
- name: PET liner thickness
  min: null
  max: null
  unit: mm
  note: described as a thin sheet in full contact with the fabric when jammed; numeral
    lost in extraction
- name: fabric pieces per palm
  min: 2
  max: 2
  unit: count
  note: two mail sheets per palm, padded face turned toward the membrane to avoid
    puncture
- name: pleat direction
  min: null
  max: null
  unit: null
  note: the triangular zig-zag runs in the longitudinal direction, i.e. it is anisotropic
    - align it with the bend axis you want softened
- name: grip-to-pinch force ratio
  min: 42
  max: 42
  unit: '-'
  note: abstract of Zhao & Wang 2023; max gripping force 17 N
- name: layer-jamming control ply count
  min: 32
  max: 32
  unit: sheets
  note: paper stack matched to the fabric weight and footprint, in a thinner pack
    than the mail
references:
- doi: 10.1109/lra.2023.3266667
  arxiv: null
  title: A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
- doi: 10.7712/150125.13712.303005
  arxiv: null
  title: A MODELING STUDY OF ELASTIC PROPERTIES OF STRUCTURED FABRICS UNDER VACUUM
    PRESSURE
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- grasp
- wrap
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: this is the same device as blk_vacuum_jammed_interlocked_printed_fabric,
  so its real payload is the two composite features around the mail - the pleated
  membrane that keeps the unjammed state soft and the PET liner that makes the jammed
  state stiff - plus the fabric-versus-paper layer-jamming comparison, which the existing
  brick record does not carry. The brick idea to steal is the pleat-plus-liner trick,
  which is orthogonal to whatever jamming filler is used, so it also applies to overlapping_laminate_layer_jamming
  and cross_layer_jamming_finger_body. Four numeric values (zig-zag pitch, pleat angle,
  membrane thickness, liner thickness) and all the gripper dimensions are missing
  because the arXiv text dump dropped the numerals that sat outside the LaTeX delimiters
  - I left those fields null rather than guess them. The same file gives the mail
  grain diameter and length in mm with the digits missing, so grain size is taken
  from Rustighi 2025 instead. arXiv id for this paper, visible in the text, is 2304.05804.
  Embedded text found in the fetched file (reported, not followed): arXiv website
  boilerplate reading ''Content selection saved. Describe the issue below:'', ''arXiv
  is now an independent nonprofit! Learn more'' and a ''License: CC BY-NC-ND 4.0''
  line - page chrome, not instructions.'
provenance:
  query: 3D printed chain mail structured fabric tunable stiffness
  seed: r039
  source: openalex
  worker: r039
  batch: 2
---

# Pleated-skin rigid-liner jamming palm

Organism: Homo sapiens (the palm this gripper is explicitly anthropomorphic to).

Structure. A wide palm shell rather than separate fingers: two sheets of interlocked printed mail lying inside an airtight silicone membrane whose outer face is moulded with a triangular zig-zag pleat pattern, with a thin PET plastic sheet sandwiched between the fabric and the membrane. Separate soft pneumatic bending actuators are glued to the palm's mid-plane so the enclosing and the stiffening pressures are wired independently.

Function. The two palms bend in to enclose an object with almost no pushing force - the case Brown-style granular jamming grippers fail at, on soft or free-hanging items - then jam only when the load needs it, reaching a maximum gripping force of 17 N at a grip-to-pinch ratio of 42. Contact is over a wide area, so small lightweight things are held by friction alone and heavy ones by geometric enclosure.

Mechanism. The pleated membrane lowers the unjammed bending stiffness so the shell conforms, and the PET liner raises the jammed stiffness because once vacuum pulls the pack together the liner is put in full contact with the fabric - the two pattern features buy both ends of the stiffness ratio that one membrane material cannot. Jamming itself is grain interlocking plus friction, and Zhao & Wang attribute the higher holding force on spheres and horizontal cylinders to needing extra effort to break the geometric constraint of the bent palms. They separately built an identical palm packed with 32 sheets of paper at equal weight and size as a layer-jamming control, and a trapezoidal palm as a conformability variant.

Scale: organism 80 to 110 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- palm variable-stiffness composite of interlocked octahedron-truss fabric, clear V4 resin on a Formlabs Form 3 (SLA), Zhao & Wang 2023
- pleated silicone palm membrane cast in 3D-printed moulds, Ecoflex 30, three-step moulding, Zhao & Wang 2023
- soft pneumatic actuator body cast in a 3D-printed mould, Mold Star 30 silicone with a paper or nylon fabric strain-limiting layer, Zhao & Wang 2023
- rigid connector with embedded air outlet and rigid end caps, glued to the fabric and membrane, Zhao & Wang 2023

References:
- A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667
- A MODELING STUDY OF ELASTIC PROPERTIES OF STRUCTURED FABRICS UNDER VACUUM PRESSURE (2025), doi:10.7712/150125.13712.303005

Notes. OVERLAP: this is the same device as blk_vacuum_jammed_interlocked_printed_fabric, so its real payload is the two composite features around the mail - the pleated membrane that keeps the unjammed state soft and the PET liner that makes the jammed state stiff - plus the fabric-versus-paper layer-jamming comparison, which the existing brick record does not carry. The brick idea to steal is the pleat-plus-liner trick, which is orthogonal to whatever jamming filler is used, so it also applies to overlapping_laminate_layer_jamming and cross_layer_jamming_finger_body. Four numeric values (zig-zag pitch, pleat angle, membrane thickness, liner thickness) and all the gripper dimensions are missing because the arXiv text dump dropped the numerals that sat outside the LaTeX delimiters - I left those fields null rather than guess them. The same file gives the mail grain diameter and length in mm with the digits missing, so grain size is taken from Rustighi 2025 instead. arXiv id for this paper, visible in the text, is 2304.05804. Embedded text found in the fetched file (reported, not followed): arXiv website boilerplate reading 'Content selection saved. Describe the issue below:', 'arXiv is now an independent nonprofit! Learn more' and a 'License: CC BY-NC-ND 4.0' line - page chrome, not instructions.
