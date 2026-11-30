---
id: blk_split_node_seam_for_continuous_lattice
name: Split-node seam for continuous lattice prints
organism: Loxodonta africana (African elephant) trunk
structure: Each printed lattice brick ends in unit-cell nodes that were deliberately
  sectioned into two identical halves, so two bricks meet half-node to half-node and,
  once glued, rebuild one unbroken lattice. Solid 8 mm plates are printed monolithically
  with the lattice only at the two extremes of the assembly.
function: The trunk has no joints, discs or steps along its length - every portion
  has the same hardware to contract, bend and twist, with no regional specialisation
  - which is why it curls smoothly at any radius. The seam brick lets a printed continuum
  be built longer than the printer's build volume while keeping that mechanical continuity
  instead of turning into a chain of rigid links.
mechanism: 'Because both faces are halves of the same node, struts continue across
  the glue line, so there is no step in local bending stiffness at the joint - the
  failure mode of a butt-jointed modular arm. Splitting also bounds how many cells
  stack up the print axis, which is what keeps the peel force on an elastomeric resin
  manageable: the 850 mm body needed a 24 mm Z-lift per layer to delaminate, and that
  distance grows with the number of cells in Z. The price is a glue line that has
  to match the struts in strength.'
bio_scale_mm:
- 130.0
- 1700.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- 850 mm tapered TPMS trunk printed in three parts and glued at half-split lattice
  nodes with no discontinuity in the body, Elastic DL160A resin (vat photopolymerisation,
  400 um cure depth, 14 h print), Naselli et al. 2026 (arXiv 2607.07622)
actuation:
- passive
parameters:
- name: printed brick length
  min: 200
  max: 340
  unit: mm
  note: the source splits 850 mm into three parts with the proximal and middle equal;
    per-part length is my average of ~283 mm
- name: node split fraction
  min: 50
  max: 50
  unit: '%'
  note: nodes are cut into two identical halves so the mating faces are congruent
- name: unit cell size
  min: 8
  max: 25
  unit: mm
  note: 25 mm in the source; must divide the brick length for a node-matched seam
- name: strut diameter
  min: 2
  max: 2
  unit: mm
  note: source value, measured at the strut midpoint
- name: end plate thickness
  min: 8
  max: 8
  unit: mm
  note: printed monolithic with the lattice at the two extremes of the whole arm,
    not at internal seams
- name: cure depth per layer
  min: 0.4
  max: 0.4
  unit: mm
  note: resin-process limit set by light bleed in XY; the FDM analogue is the layer
    height, which does not bind the seam
- name: seam stiffness mismatch
  min: 0
  max: null
  unit: '%'
  note: the design target (zero, for continuity); the source quantifies nothing, so
    treat as unverified
references:
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
tags:
- reach
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'This is a grammar/interface brick rather than a grasping mechanism: it says
  how two lattice bricks join so a taper and a tendon route pass straight through
  the joint, which is the alternative to Hansen''s friction-fit disc stack (arXiv
  2603.19124) and to blk_repeatable_stacked_continuum_module, both of which introduce
  a discrete step at every junction. No FDM entry - the source joins resin prints
  by gluing. Main risk, and the reason confidence is lowish: no strength or stiffness
  measurement of the glued seam is reported, so I cannot say an FDM TPU/PETG seam
  survives repeated curling; a print-and-pull check would settle it. The 24 mm Z-lift
  and 400 um cure depth are vat-process facts I keep only as scale context, and the
  biological claim is limited to what the paper states about continuity along the
  trunk.'
provenance:
  query: tapered continuum robot
  seed: c003
  source: arxiv
  worker: c003
  batch: 2
---

# Split-node seam for continuous lattice prints

Organism: Loxodonta africana (African elephant) trunk.

Structure. Each printed lattice brick ends in unit-cell nodes that were deliberately sectioned into two identical halves, so two bricks meet half-node to half-node and, once glued, rebuild one unbroken lattice. Solid 8 mm plates are printed monolithically with the lattice only at the two extremes of the assembly.

Function. The trunk has no joints, discs or steps along its length - every portion has the same hardware to contract, bend and twist, with no regional specialisation - which is why it curls smoothly at any radius. The seam brick lets a printed continuum be built longer than the printer's build volume while keeping that mechanical continuity instead of turning into a chain of rigid links.

Mechanism. Because both faces are halves of the same node, struts continue across the glue line, so there is no step in local bending stiffness at the joint - the failure mode of a butt-jointed modular arm. Splitting also bounds how many cells stack up the print axis, which is what keeps the peel force on an elastomeric resin manageable: the 850 mm body needed a 24 mm Z-lift per layer to delaminate, and that distance grows with the number of cells in Z. The price is a glue line that has to match the struts in strength.

Scale: organism 130 to 1700 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- 850 mm tapered TPMS trunk printed in three parts and glued at half-split lattice nodes with no discontinuity in the body, Elastic DL160A resin (vat photopolymerisation, 400 um cure depth, 14 h print), Naselli et al. 2026 (arXiv 2607.07622)

References:
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622

Notes. This is a grammar/interface brick rather than a grasping mechanism: it says how two lattice bricks join so a taper and a tendon route pass straight through the joint, which is the alternative to Hansen's friction-fit disc stack (arXiv 2603.19124) and to blk_repeatable_stacked_continuum_module, both of which introduce a discrete step at every junction. No FDM entry - the source joins resin prints by gluing. Main risk, and the reason confidence is lowish: no strength or stiffness measurement of the glued seam is reported, so I cannot say an FDM TPU/PETG seam survives repeated curling; a print-and-pull check would settle it. The 24 mm Z-lift and 400 um cure depth are vat-process facts I keep only as scale context, and the biological claim is limited to what the paper states about continuity along the trunk.
