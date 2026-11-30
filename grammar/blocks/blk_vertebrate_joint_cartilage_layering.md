---
id: blk_vertebrate_joint_cartilage_layering
name: Vertebrate joint cartilage layering
organism: Vertebrata (synovial limb joints, abstracted)
structure: A synovial joint stacks two stiff bone ends around a soft cartilage interface,
  so the compliant layer takes the squeeze and shear while the hard parts barely deform.
  Bauer et al. copy that stack inside a single printed part as a rigid-soft-rigid
  layup.
function: In the animal it lets one joint bend about more than one axis, spreads contact
  stress, and keeps bone surfaces from grinding. In the print it makes a working multiaxial
  joint out of one part with no assembly, no fasteners and no supports.
mechanism: The soft layer deforms along axes the stiff shells resist, so a joint with
  more than one DoF is a printed laminate rather than a pin and bore. A single-DoF
  revolute comes from a printed crease lying on the joint axis, and segmented bending
  from bumps combined with creases; both constrain the otherwise continuous deformation
  enough that the whole hand can be modelled as a quasi-rigid URDF chain and optimised
  with rigid-body methods instead of FEM. Because the two filaments elongate differently
  and can delaminate under actuation strain, the material boundary is printed as an
  interlocking, form-closed surface instead of a flat plane.
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence:
- Rigid-soft-rigid layered multiaxial finger joints, NinjaTek Chinchilla Shore 75A
  and Cheetah Shore 95A TPU on a dual-extrusion FDM printer (Flashforge Creator Pro
  2 retrofitted with Flexion extruders), Bauer 2021
- Fingers with reinforced internal tendon channels and dumbbell tendon anchors, FDM
  TPU plus PETG at default settings, Bauer 2021
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: soft-layer hardness
  min: 75
  max: 95
  unit: Shore A
  note: the two commercially available TPU filaments printed; 75A is the cartilage
    analogue, 95A the bone analogue
- name: printed tendon channel diameter
  min: 1
  max: 1
  unit: mm
  note: internal channels printed directly, monofilament fishing line pushed through
    with no support removal or post-processing
- name: extruders required
  min: 2
  max: 2
  unit: count
  note: independent dual extrusion, with per-extruder flow multipliers in the slicer
    - the authors call this essential when the filaments have very different elongation
- name: crease width on joint axis
  min: null
  max: null
  unit: mm
  note: Bauer 2021 describes creases coincident with the joint axis and bumps plus
    creases for segmented deformation, but gives no dimensions
- name: print orientation
  min: null
  max: null
  unit: null
  note: every finger and hand is designed to print lying flat; above a certain footprint-to-height
    ratio soft material deforms under the extruder
- name: material interface
  min: null
  max: null
  unit: null
  note: interlocking form-closed boundary surface; a flat or smooth plane orthogonal
    to the neutral bending plane separates
references:
- doi: null
  arxiv: '2111.01869'
  title: Towards Very Low-Cost Iterative Prototyping for Fully Printable Dexterous
    Soft Robotic Hands
  year: 2021
  resolved: true
tags:
- conform
- grasp
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: a compliant alternative to brick flexure, and the layer that would
  sit between a Dynamixel horn and a printed link to absorb misalignment and load
  off-centre; no existing brick covers rigid-soft-rigid laminates. This is the only
  card in the set whose process is stated as FDM with named filaments and hardnesses,
  so its parameters transfer to a template directly. The source calls the soft layer
  cartilage but reports no animal measurement: bio_scale_mm [8, 30] is my estimate
  for a small mammal or human digit joint, and print_scale_mm [15, 50] is the size
  of one printed knuckle patch on their human-scale soft hand. Actuation list is tendon/passive
  because the printed hand is tendon-driven; servo is included only for the brick-as-joint-coupling
  use this library needs. No embedded instructions in the fetched text.'
provenance:
  query: low-cost dexterous hand
  seed: s162
  source: arxiv
  worker: s162
  batch: 1
---

# Vertebrate joint cartilage layering

Organism: Vertebrata (synovial limb joints, abstracted).

Structure. A synovial joint stacks two stiff bone ends around a soft cartilage interface, so the compliant layer takes the squeeze and shear while the hard parts barely deform. Bauer et al. copy that stack inside a single printed part as a rigid-soft-rigid layup.

Function. In the animal it lets one joint bend about more than one axis, spreads contact stress, and keeps bone surfaces from grinding. In the print it makes a working multiaxial joint out of one part with no assembly, no fasteners and no supports.

Mechanism. The soft layer deforms along axes the stiff shells resist, so a joint with more than one DoF is a printed laminate rather than a pin and bore. A single-DoF revolute comes from a printed crease lying on the joint axis, and segmented bending from bumps combined with creases; both constrain the otherwise continuous deformation enough that the whole hand can be modelled as a quasi-rigid URDF chain and optimised with rigid-body methods instead of FEM. Because the two filaments elongate differently and can delaminate under actuation strain, the material boundary is printed as an interlocking, form-closed surface instead of a flat plane.

Scale: organism 8 to 30 mm; proposed brick 15 to 50 mm.

FDM evidence:
- Rigid-soft-rigid layered multiaxial finger joints, NinjaTek Chinchilla Shore 75A and Cheetah Shore 95A TPU on a dual-extrusion FDM printer (Flashforge Creator Pro 2 retrofitted with Flexion extruders), Bauer 2021
- Fingers with reinforced internal tendon channels and dumbbell tendon anchors, FDM TPU plus PETG at default settings, Bauer 2021

References:
- Towards Very Low-Cost Iterative Prototyping for Fully Printable Dexterous Soft Robotic Hands (2021), arXiv:2111.01869

Notes. Overlap: a compliant alternative to brick flexure, and the layer that would sit between a Dynamixel horn and a printed link to absorb misalignment and load off-centre; no existing brick covers rigid-soft-rigid laminates. This is the only card in the set whose process is stated as FDM with named filaments and hardnesses, so its parameters transfer to a template directly. The source calls the soft layer cartilage but reports no animal measurement: bio_scale_mm [8, 30] is my estimate for a small mammal or human digit joint, and print_scale_mm [15, 50] is the size of one printed knuckle patch on their human-scale soft hand. Actuation list is tendon/passive because the printed hand is tendon-driven; servo is included only for the brick-as-joint-coupling use this library needs. No embedded instructions in the fetched text.
