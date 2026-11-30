---
id: blk_wet_boundary_friction_pad_face
name: Wet boundary friction pad face
organism: Litoria caerulea (White's tree frog) ventral toe-pad epidermis
structure: Soft pad face subdivided into a regular mosaic of polygonal (65% hexagonal)
  epidermal cells about 10 um across, separated by about 1 um deep channels that drain
  the watery mucus, each cell centre studded with 0.1-0.4 um pegs.
function: Gives the frog high, partly static friction on wet smooth glass while the
  fluid film that makes the pad sticky stays thin enough to break away quickly - attachment
  is strong in shear but the pad is not permanently glued.
mechanism: 'Interference reflection microscopy showed the mucus film over the cell
  centres is only 0-35 nm thick (median 6 nm), often indistinguishable from zero,
  so the epidermis makes near-direct (''dry'') contact and the resistance is boundary
  friction, not lubricated shear: a continuous-film hydrodynamic calculation would
  require a film of about one water layer at the measured shear stress of ~1.1 kPa.
  AFM on the same pads in water found friction coefficients of 0.3-1.1 with no significant
  adhesion, confirming the friction comes from close solid contact rather than from
  capillary pull.'
bio_scale_mm:
- 2.5
- 3.6
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad effective elastic modulus
  min: 0.004
  max: 0.025
  unit: GPa
  note: 4-25 kPa whole pad (Barnes 2011); soft enough to flatten the asperity centres
    and squeeze the film out
- name: interstitial fluid film thickness at contact
  min: 0.0
  max: 35.0
  unit: nm
  note: median 6.0 nm over cell centres, Federle 2006 - the design goal is a drained,
    near-solid contact, not a fluid layer
- name: interstitial fluid viscosity
  min: 1.25
  max: 1.51
  unit: mPa.s
  note: 'pad mucus is barely more viscous than water (1.43 mPa.s mean), so viscosity
    contributes almost nothing: use water/thin lubricant, not a tacky gel'
- name: static shear stress
  min: 1.08
  max: 1.12
  unit: kPa
  note: median at sliding onset 1.08 kPa and still 1.12 kPa 2 min after stopping (Federle
    2006) - i.e. true static friction
- name: applied normal stress
  min: 0.1
  max: 1.0
  unit: mN over a ~1 mm^2 pad
  note: preload ~1 mN, load held at 0.1 mN during sliding (Federle 2006); shear stress
    is set by real contact area, not by load
- name: wet friction coefficient
  min: 0.3
  max: 1.1
  unit: '-'
  note: AFM probes of ~400 nm and ~13 um radius sliding on epithelium in aqueous medium
    (Kappl 2016)
- name: printed asperity pitch
  min: 0.3
  max: 1.5
  unit: mm
  note: my scaling of the 10 um cell / 1 um channel mosaic to the coarsest grid an
    FDM nozzle can hold; keeps drainage, loses the nm film - the honest limit of this
    card
- name: channel fraction of pad face
  min: 0.2
  max: 0.58
  unit: fraction
  note: 20% of projected area is micro-channel network, rising to 58% including nanochannels
    (Langowski 2018 geometric model)
references:
- doi: 10.1098/rsif.2006.0135
  arxiv: null
  title: 'Wet but not slippery: boundary friction in tree frog adhesive toe pads'
  year: 2006
  resolved: true
- doi: 10.1088/1748-3190/11/3/035003
  arxiv: null
  title: Nanoscale friction and adhesion of tree frog toe pads
  year: 2016
  resolved: true
- doi: 10.1007/s00359-011-0658-1
  arxiv: null
  title: Elastic modulus of tree frog adhesive toe pads
  year: 2011
  resolved: true
- doi: 10.1186/s12983-018-0273-x
  arxiv: null
  title: 'Tree frog attachment: mechanisms, challenges, and perspectives'
  year: 2018
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
- grasp
confidence: 0.45
status: verified
restricted: false
notes: Overlaps with blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_wet_capillary_toe_pad,
  blk_dense_nanopillar_carpet_on_frog_pad and 'Elongated pad cells for wet friction'.
  What it adds is (a) Kappl 2016 and Federle 2006 as explicit evidence that the useful
  quantity is FRICTION, not adhesion - mu up to 1.1 wet with no measurable adhesion
  - and (b) hard numbers for the drained film, mucus viscosity and shear stress that
  a template can be checked against. The nm-scale contact is not reproducible in filament;
  a printed pad can only reproduce the drainage geometry and the softness, so this
  card is a design rule ('drain before you shear; keep the interstitial fluid water-thin')
  more than a shape. Confidence 0.45 for that reason. No FDM print in any source.
provenance:
  query: tree frog toe pad friction
  seed: g018
  source: openalex
  worker: g018
  batch: 3
---

# Wet boundary friction pad face

Organism: Litoria caerulea (White's tree frog) ventral toe-pad epidermis.

Structure. Soft pad face subdivided into a regular mosaic of polygonal (65% hexagonal) epidermal cells about 10 um across, separated by about 1 um deep channels that drain the watery mucus, each cell centre studded with 0.1-0.4 um pegs.

Function. Gives the frog high, partly static friction on wet smooth glass while the fluid film that makes the pad sticky stays thin enough to break away quickly - attachment is strong in shear but the pad is not permanently glued.

Mechanism. Interference reflection microscopy showed the mucus film over the cell centres is only 0-35 nm thick (median 6 nm), often indistinguishable from zero, so the epidermis makes near-direct ('dry') contact and the resistance is boundary friction, not lubricated shear: a continuous-film hydrodynamic calculation would require a film of about one water layer at the measured shear stress of ~1.1 kPa. AFM on the same pads in water found friction coefficients of 0.3-1.1 with no significant adhesion, confirming the friction comes from close solid contact rather than from capillary pull.

Scale: organism 2.5 to 3.6 mm; proposed brick 12 to 35 mm.

References:
- Wet but not slippery: boundary friction in tree frog adhesive toe pads (2006), doi:10.1098/rsif.2006.0135
- Nanoscale friction and adhesion of tree frog toe pads (2016), doi:10.1088/1748-3190/11/3/035003
- Elastic modulus of tree frog adhesive toe pads (2011), doi:10.1007/s00359-011-0658-1
- Tree frog attachment: mechanisms, challenges, and perspectives (2018), doi:10.1186/s12983-018-0273-x

Notes. Overlaps with blk_tree_frog_hexagonal_toe_pad_cells, blk_tree_frog_wet_capillary_toe_pad, blk_dense_nanopillar_carpet_on_frog_pad and 'Elongated pad cells for wet friction'. What it adds is (a) Kappl 2016 and Federle 2006 as explicit evidence that the useful quantity is FRICTION, not adhesion - mu up to 1.1 wet with no measurable adhesion - and (b) hard numbers for the drained film, mucus viscosity and shear stress that a template can be checked against. The nm-scale contact is not reproducible in filament; a printed pad can only reproduce the drainage geometry and the softness, so this card is a design rule ('drain before you shear; keep the interstitial fluid water-thin') more than a shape. Confidence 0.45 for that reason. No FDM print in any source.
