---
id: blk_hinged_microspine_array_in_soft_pad
name: Hinged microspine array in soft pad
organism: caterpillar and cockroach leg spines (Lepidoptera larvae, Blattodea)
structure: A pad insert of individually hinged carriers, each holding one rigid hook
  in a central channel, arranged as two staggered stacked rows of ten spines (four
  upper, six lower). Half of every carrier is left open with anchoring holes that
  the surrounding soft limb material flows into; the exposed half carries the hook.
function: In the insect it lets a small spine catch on surface asperities so the animal
  can stand and climb on vertical and irregular ground without penetrating the surface.
mechanism: Each spine pivots on its own printed hinge, so the array conforms to irregular
  topography and only the spines that meet an asperity load up; the rest stay flat.
  A single limb actuator therefore controls the whole array passively, and the hinge
  plus the anchored half solve the stiffness mismatch between a soft pad and hard
  hooks. The hooks engage asperities in shear, raising traction and grip stability.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- two-row stacked compliant microspine carrier with hinge joint and spine channel,
  TPU Shore 95A, Ervin 2025 (print paused mid-part to insert the rigid spine, then
  resumed)
other_print_evidence:
- motor-tendon soft limb cast in DragonSkin silicone rubber from a mould with channels
  for the printed carriers, Ervin 2025 (casting, not printing)
actuation:
- passive
- tendon
- host_jaw
parameters:
- name: spines_per_array
  min: 10
  max: 10
  unit: count
  note: 'source: one array = 10 microspines'
- name: rows
  min: 2
  max: 2
  unit: count
  note: stacked/staggered rows, 4 upper and 6 lower
- name: spine_contact_angle
  min: null
  max: null
  unit: deg
  note: source states the angle was fixed during testing but the numeric symbol was
    lost in text extraction; sweep 30-60 deg as a template range and treat as unverified
- name: carrier_material_hardness
  min: 95
  max: 95
  unit: Shore A
  note: TPU 95A, single-material carrier
- name: anchored_fraction_of_carrier
  min: 0.5
  max: 0.5
  unit: ratio
  note: half the carrier embedded in the soft body with through-holes, half exposed
- name: hinge_width
  min: 0.8
  max: 2.5
  unit: mm
  note: 'proposal only, not from source: exposed monostrand flexure that survives
    repeated deflection in 95A'
- name: spine_protrusion
  min: 3
  max: 10
  unit: mm
  note: proposal only, scaled to the asperity size of tile grout, brick and textured
    plastic
- name: array_pitch
  min: 4
  max: 10
  unit: mm
  note: proposal only, from the 10-spine two-row layout at fingertip scale
references:
- doi: 10.1109/icra55743.2025.11128855
  arxiv: '2502.12347'
  title: Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft
    Robots in Unstructured Terrain
  year: 2025
  resolved: true
tags:
- conform
- adhere
- lock
- grasp
confidence: 0.8
status: promoted
restricted: false
notes: 'Best printable evidence in this seed: the carrier itself is FDM TPU 95A with
  a pause-and-insert hard hook, which is exactly the recipe for a replaceable conforming
  fingertip insert (TPU pad body, PETG or PLA hooks). Array field experiments gave
  up to 10x planar displacement over the spine-free baseline on concrete, brick, sand
  and tree roots, i.e. engagement improves as the surface gets more uneven. Overlap:
  shares the tip-brick slot with pad_bristle and pad_scales; the hook-and-hinge idea
  is closer to adhesion without vacuum than to a skin pad, and the curator may file
  it under either class - it also answers the brief''s stiffness-mismatch problem
  for embedding hard elements in soft printed parts. bio_scale_mm [0.1, 2.0] mm is
  an order-of-magnitude placeholder for insect leg spines: this source gives no biological
  spine dimension (it cites LEMUR IIB with 250 spines per gripper, no size), so do
  not treat it as a measured value. print_scale_mm chosen as a pad insert that spans
  a finger segment (20 mm) up to a full palm patch (60 mm) holding 10-20 hooks. Fetched
  text contains only arXiv page boilerplate, no instructions.'
provenance:
  query: conformable gripper pad uneven surfaces
  seed: s060
  source: s2
  worker: s060
  batch: 1
---

# Hinged microspine array in soft pad

Organism: caterpillar and cockroach leg spines (Lepidoptera larvae, Blattodea).

Structure. A pad insert of individually hinged carriers, each holding one rigid hook in a central channel, arranged as two staggered stacked rows of ten spines (four upper, six lower). Half of every carrier is left open with anchoring holes that the surrounding soft limb material flows into; the exposed half carries the hook.

Function. In the insect it lets a small spine catch on surface asperities so the animal can stand and climb on vertical and irregular ground without penetrating the surface.

Mechanism. Each spine pivots on its own printed hinge, so the array conforms to irregular topography and only the spines that meet an asperity load up; the rest stay flat. A single limb actuator therefore controls the whole array passively, and the hinge plus the anchored half solve the stiffness mismatch between a soft pad and hard hooks. The hooks engage asperities in shear, raising traction and grip stability.

Scale: organism 0.1 to 2 mm; proposed brick 20 to 60 mm.

FDM evidence:
- two-row stacked compliant microspine carrier with hinge joint and spine channel, TPU Shore 95A, Ervin 2025 (print paused mid-part to insert the rigid spine, then resumed)

Other print evidence (not FDM):
- motor-tendon soft limb cast in DragonSkin silicone rubber from a mould with channels for the printed carriers, Ervin 2025 (casting, not printing)

References:
- Improving Grip Stability Using Passive Compliant Microspine Arrays for Soft Robots in Unstructured Terrain (2025), doi:10.1109/icra55743.2025.11128855

Notes. Best printable evidence in this seed: the carrier itself is FDM TPU 95A with a pause-and-insert hard hook, which is exactly the recipe for a replaceable conforming fingertip insert (TPU pad body, PETG or PLA hooks). Array field experiments gave up to 10x planar displacement over the spine-free baseline on concrete, brick, sand and tree roots, i.e. engagement improves as the surface gets more uneven. Overlap: shares the tip-brick slot with pad_bristle and pad_scales; the hook-and-hinge idea is closer to adhesion without vacuum than to a skin pad, and the curator may file it under either class - it also answers the brief's stiffness-mismatch problem for embedding hard elements in soft printed parts. bio_scale_mm [0.1, 2.0] mm is an order-of-magnitude placeholder for insect leg spines: this source gives no biological spine dimension (it cites LEMUR IIB with 250 spines per gripper, no size), so do not treat it as a measured value. print_scale_mm chosen as a pad insert that spans a finger segment (20 mm) up to a full palm patch (60 mm) holding 10-20 hooks. Fetched text contains only arXiv page boilerplate, no instructions.
