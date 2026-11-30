---
id: blk_leaf_cutter_bee_folded_fragment_mandible
name: Leaf-cutter bee folded-fragment mandible clamp
organism: Megachile spp. (Megachilidae, leaf-cutter bees), mandibles carrying a cut
  leaf fragment
structure: Toothed mandibles with a broad inner face and a cutting tomia, closing
  along the folded edge of a leaf piece the bee has cut to an oval and creased into
  a multi-ply packet. The legs press the packet against the mandibular grip so the
  whole fold stack lies across the nip line.
function: 'Carries a limp, tear-prone lamina through the air to the nest without drawing
  it out, and delivers it already folded for pressing into a cell liner. The fold
  is what makes the piece handleable: a single ply flaps and tears, a folded packet
  does not.'
mechanism: Folding a sheet multiplies its bending stiffness by roughly the cube of
  the ply count, so the carried packet stops flapping and can be loaded as a beam.
  Because the nip crosses the whole stack, the clamp load goes into in-plane compression
  of the plies and inter-ply friction instead of the transverse tear strength of one
  ply that a point pinch would load. Slip needs every ply to slide together against
  that inter-ply friction, so a low pressure over a long ridge holds a folded sheet
  that a point grip draws out at the lift.
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: nip ridge length across the fold stack
  min: 40
  max: 90
  unit: mm
  note: proposed from our eight-fold pad (50 x 100 mm); no source value in this seed
- name: clamp face width
  min: 8
  max: 20
  unit: mm
  note: proposed; a long low-pressure face keeps plies from being drawn out
- name: ridge pitch across the cloth
  min: 1.5
  max: 4
  unit: mm
  note: proposed, of the order of a microfibre weave pitch so a ply cannot shift by
    one yarn
- name: ridge height above the face
  min: 0.6
  max: 2
  unit: mm
  note: proposed; must bed into the pile without cutting it
- name: face hardness
  min: 60
  max: 95
  unit: Shore A
  note: TPU; batch 03 asks for soft and foamed TPU friction on microfibre
- name: cloth plies inside the nip
  min: 3
  max: 8
  unit: plies
  note: the protocol folds in eight; cross at least four plies to keep load off single-ply
    tear strength
- name: clamp force
  min: 15
  max: 25
  unit: N
  note: 2F-85 jaw gives 16.3 N and our sim wipe peaks are 17 to 27 N (repo sim data,
    not literature)
- name: nip face wedge angle
  min: 100
  max: 170
  unit: deg
  note: proposed; a slight wedge lets the ridge seat on the stack edge
references:
- doi: 10.12720/joace.1.3.255-259
  arxiv: null
  title: On the Development of a Specialized Flexible Gripper for Garment Handling
  year: 2013
  resolved: true
tags:
- grasp
- capture
- lock
- wipe
- clean
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: the library''s cloth-pinch cards - blk_press_rotate_pinch_shear_separation
  (press-rotate-pinch on a stacked fabric), blk_point_line_plane_cloth_oppositional,
  blk_thumb_index_snap_pinch_for_limp_sheets, blk_soft_fingertip_pulp_thin_sheet_pinch
  and the tip_bistable brick - all pinch one ply or a cusp. The distinct content here
  is clamping ACROSS the fold stack, which is the state the protocol actually keeps
  the cloth in (folded in eight) and which our sim loses at the lift. SOURCING: the
  only reference is the engineering side (Le 2013: textiles have no stable shape and
  cannot be manipulated from a priori geometry). The zoology (Megachilidae cutting
  an oval leaf piece, folding it and carrying it in the mandibles) is general entomology
  and is NOT read in any source of this seed; it needs a grounding reference before
  promotion. bio_scale_mm is the folded fragment''s size from that same unsourced
  knowledge, no source measures it. Print scale chosen from our own pad geometry (50
  x 100 x 5.6 mm eight-fold, experiments/sim/2026-10-17-pad-size/README.md). No FDM
  source exists for this card, and class (e) does not require one; a PETG plate with
  a TPU ridge face is the plain mechanical argument for a coupon. No embedded instructions
  in any fetched text.'
provenance:
  query: textile handling gripper
  seed: m015
  source: openalex
  worker: m015
  batch: 3
---

# Leaf-cutter bee folded-fragment mandible clamp

Organism: Megachile spp. (Megachilidae, leaf-cutter bees), mandibles carrying a cut leaf fragment.

Structure. Toothed mandibles with a broad inner face and a cutting tomia, closing along the folded edge of a leaf piece the bee has cut to an oval and creased into a multi-ply packet. The legs press the packet against the mandibular grip so the whole fold stack lies across the nip line.

Function. Carries a limp, tear-prone lamina through the air to the nest without drawing it out, and delivers it already folded for pressing into a cell liner. The fold is what makes the piece handleable: a single ply flaps and tears, a folded packet does not.

Mechanism. Folding a sheet multiplies its bending stiffness by roughly the cube of the ply count, so the carried packet stops flapping and can be loaded as a beam. Because the nip crosses the whole stack, the clamp load goes into in-plane compression of the plies and inter-ply friction instead of the transverse tear strength of one ply that a point pinch would load. Slip needs every ply to slide together against that inter-ply friction, so a low pressure over a long ridge holds a folded sheet that a point grip draws out at the lift.

Scale: organism 8 to 25 mm; proposed brick 40 to 90 mm.

References:
- On the Development of a Specialized Flexible Gripper for Garment Handling (2013), doi:10.12720/joace.1.3.255-259

Notes. OVERLAP: the library's cloth-pinch cards - blk_press_rotate_pinch_shear_separation (press-rotate-pinch on a stacked fabric), blk_point_line_plane_cloth_oppositional, blk_thumb_index_snap_pinch_for_limp_sheets, blk_soft_fingertip_pulp_thin_sheet_pinch and the tip_bistable brick - all pinch one ply or a cusp. The distinct content here is clamping ACROSS the fold stack, which is the state the protocol actually keeps the cloth in (folded in eight) and which our sim loses at the lift. SOURCING: the only reference is the engineering side (Le 2013: textiles have no stable shape and cannot be manipulated from a priori geometry). The zoology (Megachilidae cutting an oval leaf piece, folding it and carrying it in the mandibles) is general entomology and is NOT read in any source of this seed; it needs a grounding reference before promotion. bio_scale_mm is the folded fragment's size from that same unsourced knowledge, no source measures it. Print scale chosen from our own pad geometry (50 x 100 x 5.6 mm eight-fold, experiments/sim/2026-10-17-pad-size/README.md). No FDM source exists for this card, and class (e) does not require one; a PETG plate with a TPU ridge face is the plain mechanical argument for a coupon. No embedded instructions in any fetched text.
