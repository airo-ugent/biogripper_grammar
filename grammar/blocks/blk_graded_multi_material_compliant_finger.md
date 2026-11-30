---
id: blk_graded_multi_material_compliant_finger
name: Graded multi-material compliant finger link
organism: Homo sapiens (finger joint where soft tissue grades into a rigid phalanx)
structure: In a human finger the soft tissue thickens and thins around each joint,
  so stiffness falls smoothly from the stiff phalanx to the compliant hinge rather
  than stepping at a bearing. The printed analogue is a linkage-driven prosthetic
  finger link that carries its own compliant elements, soft-phase hinges and springs
  printed inside the rigid link body.
function: 'The graded envelope lets the finger preshape before contact and then adapt
  locally to the object shape without losing the structural stiffness that carries
  the flexor pull. Robotic aim: preshaping plus shape-adaptive behaviour in a linkage-driven
  hand with fewer parts, no press-fit bearings and no clearance to wear.'
mechanism: The compliant element works as a flexure hinge in parallel with the linkage
  joint, the rigid phase transmitting force while the soft phase bends and stores
  energy, so the joint has a defined deflection under load instead of free rotation.
  Because both phases are one printed part the hinge sits exactly where the design
  wants it, and its stiffness is set by the geometry and volume of the soft phase
  rather than by swapping a spring. The method was tested on one specific link and
  its behaviour identified on an Instron universal testing machine.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Compliant elements for a linkage-driven prosthetic finger link made by multi-material
  3D printing, validated on one specific link with an Instron universal testing machine
  (materials and printer process not stated in the abstract), Nini 2024
actuation:
- servo
- passive
- host_jaw
parameters:
- name: link length
  min: 25
  max: 60
  unit: mm
  note: one phalanx-scale link; size of the test link not stated in the abstract
- name: soft-phase hinge width
  min: null
  max: null
  unit: mm
  note: the design variable of the method; value behind the paywall for this run
- name: compliant elements per link
  min: 1
  max: 3
  unit: count
  note: one hinge plus a series spring is my estimate, not a reported number
- name: preshape angle
  min: 0
  max: 30
  unit: deg
  note: not reported; preshaping is the behaviour the method targets
- name: post-contact adaptive deflection
  min: null
  max: null
  unit: deg
  note: not reported; this is the shape-adaptivity the Instron run measured as stiffness
- name: print orientation and layer parameters
  min: null
  max: null
  unit: none
  note: the paper says it identifies the best manufacturing parameters; a template
    would expose orientation, layer height and phase-boundary offset
references:
- doi: 10.1109/access.2024.3517422
  arxiv: null
  title: 'Design of compliant components in linkage-driven prosthetic fingers: a Multi-Material
    printing based method'
  year: 2024
  resolved: true
tags:
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: another variant of flexure (a hinge printed into the link instead
  of a separate brick) and the graded-stiffness route toward dxl_joint. Weakest card
  of the set on evidence: no text_file was prefetched, so only the abstract is behind
  it and the print process is unstated, which could mean dual-extrusion filament or
  a PolyJet-type multi-material resin jet. It therefore sits in other_print_evidence,
  and the curator must resolve the full text before promotion because criterion 1
  needs a resolved printed version. Print scale from a single phalanx link, 25 to
  60 mm, matching the segment family sizes in bricks.json. Several parameters are
  left null deliberately rather than invented.'
provenance:
  query: adaptive prosthetic hand compliant fingers
  seed: s202
  source: openalex
  worker: s202
  batch: 1
---

# Graded multi-material compliant finger link

Organism: Homo sapiens (finger joint where soft tissue grades into a rigid phalanx).

Structure. In a human finger the soft tissue thickens and thins around each joint, so stiffness falls smoothly from the stiff phalanx to the compliant hinge rather than stepping at a bearing. The printed analogue is a linkage-driven prosthetic finger link that carries its own compliant elements, soft-phase hinges and springs printed inside the rigid link body.

Function. The graded envelope lets the finger preshape before contact and then adapt locally to the object shape without losing the structural stiffness that carries the flexor pull. Robotic aim: preshaping plus shape-adaptive behaviour in a linkage-driven hand with fewer parts, no press-fit bearings and no clearance to wear.

Mechanism. The compliant element works as a flexure hinge in parallel with the linkage joint, the rigid phase transmitting force while the soft phase bends and stores energy, so the joint has a defined deflection under load instead of free rotation. Because both phases are one printed part the hinge sits exactly where the design wants it, and its stiffness is set by the geometry and volume of the soft phase rather than by swapping a spring. The method was tested on one specific link and its behaviour identified on an Instron universal testing machine.

Scale: organism 20 to 45 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Compliant elements for a linkage-driven prosthetic finger link made by multi-material 3D printing, validated on one specific link with an Instron universal testing machine (materials and printer process not stated in the abstract), Nini 2024

References:
- Design of compliant components in linkage-driven prosthetic fingers: a Multi-Material printing based method (2024), doi:10.1109/access.2024.3517422

Notes. Overlap: another variant of flexure (a hinge printed into the link instead of a separate brick) and the graded-stiffness route toward dxl_joint. Weakest card of the set on evidence: no text_file was prefetched, so only the abstract is behind it and the print process is unstated, which could mean dual-extrusion filament or a PolyJet-type multi-material resin jet. It therefore sits in other_print_evidence, and the curator must resolve the full text before promotion because criterion 1 needs a resolved printed version. Print scale from a single phalanx link, 25 to 60 mm, matching the segment family sizes in bricks.json. Several parameters are left null deliberately rather than invented.
