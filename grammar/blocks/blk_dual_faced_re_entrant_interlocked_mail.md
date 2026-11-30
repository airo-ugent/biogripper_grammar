---
id: blk_dual_faced_re_entrant_interlocked_mail
name: Dual-faced re-entrant interlocked mail
organism: None claimed - additively manufactured re-entrant cells in a mail layout,
  motivated by wearable protection
structure: A chain-mail sheet whose elements are three-dimensional re-entrant unit
  cells instead of rings, and which carries two different faces - a dual-faced layout
  - with the cells topologically interlocked across the sheet.
function: It adapts its shape to the surface it sits on and then resists the load
  that surface puts into it, which the authors position as shape-adaptive protection;
  the near-80% recovery ratio means the same part survives repeated large deformation
  rather than taking a permanent set.
mechanism: 'Two effects act together: the re-entrant cells absorb energy by post-buckling
  collapse, and the topological interlocking between cells restrains the in-plane
  spread that would waste that collapse. Reported peaks are specific energy absorption
  up to 1530 J/kg and specific strength up to 5900 N m/kg, which the authors say beats
  a wide range of wearable materials and overcomes the usual strength-versus-recoverability
  trade-off.'
bio_scale_mm:
- 5.0
- 10.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- dual-faced re-entrant unit-cell chain mail, additive manufacturing, process and
  material not stated in the abstract, Tian 2023
actuation:
- passive
parameters:
- name: faces per mail element
  min: 2
  max: 2
  unit: faces
  note: the dual-faced layout is the stated novelty - first time a dual-faced chain
    mail of 3D re-entrant cells is fabricated
- name: re-entrant cell angle
  min: null
  max: null
  unit: degrees
  note: the primary free parameter of any re-entrant cell; not given in the abstract
- name: cell size
  min: null
  max: null
  unit: mm
  note: not stated in the abstract; my bio_scale_mm is an assumption carried over
    from the 6-10 mm grains of the same mail family in this batch, flagged as such
- name: specific energy absorption
  min: 1530
  max: 1530
  unit: J/kg
  note: up to 1530 J/kg, Tian 2023 abstract - performance, not geometry
- name: specific strength
  min: 5900
  max: 5900
  unit: N m/kg
  note: up to 5900 N m/kg, Tian 2023 abstract - performance, not geometry
- name: recovery ratio
  min: 80
  max: 80
  unit: '%'
  note: about 80% recovery, so a scraping pad keeps its shape over cycles
- name: interlock pattern
  min: null
  max: null
  unit: null
  note: called a novel interlocking pattern; the abstract gives no geometry
references:
- doi: 10.1002/advs.202301567
  arxiv: null
  title: Additively Manufactured Dual-Faced Structured Fabric for Shape-Adaptive Protection
  year: 2023
  resolved: true
tags:
- conform
- stiffen
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: sits between the mail jamming cards and blk_armadillo_osteoderm_layer_jamming
  in intent (a draped sheet that becomes a shield), but its mechanism is different
  in kind - load-driven collapse and recovery with no vacuum bag and no confinement
  pressure, so it is a passive impact-stiffening face rather than a switchable joint.
  Abstract only; I could not open the Wiley PDF, so there are no cell dimensions,
  wall thicknesses or material data and most parameter rows are null. bio_scale_mm
  5-10 mm is my assumption imported from Rustighi 2025 grain sizes and is NOT a number
  from this source. print_scale_mm 40-80 mm is my proposal for a fingertip or palm
  facing. Combining it with a vacuum bag to get an actively switched pad is my suggestion,
  not a claim made by the paper.'
provenance:
  query: 3D printed chain mail structured fabric tunable stiffness
  seed: r039
  source: openalex
  worker: r039
  batch: 2
---

# Dual-faced re-entrant interlocked mail

Organism: None claimed - additively manufactured re-entrant cells in a mail layout, motivated by wearable protection.

Structure. A chain-mail sheet whose elements are three-dimensional re-entrant unit cells instead of rings, and which carries two different faces - a dual-faced layout - with the cells topologically interlocked across the sheet.

Function. It adapts its shape to the surface it sits on and then resists the load that surface puts into it, which the authors position as shape-adaptive protection; the near-80% recovery ratio means the same part survives repeated large deformation rather than taking a permanent set.

Mechanism. Two effects act together: the re-entrant cells absorb energy by post-buckling collapse, and the topological interlocking between cells restrains the in-plane spread that would waste that collapse. Reported peaks are specific energy absorption up to 1530 J/kg and specific strength up to 5900 N m/kg, which the authors say beats a wide range of wearable materials and overcomes the usual strength-versus-recoverability trade-off.

Scale: organism 5 to 10 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- dual-faced re-entrant unit-cell chain mail, additive manufacturing, process and material not stated in the abstract, Tian 2023

References:
- Additively Manufactured Dual-Faced Structured Fabric for Shape-Adaptive Protection (2023), doi:10.1002/advs.202301567

Notes. OVERLAP: sits between the mail jamming cards and blk_armadillo_osteoderm_layer_jamming in intent (a draped sheet that becomes a shield), but its mechanism is different in kind - load-driven collapse and recovery with no vacuum bag and no confinement pressure, so it is a passive impact-stiffening face rather than a switchable joint. Abstract only; I could not open the Wiley PDF, so there are no cell dimensions, wall thicknesses or material data and most parameter rows are null. bio_scale_mm 5-10 mm is my assumption imported from Rustighi 2025 grain sizes and is NOT a number from this source. print_scale_mm 40-80 mm is my proposal for a fingertip or palm facing. Combining it with a vacuum bag to get an actively switched pad is my suggestion, not a claim made by the paper.
