---
id: blk_over_moulded_through_cell_skin_anchor
name: Over-moulded through-cell skin anchor
organism: 'none (engineered silicone-to-thermoplastic joint; device part: printed
  interlocking cell field keyed through a cast skin)'
structure: A field of small interlocking cells printed as part of a hard thermoplastic
  body and of its mould, into which silicone is cast so the cured skin is keyed through
  the cells. A CAD tool tiles the cells automatically over a product surface and shows
  the theoretical strength of each cell live as the designer changes its parameters.
function: Bonds a soft silicone skin to a hard body where chemical adhesion fails,
  keeping skin-safe, heat-resistant, flexible layers attached to rigid parts. Demonstrated
  on over-moulded products, airtight seals and soft pneumatic actuators; for a gripper
  it moulds a terry or foam wipe layer directly onto a printed tip and lets it be
  renewed by re-casting.
mechanism: Load in tension or peel is carried by silicone keys inside the cells -
  mechanical interference across a quasi-continuous field - rather than by an adhesive
  interface film, so joint strength is a designed quantity set by cell geometry and
  density. The measured bonding strength is more than 5.5 times what a commercially
  available primer achieves. Theoretical cell-strength modelling was combined with
  physical testing, with manufacturability of the printed structure checked as a constraint.
bio_scale_mm:
- 5.0
- 80.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Silicone skin cast onto a 3D-printed mould and a 3D-printed interlocking structure
  (process not stated in the abstract, and a cast part per the brief's rule), Rossing
  2019
actuation:
- passive
parameters:
- name: cell_density
  min: null
  max: null
  unit: cells/cm2
  note: tiled automatically by the source's CAD tool; no pitch in the abstract
- name: cell_depth
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: cell_undercut_shape
  min: null
  max: null
  unit: '-'
  note: the cell must key the silicone against pull-out; shape not in the abstract
- name: skin_thickness
  min: 1
  max: 5
  unit: mm
  note: my proposal for a cast TPU/silicone wipe layer
- name: pad_face_length
  min: 20
  max: 60
  unit: mm
  note: my proposal for a cobot fingertip
- name: joint_strength_vs_primer
  min: 5.5
  max: null
  unit: x
  note: 'source: more than 5.5 times a commercially available primer'
references:
- doi: 10.1016/j.matdes.2019.108254
  arxiv: null
  title: Bonding between silicones and thermoplastics using 3D printed mechanical
    interlocking
  year: 2019
  resolved: true
tags:
- lock
- adhere
- conform
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'Only measured value available to me: bonding strength more than 5.5 times
  that of a commercially available primer. The design-parameter study (cell geometry
  versus bonding strength) is in the paper body, and this hit''s text_file (experiments/scout/batch-04/hits/h017/01.txt)
  contained a JPEG graphical abstract rather than text - unreadable binary - so no
  absolute peel force in N or adhesion pressure in kPa could be read, and no FDM/filament
  wording could be confirmed. bio_scale_mm and the un-noted parameter ranges are my
  proposals; print_scale_mm sized to a 20-60 mm fingertip pad. Overlap: an alternative
  route to pad_core (printed TPU pad over PLA jaw) and pad_plain (foam-TPU pad with
  taped friction skin), and the same glue-free anchoring theme as the double-hook
  card - the difference is that the soft phase is cast in place instead of printed,
  so a worn wipe skin can be re-cast onto the same hard tip. Doubt: the moulded skin
  is silicone rather than filament, so an all-FDM brick should use the double-hook
  card instead; and this hit cannot be re-verified because the fetched text was corrupt.'
provenance:
  query: mechanical interlocking 3D printed hooks
  seed: h017
  source: openalex
  worker: h017
  batch: 4
---

# Over-moulded through-cell skin anchor

Organism: none (engineered silicone-to-thermoplastic joint; device part: printed interlocking cell field keyed through a cast skin).

Structure. A field of small interlocking cells printed as part of a hard thermoplastic body and of its mould, into which silicone is cast so the cured skin is keyed through the cells. A CAD tool tiles the cells automatically over a product surface and shows the theoretical strength of each cell live as the designer changes its parameters.

Function. Bonds a soft silicone skin to a hard body where chemical adhesion fails, keeping skin-safe, heat-resistant, flexible layers attached to rigid parts. Demonstrated on over-moulded products, airtight seals and soft pneumatic actuators; for a gripper it moulds a terry or foam wipe layer directly onto a printed tip and lets it be renewed by re-casting.

Mechanism. Load in tension or peel is carried by silicone keys inside the cells - mechanical interference across a quasi-continuous field - rather than by an adhesive interface film, so joint strength is a designed quantity set by cell geometry and density. The measured bonding strength is more than 5.5 times what a commercially available primer achieves. Theoretical cell-strength modelling was combined with physical testing, with manufacturability of the printed structure checked as a constraint.

Scale: organism 5 to 80 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Silicone skin cast onto a 3D-printed mould and a 3D-printed interlocking structure (process not stated in the abstract, and a cast part per the brief's rule), Rossing 2019

References:
- Bonding between silicones and thermoplastics using 3D printed mechanical interlocking (2019), doi:10.1016/j.matdes.2019.108254

Notes. Only measured value available to me: bonding strength more than 5.5 times that of a commercially available primer. The design-parameter study (cell geometry versus bonding strength) is in the paper body, and this hit's text_file (experiments/scout/batch-04/hits/h017/01.txt) contained a JPEG graphical abstract rather than text - unreadable binary - so no absolute peel force in N or adhesion pressure in kPa could be read, and no FDM/filament wording could be confirmed. bio_scale_mm and the un-noted parameter ranges are my proposals; print_scale_mm sized to a 20-60 mm fingertip pad. Overlap: an alternative route to pad_core (printed TPU pad over PLA jaw) and pad_plain (foam-TPU pad with taped friction skin), and the same glue-free anchoring theme as the double-hook card - the difference is that the soft phase is cast in place instead of printed, so a worn wipe skin can be re-cast onto the same hard tip. Doubt: the moulded skin is silicone rather than filament, so an all-FDM brick should use the double-hook card instead; and this hit cannot be re-verified because the fetched text was corrupt.
