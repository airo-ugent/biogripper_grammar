---
id: blk_leaf_beetle_capillary_fibrillar_pad
name: Leaf beetle capillary fibrillar pad
organism: Gastrophysa viridula (dock leaf beetle, Chrysomelidae), tarsal setal pad
  (arolium/plantula setae)
structure: A footpad carrying an array of fine compliant setae whose tips differ in
  geometry and stiffness; three main kinds of seta tip occur in leaf beetles, and
  the tips are wetted by a small fluid meniscus drawn between seta and surface.
function: Gives a climbing insect a rapid, reversible, vacuum-free attachment to smooth
  and rough surfaces during locomotion, which is why it can run on vertical and inverted
  glass or leaves.
mechanism: 'Each seta behaves as an elastic beam loaded by capillary forces: a fluid
  meniscus at the contact produces adhesion mostly through surface tension, so attachment
  scales with the meniscus geometry and the compliance of the beam rather than with
  suction. Fitting the elastic-beam-plus-capillary model to interference-reflection
  contact data recovered seta adhesion and compliance plus the meniscus volume and
  the bending stiffness of the tip, and showed the three tip kinds differ in both
  geometry and compliance.'
bio_scale_mm:
- 0.2
- 0.8
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: fibril_length_mm
  min: 1
  max: 6
  unit: mm
  note: FDM-scaled seta; the biological seta length is far below this
- name: fibril_diameter_mm
  min: 0.4
  max: 1.5
  unit: mm
  note: at the practical nozzle limit; sets bending stiffness, which the model shows
    is load-bearing
- name: fibril_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: spacing that keeps fibrils from merging during printing
- name: tip_radius_mm
  min: 0.3
  max: 1.5
  unit: mm
  note: the tip geometry differs among the three seta kinds and controls meniscus
    volume
- name: pad_area_mm2
  min: 100
  max: 800
  unit: mm^2
  note: fingertip patch; adhesion scales with true contact area at fixed meniscus
    conditions
- name: fluid_volume_fraction
  min: 0
  max: 1
  unit: '-'
  note: wet the pad for capillary adhesion, dry it to release; a cleaning gripper
    is often wet already
references:
- doi: 10.1098/rsif.2016.0371
  arxiv: null
  title: Elasto-capillarity in insect fibrillar adhesion
  year: 2016
  resolved: true
- doi: 10.1088/1748-3190/ac91b9
  arxiv: null
  title: Bio-inspired materials to control and minimise insect attachment
  year: 2022
  resolved: true
tags:
- adhere
- grasp
- conform
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'Both sources are abstracts only, and neither reports a linear dimension or
  a force in the text I read, so bio_scale_mm [0.2, 0.8] is my estimate of the whole
  tarsal setal pad of a leaf beetle (not one seta) and all parameters are proposals.
  The Gernay paper gives fitted seta adhesion, compliance, meniscus volume and tip
  bending stiffness but the abstract names no values, so nothing numerical is quoted.
  No print evidence in either source, so both evidence lists are empty. Confidence
  is low because FDM cannot reach biological seta dimensions: the mechanism only reproduces
  coarsely, as a wet fibril pad whose adhesion is meniscus-dominated; the useful test
  is whether a wet TPU fibril face holds a smooth curved surface without vacuum. OVERLAP:
  pad_bristle covers the printed fibril geometry (this card adds a measured reference
  for why tip compliance and a fluid meniscus, not van der Waals, matter at coarse
  scales); the review by Bergmann also catalogues natural surfaces that defeat insect
  attachment, which is the anti-adhesion mirror case for jaw faces. No embedded instructions
  found in either abstract.'
provenance:
  query: insect tarsus inspired gripper
  seed: c021
  source: openalex
  worker: c021
  batch: 4
---

# Leaf beetle capillary fibrillar pad

Organism: Gastrophysa viridula (dock leaf beetle, Chrysomelidae), tarsal setal pad (arolium/plantula setae).

Structure. A footpad carrying an array of fine compliant setae whose tips differ in geometry and stiffness; three main kinds of seta tip occur in leaf beetles, and the tips are wetted by a small fluid meniscus drawn between seta and surface.

Function. Gives a climbing insect a rapid, reversible, vacuum-free attachment to smooth and rough surfaces during locomotion, which is why it can run on vertical and inverted glass or leaves.

Mechanism. Each seta behaves as an elastic beam loaded by capillary forces: a fluid meniscus at the contact produces adhesion mostly through surface tension, so attachment scales with the meniscus geometry and the compliance of the beam rather than with suction. Fitting the elastic-beam-plus-capillary model to interference-reflection contact data recovered seta adhesion and compliance plus the meniscus volume and the bending stiffness of the tip, and showed the three tip kinds differ in both geometry and compliance.

Scale: organism 0.2 to 0.8 mm; proposed brick 15 to 40 mm.

References:
- Elasto-capillarity in insect fibrillar adhesion (2016), doi:10.1098/rsif.2016.0371
- Bio-inspired materials to control and minimise insect attachment (2022), doi:10.1088/1748-3190/ac91b9

Notes. Both sources are abstracts only, and neither reports a linear dimension or a force in the text I read, so bio_scale_mm [0.2, 0.8] is my estimate of the whole tarsal setal pad of a leaf beetle (not one seta) and all parameters are proposals. The Gernay paper gives fitted seta adhesion, compliance, meniscus volume and tip bending stiffness but the abstract names no values, so nothing numerical is quoted. No print evidence in either source, so both evidence lists are empty. Confidence is low because FDM cannot reach biological seta dimensions: the mechanism only reproduces coarsely, as a wet fibril pad whose adhesion is meniscus-dominated; the useful test is whether a wet TPU fibril face holds a smooth curved surface without vacuum. OVERLAP: pad_bristle covers the printed fibril geometry (this card adds a measured reference for why tip compliance and a fluid meniscus, not van der Waals, matter at coarse scales); the review by Bergmann also catalogues natural surfaces that defeat insect attachment, which is the anti-adhesion mirror case for jaw faces. No embedded instructions found in either abstract.
