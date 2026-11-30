---
id: blk_gecko_directional_micro_wedge_traction
name: Gecko directional micro-wedge traction tread
organism: Gekkonidae (geckos); setal tread analogue
structure: A skin of small, closely spaced, backward-leaning ribs or pillars over
  the contact face, standing a fraction of a to a few millimetres above the pad body,
  printed in one pass with the pad on an FDM machine or, in the source, in photopolymer
  resin at microscale. The compliant body underneath lets individual features tilt
  and flatten against the surface.
function: Gives high traction and a predictable stick-slip direction while staying
  non-tacky at rest, so the tool can be pressed, dragged and lifted without peeling
  residue off the surface; in the source the target is a gripper or crawler foot that
  holds on rough metal in low gravity.
mechanism: Leaning features act as cantilevers that are easy to deflect with the lean
  and stiff against it, so shear one way is resisted by bending plus increased real
  contact while the opposite way sweeps them flat. Because the load is carried by
  bending of thin walls rather than by a thick pad, contact pressure concentrates
  at the tips even under a small normal preload, which is what makes the traction
  on rough metal disproportionate to the applied force.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Resin-based 3D-printed gecko-inspired tread coupons tested against FEM on rough
  metal surfaces, De 2025 (vat photopolymer implied by 'resin-based'; machine not
  named in the abstract)
actuation:
- passive
- host_jaw
parameters:
- name: rib_pitch
  min: 0.4
  max: 2.0
  unit: mm
  note: 'proposed for the FDM floor: one or two extrusion widths; source reports microscale
    features with no numeric pitch'
- name: rib_height
  min: 0.5
  max: 3.0
  unit: mm
  note: proposed; must exceed the nozzle diameter so tips stay unconstrained by the
    pad body
- name: wedge_lean_angle
  min: 20
  max: 60
  unit: deg
  note: proposed; Hassan 2025 names wedge-shaped/angled structures as the route to
    directional behaviour, but gives no angle
- name: tread_footprint
  min: 25
  max: 80
  unit: mm
  note: 'proposed: covers a fingertip or one finger segment in the wiping stroke direction'
- name: contact_area
  min: 8.06
  max: 103.23
  unit: cm2
  note: area range used for the companion gecko cast skin (Hassan 2025); useful as
    the upper bound for scaling traction
- name: target_substrate_roughness
  min: null
  max: null
  unit: null
  note: source validated on rough metal surfaces; no roughness value in the abstract,
    so a template should sweep the print's own perimeters (0.2 vs 0.4 mm) against
    smooth and brushed targets
- name: directional_anisotropy_ratio
  min: null
  max: null
  unit: null
  note: not reported; this is the measurement that decides whether the lean angle
    is worth printing, so the template should log forward vs backward drag force
references:
- doi: 10.1115/ssdm2025-152355
  arxiv: null
  title: 'Gecko-Inspired Surface Microstructures: Friction Control and Adaptive Design
    for Space Environments'
  year: 2025
  resolved: true
- doi: 10.1002/eng2.70352
  arxiv: null
  title: 'Scalable Gecko‐Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost,
    Directional PDMS System'
  year: 2025
  resolved: true
- doi: 10.1016/j.jdsr.2023.10.005
  arxiv: null
  title: 'From biomimetics to smart materials and 3D technology: Applications in orthodontic
    bonding, debonding, and appliance design or fabrication'
  year: 2023
  resolved: true
tags:
- adhere
- wipe
- conform
- scrape
confidence: 0.6
status: verified
restricted: false
notes: 'Kept separate from the cast-skin card on purpose: it is the same animal but
  a different brick and a different job (traction control for strokes, no normal holding
  force), and it is the geometry an FDM machine can print monolithically. It pairs
  with blk_snake_scale as its coarse-scale sibling and with pad_plain/pad_scales as
  a tread layer; the 50 percent friction reduction of oriented snake-flake textures
  quoted in Eliades 2023 shows the same direction-by-geometry control can also lower
  friction, which a wiping brick sometimes needs. Two cautions: the ASME paper''s
  own evidence is FEM plus traction tests on rough metal in a space-debris-capture
  framing, so no adhesion number or geometry is available from what I could read,
  and its ''resin-based'' print is not FDM, so every dimension above is a proposal
  rather than a source value. Confidence 0.6 reflects that anisotropic traction at
  a 0.4-2 mm pitch is genuinely printable in TPU, while any claim of gecko-like adhesion
  from a directly printed tread would be false.'
provenance:
  query: gecko adhesive 3D printed mould
  seed: s118
  source: s2
  worker: s118
  batch: 1
---

# Gecko directional micro-wedge traction tread

Organism: Gekkonidae (geckos); setal tread analogue.

Structure. A skin of small, closely spaced, backward-leaning ribs or pillars over the contact face, standing a fraction of a to a few millimetres above the pad body, printed in one pass with the pad on an FDM machine or, in the source, in photopolymer resin at microscale. The compliant body underneath lets individual features tilt and flatten against the surface.

Function. Gives high traction and a predictable stick-slip direction while staying non-tacky at rest, so the tool can be pressed, dragged and lifted without peeling residue off the surface; in the source the target is a gripper or crawler foot that holds on rough metal in low gravity.

Mechanism. Leaning features act as cantilevers that are easy to deflect with the lean and stiff against it, so shear one way is resisted by bending plus increased real contact while the opposite way sweeps them flat. Because the load is carried by bending of thin walls rather than by a thick pad, contact pressure concentrates at the tips even under a small normal preload, which is what makes the traction on rough metal disproportionate to the applied force.

Scale: organism 2 to 10 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- Resin-based 3D-printed gecko-inspired tread coupons tested against FEM on rough metal surfaces, De 2025 (vat photopolymer implied by 'resin-based'; machine not named in the abstract)

References:
- Gecko-Inspired Surface Microstructures: Friction Control and Adaptive Design for Space Environments (2025), doi:10.1115/ssdm2025-152355
- Scalable Gecko‐Inspired Adhesives via Diffraction-Grated Molds: A Low-Cost, Directional PDMS System (2025), doi:10.1002/eng2.70352
- From biomimetics to smart materials and 3D technology: Applications in orthodontic bonding, debonding, and appliance design or fabrication (2023), doi:10.1016/j.jdsr.2023.10.005

Notes. Kept separate from the cast-skin card on purpose: it is the same animal but a different brick and a different job (traction control for strokes, no normal holding force), and it is the geometry an FDM machine can print monolithically. It pairs with blk_snake_scale as its coarse-scale sibling and with pad_plain/pad_scales as a tread layer; the 50 percent friction reduction of oriented snake-flake textures quoted in Eliades 2023 shows the same direction-by-geometry control can also lower friction, which a wiping brick sometimes needs. Two cautions: the ASME paper's own evidence is FEM plus traction tests on rough metal in a space-debris-capture framing, so no adhesion number or geometry is available from what I could read, and its 'resin-based' print is not FDM, so every dimension above is a proposal rather than a source value. Confidence 0.6 reflects that anisotropic traction at a 0.4-2 mm pitch is genuinely printable in TPU, while any claim of gecko-like adhesion from a directly printed tread would be false.
