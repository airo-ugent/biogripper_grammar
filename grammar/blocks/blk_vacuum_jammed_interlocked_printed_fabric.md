---
id: blk_vacuum_jammed_interlocked_printed_fabric
name: Vacuum-jammed interlocked printed fabric palm
organism: none stated (interlocked non-convex elements; I compare it to overlapping
  scale armour, the source does not)
structure: A flexible sheet of 3D-printed regular octahedron trusses linked edge-to-edge
  like chain mail, sealed inside an airtight silicone skin with a zig-zag wavy pattern,
  backed by a thin PET sheet and glued to a rigid air-outlet connector.
function: Forms a wide palm that is soft and highly conformable while loose, then
  locks into a stiff envelope around an object only when a grip must be held.
mechanism: 'Evacuating the sealed volume applies confining pressure, so the interlocking
  non-convex cells jam; because the elements interpenetrate rather than merely touch,
  the jammed sheet reaches a much higher bending stiffness than a granular bed of
  the same mass. Positive pressure in separately wired soft pneumatic actuators bends
  the two palms to enclose the object first, so no pushing force on the object is
  needed. Two mechanisms carry the load: friction on cubes and upright cylinders,
  geometric interlocking of the bent palms on spheres and horizontal cylinders, and
  jamming multiplies only the interlocking part.'
bio_scale_mm:
- 30.0
- 70.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Interlocked regular-octahedron-truss fabric, clear V4 resin on a stereolithography
  printer (Formlabs Form 3), Zhao & Wang 2023
- Two-part moulds for the silicone zig-zag membrane, 3D-printed, process unstated,
  Zhao & Wang 2023 (silicone casting in printed moulds)
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: octahedron-truss cell diameter
  min: null
  max: null
  unit: mm
  note: the source states a value in mm; digits lost when the PDF text was extracted
- name: octahedron-truss cell length
  min: null
  max: null
  unit: mm
  note: same extraction loss; the truncated bottom pad that carries the print support
    and stops membrane puncture is a design rule, not a number
- name: membrane zig-zag half-angle
  min: null
  max: null
  unit: deg
  note: triangular wavy pattern along the palm; lowers unjammed bending stiffness
    for conformability
- name: membrane pitch length
  min: null
  max: null
  unit: mm
  note: paired with the zig-zag angle; value lost in extraction
- name: PET stiffener sheet thickness
  min: null
  max: null
  unit: mm
  note: thin sheet between fabric and membrane; contacts the fabric fully only when
    jammed, raising bending stiffness
- name: maximum gripping force
  min: 17
  max: 17
  unit: N
  note: fabric-jammed palm, from the abstract
- name: grip-to-pinch force ratio
  min: 42
  max: 42
  unit: '-'
  note: 'deliberately weak pinch, strong envelope: gentle approach, hard hold'
- name: layer-jamming comparator sheet count
  min: 32
  max: 32
  unit: sheets
  note: equal-mass paper stack replaced the fabric in gripper L1 and needed a thinner
    palm
references:
- doi: 10.1109/lra.2023.3266667
  arxiv: '2304.05804'
  title: A Palm-Shape Variable-Stiffness Gripper based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
tags:
- conform
- stiffen
- lock
- grasp
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same reversible-jamming family as jamming_string (beaded-string jamming
  joint), but the medium is interlocking non-convex printed cells instead of beads/string,
  and the reference is a print-in-place textile, which is the piece jamming_string
  lacks; also touches intervertebral (non-convex element lock) and the palm hub. bio_scale_mm
  is not an organism size: the source reports no biology, and I bracketed the palm
  envelope from the fruit and package objects it lifted, so treat it as machine scale.
  print_scale_mm 60-120 mm is a gripper palm panel that keeps dozens of unit cells
  across it (a jamming skin needs many cells to behave as a sheet). The fabric itself
  is SLA resin, not filament, so fdm_evidence is empty by the rule against inferring
  process; the brick would have to be re-printed in PETG/TPU as a print-in-place octahedron
  lattice, which is the main risk. Numbers are weak here because the arXiv HTML lost
  essentially every inline numeral (only units survived), so most parameters are null
  with the quantity named.'
provenance:
  query: fabric gripper
  seed: s178
  source: arxiv
  worker: s178
  batch: 1
---

# Vacuum-jammed interlocked printed fabric palm

Organism: none stated (interlocked non-convex elements; I compare it to overlapping scale armour, the source does not).

Structure. A flexible sheet of 3D-printed regular octahedron trusses linked edge-to-edge like chain mail, sealed inside an airtight silicone skin with a zig-zag wavy pattern, backed by a thin PET sheet and glued to a rigid air-outlet connector.

Function. Forms a wide palm that is soft and highly conformable while loose, then locks into a stiff envelope around an object only when a grip must be held.

Mechanism. Evacuating the sealed volume applies confining pressure, so the interlocking non-convex cells jam; because the elements interpenetrate rather than merely touch, the jammed sheet reaches a much higher bending stiffness than a granular bed of the same mass. Positive pressure in separately wired soft pneumatic actuators bends the two palms to enclose the object first, so no pushing force on the object is needed. Two mechanisms carry the load: friction on cubes and upright cylinders, geometric interlocking of the bent palms on spheres and horizontal cylinders, and jamming multiplies only the interlocking part.

Scale: organism 30 to 70 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Interlocked regular-octahedron-truss fabric, clear V4 resin on a stereolithography printer (Formlabs Form 3), Zhao & Wang 2023
- Two-part moulds for the silicone zig-zag membrane, 3D-printed, process unstated, Zhao & Wang 2023 (silicone casting in printed moulds)

References:
- A Palm-Shape Variable-Stiffness Gripper based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667

Notes. OVERLAP: same reversible-jamming family as jamming_string (beaded-string jamming joint), but the medium is interlocking non-convex printed cells instead of beads/string, and the reference is a print-in-place textile, which is the piece jamming_string lacks; also touches intervertebral (non-convex element lock) and the palm hub. bio_scale_mm is not an organism size: the source reports no biology, and I bracketed the palm envelope from the fruit and package objects it lifted, so treat it as machine scale. print_scale_mm 60-120 mm is a gripper palm panel that keeps dozens of unit cells across it (a jamming skin needs many cells to behave as a sheet). The fabric itself is SLA resin, not filament, so fdm_evidence is empty by the rule against inferring process; the brick would have to be re-printed in PETG/TPU as a print-in-place octahedron lattice, which is the main risk. Numbers are weak here because the arXiv HTML lost essentially every inline numeral (only units survived), so most parameters are null with the quantity named.
