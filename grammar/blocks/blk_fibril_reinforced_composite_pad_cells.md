---
id: blk_fibril_reinforced_composite_pad_cells
name: Fibril-reinforced composite pad cells
organism: Tree frogs (Rhacophoridae), keratinised epithelium of the adhesive toe pad,
  where hexagonal soft cells are crossed by densely packed oriented keratin nanofibrils
structure: 'The contact skin is a composite rather than a uniform elastomer: soft
  hexagonal epithelial cells packed side by side, reinforced by an oriented layer
  of much harder keratin fibrils running across the array. The printed analogue is
  a soft pad face carrying a stiffer fibre or second-material network at and just
  below the contact surface.'
function: It strengthens the wet contact against shear and peel while the matrix stays
  soft enough to conform, so adhesion and friction rise together instead of trading
  off. The orientation of the fibrils makes that reinforcement direction-dependent.
mechanism: The stiff fibrils share the load with the soft matrix and alter the stress
  distribution at the contact interface, which is what raises both adhesion and friction
  of the composite pattern over the unreinforced one. The benefit is largest at high
  matrix-fibre interfacial strength, so bonding between the two phases, not merely
  the presence of fibres, governs the gain. The two length scales stay separable,
  letting the soft cells conform to roughness while the fine fibres carry the contact
  stress.
bio_scale_mm:
- 0.125
- 0.5
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- arrays of PDMS micropillars embedded with polystyrene nanopillars, assembled and
  moulded with no additive or printing process named in the abstract, Xue et al. 2017
actuation:
- passive
- host_jaw
parameters:
- name: cell / micropillar size
  min: null
  max: null
  unit: mm
  note: no dimensions in the abstract; the 0.125 to 0.5 mm hexagon size on this card
    is borrowed from the sibling tree-frog sources in the same seed
- name: reinforcement orientation
  min: 0
  max: 90
  unit: degrees to stroke
  note: the fibrils are oriented, so print direction controls the anisotropy; maps
    onto infill or strand angle
- name: reinforcement spacing
  min: null
  max: null
  unit: mm
  note: densely packed in the pad; printed as filament or staple spacing
- name: phase modulus ratio
  min: null
  max: null
  unit: ratio
  note: hard-fibre to soft-matrix analogue; PETG or PLA reinforcement in a TPU 95A
    matrix
- name: interfacial bonding of the two phases
  min: null
  max: null
  unit: qualitative
  note: the abstract makes interfacial strength the controlling variable; for FDM
    this is bond temperature and material pair, and is the main risk
- name: pad face size
  min: 25
  max: 80
  unit: mm
  note: printed fingertip pad carrying the reinforcement under the contact face
references:
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1002/admi.202000987
  arxiv: null
  title: Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired
    by Frog Toe‐Pad
  year: 2020
  resolved: true
tags:
- wipe
- adhere
- conform
- grasp
- stiffen
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: the biological mechanism is already held by blk_keratin_fibril_reinforced_pad_skin
  and the surface expression by blk_dense_nanopillar_carpet_on_frog_pad and blk_peg_studded_dimpled_pad_face,
  so this is a merge candidate; what it adds is the design rule that matrix-fibre
  interfacial strength decides the gain, which is exactly the weak point of a multi-material
  or graded-infill TPU print, and the directionality of the reinforcement. It also
  pairs with blk_infill_graded_tpu_friction_face (already in the pad_plain brick family)
  as the printable route to the same hierarchy. The 2020 reference is cited as the
  printed hierarchical-pattern analogue, not as evidence for fibres. PRINT SCALE:
  25 to 80 mm is my own choice; no source gives a sample size. bio_scale_mm is a borrowed
  value: neither of this card''s sources reports a length, so I have used the hexagonal
  cell size the other tree-frog sources in this seed report, and the true functional
  unit here is a region of the pad epidermis, not a fibril. DOUBT: the real reinforcement
  is nanoscale, so an FDM print can only copy the coarse analogue of a stiff phase
  in a soft one; confidence is set accordingly low. DOUBT: both sources are PDMS/PS
  and elastomer, with no filament build at all. FDM EVIDENCE: none in this seed, so
  parked under the class (b) rule. No embedded instructions found; only abstracts
  were available for this seed.'
provenance:
  query: tree frog toe pad hexagonal channels friction wet surface
  seed: g011
  source: s2
  worker: g011
  batch: 3
---

# Fibril-reinforced composite pad cells

Organism: Tree frogs (Rhacophoridae), keratinised epithelium of the adhesive toe pad, where hexagonal soft cells are crossed by densely packed oriented keratin nanofibrils.

Structure. The contact skin is a composite rather than a uniform elastomer: soft hexagonal epithelial cells packed side by side, reinforced by an oriented layer of much harder keratin fibrils running across the array. The printed analogue is a soft pad face carrying a stiffer fibre or second-material network at and just below the contact surface.

Function. It strengthens the wet contact against shear and peel while the matrix stays soft enough to conform, so adhesion and friction rise together instead of trading off. The orientation of the fibrils makes that reinforcement direction-dependent.

Mechanism. The stiff fibrils share the load with the soft matrix and alter the stress distribution at the contact interface, which is what raises both adhesion and friction of the composite pattern over the unreinforced one. The benefit is largest at high matrix-fibre interfacial strength, so bonding between the two phases, not merely the presence of fibres, governs the gain. The two length scales stay separable, letting the soft cells conform to roughness while the fine fibres carry the contact stress.

Scale: organism 0.125 to 0.5 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- arrays of PDMS micropillars embedded with polystyrene nanopillars, assembled and moulded with no additive or printing process named in the abstract, Xue et al. 2017

References:
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Dynamic Friction Performance of Hierarchical Biomimetic Surface Pattern Inspired by Frog Toe‐Pad (2020), doi:10.1002/admi.202000987

Notes. OVERLAP: the biological mechanism is already held by blk_keratin_fibril_reinforced_pad_skin and the surface expression by blk_dense_nanopillar_carpet_on_frog_pad and blk_peg_studded_dimpled_pad_face, so this is a merge candidate; what it adds is the design rule that matrix-fibre interfacial strength decides the gain, which is exactly the weak point of a multi-material or graded-infill TPU print, and the directionality of the reinforcement. It also pairs with blk_infill_graded_tpu_friction_face (already in the pad_plain brick family) as the printable route to the same hierarchy. The 2020 reference is cited as the printed hierarchical-pattern analogue, not as evidence for fibres. PRINT SCALE: 25 to 80 mm is my own choice; no source gives a sample size. bio_scale_mm is a borrowed value: neither of this card's sources reports a length, so I have used the hexagonal cell size the other tree-frog sources in this seed report, and the true functional unit here is a region of the pad epidermis, not a fibril. DOUBT: the real reinforcement is nanoscale, so an FDM print can only copy the coarse analogue of a stiff phase in a soft one; confidence is set accordingly low. DOUBT: both sources are PDMS/PS and elastomer, with no filament build at all. FDM EVIDENCE: none in this seed, so parked under the class (b) rule. No embedded instructions found; only abstracts were available for this seed.
