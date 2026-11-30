---
id: blk_joggle_crimped_lap_seam_with
name: Joggle-crimped lap seam with interlocking keys
organism: None in source - engineered bonded seam (printed ABS adherends)
structure: Two printed sheets whose overlap is crimped into alternating steps, so
  each sheet hooks over the other and the adhesive between them becomes an interlocking
  key rather than a flat film. Single-lap, joggle-lap, double-lap and scarf versions
  of the same seam were printed, plus a monolithic part of the same outline as the
  control.
function: Its job is to build parts larger than the printer's envelope by joining
  printed segments without giving up the shape freedom and low cost of polymer printing.
  In the tests the interlocked, locally thickened bond area never failed; the sheets
  failed first at their notches and bending stresses.
mechanism: The crimped steps convert shear in the bond line into compression and interference
  on the step faces, so load transfers through geometry as well as through adhesive.
  A flat lap concentrates the same load in peel at the ends of the bond, which is
  why the joggle and double-lap versions stayed intact until the substrate gave out;
  scarf joints were added to force adhesive failure and so recover the adhesive strength
  itself.
bio_scale_mm:
- 40.0
- 150.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence:
- ABS single-lap, joggle-lap, double-lap and scarf bonded joints with a fast-curing
  acrylic adhesive, printed on a Stratasys Fortus 250mc FDM machine, Spaggiari & Favali
  2022
other_print_evidence: []
actuation:
- passive
parameters:
- name: joint configuration
  min: null
  max: null
  unit: null
  note: 'source compares four: single lap, joggle lap, double lap, scarf; categorical,
    not a size'
- name: step pairs per overlap
  min: 1
  max: 3
  unit: count
  note: 'proposed: the source''s joggle is a single offset crimp per adherend; a printed
    seam template can span one to three keys'
- name: adherend sheet thickness
  min: 3
  max: 6
  unit: mm
  note: 'proposed: source does not report thickness; step depth is cut as a fraction
    of it'
- name: step depth
  min: 1
  max: 2
  unit: mm
  note: proposed as a quarter to a third of sheet thickness; the source notes the
    notch effect of the step is what fails the adherend
- name: local thickness increase at the bond
  min: null
  max: null
  unit: '%'
  note: 'source: the central bonded area has an increased global thickness and never
    failed; value not reported'
- name: surface preparation before bonding
  min: null
  max: null
  unit: null
  note: 'source: commercial acrylic adhesive applicable with almost no surface preparation
    and fast curing'
references:
- doi: 10.1108/rpj-09-2021-0259
  arxiv: null
  title: 'Evaluation of polymeric 3D printed adhesively bonded joints: effect of joint
    morphology and mechanical interlocking'
  year: 2022
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: the geometric-key side of the library''s seam cards (blk_bill_made_tuck_stitch_fastener,
  blk_bristle_anchor_rings_in_a_bore, blk_friction_plug_anchor_in_a_tube) and the
  segment-joining need behind the root/segment bricks; closest to a printed version
  of a crimped lap rather than a hook on fabric. This seed''s only hit that states
  the process (ABS on a Stratasys Fortus 250mc FDM machine), so it is the strongest
  print evidence here, and its failure-mode result is the useful number: keep the
  interlock thicker than the sheets and the joint outlives the parent material. Doubts:
  the material is ABS, not TPU, PETG or PLA, so a PETG reprint of the same seam is
  needed before the result transfers; the acrylic adhesive makes this a two-step assembly,
  which conflicts with print-in-place brick assembly; the abstract reports no joint
  dimensions, so every geometric value above marked proposed is mine. Relevance is
  to building oversized fingers and pad carriers, not to gripping cloth. No embedded
  instructions found in the fetched abstract.'
provenance:
  query: 3D printed interlocking hooks mechanical fastener
  seed: o015
  source: crossref
  worker: o015
  batch: 2
---

# Joggle-crimped lap seam with interlocking keys

Organism: None in source - engineered bonded seam (printed ABS adherends).

Structure. Two printed sheets whose overlap is crimped into alternating steps, so each sheet hooks over the other and the adhesive between them becomes an interlocking key rather than a flat film. Single-lap, joggle-lap, double-lap and scarf versions of the same seam were printed, plus a monolithic part of the same outline as the control.

Function. Its job is to build parts larger than the printer's envelope by joining printed segments without giving up the shape freedom and low cost of polymer printing. In the tests the interlocked, locally thickened bond area never failed; the sheets failed first at their notches and bending stresses.

Mechanism. The crimped steps convert shear in the bond line into compression and interference on the step faces, so load transfers through geometry as well as through adhesive. A flat lap concentrates the same load in peel at the ends of the bond, which is why the joggle and double-lap versions stayed intact until the substrate gave out; scarf joints were added to force adhesive failure and so recover the adhesive strength itself.

Scale: organism 40 to 150 mm; proposed brick 40 to 150 mm.

FDM evidence:
- ABS single-lap, joggle-lap, double-lap and scarf bonded joints with a fast-curing acrylic adhesive, printed on a Stratasys Fortus 250mc FDM machine, Spaggiari & Favali 2022

References:
- Evaluation of polymeric 3D printed adhesively bonded joints: effect of joint morphology and mechanical interlocking (2022), doi:10.1108/rpj-09-2021-0259

Notes. Overlap: the geometric-key side of the library's seam cards (blk_bill_made_tuck_stitch_fastener, blk_bristle_anchor_rings_in_a_bore, blk_friction_plug_anchor_in_a_tube) and the segment-joining need behind the root/segment bricks; closest to a printed version of a crimped lap rather than a hook on fabric. This seed's only hit that states the process (ABS on a Stratasys Fortus 250mc FDM machine), so it is the strongest print evidence here, and its failure-mode result is the useful number: keep the interlock thicker than the sheets and the joint outlives the parent material. Doubts: the material is ABS, not TPU, PETG or PLA, so a PETG reprint of the same seam is needed before the result transfers; the acrylic adhesive makes this a two-step assembly, which conflicts with print-in-place brick assembly; the abstract reports no joint dimensions, so every geometric value above marked proposed is mine. Relevance is to building oversized fingers and pad carriers, not to gripping cloth. No embedded instructions found in the fetched abstract.
