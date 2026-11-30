---
id: blk_strain_stiffening_series_elastic_tendon
name: Strain-stiffening series elastic tendon
organism: Carausius morosus (Indian stick insect), middle leg extensor tibiae
structure: 'The series elastic element of the extensor tibiae: the apodeme and tendon
  path lying in series with the 1.41 mm fibres between muscle and femur-tibia joint.
  The abstract reports its behaviour, not its length, so its size is bounded by the
  reported fibre lengths (1.41-2.11 mm) of the muscles it serves.'
function: Transmits fibre force to the joint while stretching, letting the fibres
  shorten and do work against a load that moves only after the element takes up travel,
  and returning part of that energy on the following step.
mechanism: 'Loaded-release step experiments show a non-linear series element characterised
  as a quadratic spring: force rises as a square of extension, so tangent stiffness
  climbs with load. Compliant at small activations, it cushions the joint and absorbs
  length steps; near maximum force it is nearly rigid, so almost none of the contraction
  is lost to element stretch. The same non-linearity is consistent with the force-velocity
  curve bending away from the Hill hyperbola close to isometric maximum force.'
bio_scale_mm:
- 1.41
- 2.11
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: element diameter
  min: 12
  max: 35
  unit: mm
  note: must fit inside a 20-50 mm joint pitch beside an XL330/XC330 body
- name: element thickness in load path
  min: 2
  max: 6
  unit: mm
  note: TPU 95A min wall 0.8 mm; thickness sets the low-end stiffness
- name: tangent stiffness rise ratio
  min: 2
  max: 6
  unit: ratio
  note: stiffness at the top of the travel over stiffness near zero load; a quadratic
    element gives ~2-3, more by geometry (taper, wedge stacking)
- name: deflection at working joint torque
  min: 2
  max: 10
  unit: deg
  note: print target; enough to cushion contact disturbance without eating the curl
    range
- name: non-linearity exponent
  min: 1.5
  max: 2.5
  unit: exponent of force vs extension
  note: source describes a quadratic spring (exponent 2)
- name: material durometer
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A is the batch print set; not a value from the source
references:
- doi: 10.1242/jeb.02729
  arxiv: null
  title: 'The extensor tibiae muscle of the stick insect: biomechanical properties
    of an insect walking leg muscle'
  year: 2007
  resolved: true
tags:
- grasp
- stiffen
- lock
confidence: 0.82
status: verified
restricted: false
notes: 'Overlaps `flexure` (monolithic compliant hinge, sources empty, so a source-card
  candidate) and is the elastic element a `dxl_joint` still lacks; distinct from `return_strip`
  because it sits in series with the drive, not in parallel as an antagonist. Print
  scale 12-35 mm is my choice: the element has to live inside the dxl_joint pitch
  envelope (20-50 mm) next to the servo body, so it is bounded by the brick, not by
  the insect. Progressive (quadratic rather than linear) stiffening is printable in
  TPU 95A by a tapered wedge stack or an annular disc whose thickness falls along
  the load path; that is a plain mechanical argument, no source printed it. Strain-stiffening
  also gives a deflection readout that a Dynamixel position loop can use as a crude
  torque signal at contact. Only the abstract of one paper supports this card: no
  printed evidence, no measured stiffness values at printable scale.'
provenance:
  query: insect leg muscle joint torque
  seed: s176
  source: crossref
  worker: s176
  batch: 1
---

# Strain-stiffening series elastic tendon

Organism: Carausius morosus (Indian stick insect), middle leg extensor tibiae.

Structure. The series elastic element of the extensor tibiae: the apodeme and tendon path lying in series with the 1.41 mm fibres between muscle and femur-tibia joint. The abstract reports its behaviour, not its length, so its size is bounded by the reported fibre lengths (1.41-2.11 mm) of the muscles it serves.

Function. Transmits fibre force to the joint while stretching, letting the fibres shorten and do work against a load that moves only after the element takes up travel, and returning part of that energy on the following step.

Mechanism. Loaded-release step experiments show a non-linear series element characterised as a quadratic spring: force rises as a square of extension, so tangent stiffness climbs with load. Compliant at small activations, it cushions the joint and absorbs length steps; near maximum force it is nearly rigid, so almost none of the contraction is lost to element stretch. The same non-linearity is consistent with the force-velocity curve bending away from the Hill hyperbola close to isometric maximum force.

Scale: organism 1.41 to 2.11 mm; proposed brick 12 to 35 mm.

References:
- The extensor tibiae muscle of the stick insect: biomechanical properties of an insect walking leg muscle (2007), doi:10.1242/jeb.02729

Notes. Overlaps `flexure` (monolithic compliant hinge, sources empty, so a source-card candidate) and is the elastic element a `dxl_joint` still lacks; distinct from `return_strip` because it sits in series with the drive, not in parallel as an antagonist. Print scale 12-35 mm is my choice: the element has to live inside the dxl_joint pitch envelope (20-50 mm) next to the servo body, so it is bounded by the brick, not by the insect. Progressive (quadratic rather than linear) stiffening is printable in TPU 95A by a tapered wedge stack or an annular disc whose thickness falls along the load path; that is a plain mechanical argument, no source printed it. Strain-stiffening also gives a deflection readout that a Dynamixel position loop can use as a crude torque signal at contact. Only the abstract of one paper supports this card: no printed evidence, no measured stiffness values at printable scale.
