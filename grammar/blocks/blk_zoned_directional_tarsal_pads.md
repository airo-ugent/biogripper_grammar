---
id: blk_zoned_directional_tarsal_pads
name: Zoned directional tarsal pads
organism: Coleoptera (beetles with three fibrillar tarsal adhesive pads per leg; ladybird
  and leaf beetle corroboration)
structure: Each tarsus bears several separate fibrillar pads - distal, middle, proximal
  - built from the same cuticle (calculated setal modulus 5-16 GPa) but with different
  seta diameters, so distal arrays are significantly softer than middle and proximal
  ones. The setae are angled and anisotropically arranged (in the pine sawyer they
  face inward across bilobed tarsomeres), and male leaf beetles add discoid setal
  terminals that females lack.
function: 'Division of labour during climbing: legs above the body centre of gravity
  pull with the soft distal pads, which give higher adhesion and friction on rough
  substrates, while legs below it push with the stiff proximal pads, which carry larger
  pushing forces; males'' proximal pads are less direction dependent and grip a mate''s
  elytra for bonds lasting minutes to hours.'
mechanism: 'Array stiffness is tuned by bristle diameter rather than by material,
  so a soft zone conforms and grabs while a stiff zone resists buckling under compression.
  Adhesion is shear-directional: loading toward the body recruits contact and strengthens
  the joint, reverse shear peels it from the trailing edge with little energy, which
  makes attachment switchable by pull direction alone. Because the pads differ in
  stiffness and directionality, one tarsus can hold, push and release without any
  active element.'
bio_scale_mm:
- 0.76
- 1.26
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: pads_per_tarsus
  min: 2
  max: 3
  unit: count
  note: distinct distal, middle and proximal fibrillar zones on one tarsus
- name: seta_length_um
  min: 50
  max: 80
  unit: um
  note: ladybird adhesive setae; length grows toward the distal pad
- name: seta_cuticle_youngs_modulus_GPa
  min: 5
  max: 16
  unit: GPa
  note: material property, essentially constant across pads, so stiffness zoning must
    come from geometry
- name: printed_bristle_diameter_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: my scaling; the knob that reproduces soft and stiff zones in one single-material
    print
- name: printed_zone_width_mm
  min: 6
  max: 20
  unit: mm
  note: 'my choice: 2-3 diameter zones along a 30-60 mm fingertip pad'
- name: bristle_inclination_deg
  min: 10
  max: 35
  unit: deg
  note: no value in the texts I read; inclination is what makes the array directional,
    so sweep it in a template
- name: reverse_peel_release
  min: null
  max: null
  unit: null
  note: 'boolean design lever: approach from the sticky side, leave by peeling toward
    the free side'
- name: safety_factor
  min: 30
  max: 45
  unit: body weights
  note: female and male leaf-beetle pull-off on elytra; 32 for male pine sawyer traction
    on a rod
references:
- doi: 10.1242/jeb.030551
  arxiv: null
  title: 'Division of labour and sex differences between fibrillar, tarsal adhesive
    pads in beetles: effective elastic modulus and attachment performance'
  year: 2009
  resolved: true
- doi: 10.1098/rsos.171108
  arxiv: null
  title: How tight are beetle hugs? Attachment in mating leaf beetles
  year: 2017
  resolved: true
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
- doi: 10.1186/s40851-017-0076-5
  arxiv: null
  title: 'Strongest grip on the rod: tarsal morphology and attachment of Japanese
    pine sawyer beetles'
  year: 2017
  resolved: true
tags:
- adhere
- conform
- lock
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Overlaps pad_scales (snake ventral scales, anisotropic friction): it adds
  a fibrillar route to the same direction-dependence plus a second, independent knob,
  stiffness zoning by bristle diameter within one print, which the scale brick cannot
  do. Also overlaps pad_bristle in geometry. Actuation ''other'' means the grip and
  release switch is produced by the approach and withdraw trajectory, not by an actuator.
  Doubt: the Bullock and Federle 2009 abstract gives effective stiffness only qualitatively
  (distal softer) and reports no array modulus values; setal diameters and inclinations
  are not quantified in what I read, so the inclination range above is my proposal,
  not a source figure. bio_scale_mm follows the tarsomere-scale pads (Voigt 2017 numbers).'
provenance:
  query: beetle tarsal setae attachment
  seed: s115
  source: openalex
  worker: s115
  batch: 1
---

# Zoned directional tarsal pads

Organism: Coleoptera (beetles with three fibrillar tarsal adhesive pads per leg; ladybird and leaf beetle corroboration).

Structure. Each tarsus bears several separate fibrillar pads - distal, middle, proximal - built from the same cuticle (calculated setal modulus 5-16 GPa) but with different seta diameters, so distal arrays are significantly softer than middle and proximal ones. The setae are angled and anisotropically arranged (in the pine sawyer they face inward across bilobed tarsomeres), and male leaf beetles add discoid setal terminals that females lack.

Function. Division of labour during climbing: legs above the body centre of gravity pull with the soft distal pads, which give higher adhesion and friction on rough substrates, while legs below it push with the stiff proximal pads, which carry larger pushing forces; males' proximal pads are less direction dependent and grip a mate's elytra for bonds lasting minutes to hours.

Mechanism. Array stiffness is tuned by bristle diameter rather than by material, so a soft zone conforms and grabs while a stiff zone resists buckling under compression. Adhesion is shear-directional: loading toward the body recruits contact and strengthens the joint, reverse shear peels it from the trailing edge with little energy, which makes attachment switchable by pull direction alone. Because the pads differ in stiffness and directionality, one tarsus can hold, push and release without any active element.

Scale: organism 0.76 to 1.26 mm; proposed brick 30 to 60 mm.

References:
- Division of labour and sex differences between fibrillar, tarsal adhesive pads in beetles: effective elastic modulus and attachment performance (2009), doi:10.1242/jeb.030551
- How tight are beetle hugs? Attachment in mating leaf beetles (2017), doi:10.1098/rsos.171108
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9
- Strongest grip on the rod: tarsal morphology and attachment of Japanese pine sawyer beetles (2017), doi:10.1186/s40851-017-0076-5

Notes. Overlaps pad_scales (snake ventral scales, anisotropic friction): it adds a fibrillar route to the same direction-dependence plus a second, independent knob, stiffness zoning by bristle diameter within one print, which the scale brick cannot do. Also overlaps pad_bristle in geometry. Actuation 'other' means the grip and release switch is produced by the approach and withdraw trajectory, not by an actuator. Doubt: the Bullock and Federle 2009 abstract gives effective stiffness only qualitatively (distal softer) and reports no array modulus values; setal diameters and inclinations are not quantified in what I read, so the inclination range above is my proposal, not a source figure. bio_scale_mm follows the tarsomere-scale pads (Voigt 2017 numbers).
