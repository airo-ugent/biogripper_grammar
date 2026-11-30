---
id: blk_stiff_core_soft_shell_contact_asperity
name: Stiff-core soft-shell contact asperity
organism: Tree frog toe pad epithelium (hexagonal soft cells crossed by oriented hard
  keratin nanofibrils); replicated as synthetic composite pillars
structure: 'Each contact subunit is a composite: a soft elastomeric pillar whose interior
  carries a denser, much stiffer core of perpendicular fibrils, with only a thin film
  of soft material over the tips; the subunits sit in a hexagonal grid separated by
  about 5 um deep, 3 um wide channels.'
function: Raises adhesion and friction from the same footprint, especially in wet
  conditions, and does it directionally - the frog's keratinised epithelium is reinforced
  along the loading axis while remaining soft overall.
mechanism: The stiff core under a thin soft shell moves the maximum normal stress
  from the contact edge to the contact centre, so a peel crack must start in the middle
  and run outward instead of unzipping from the rim, which raises pull-off force;
  the embedded fibrils also carry shear, and the gain depends on the core-matrix interface
  being covalently bonded rather than merely interlocked. Measured with a 5 mm ruby
  sphere at 1-10 mN preload, well-bonded composites beat plain PDMS pillars while
  poorly bonded ones were worse, i.e. the interface, not the stiffness alone, decides.
bio_scale_mm:
- 2.5
- 4.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: soft matrix Young's modulus
  min: 2.0
  max: 2.0
  unit: MPa
  note: PDMS pillars, E ~2 MPa (Xue 2017); a soft TPU is in the same decade
- name: core fibril modulus
  min: 3.0
  unit: GPa
  max: 3.0
  note: PS nanorods E ~3 GPa (Xue 2017); PETG/PLA are the filament analogue
- name: core volume fraction
  min: 0.39
  max: 0.39
  unit: fraction
  note: V_PS used by Xue 2017 to estimate E_comp ~1.2 GPa - a printable target for
    how much stiff core to leave in a pillar
- name: soft shell thickness over core
  min: 0.0001
  max: 0.1
  unit: mm
  note: t ~100 nm biologically/synthetically; I propose up to 0.1 mm for a print and
    flag that the stress-centre effect decays as the shell thickens - this is the
    main technical risk
- name: microchannel depth
  min: 0.005
  max: 0.005
  unit: mm
  note: ~5 um channels (Xue 2017); printed equivalent 0.2-0.5 mm
- name: microchannel width
  min: 0.003
  max: 0.003
  unit: mm
  note: ~3 um (Xue 2017)
- name: asperity pitch
  min: 0.0005
  max: 0.0005
  unit: mm
  note: 500 nm nanopillar period inside ~10 um cells (Xue 2017 / frog epithelium);
    hierarchy is the point, so a print should keep two scales, e.g. 3 mm asperities
    with 0.4 mm grooves
- name: test preload
  min: 1.0
  max: 10.0
  unit: mN
  note: range used against a 5 mm sphere probe (Xue 2017); a useful low end for characterising
    printed pads
references:
- doi: 10.1021/acsnano.7b04994
  arxiv: null
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
- doi: 10.1186/s12983-018-0273-x
  arxiv: null
  title: 'Tree frog attachment: mechanisms, challenges, and perspectives'
  year: 2018
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'Mechanism-level overlap with blk_tree_frog_hexagonal_toe_pad_cells and blk_dense_nanopillar_carpet_on_frog_pad,
  and structural overlap with ''Hyoid stiff-core compliant-shell rod'', ''Low-infill
  core under a thermal shell'' and ''Pressurized thin shell, incompressible core''.
  New content: (i) Xue 2017 is read in full text here and gives the design rule that
  a stiff core under a THIN soft shell moves the stress peak to the contact centre
  and that a weak core-matrix interface makes the composite worse than plain elastomer
  - directly relevant to bonding PETG cores to TPU skins; (ii) volume fraction and
  modulus numbers a template can span. other_print_evidence deliberately empty: the
  fabrication is AAO replication plus Ni-shim embossing and PDMS casting - moulding
  from a machined/lithographic stamp, not a print and not a printed mould. Confidence
  0.35 because the whole effect lives in a 100 nm shell that no filament printer can
  make; a 0.1-0.3 mm shell must be tested before anyone promises this as a brick.'
provenance:
  query: tree frog toe pad friction
  seed: g018
  source: openalex
  worker: g018
  batch: 3
---

# Stiff-core soft-shell contact asperity

Organism: Tree frog toe pad epithelium (hexagonal soft cells crossed by oriented hard keratin nanofibrils); replicated as synthetic composite pillars.

Structure. Each contact subunit is a composite: a soft elastomeric pillar whose interior carries a denser, much stiffer core of perpendicular fibrils, with only a thin film of soft material over the tips; the subunits sit in a hexagonal grid separated by about 5 um deep, 3 um wide channels.

Function. Raises adhesion and friction from the same footprint, especially in wet conditions, and does it directionally - the frog's keratinised epithelium is reinforced along the loading axis while remaining soft overall.

Mechanism. The stiff core under a thin soft shell moves the maximum normal stress from the contact edge to the contact centre, so a peel crack must start in the middle and run outward instead of unzipping from the rim, which raises pull-off force; the embedded fibrils also carry shear, and the gain depends on the core-matrix interface being covalently bonded rather than merely interlocked. Measured with a 5 mm ruby sphere at 1-10 mN preload, well-bonded composites beat plain PDMS pillars while poorly bonded ones were worse, i.e. the interface, not the stiffness alone, decides.

Scale: organism 2.5 to 4 mm; proposed brick 8 to 30 mm.

References:
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994
- Tree frog attachment: mechanisms, challenges, and perspectives (2018), doi:10.1186/s12983-018-0273-x

Notes. Mechanism-level overlap with blk_tree_frog_hexagonal_toe_pad_cells and blk_dense_nanopillar_carpet_on_frog_pad, and structural overlap with 'Hyoid stiff-core compliant-shell rod', 'Low-infill core under a thermal shell' and 'Pressurized thin shell, incompressible core'. New content: (i) Xue 2017 is read in full text here and gives the design rule that a stiff core under a THIN soft shell moves the stress peak to the contact centre and that a weak core-matrix interface makes the composite worse than plain elastomer - directly relevant to bonding PETG cores to TPU skins; (ii) volume fraction and modulus numbers a template can span. other_print_evidence deliberately empty: the fabrication is AAO replication plus Ni-shim embossing and PDMS casting - moulding from a machined/lithographic stamp, not a print and not a printed mould. Confidence 0.35 because the whole effect lives in a 100 nm shell that no filament printer can make; a 0.1-0.3 mm shell must be tested before anyone promises this as a brick.
