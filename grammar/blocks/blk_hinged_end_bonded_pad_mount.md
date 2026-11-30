---
id: blk_hinged_end_bonded_pad_mount
name: Hinged-end bonded pad mount
organism: None named in source - end boundary condition of an elastomer shear pad
  in an RCC body
structure: The same bonded elastomer-metal column, but only one face is fully bonded
  to its plate while the other face terminates in either a single hinge axis or a
  ball (gimbal) joint, so no end moment can build up at that face.
function: One pad geometry yields two different compliances and a choice of isotropic
  or direction-selective softness, which is how a single printed wrist brick is tuned
  to a tool length and to a wiping stroke direction without redesigning the pad stack.
mechanism: With both ends bonded the pad behaves like a fixed-fixed beam and reaction
  moments appear at both faces, which stiffens it in shear and shortens the remote-centre
  projection. Releasing one end into a hinge removes those reactions, so the same
  pad is softer in shear and projects the compliance centre further out. Because a
  single hinge constrains rotation about one axis only, the lateral deflection differs
  between the two transverse directions (anisotropic softness), whereas a ball-jointed
  end gives equal deflection in every direction.
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 55.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: end_condition
  min: null
  max: null
  unit: configuration
  note: 'Three usages analysed in the read text: both ends bonded; one end bonded
    with the other hinged; one end bonded with the other ball-jointed'
- name: compliance_centre_projection
  min: null
  max: null
  unit: mm
  note: Hinged-end pad gives a longer projection than a fixed-end pad built from the
    same stack; the paper reports the trend, not a ratio
- name: lateral_stiffness_hinged_vs_fixed
  min: null
  max: null
  unit: N/mm
  note: Fixed-end shear stiffness is the larger of the two because of the end reaction
    moments; no numeric ratio in the OCR'd text
- name: directional_deflection_anisotropy
  min: null
  max: null
  unit: null
  note: 'Single hinge: the two lateral deflections differ; ball joint: they are equal.
    The source gives the qualitative split only'
- name: hinge_axis_orientation
  min: 0
  max: 360
  unit: deg
  note: 'Proposed template knob: rotate the hinge axis so the soft direction lies
    across the wiping or scraping stroke'
references:
- doi: 10.5687/iscie.9.383
  arxiv: null
  title: On the Mechanics of Elastomer Shear Pads for Remote Center Compliance (RCC)
  year: 1996
  resolved: true
- doi: 10.1109/robot.1996.503792
  arxiv: null
  title: On the mechanics of elastomer shear pads for remote center compliance (RCC)
  year: 2002
  resolved: true
- doi: 10.1299/jsmec.41.867
  arxiv: null
  title: Development of Variable RCC Using Elastomer Shear Pads.
  year: 1998
  resolved: true
tags:
- conform
- wipe
- scrape
confidence: 0.75
status: verified
restricted: false
notes: 'OVERLAP: the mechanism is a boundary-condition variant of blk_shear_loaded_elastomer_pad_rcc_mount,
  and its isotropic case is what blk_isotropic_circular_periodic_rcc_ring reaches
  with geometry instead of a joint; it adds a new parameter (end condition) with a
  stated direction of effect, which is the cheapest way to get two stiffnesses from
  one printed pad. Closest biological relative in the library is blk_arthropod_arthrodial_membrane_hinge
  (soft membrane between hard plates, directional) but no source here names an organism,
  so no biological claim is made. The whole card comes from the 1996 full text, which
  is OCR of a Japanese-English layout, so the fixed-versus-hinged ordering and the
  anisotropy statement are read from the text around figures 6 to 11; absolute stiffness
  ratios are not recoverable. print_scale_mm 55-90 mm is the hinged carrier plate
  plus pad envelope sized to the iso50 / rm49 flange family; bio_scale_mm repeats
  the engineered pad size and is flagged as an assumption, no organism is involved.'
provenance:
  query: remote center compliance device elastomer shear pad
  seed: t022
  source: openalex
  worker: t022
  batch: 2
---

# Hinged-end bonded pad mount

Organism: None named in source - end boundary condition of an elastomer shear pad in an RCC body.

Structure. The same bonded elastomer-metal column, but only one face is fully bonded to its plate while the other face terminates in either a single hinge axis or a ball (gimbal) joint, so no end moment can build up at that face.

Function. One pad geometry yields two different compliances and a choice of isotropic or direction-selective softness, which is how a single printed wrist brick is tuned to a tool length and to a wiping stroke direction without redesigning the pad stack.

Mechanism. With both ends bonded the pad behaves like a fixed-fixed beam and reaction moments appear at both faces, which stiffens it in shear and shortens the remote-centre projection. Releasing one end into a hinge removes those reactions, so the same pad is softer in shear and projects the compliance centre further out. Because a single hinge constrains rotation about one axis only, the lateral deflection differs between the two transverse directions (anisotropic softness), whereas a ball-jointed end gives equal deflection in every direction.

Scale: organism 20 to 80 mm; proposed brick 55 to 90 mm.

References:
- On the Mechanics of Elastomer Shear Pads for Remote Center Compliance (RCC) (1996), doi:10.5687/iscie.9.383
- On the mechanics of elastomer shear pads for remote center compliance (RCC) (2002), doi:10.1109/robot.1996.503792
- Development of Variable RCC Using Elastomer Shear Pads. (1998), doi:10.1299/jsmec.41.867

Notes. OVERLAP: the mechanism is a boundary-condition variant of blk_shear_loaded_elastomer_pad_rcc_mount, and its isotropic case is what blk_isotropic_circular_periodic_rcc_ring reaches with geometry instead of a joint; it adds a new parameter (end condition) with a stated direction of effect, which is the cheapest way to get two stiffnesses from one printed pad. Closest biological relative in the library is blk_arthropod_arthrodial_membrane_hinge (soft membrane between hard plates, directional) but no source here names an organism, so no biological claim is made. The whole card comes from the 1996 full text, which is OCR of a Japanese-English layout, so the fixed-versus-hinged ordering and the anisotropy statement are read from the text around figures 6 to 11; absolute stiffness ratios are not recoverable. print_scale_mm 55-90 mm is the hinged carrier plate plus pad envelope sized to the iso50 / rm49 flange family; bio_scale_mm repeats the engineered pad size and is flagged as an assumption, no organism is involved.
