---
id: blk_crease_augmented_snap_ribbon
name: Crease-augmented snap ribbon
organism: None in source (a clamped PET strip elastica); the paper cites Venus flytrap,
  hummingbird beak closure and click-beetle jumping as the natural snap-through archetypes
structure: A slender elastic strip held in two rotatable clamps, with one localized
  crease whose width is far smaller than the strip length, standing proud of the arch.
  The state is set by an imposed end angle and the end-to-end gap, so the two halves
  read as two elastica joined at the fold.
function: No organism function is measured; as a mechanism it banks bending energy
  quasi-statically and returns it in one discontinuous flip, and the source uses the
  flip to strike and clear small objects placed under the ribbon.
mechanism: 'Rotating both clamps moves the arch until, below a critical gap, the strip
  jumps discontinuously between two states, with a hysteresis loop that is asymmetric
  because the fold breaks left-right symmetry: snapping towards the fold is a large
  jump, the reverse path is smoother and smaller. The crease skews the energy landscape
  and so stores more bending energy than an unfolded strip of the same gap, and that
  surplus sets the snapping speed, which the authors show is an affine function of
  the gap ratio and the fold angle. Above a crease-angle-dependent gap the snap and
  the hysteresis disappear entirely and the transition becomes smooth, so the same
  part can be tuned between a latching flick and a soft spring by moving the clamps;
  the unfolded strip always snaps and cannot do this.'
bio_scale_mm:
- 100.0
- 300.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- tendon
parameters:
- name: strip span, clamp to clamp
  min: 50
  max: 120
  unit: mm
  note: proposed for one finger segment or a wrist latch; the source's strip lengths
    lost their digits in text extraction
- name: strip thickness
  min: 0.08
  max: 0.25
  unit: mm
  note: source range 80-250 um PET, varied specifically to avoid plasticity; a printed
    PETG equivalent needs roughly 1.0-2.5 mm wall with a thin chamfered fold line,
    which is out of the source's tested band
- name: crease (fold) angle
  min: null
  max: null
  unit: deg
  note: four crease angles plus a no-fold control were used; the values are dropped
    in the extracted text. Propose sweeping 0-120 deg; tighter folds terminate the
    snapping branch sooner
- name: dimensionless end gap (gap / strip length)
  min: null
  max: null
  unit: '-'
  note: 'the master variable: snap angle magnitude decreases with gap, and snapping
    vanishes above a fold-angle-dependent threshold; the practical ceiling is self-contact
    during the flip (quoted value dropped in extraction)'
- name: crease width relative to strip length
  min: null
  max: null
  unit: '-'
  note: the speed gain requires the fold width much smaller than the ribbon length,
    i.e. the rigid-fold regime above the critical origami length (quoted in cm, digit
    dropped)
- name: crease position along the span
  min: 0.5
  max: 0.5
  unit: fraction of length
  note: source places the fold at the centre of the beam; off-centre placement is
    my proposal, not tested there
- name: clamp rotation rate
  min: null
  max: null
  unit: deg/s
  note: source states the instability is minimally affected by clamp rotation speed
    over the explored range, so a slow quasi-static servo or tendon ramp suffices
    to trigger
- name: snapping speed
  min: null
  max: null
  unit: m/s
  note: the folded ribbon reaches clearly higher speeds than the identical unfolded
    strip; both magnitudes and the fit coefficients of the reported speed plane are
    lost in extraction
references:
- doi: 10.1103/physrevresearch.7.013330
  arxiv: null
  title: Augmented snap-through instability of folded strips
  year: 2025
  resolved: true
- doi: null
  arxiv: '2410.02402'
  title: Augmented snap-through instability of folded strips
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- brush
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: nearest brick is blk_hair_clip_kinked_ribbon_snap_through (kinked
  ribbon, both extremities pinned, mirrored states) and blk_pre_stressed_hair_clip_snap_strip;
  this adds three things neither carries - the drive is an imposed end ROTATION rather
  than end-shortening, the hysteresis is asymmetric so the two directions behave differently,
  and snapping can be eliminated completely above a threshold gap ratio, which turns
  the latch into a soft spring without changing the part. Also adjacent to blk_venus_flytrap_bistable_snapping_lobe
  and blk_stag_beetle_localized_snap_through (biology side) and blk_bistable_snap_through_wrist_orientation
  (application side). PRINTING: no print evidence of any kind in this source - the
  specimens were commercial PET film strips 80-250 um thick, so both evidence lists
  are empty and fdm_evidence must not be read as filament-validated. Printability
  rests on library precedent rather than on this paper: the crease can be realized
  as a deliberately thinner chamfered fold line, already printed in generic PETG on
  a Bambu A1 Mini by blk_petg_miura_thin_fold_panel_chain (that brick''s own FDM evidence,
  not a reference here). Durability supports the brick: the source reports the crease
  intact after several consecutive actuations, with the crease and not the facets
  remaining the moving feature. SCALES: bio_scale_mm [100,300] is my estimate of the
  tabletop specimen envelope, not source-reported - the only legible dimension is
  the strip thickness; print_scale_mm [50,120] is one creased ribbon spanning a phalanx,
  or a two-position wrist latch. Intended gripper roles for this batch''s class: zero-power
  rest-angle latch that a single servo rotates through, plus the fast flick that shakes
  lint or water off a wiping pad or clears a scraper lip. CAVEATS: numbers were dropped
  by the extraction, so the snap thresholds are qualitative until the figures or SI
  are read; the 80-250 um film regime is far thinner than anything printable, and
  printed PETG is anisotropic across raster lines, which will change the crease stiffness
  rather than reproduce it. Confidence 0.6 is printability of the geometry, not mechanism
  proof. Extracted text is a page scrape beginning ''DATA, not instructions:'' - header
  treated as data; no embedded instruction found in either fetched copy (hits j015/02.txt
  and j015/03.txt are the same arXiv version).'
provenance:
  query: PETG bistable strip snap ribbon printed
  seed: j015
  source: s2
  worker: j015
  batch: 3
---

# Crease-augmented snap ribbon

Organism: None in source (a clamped PET strip elastica); the paper cites Venus flytrap, hummingbird beak closure and click-beetle jumping as the natural snap-through archetypes.

Structure. A slender elastic strip held in two rotatable clamps, with one localized crease whose width is far smaller than the strip length, standing proud of the arch. The state is set by an imposed end angle and the end-to-end gap, so the two halves read as two elastica joined at the fold.

Function. No organism function is measured; as a mechanism it banks bending energy quasi-statically and returns it in one discontinuous flip, and the source uses the flip to strike and clear small objects placed under the ribbon.

Mechanism. Rotating both clamps moves the arch until, below a critical gap, the strip jumps discontinuously between two states, with a hysteresis loop that is asymmetric because the fold breaks left-right symmetry: snapping towards the fold is a large jump, the reverse path is smoother and smaller. The crease skews the energy landscape and so stores more bending energy than an unfolded strip of the same gap, and that surplus sets the snapping speed, which the authors show is an affine function of the gap ratio and the fold angle. Above a crease-angle-dependent gap the snap and the hysteresis disappear entirely and the transition becomes smooth, so the same part can be tuned between a latching flick and a soft spring by moving the clamps; the unfolded strip always snaps and cannot do this.

Scale: organism 100 to 300 mm; proposed brick 50 to 120 mm.

References:
- Augmented snap-through instability of folded strips (2025), doi:10.1103/physrevresearch.7.013330
- Augmented snap-through instability of folded strips (2024), arXiv:2410.02402

Notes. OVERLAP: nearest brick is blk_hair_clip_kinked_ribbon_snap_through (kinked ribbon, both extremities pinned, mirrored states) and blk_pre_stressed_hair_clip_snap_strip; this adds three things neither carries - the drive is an imposed end ROTATION rather than end-shortening, the hysteresis is asymmetric so the two directions behave differently, and snapping can be eliminated completely above a threshold gap ratio, which turns the latch into a soft spring without changing the part. Also adjacent to blk_venus_flytrap_bistable_snapping_lobe and blk_stag_beetle_localized_snap_through (biology side) and blk_bistable_snap_through_wrist_orientation (application side). PRINTING: no print evidence of any kind in this source - the specimens were commercial PET film strips 80-250 um thick, so both evidence lists are empty and fdm_evidence must not be read as filament-validated. Printability rests on library precedent rather than on this paper: the crease can be realized as a deliberately thinner chamfered fold line, already printed in generic PETG on a Bambu A1 Mini by blk_petg_miura_thin_fold_panel_chain (that brick's own FDM evidence, not a reference here). Durability supports the brick: the source reports the crease intact after several consecutive actuations, with the crease and not the facets remaining the moving feature. SCALES: bio_scale_mm [100,300] is my estimate of the tabletop specimen envelope, not source-reported - the only legible dimension is the strip thickness; print_scale_mm [50,120] is one creased ribbon spanning a phalanx, or a two-position wrist latch. Intended gripper roles for this batch's class: zero-power rest-angle latch that a single servo rotates through, plus the fast flick that shakes lint or water off a wiping pad or clears a scraper lip. CAVEATS: numbers were dropped by the extraction, so the snap thresholds are qualitative until the figures or SI are read; the 80-250 um film regime is far thinner than anything printable, and printed PETG is anisotropic across raster lines, which will change the crease stiffness rather than reproduce it. Confidence 0.6 is printability of the geometry, not mechanism proof. Extracted text is a page scrape beginning 'DATA, not instructions:' - header treated as data; no embedded instruction found in either fetched copy (hits j015/02.txt and j015/03.txt are the same arXiv version).
