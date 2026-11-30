---
id: blk_knobs_in_holes_interface_entanglement
name: Knobs-in-holes interface entanglement
organism: none, printed coiled-coil and domain-swapped protein interface models
structure: Crick's knobs-into-holes packing, where a side chain of one helix sits
  in a hole made by four side chains of the partner, printed as solid male and female
  surface pairs. Modified forms of the same packing are named leucine zipper, jigsaw
  puzzle and peptide Velcro, and the domain-swapped interfaces come from circular
  permutation of the chain.
function: In the protein these packs contribute to oligomer stability on top of non-covalent
  attraction. In the printed model they let the geometric part of that holding force
  be measured on its own, with attractive chemistry absent.
mechanism: 'Separating two printed interfaces requires the knobs to travel back out
  along the packing axis, so the geometry is itself an energy barrier. Coiled-coil
  interfaces dissociated with little energy, meaning shallow knobs resting in holes
  give minimal steric entanglement, while domain-swapped interfaces entangled extensively
  and kinetically trapped the parts. The design rule for a printed hook face follows
  directly: a stud sitting in a dimple adds almost nothing, a hook that closes around
  a strut or through a loop adds a lot.'
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Coiled-coil and domain-swapped protein interface models, 3D printed with the process
  unstated in the abstract, Blaber 2022
actuation:
- passive
parameters:
- name: interlock_feature_size
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed printable knob or hook stud; the source gives no dimensions
- name: wrap_fraction_of_strut
  min: 0.5
  max: 1.0
  unit: '-'
  note: 'proposed: how far a printed hook must close around a core strut before pull-out
    stops being free'
- name: engage_count
  min: 20
  max: 100
  unit: per cm^2
  note: proposed hook density on a fingertip face
- name: pullout_axis_tilt
  min: 0
  max: 90
  unit: deg
  note: proposed; circular permutation changes whether the strand can pull straight
    free, i.e. directional detachability
references:
- doi: 10.1007/s42485-022-00099-w
  arxiv: null
  title: Evaluation of steric entanglement in coiled-coil and domain-swapped protein
    interfaces using 3D printed models
  year: 2022
  resolved: true
tags:
- lock
- adhere
- capture
confidence: 0.4
status: verified
restricted: false
notes: 'OVERLAP: it is the design rule behind intervertebral (brittle-star boss-and-recess
  lock) and the hook cassettes in pad_microspine, and behind the hook face in the
  first card of this seed; it restates no brick, it argues why shallow dimples fail
  and full encirclement holds. Only the abstract was available for this hit (no text_file),
  so no force, energy or dimension is quoted, and both bio_scale_mm [0.5, 5.0] and
  print_scale_mm [30, 80] mm are proposals for a printed engagement patch on a fingertip,
  not source values. Confidence is low for that reason: the paper is evidence about
  interlock geometry, not about a printed gripper part. The process is not named,
  so the print goes in other_print_evidence and no FDM claim is made.'
provenance:
  query: 3D printed Velcro
  seed: h007
  source: openalex
  worker: h007
  batch: 4
---

# Knobs-in-holes interface entanglement

Organism: none, printed coiled-coil and domain-swapped protein interface models.

Structure. Crick's knobs-into-holes packing, where a side chain of one helix sits in a hole made by four side chains of the partner, printed as solid male and female surface pairs. Modified forms of the same packing are named leucine zipper, jigsaw puzzle and peptide Velcro, and the domain-swapped interfaces come from circular permutation of the chain.

Function. In the protein these packs contribute to oligomer stability on top of non-covalent attraction. In the printed model they let the geometric part of that holding force be measured on its own, with attractive chemistry absent.

Mechanism. Separating two printed interfaces requires the knobs to travel back out along the packing axis, so the geometry is itself an energy barrier. Coiled-coil interfaces dissociated with little energy, meaning shallow knobs resting in holes give minimal steric entanglement, while domain-swapped interfaces entangled extensively and kinetically trapped the parts. The design rule for a printed hook face follows directly: a stud sitting in a dimple adds almost nothing, a hook that closes around a strut or through a loop adds a lot.

Scale: organism 0.5 to 5 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- Coiled-coil and domain-swapped protein interface models, 3D printed with the process unstated in the abstract, Blaber 2022

References:
- Evaluation of steric entanglement in coiled-coil and domain-swapped protein interfaces using 3D printed models (2022), doi:10.1007/s42485-022-00099-w

Notes. OVERLAP: it is the design rule behind intervertebral (brittle-star boss-and-recess lock) and the hook cassettes in pad_microspine, and behind the hook face in the first card of this seed; it restates no brick, it argues why shallow dimples fail and full encirclement holds. Only the abstract was available for this hit (no text_file), so no force, energy or dimension is quoted, and both bio_scale_mm [0.5, 5.0] and print_scale_mm [30, 80] mm are proposals for a printed engagement patch on a fingertip, not source values. Confidence is low for that reason: the paper is evidence about interlock geometry, not about a printed gripper part. The process is not named, so the print goes in other_print_evidence and no FDM claim is made.
