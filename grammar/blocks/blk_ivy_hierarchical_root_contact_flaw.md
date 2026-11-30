---
id: blk_ivy_hierarchical_root_contact_flaw
name: Ivy hierarchical root contact, flaw tolerance
organism: Hedera helix (English ivy) - stem/root/rootlet/hair/pad branching hierarchy
structure: Four or five nested scales between the stem and the surface - stem, millimetre
  roots, rootlets, sub-millimetre hairs and their bonded pads - each level slender
  enough to bend on its own.
function: Holds a large climbing stem onto a large, rough and curved surface using
  only microscopic bonded areas, and stops one small debonding event from unzipping
  the rest.
mechanism: 'Each level of the hierarchy makes the next contact front smaller and the
  local compliance higher, so the load sits on many independent small contacts instead
  of on one crack. The model lever is the ratio of elastic deformation to the range
  of the adhesive forces (the Maugis number): large compliant tips go crack-like with
  a singular contact edge and peel easily, while small or stiff ones become flaw-insensitive.
  The gecko solves this with micrometre spatulae; the plant''s contacts are orders
  of magnitude coarser and reach the same robustness by supplying fresh adhesive to
  the front instead.'
bio_scale_mm:
- 0.1
- 10.0
print_scale_mm:
- 3.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hierarchy levels between stem and surface
  min: 4
  max: 5
  unit: count
  note: stem, roots, rootlets, hairs, pads
- name: root scale
  min: 1.0
  max: 10.0
  unit: mm
  note: stated as millimetre-sized roots
- name: hair scale
  min: 0.02
  max: 0.3
  unit: mm
  note: sub-millimetre, tens to hundreds of micrometres
- name: tip radius R
  min: null
  max: null
  unit: mm
  note: spherical tip radius in the model; the source gives it as a symbol, no value
- name: bonded annulus ratio c/a
  min: null
  max: null
  unit: '-'
  note: contact edge a to process-zone edge c; a/c approaching 1 is crack-like, c
    much greater than a is flaw-insensitive
- name: printed post diameter
  min: 2.0
  max: 6.0
  unit: mm
  note: my proposal for level one of the print
- name: printed micro-tip diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: my proposal for level two; 0.4 mm is the practical FDM floor
- name: printed compliant backing thickness
  min: 1.0
  max: 4.0
  unit: mm
  note: my proposal, to give the contact compliance the hierarchy provides biologically
references:
- doi: 10.3390/ijpb13040050
  arxiv: null
  title: A Coupled Transport-Adhesion Mechanism Responsible for the Attachment of
    Adventitious Root Hairs of Climbing Plants to the Surrounding Surface
  year: 2022
  resolved: true
- doi: 10.1093/jxb/err260
  arxiv: null
  title: Structure, attachment properties, and ecological importance of the attachment
    system of English ivy (Hedera helix)
  year: 2011
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Design-rule companion to the first card from the same two papers: here the
  transferable content is the multi-level geometry, not the chemistry, so it should
  be read as a parameter sweep (post diameter, micro-tip diameter, backing thickness)
  for the pad_bristle and pad_plain templates. Key practical point for the library:
  FDM cannot reach the micrometre spatula scale, so at 5-150 mm the gecko route is
  closed and the plant route (keep each contact front small and independent, and widen
  the process zone with a soft skin) is the accessible one. Overlaps blk_gecko_setal_fibrillar_array,
  blk_beetle_mushroom_shaped_fibrillar_pad and the mushroom-contact family, all of
  which stop at the dry two-level geometry. The pull-off coefficients of the JKR and
  DMT limits and the Maugis expression are in the paper; the OCR of the fetched text
  garbles the JKR prefactor, so I have not quoted it. No print evidence in this seed;
  confidence is moderate because a two-level TPU post array is straightforward to
  print but the flaw-tolerant behaviour will be diluted by the coarser FDM surface.'
provenance:
  query: ivy adventitious root attachment
  seed: b024
  source: s2
  worker: b024
  batch: 3
---

# Ivy hierarchical root contact, flaw tolerance

Organism: Hedera helix (English ivy) - stem/root/rootlet/hair/pad branching hierarchy.

Structure. Four or five nested scales between the stem and the surface - stem, millimetre roots, rootlets, sub-millimetre hairs and their bonded pads - each level slender enough to bend on its own.

Function. Holds a large climbing stem onto a large, rough and curved surface using only microscopic bonded areas, and stops one small debonding event from unzipping the rest.

Mechanism. Each level of the hierarchy makes the next contact front smaller and the local compliance higher, so the load sits on many independent small contacts instead of on one crack. The model lever is the ratio of elastic deformation to the range of the adhesive forces (the Maugis number): large compliant tips go crack-like with a singular contact edge and peel easily, while small or stiff ones become flaw-insensitive. The gecko solves this with micrometre spatulae; the plant's contacts are orders of magnitude coarser and reach the same robustness by supplying fresh adhesive to the front instead.

Scale: organism 0.1 to 10 mm; proposed brick 3 to 50 mm.

References:
- A Coupled Transport-Adhesion Mechanism Responsible for the Attachment of Adventitious Root Hairs of Climbing Plants to the Surrounding Surface (2022), doi:10.3390/ijpb13040050
- Structure, attachment properties, and ecological importance of the attachment system of English ivy (Hedera helix) (2011), doi:10.1093/jxb/err260

Notes. Design-rule companion to the first card from the same two papers: here the transferable content is the multi-level geometry, not the chemistry, so it should be read as a parameter sweep (post diameter, micro-tip diameter, backing thickness) for the pad_bristle and pad_plain templates. Key practical point for the library: FDM cannot reach the micrometre spatula scale, so at 5-150 mm the gecko route is closed and the plant route (keep each contact front small and independent, and widen the process zone with a soft skin) is the accessible one. Overlaps blk_gecko_setal_fibrillar_array, blk_beetle_mushroom_shaped_fibrillar_pad and the mushroom-contact family, all of which stop at the dry two-level geometry. The pull-off coefficients of the JKR and DMT limits and the Maugis expression are in the paper; the OCR of the fetched text garbles the JKR prefactor, so I have not quoted it. No print evidence in this seed; confidence is moderate because a two-level TPU post array is straightforward to print but the flaw-tolerant behaviour will be diluted by the coarser FDM surface.
