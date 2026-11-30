---
id: blk_modulus_graded_fingertip_skin_stack
name: Modulus-graded fingertip skin stack
organism: Homo sapiens (human fingertip tissue layers)
structure: 'The modelled stack is six layers: 0.4 mm stratum corneum at 1.0 MPa, 0.1
  mm epidermis at 0.14 MPa, 1.5 mm dermis at 0.08 MPa and a hypodermis pulp at 0.034
  MPa, with a 0.4 mm nail plate at 170 MPa on a 1 MPa nail bed behind the core. The
  soft envelope is 15 mm tall on an 18 mm wide tip, thinning to 2.9 mm at the joint,
  over a bone whose distal section measures 8.6 by 4.2 mm.'
function: The hard thin skin carries the wear and spreads a point load into a broad
  shallow pressure footprint while the soft core supplies nearly all the compliance,
  so the pad flattens onto uneven and curved surfaces without a local pinch. The stiff
  nail behind the core gives it a hard back stop, which limits how deep any indentation
  can go.
mechanism: Dermis and pulp are nearly incompressible at a Poisson ratio of 0.48 and
  the skin above them is roughly 30 times stiffer, so a load is met by membrane stretch
  of the shell plus a wide contact patch rather than a deep dent - a 25 mm plate at
  3 N thins the pad far less than a 4 mm ball at 3 N. Homogeneous fingertip models,
  with one soft-tissue modulus anywhere in the reported 34 to 200 kPa band, could
  not reproduce the measured MRI deformations, and that failure was attributed to
  a soft core wrapped in a harder skin whose phases interact. The practical rule for
  a print is to make the pad two-phase on purpose, a dense or rigid shell over an
  open graded core, instead of a monolithic blob of soft filament.
bio_scale_mm:
- 15.0
- 28.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: skin_modulus_mpa
  min: 1.0
  max: 170.0
  unit: MPa
  note: bio stratum corneum to nail plate; printed as a dense TPU skin or a PETG/PLA
    shell
- name: core_modulus_mpa
  min: 0.034
  max: 0.14
  unit: MPa
  note: bio pulp to epidermis; in FDM only reachable with a lattice or very low infill,
    geometry not given by the sources
- name: skin_thickness_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: bio layer thicknesses
- name: core_thickness_mm
  min: 2.9
  max: 15.0
  unit: mm
  note: bio soft-tissue thickness from the joint to the pad
- name: stiffness_ratio
  min: 8.0
  max: 30.0
  unit: ratio
  note: skin to core modulus ratio implied by the layer table
- name: counterface_size_mm
  min: 4.0
  max: 25.0
  unit: mm
  note: 'the test surfaces: 4 mm hemisphere, 5 mm cylinder, 25 mm square plate; sets
    what the pad must conform to'
- name: normal_force_n
  min: 1.0
  max: 3.0
  unit: N
  note: MRI compression loads
- name: structural_loss_factor
  min: 0.1
  max: 0.11
  unit: dimensionless
  note: damping fitted to measured fingertip impedance
references:
- doi: 10.3390/app11125709
  arxiv: null
  title: Free and Forced Vibration Modes of the Human Fingertip
  year: 2021
  resolved: true
- doi: 10.1299/kikaic.79.1709
  arxiv: null
  title: Mechanical Deformity of the Fingertip and Pulp Measured Using Magnetic Resonance
    Imaging (MRI)
  year: 2013
  resolved: true
- doi: 10.1016/j.mex.2022.101781
  arxiv: null
  title: A methodology to evaluate contact areas and indentations of human fingertips
    based on 3D techniques for haptic purposes
  year: 2022
  resolved: true
- doi: 10.21014/acta_imeko.v6i2.393
  arxiv: null
  title: A preliminary approach to study the behavior of human fingertip at contact
    via experimental test and numerical model
  year: 2017
  resolved: true
tags:
- conform
- wipe
- grasp
- clean
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: again `pad_plain` - this card''s real content is a parameter set
  for a graded-infill tip pad, and the curator may want it folded into the pad_plain
  template rather than promoted as its own brick; it also constrains the pulp-compartment
  card, whose walls sit inside this shell. Confidence is high because a one-material
  TPU print with a dense shell and an open lattice core is ordinary slicing and the
  mechanical argument is plain (criterion 1), but no source printed one: these are
  FE models, MRI and imprint rigs. Logozzo et al.''s ''dough material layer'' over
  a force-sensitive resistor is a measuring device for contact prints, not a gripper
  pad, though their imprint method is the cheapest way to verify a printed pad''s
  contact patch. D''Angelo et al. supply the pressure-contour validation and the strain-limit
  idea. The 34 to 200 kPa band is the number a lattice must hit and none of these
  sources gives a lattice geometry.'
provenance:
  query: human fingertip pulp mechanics contact
  seed: s049
  source: openalex
  worker: s049
  batch: 1
---

# Modulus-graded fingertip skin stack

Organism: Homo sapiens (human fingertip tissue layers).

Structure. The modelled stack is six layers: 0.4 mm stratum corneum at 1.0 MPa, 0.1 mm epidermis at 0.14 MPa, 1.5 mm dermis at 0.08 MPa and a hypodermis pulp at 0.034 MPa, with a 0.4 mm nail plate at 170 MPa on a 1 MPa nail bed behind the core. The soft envelope is 15 mm tall on an 18 mm wide tip, thinning to 2.9 mm at the joint, over a bone whose distal section measures 8.6 by 4.2 mm.

Function. The hard thin skin carries the wear and spreads a point load into a broad shallow pressure footprint while the soft core supplies nearly all the compliance, so the pad flattens onto uneven and curved surfaces without a local pinch. The stiff nail behind the core gives it a hard back stop, which limits how deep any indentation can go.

Mechanism. Dermis and pulp are nearly incompressible at a Poisson ratio of 0.48 and the skin above them is roughly 30 times stiffer, so a load is met by membrane stretch of the shell plus a wide contact patch rather than a deep dent - a 25 mm plate at 3 N thins the pad far less than a 4 mm ball at 3 N. Homogeneous fingertip models, with one soft-tissue modulus anywhere in the reported 34 to 200 kPa band, could not reproduce the measured MRI deformations, and that failure was attributed to a soft core wrapped in a harder skin whose phases interact. The practical rule for a print is to make the pad two-phase on purpose, a dense or rigid shell over an open graded core, instead of a monolithic blob of soft filament.

Scale: organism 15 to 28 mm; proposed brick 20 to 40 mm.

References:
- Free and Forced Vibration Modes of the Human Fingertip (2021), doi:10.3390/app11125709
- Mechanical Deformity of the Fingertip and Pulp Measured Using Magnetic Resonance Imaging (MRI) (2013), doi:10.1299/kikaic.79.1709
- A methodology to evaluate contact areas and indentations of human fingertips based on 3D techniques for haptic purposes (2022), doi:10.1016/j.mex.2022.101781
- A preliminary approach to study the behavior of human fingertip at contact via experimental test and numerical model (2017), doi:10.21014/acta_imeko.v6i2.393

Notes. Overlap: again `pad_plain` - this card's real content is a parameter set for a graded-infill tip pad, and the curator may want it folded into the pad_plain template rather than promoted as its own brick; it also constrains the pulp-compartment card, whose walls sit inside this shell. Confidence is high because a one-material TPU print with a dense shell and an open lattice core is ordinary slicing and the mechanical argument is plain (criterion 1), but no source printed one: these are FE models, MRI and imprint rigs. Logozzo et al.'s 'dough material layer' over a force-sensitive resistor is a measuring device for contact prints, not a gripper pad, though their imprint method is the cheapest way to verify a printed pad's contact patch. D'Angelo et al. supply the pressure-contour validation and the strain-limit idea. The 34 to 200 kPa band is the number a lattice must hit and none of these sources gives a lattice geometry.
