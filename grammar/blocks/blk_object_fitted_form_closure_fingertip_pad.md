---
id: blk_object_fitted_form_closure_fingertip_pad
name: Object-fitted form-closure fingertip pad
organism: None reported (automatic fingertip design-and-print pipeline for assembly
  lines; no biological model)
structure: A fingertip pad whose contacting surface is generated from the mesh of
  the part to be handled, by one of two strategies - a projected surface representation
  or a Bezier surface fit - then printed on an automatic production unit and swapped
  onto the gripper without human redesign.
function: It gives an assembly line a matched finger for a new product in a small
  batch, and the pads are evaluated on pick and insertion tasks with three different
  manipulation objects, where the finger must enter a constrained workspace and withdraw
  along an insertion path.
mechanism: 'Form closure rather than friction carries the load: the generated surface
  wraps enough independent faces of the part that a range of admissible contact forces
  still constrains it, so the part cannot rotate out when the arm pushes along an
  insertion path. Because the pad is a fit to a mesh, the same rule produces anything
  from a shallow scoop-under lip to a full cradle, and the pipeline can trade contact
  area against clearance automatically.'
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Automatically generated object-specific fingertips, printed via an automatic production
  unit (filament versus resin not stated in the abstract), Ringwald et al. 2023
actuation:
- host_jaw
- passive
parameters:
- name: surface synthesis strategy
  min: null
  max: null
  unit: null
  note: 'two implemented alternatives: projected surface representation, or Bezier
    surface fitting to the object mesh'
- name: pad envelope
  min: 40
  max: 80
  unit: mm
  note: proposed for a cobot fingertip brick; no dimension in the abstract
- name: fit tolerance to the object mesh
  min: 1
  max: null
  unit: mm
  note: not stated in this source; borrowed from the passive-design pipeline arXiv
    2609.03761, which reserves at least 1 mm for a compliant liner
- name: number of independent contact faces
  min: null
  max: null
  unit: count
  note: form closure needs enough contacts to constrain the part; the abstract gives
    no target count
- name: batch size
  min: 1
  max: null
  unit: parts
  note: aimed at fast, cost-effective small-batch production, i.e. a new printed pad
    per product
references:
- doi: 10.1109/mra.2023.3269404
  arxiv: null
  title: 'Automatic Gripper-Finger Design, Production, and Application: Toward Fast
    and Cost-Effective Small-Batch Production'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2609.03761'
  title: Robot Aware Computational Design of Object Specific Passive Grippers for
    Additive Manufacturing
  year: 2026
  resolved: true
tags:
- grasp
- conform
- reach
- lock
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: pad_plain, blk_conformed_vertebral_endplate_contact_pad, blk_origami_endoskeleton_backed_conforming_pad
  and the caging bricks. Weakest card of the five: paywalled IEEE R&A Magazine with
  no text_file, abstract only, so it carries no geometry, no material, no print process
  and no measured insertion result - treat it as a pointer for the library''s automated-fingertip
  thread, not as a parameter source. Its corner/gap relevance is indirect: a constrained
  insertion path needs a fingertip that cannot rotate out of the gap, which is what
  form closure buys. arXiv 2609.03761 is listed here only as the source of the 1 mm
  liner tolerance; the two papers are alternative answers to the same problem (form-closure
  pad versus passive keyed body).'
provenance:
  query: fingertip wedge insertion under object gripper printed
  seed: c020
  source: s2
  worker: c020
  batch: 2
---

# Object-fitted form-closure fingertip pad

Organism: None reported (automatic fingertip design-and-print pipeline for assembly lines; no biological model).

Structure. A fingertip pad whose contacting surface is generated from the mesh of the part to be handled, by one of two strategies - a projected surface representation or a Bezier surface fit - then printed on an automatic production unit and swapped onto the gripper without human redesign.

Function. It gives an assembly line a matched finger for a new product in a small batch, and the pads are evaluated on pick and insertion tasks with three different manipulation objects, where the finger must enter a constrained workspace and withdraw along an insertion path.

Mechanism. Form closure rather than friction carries the load: the generated surface wraps enough independent faces of the part that a range of admissible contact forces still constrains it, so the part cannot rotate out when the arm pushes along an insertion path. Because the pad is a fit to a mesh, the same rule produces anything from a shallow scoop-under lip to a full cradle, and the pipeline can trade contact area against clearance automatically.

Scale: organism 40 to 80 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Automatically generated object-specific fingertips, printed via an automatic production unit (filament versus resin not stated in the abstract), Ringwald et al. 2023

References:
- Automatic Gripper-Finger Design, Production, and Application: Toward Fast and Cost-Effective Small-Batch Production (2023), doi:10.1109/mra.2023.3269404
- Robot Aware Computational Design of Object Specific Passive Grippers for Additive Manufacturing (2026), arXiv:2609.03761

Notes. OVERLAP: pad_plain, blk_conformed_vertebral_endplate_contact_pad, blk_origami_endoskeleton_backed_conforming_pad and the caging bricks. Weakest card of the five: paywalled IEEE R&A Magazine with no text_file, abstract only, so it carries no geometry, no material, no print process and no measured insertion result - treat it as a pointer for the library's automated-fingertip thread, not as a parameter source. Its corner/gap relevance is indirect: a constrained insertion path needs a fingertip that cannot rotate out of the gap, which is what form closure buys. arXiv 2609.03761 is listed here only as the source of the 1 mm liner tolerance; the two papers are alternative answers to the same problem (form-closure pad versus passive keyed body).
