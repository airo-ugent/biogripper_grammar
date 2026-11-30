---
id: blk_lamellated_graded_contact_stack
name: Lamellated graded contact stack
organism: Homo sapiens (lamellated capsule of fast-adapting digit mechanoreceptors)
structure: In glabrous skin the rapidly adapting receptors are wrapped in concentric
  lamellae, a stack of soft shells whose successive layers stiffen and shear against
  each other. The engineered analogue in the seed hit is a five-layer stack of conductive
  foam sheets, each 2 mm thick, with footprints shrinking from 45 x 45 mm to 9 x 45
  mm in 9 mm steps, opposed to a 0.5 mm porous ePTFE film inside a 40 x 40 mm sandwich.
function: The capsule passes a sudden indentation to the nerve ending and blocks a
  sustained one, so the receptor signals contact events rather than hold force; the
  built stack reports a continuous static channel and a transient dynamic channel
  from one passive interface, with high sensitivity only below about 1.8 kPa. In a
  gripper pad it separates 'just touched' from 'how hard' during wiping contact.
mechanism: 'Each layer carries a built-in separation gap, so a light load closes only
  the widest outer layers and successive layers are recruited as force rises, giving
  a stepped force-displacement curve and a multi-region sensitivity profile. Microscale
  separation across the porous film sustains the static signal while large-scale separation
  of whole layers produces the transient one. Printed as a graded-density TPU wall
  the same geometry is a mechanical compliance ramp with no electronics: soft at first
  touch, progressively stiff under a held load.'
bio_scale_mm:
- 0.5
- 4.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: number of stacked layers
  min: 3
  max: 5
  unit: count
  note: source builds 5; 3 keeps a printed graded version simple
- name: layer thickness
  min: 1
  max: 2
  unit: mm
  note: gradient layers are 2 mm each; the adhesive conductive sponge sheet is 1 mm
- name: layer footprint
  min: 9
  max: 45
  unit: mm
  note: footprints 45, 36, 27, 18 and 9 mm against a constant 45 mm width
- name: lateral step per layer
  min: 9
  max: 9
  unit: mm
  note: uniform shrink in one axis, which is what creates the progressive contact
    order
- name: counterface film thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: ePTFE film; a printed skin of comparable gauge would carry the same role
- name: interlayer spacing (built-in gap)
  min: null
  max: null
  unit: mm
  note: set by an elastic sponge interlayer whose thickness the source does not report;
    this is the key template parameter
- name: static pressure window
  min: 0.6
  max: 27.5
  unit: kPa
  note: range over which the three static sensitivity regimes were measured
references:
- doi: null
  arxiv: '2505.24645'
  title: Intrinsic static/dynamic triboelectric pressure sensor for continuous and
    event-triggered control
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'No print evidence of any kind: the device is assembled from commercial adhesive
  conductive sponge, ePTFE film, aluminium foil and acrylic sheets, so both evidence
  lists are empty by rule. Biology is general anatomy stated as background - the seed
  hit only says its sensors are ''inspired by human mechanoreceptors'' and names no
  corpuscle, so promotion criterion 4 (resolved reference for the mechanism itself)
  is NOT satisfied by this card and needs a biology seed. My claim is only that a
  graded layer stack with built-in gaps reproduces the progressive-contact mechanics;
  the triboelectric sensing itself is not reproducible in plain FDM. Expected merge:
  seeds s051 (soft fingertip lattice 3D printed TPU), s058 (lattice soft fingertip)
  and s060 (conformable gripper pad) should return the same idea with print evidence;
  the value here is the concrete 1-2 mm layer geometry. Overlaps existing pad_plain
  and pad_pocket as a wall-geometry variant.'
provenance:
  query: sponge grasping
  seed: s181
  source: arxiv
  worker: s181
  batch: 1
---

# Lamellated graded contact stack

Organism: Homo sapiens (lamellated capsule of fast-adapting digit mechanoreceptors).

Structure. In glabrous skin the rapidly adapting receptors are wrapped in concentric lamellae, a stack of soft shells whose successive layers stiffen and shear against each other. The engineered analogue in the seed hit is a five-layer stack of conductive foam sheets, each 2 mm thick, with footprints shrinking from 45 x 45 mm to 9 x 45 mm in 9 mm steps, opposed to a 0.5 mm porous ePTFE film inside a 40 x 40 mm sandwich.

Function. The capsule passes a sudden indentation to the nerve ending and blocks a sustained one, so the receptor signals contact events rather than hold force; the built stack reports a continuous static channel and a transient dynamic channel from one passive interface, with high sensitivity only below about 1.8 kPa. In a gripper pad it separates 'just touched' from 'how hard' during wiping contact.

Mechanism. Each layer carries a built-in separation gap, so a light load closes only the widest outer layers and successive layers are recruited as force rises, giving a stepped force-displacement curve and a multi-region sensitivity profile. Microscale separation across the porous film sustains the static signal while large-scale separation of whole layers produces the transient one. Printed as a graded-density TPU wall the same geometry is a mechanical compliance ramp with no electronics: soft at first touch, progressively stiff under a held load.

Scale: organism 0.5 to 4 mm; proposed brick 20 to 45 mm.

References:
- Intrinsic static/dynamic triboelectric pressure sensor for continuous and event-triggered control (2025), arXiv:2505.24645

Notes. No print evidence of any kind: the device is assembled from commercial adhesive conductive sponge, ePTFE film, aluminium foil and acrylic sheets, so both evidence lists are empty by rule. Biology is general anatomy stated as background - the seed hit only says its sensors are 'inspired by human mechanoreceptors' and names no corpuscle, so promotion criterion 4 (resolved reference for the mechanism itself) is NOT satisfied by this card and needs a biology seed. My claim is only that a graded layer stack with built-in gaps reproduces the progressive-contact mechanics; the triboelectric sensing itself is not reproducible in plain FDM. Expected merge: seeds s051 (soft fingertip lattice 3D printed TPU), s058 (lattice soft fingertip) and s060 (conformable gripper pad) should return the same idea with print evidence; the value here is the concrete 1-2 mm layer geometry. Overlaps existing pad_plain and pad_pocket as a wall-geometry variant.
