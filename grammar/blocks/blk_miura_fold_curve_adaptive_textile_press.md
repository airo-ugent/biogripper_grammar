---
id: blk_miura_fold_curve_adaptive_textile_press
name: Miura-fold curve-adaptive textile press pad
organism: None reported (Miura-ori tessellation with integrated living hinges; the
  source claims no organism). Nearest library biology is the insect hind-wing radial
  pleats and earwig anal fan named in blk_petg_miura_thin_fold_panel_chain
structure: A shallow shell of repeated parallelogram facets joined by crease lines
  printed as thin living hinges, so the face folds on essentially one degree of freedom
  while each facet stays nearly rigid. Built as the contact face of a pincer that
  lays textiles on curved moulds, with the crease pattern integrated into the same
  printed part.
function: Holds and presses a limp fabric against a non-planar surface - the curvature
  of a mould, in our case a concave bowl or a convex pipe - without the point loads,
  residue or weave damage that the source says adhesive, needle and suction handling
  leave, and without the wrinkles and folded-over edges a rigid pincer introduces
  at release.
mechanism: Collapsing the tessellation changes the face's curvature, so the pad conforms
  to a dome or a saddle while most of the fabric area stays supported rather than
  loaded at a few points. The living-hinge creases make the shell spring-like, so
  the normal force comes from the shell's own elastic return and varies little as
  the surface profile changes. Because conformation is geometric and not pressure-driven,
  the cloth is let go by unloading the fold instead of peeling it off a suction cup.
bio_scale_mm:
- 60.0
- 200.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence:
- Miura-fold curve-adaptive textile gripper shells with integrated living hinges,
  variants built by material extrusion additive manufacturing (the paper does not
  name the filament or machine), Strelkova and Urbanic 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: facet edge length
  min: 8
  max: 20
  unit: mm
  note: proposed; sets the print radius of the crease line and the fabric span between
    supports
- name: living-hinge thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed printable range; the source says living hinges are integrated for
    controlled compliance but gives no value
- name: Miura crease angle
  min: 20
  max: 70
  unit: deg
  note: proposed sweep of the fold state; the source outlines design parameters without
    values in its abstract
- name: unit cells across the face
  min: 3
  max: 7
  unit: cells
  note: proposed; more cells lower the unsupported facet span and the fabric point
    load
- name: pad face size
  min: 50
  max: 110
  unit: mm
  note: proposed to cover the eight-fold pad footprint (50 x 100 mm, repo protocol)
- name: target surface radius it conforms to
  min: 25
  max: 150
  unit: mm
  note: 'our task set: convex 63 mm pipe is 31.5 mm radius, concave bowl larger; repo
    geometry, not a source value'
- name: shell normal load
  min: 5
  max: 20
  unit: N
  note: the source measures compression force and deflection but reports no values
    in the abstract; range set by our 17 to 27 N wipe peaks and 16.3 N jaw
- name: pad sweep tilt for the wipe stroke
  min: 5
  max: 25
  unit: deg
  note: proposed; the tilt that makes the conformed face drag the cloth instead of
    lifting it
references:
- doi: 10.4271/2024-01-2575
  arxiv: null
  title: 'Art Meets Automotive: Design of a Curve-Adaptive Origami Gripper for Handling
    Textiles on Non-Planar Mold Surfaces'
  year: 2024
  resolved: true
tags:
- conform
- grasp
- wipe
- clean
- reach
confidence: 0.72
status: parked
restricted: false
notes: 'OVERLAP: merge candidate with the wrist_waterbomb brick via blk_constant_force_tapered_waterbomb_panel,
  and with blk_petg_miura_thin_fold_panel_chain (same crease family, PETG, thin-fold)
  and blk_origami_endoskeleton_backed_conforming. What it adds is application evidence:
  a printed fold-shell used to hold a TEXTILE on a curved target, which is exactly
  the S1/S2 failure mode in our sim (the pad is lost at the lift and mid-raster),
  and a compliant-release alternative to suction, needles and adhesive. FDM JUDGEMENT
  CALL: the abstract says ''material extrusion additive manufacturing'', which is
  the FDM/FFF family under ISO/ASTM 52900, but it never names a filament, so I recorded
  it in fdm_evidence with that caveat inside the entry rather than moving it to other_print_evidence;
  the curator should treat it as FFF-without-material-data. bio_scale_mm is not an
  organism measurement - it is the size of the handled automotive textile blank implied
  by the application; the source''s abstract gives no dimension. This is the only
  hit of the seven with abstracts that reports a printed gripper, so it is the whole
  print evidence this seed can give class (e). No embedded instructions in the abstract.'
provenance:
  query: textile handling gripper
  seed: m015
  source: openalex
  worker: m015
  batch: 3
---

# Miura-fold curve-adaptive textile press pad

Organism: None reported (Miura-ori tessellation with integrated living hinges; the source claims no organism). Nearest library biology is the insect hind-wing radial pleats and earwig anal fan named in blk_petg_miura_thin_fold_panel_chain.

Structure. A shallow shell of repeated parallelogram facets joined by crease lines printed as thin living hinges, so the face folds on essentially one degree of freedom while each facet stays nearly rigid. Built as the contact face of a pincer that lays textiles on curved moulds, with the crease pattern integrated into the same printed part.

Function. Holds and presses a limp fabric against a non-planar surface - the curvature of a mould, in our case a concave bowl or a convex pipe - without the point loads, residue or weave damage that the source says adhesive, needle and suction handling leave, and without the wrinkles and folded-over edges a rigid pincer introduces at release.

Mechanism. Collapsing the tessellation changes the face's curvature, so the pad conforms to a dome or a saddle while most of the fabric area stays supported rather than loaded at a few points. The living-hinge creases make the shell spring-like, so the normal force comes from the shell's own elastic return and varies little as the surface profile changes. Because conformation is geometric and not pressure-driven, the cloth is let go by unloading the fold instead of peeling it off a suction cup.

Scale: organism 60 to 200 mm; proposed brick 50 to 110 mm.

FDM evidence:
- Miura-fold curve-adaptive textile gripper shells with integrated living hinges, variants built by material extrusion additive manufacturing (the paper does not name the filament or machine), Strelkova and Urbanic 2024

References:
- Art Meets Automotive: Design of a Curve-Adaptive Origami Gripper for Handling Textiles on Non-Planar Mold Surfaces (2024), doi:10.4271/2024-01-2575

Notes. OVERLAP: merge candidate with the wrist_waterbomb brick via blk_constant_force_tapered_waterbomb_panel, and with blk_petg_miura_thin_fold_panel_chain (same crease family, PETG, thin-fold) and blk_origami_endoskeleton_backed_conforming. What it adds is application evidence: a printed fold-shell used to hold a TEXTILE on a curved target, which is exactly the S1/S2 failure mode in our sim (the pad is lost at the lift and mid-raster), and a compliant-release alternative to suction, needles and adhesive. FDM JUDGEMENT CALL: the abstract says 'material extrusion additive manufacturing', which is the FDM/FFF family under ISO/ASTM 52900, but it never names a filament, so I recorded it in fdm_evidence with that caveat inside the entry rather than moving it to other_print_evidence; the curator should treat it as FFF-without-material-data. bio_scale_mm is not an organism measurement - it is the size of the handled automotive textile blank implied by the application; the source's abstract gives no dimension. This is the only hit of the seven with abstracts that reports a printed gripper, so it is the whole print evidence this seed can give class (e). No embedded instructions in the abstract.
