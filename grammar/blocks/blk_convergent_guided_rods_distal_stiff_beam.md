---
id: blk_convergent_guided_rods_distal_stiff_beam
name: Convergent guided rods distal-stiff beam
organism: None (engineered structural primitive for continuum robots; the source names
  no organism)
structure: A beam-like continuum member of three slender rods running side by side
  - two parallel and one convergent - held in registration by guide disks spaced along
  the span so the rods cannot splay apart or slide freely relative to one another.
  Nothing changes material along the member and nothing is switched; the stiffness
  profile is entirely rod layout plus disk constraint.
function: Keeps a tool tip where it was commanded while the middle of the member stays
  compliant. Continuum arms lose distal posture under external load, and this primitive
  gives safety near the mount and rigidity at the contact in one passive piece, with
  no actuation, locking or vacuum to supply or control.
mechanism: 'Because the third rod converges on its neighbours, any bend that would
  grow or shrink the span has to change the relative length or position of the rods;
  the guide disks block that relative motion, which is the geometric coupling the
  source says suppresses deformation modes and preserves distal posture (the mode-by-mode
  reasoning here is my reading of the abstract, not a derivation the paper gives me).
  The result is a strong stiffness gradient made by geometry: the reported experiments
  give a distal stiffness 12 times the centre stiffness, about 100 times a conventional
  cantilever beam of the same envelope, achieved without active stiffness modulation.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: rods per member
  min: 3
  max: 3
  unit: count
  note: two parallel plus one convergent, per the abstract
- name: distal-to-centre stiffness ratio
  min: 12
  max: 12
  unit: ratio
  note: measured, reported in the abstract; the number a template is tuned to reproduce
- name: gain over plain cantilever
  min: 100
  max: 100
  unit: x
  note: approximate factor the abstract gives for distal stiffness against a conventional
    cantilever beam
- name: guide disks per member
  min: null
  max: null
  unit: count
  note: not in the abstract; the sibling hit 2303.00891 uses 20 equally spaced spacer
    disks across two bending segments of a tendon-driven robot, so a disk stack of
    that density is physically workable at our scale
- name: disk spacing
  min: null
  max: null
  unit: mm
  note: not reported; the knob a template would sweep to trade stroke against distal
    stiffness
- name: convergent rod angle
  min: null
  max: null
  unit: deg
  note: not reported; sets how strongly the deformation modes couple, so it is the
    parameter worth scanning first
- name: rod diameter
  min: 2
  max: 4
  unit: mm
  note: my proposal for printed rods or filament rods through printed disks, not a
    source value
- name: member length
  min: 60
  max: 120
  unit: mm
  note: 'my proposal: a wrist-to-tip member that still reaches a bowl wall or an inside
    corner; the abstract gives no absolute size'
references:
- doi: null
  arxiv: '2604.01490'
  title: Distal-Stable Beam for Continuum Robots
  year: 2026
  resolved: true
- doi: 10.1109/lra.2023.3346271
  arxiv: '2303.00891'
  title: 'MoSS: Monocular Shape Sensing for Continuum Robots'
  year: 2023
  resolved: true
tags:
- reach
- stiffen
- conform
- wipe
confidence: 0.42
status: verified
restricted: false
notes: 'Overlap: the stiffness-gradient cluster - blk_stiffness_graded_ovipositor_shaft,
  blk_elephant_trunk_graded_stiffness_sections, blk_regional_neck_flexibility_gradient,
  blk_human_finger_tri_layer_stiffness and the return_strip brick blk_graded_restoring_stiffness_along_the
  - all grade stiffness by material, wall thickness or tissue layering, and blk_intervertebral,
  blk_jamming_string and blk_bird_tendon_lock switch stiffness by locking. This card''s
  distinct content is a gradient produced purely by three-rod layout and guide disks:
  passive, unpowered, no vacuum path and no strain-limiting layer, which is exactly
  the combination the wrist family lacks. Also distinct from blk_nested_precurved_tube_variable_curvature
  (open chain, curvature changed by rotating tubes) and from blk_shear_loaded_elastomer_pad_rcc_mount
  (compliance in shear pads, no distal rigidity). Evidence limits: this hit has no
  text_file, so it is abstract-only; both ratios are the paper''s own experimental
  claims, no absolute dimension, material or print process is available to me, hence
  the nulls and a confidence that reflects printability rather than evidence. 2303.00891
  is cited here only for the guide-disk precedent (I read its abstract and grepped
  its extracted text: two identical bending segments with 20 equally distributed spacer
  disks routing tendons on a super-elastic Nitinol backbone) - there the disks route
  tendons, not constrain rods, and no print is reported, so it supports disk density
  and manufacturability, not this mechanism. Relevance to the task set: wiping a concave
  bowl or pushing a brush into a gap needs a compliant mount and a tip that does not
  wander, and a 60-120 mm version doubles as a slender probe for the corner-and-gap
  class; that is why the tags carry reach. Practical risk for a printed copy: the
  rods must slide or at least register in the disk holes, so printed hole clearance
  and disk-face friction become the tuning parameters - I would start around 0.2 to
  0.4 mm diametral clearance, my estimate and not from any source. No instructions
  embedded in any fetched text for this card; the hits file is plain bibliographic
  JSON and 02.txt carries only the harness banner. restricted false.'
provenance:
  query: parallel continuum robot
  seed: r159
  source: arxiv
  worker: r159
  batch: 2
---

# Convergent guided rods distal-stiff beam

Organism: None (engineered structural primitive for continuum robots; the source names no organism).

Structure. A beam-like continuum member of three slender rods running side by side - two parallel and one convergent - held in registration by guide disks spaced along the span so the rods cannot splay apart or slide freely relative to one another. Nothing changes material along the member and nothing is switched; the stiffness profile is entirely rod layout plus disk constraint.

Function. Keeps a tool tip where it was commanded while the middle of the member stays compliant. Continuum arms lose distal posture under external load, and this primitive gives safety near the mount and rigidity at the contact in one passive piece, with no actuation, locking or vacuum to supply or control.

Mechanism. Because the third rod converges on its neighbours, any bend that would grow or shrink the span has to change the relative length or position of the rods; the guide disks block that relative motion, which is the geometric coupling the source says suppresses deformation modes and preserves distal posture (the mode-by-mode reasoning here is my reading of the abstract, not a derivation the paper gives me). The result is a strong stiffness gradient made by geometry: the reported experiments give a distal stiffness 12 times the centre stiffness, about 100 times a conventional cantilever beam of the same envelope, achieved without active stiffness modulation.

Scale: organism 0 to 0 mm; proposed brick 60 to 120 mm.

References:
- Distal-Stable Beam for Continuum Robots (2026), arXiv:2604.01490
- MoSS: Monocular Shape Sensing for Continuum Robots (2023), doi:10.1109/lra.2023.3346271

Notes. Overlap: the stiffness-gradient cluster - blk_stiffness_graded_ovipositor_shaft, blk_elephant_trunk_graded_stiffness_sections, blk_regional_neck_flexibility_gradient, blk_human_finger_tri_layer_stiffness and the return_strip brick blk_graded_restoring_stiffness_along_the - all grade stiffness by material, wall thickness or tissue layering, and blk_intervertebral, blk_jamming_string and blk_bird_tendon_lock switch stiffness by locking. This card's distinct content is a gradient produced purely by three-rod layout and guide disks: passive, unpowered, no vacuum path and no strain-limiting layer, which is exactly the combination the wrist family lacks. Also distinct from blk_nested_precurved_tube_variable_curvature (open chain, curvature changed by rotating tubes) and from blk_shear_loaded_elastomer_pad_rcc_mount (compliance in shear pads, no distal rigidity). Evidence limits: this hit has no text_file, so it is abstract-only; both ratios are the paper's own experimental claims, no absolute dimension, material or print process is available to me, hence the nulls and a confidence that reflects printability rather than evidence. 2303.00891 is cited here only for the guide-disk precedent (I read its abstract and grepped its extracted text: two identical bending segments with 20 equally distributed spacer disks routing tendons on a super-elastic Nitinol backbone) - there the disks route tendons, not constrain rods, and no print is reported, so it supports disk density and manufacturability, not this mechanism. Relevance to the task set: wiping a concave bowl or pushing a brush into a gap needs a compliant mount and a tip that does not wander, and a 60-120 mm version doubles as a slender probe for the corner-and-gap class; that is why the tags carry reach. Practical risk for a printed copy: the rods must slide or at least register in the disk holes, so printed hole clearance and disk-face friction become the tuning parameters - I would start around 0.2 to 0.4 mm diametral clearance, my estimate and not from any source. No instructions embedded in any fetched text for this card; the hits file is plain bibliographic JSON and 02.txt carries only the harness banner. restricted false.
