---
id: blk_soft_graded_skin_on_the_arolium
name: Soft graded skin on the arolium
organism: Phasmatodea (stick insects), arolium and euplantulae - Medauroidea extradentata,
  Carausius morosus
structure: 'The contact face of the pad is a thickened mesh of fine flexible cuticle
  fibres with a low degree of sclerotization, laid over a cellular, fluid-bearing
  interior dominated by exocrine cells. The frame around it is harder: the neighbouring
  tarsomere walls and the distal ventral edge of the arolium stain for a higher degree
  of sclerotization.'
function: 'It keeps the contact compliant enough to wet microscopic roughness and
  generate adhesion, while the stiffer frame carries body weight and keeps the deformation
  confined to the surface layer. The same leg splits the job: the pretarsal arolium
  makes adhesion, the tarsal euplantulae make friction.'
mechanism: In vivo atomic force microscopy on the same tarsus shows the arolium has
  a lower effective elastic modulus and a higher work of adhesion than the euplantulae,
  so the soft pad sticks and the firm pad rubs. Both pads are viscoelastic - measured
  modulus and work of adhesion shift with indentation depth and loading velocity -
  so stiffness is not one number but a depth- and rate-dependent gradient. Fluid moving
  through the interior is thought to tune that viscoelasticity, contributing to attachment
  and detachment control.
bio_scale_mm:
- 0.3
- 0.5
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pretarsus width
  min: 0.4
  max: 0.5
  unit: mm
  note: Medauroidea extradentata pretarsus, reported as 500 um wide
- name: pretarsus length
  min: 0.3
  max: 0.4
  unit: mm
  note: reported as 400 um long
- name: face-layer thickness
  min: null
  max: null
  unit: null
  note: described as a thickened fibrous layer but not dimensioned; the 0.2-1.0 um
    figures in the source are section thicknesses, not layer thicknesses
- name: arolium vs euplantula modulus
  min: null
  max: null
  unit: null
  note: the arolium has the LOWER effective elastic modulus and HIGHER work of adhesion;
    the AFM paper reports the ordering, not a usable ratio
- name: printed face infill
  min: 20
  max: 60
  unit: '%'
  note: PROPOSED - soft skin built from infill fraction rather than a second material
- name: printed backing infill
  min: 85
  max: 100
  unit: '%'
  note: PROPOSED - stiff subsurface, the printed stand-in for the sclerotized tarsomere
    walls
- name: printed stiffer perimeter band
  min: 1
  max: 4
  unit: mm
  note: PROPOSED - echoing the higher-sclerotization distal ventral arolium zone at
    the pad edge
- name: printed pad total thickness
  min: 3
  max: 8
  unit: mm
  note: PROPOSED - thick enough to keep the soft skin local to the contact
references:
- doi: 10.3762/bjnano.15.52
  arxiv: null
  title: Comparative analysis of the ultrastructure and adhesive secretion pathways
    of different smooth attachment pads of the stick insect Medauroidea extradentata
    (Phasmatodea)
  year: 2024
  resolved: true
- doi: 10.1002/admi.202500616
  arxiv: null
  title: Comparative Analysis of Mechanical Properties of Arolium and Euplantulae
    in Medauroidea extradentata (Phasmatodea), Using In Vivo Atomic Force Microscopy,
    Supports Functional Specialization of both Types of Attachment Pads
  year: 2025
  resolved: true
- doi: 10.3389/fevo.2018.00069
  arxiv: null
  title: The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects
    (Phasmatodea)
  year: 2018
  resolved: true
tags:
- conform
- adhere
- wipe
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: heavy with the existing stiffness-gradient pad bricks, named in the
  library as Lamellated graded contact stack, Modulus-graded fingertip skin stack,
  Gradient-stiffness frog-pad micropillars, Human finger tri-layer stiffness gradient,
  and pad_plain''s infill_graded_tpu_friction_face. Its new payload is the measured
  adhesion-pad vs friction-pad modulus split on ONE tarsus (in vivo AFM) plus the
  low-sclerotization fibrous mesh, which argues for a two-face brick on one finger:
  sticky face proximally, rubby face distally. NOT CITED: Micromechanics of smooth
  adhesive organs in stick insects (doi 10.1007/s00359-008-0314-6, Scholz, Baumaertner,
  Federle 2008) arrived in the hits file with an EMPTY abstract, so under the reference
  rule it is excluded; its title is the only place in this seed stating that pads
  are anisotropic and softer towards the adhesive surface, so that specific claim
  rests on a title alone and the card is scored on the two citable papers instead.
  FDM EVIDENCE GAP: the infill gradient is our own proposal.'
provenance:
  query: insect smooth adhesive pad arolium
  seed: g019
  source: openalex
  worker: g019
  batch: 3
---

# Soft graded skin on the arolium

Organism: Phasmatodea (stick insects), arolium and euplantulae - Medauroidea extradentata, Carausius morosus.

Structure. The contact face of the pad is a thickened mesh of fine flexible cuticle fibres with a low degree of sclerotization, laid over a cellular, fluid-bearing interior dominated by exocrine cells. The frame around it is harder: the neighbouring tarsomere walls and the distal ventral edge of the arolium stain for a higher degree of sclerotization.

Function. It keeps the contact compliant enough to wet microscopic roughness and generate adhesion, while the stiffer frame carries body weight and keeps the deformation confined to the surface layer. The same leg splits the job: the pretarsal arolium makes adhesion, the tarsal euplantulae make friction.

Mechanism. In vivo atomic force microscopy on the same tarsus shows the arolium has a lower effective elastic modulus and a higher work of adhesion than the euplantulae, so the soft pad sticks and the firm pad rubs. Both pads are viscoelastic - measured modulus and work of adhesion shift with indentation depth and loading velocity - so stiffness is not one number but a depth- and rate-dependent gradient. Fluid moving through the interior is thought to tune that viscoelasticity, contributing to attachment and detachment control.

Scale: organism 0.3 to 0.5 mm; proposed brick 15 to 50 mm.

References:
- Comparative analysis of the ultrastructure and adhesive secretion pathways of different smooth attachment pads of the stick insect Medauroidea extradentata (Phasmatodea) (2024), doi:10.3762/bjnano.15.52
- Comparative Analysis of Mechanical Properties of Arolium and Euplantulae in Medauroidea extradentata (Phasmatodea), Using In Vivo Atomic Force Microscopy, Supports Functional Specialization of both Types of Attachment Pads (2025), doi:10.1002/admi.202500616
- The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects (Phasmatodea) (2018), doi:10.3389/fevo.2018.00069

Notes. OVERLAP: heavy with the existing stiffness-gradient pad bricks, named in the library as Lamellated graded contact stack, Modulus-graded fingertip skin stack, Gradient-stiffness frog-pad micropillars, Human finger tri-layer stiffness gradient, and pad_plain's infill_graded_tpu_friction_face. Its new payload is the measured adhesion-pad vs friction-pad modulus split on ONE tarsus (in vivo AFM) plus the low-sclerotization fibrous mesh, which argues for a two-face brick on one finger: sticky face proximally, rubby face distally. NOT CITED: Micromechanics of smooth adhesive organs in stick insects (doi 10.1007/s00359-008-0314-6, Scholz, Baumaertner, Federle 2008) arrived in the hits file with an EMPTY abstract, so under the reference rule it is excluded; its title is the only place in this seed stating that pads are anisotropic and softer towards the adhesive surface, so that specific claim rests on a title alone and the card is scored on the two citable papers instead. FDM EVIDENCE GAP: the infill gradient is our own proposal.
