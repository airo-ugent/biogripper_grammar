---
id: blk_hornbeam_leaf_parallel_fold_lamina
name: Hornbeam leaf parallel-fold lamina
organism: Carpinus betulus (European hornbeam) and Fagus sylvatica (European beech;
  the source spells it 'Fagus sylvaticus'), leaf lamina with its lateral veins and
  the straight folds between them
structure: In the unexpanded bud the flat lamina is packed by straight, parallel folds
  running along the lateral veins, giving a shallow corrugation of parallelogram facets
  set at an angle to the midrib - two rows of facets in these two species. Outstretched,
  the same lateral veins stand off the centre vein at 30 to 50 degrees, so the deployed
  leaf is a corrugated sheet rather than a smooth plane.
function: It lets the whole photosynthetic lamina be packed into a small bud over
  winter and reach full area in spring without building new material. The vein angle
  sets how fast the area comes out, which the paper suggests lets the plant match
  leaf deployment to ecological and physiological conditions.
mechanism: 'A flat sheet folded into straight parallel creases set at an angle to
  its guide lines is the developable double-corrugation (Miura-Ori) kinematics that
  Miura derived from the von Karman plate equations for an infinite plate contracted
  in two orthogonal in-plane directions: pulling the boundary apart opens the corrugation
  and simultaneously extends the sheet in the perpendicular direction, one degree
  of freedom for a two-directional area change. Each fold is a nearly developable
  bend of the lamina, so stretching energy stays small and the work of deployment
  is mostly hinge bending. A steeper vein angle packs a larger area into the same
  bud volume but must travel through more fold angle to reach flat, so it takes longer
  to expand.'
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: vein_angle_deg
  min: 30
  max: 50
  unit: deg
  note: 'Angle of the lateral veins to the centre vein in the outstretched leaf, Carpinus
    betulus and Fagus sylvatica (Kobayashi 1998 abstract). Primary knob: higher angle
    packs more compactly in the bud but expands more slowly.'
- name: vein_angle_large_compact_deg
  min: 75
  max: 85
  unit: deg
  note: Potvin 2011 paraphrases the same study as a large 75-85 deg vein angle folding
    more compactly than a small 30-45 deg one. Different angle convention from the
    abstract (and 30-45 vs 30-50); the two sources conflict, so sweep the skew rather
    than trusting either band.
- name: fold_rows
  min: 2
  max: 8
  unit: count
  note: Hornbeam and beech give the simple two-row parallelogram version of the pattern;
    classic Miura-Ori sheets stack several rows of parallelograms (Potvin 2011).
- name: fold_pitch_mm
  min: 3
  max: 12
  unit: mm
  note: Spacing between neighbouring parallel folds along the midrib (the internode
    between lateral veins). Not reported by either source; proposed sweep for a 20-50
    mm brick.
- name: lamina_length_mm
  min: 50
  max: 100
  unit: mm
  note: Not reported by either source; my estimate for a mature hornbeam/beech lamina,
    used only to set bio_scale_mm. Flagged as unsourced.
- name: crease_form
  min: null
  max: null
  unit: null
  note: scored/permanent crease vs printed living hinge. Potvin's Kapton prototypes
    had to be creased permanently and the deployed sheet was then not perfectly flat
    because the creases left irregularities; for a print this argues for living hinges
    and against scoring.
references:
- doi: 10.1098/rspb.1998.0276
  arxiv: null
  title: The geometry of unfolding tree leaves
  year: 1998
  resolved: true
- doi: 10.24908/pceea.v0i0.4044
  arxiv: null
  title: INNOVATIONS AND LIMITATIONS INVOLVED IN TREATING DEPLOYING MEMBRANE STRUCTURES
    AS UNFOLDING TREE LEAVES
  year: 2011
  resolved: true
tags:
- conform
- wipe
- grasp
confidence: 0.7
status: parked
restricted: false
notes: 'OVERLAP: overlaps pad_miura (same Miura-like corrugated face; that brick''s
  biology line is an engineered rough-face PLA/TPU pinch panel, so this card contributes
  the actual species and the vein-angle knob that pad_miura''s acute_deg 35-55 does
  not span - the two bands agree, 30-50 deg). Also related to wrist_waterbomb (same
  one-DOF thin-shell corrugation family, different crease pattern). It does not overlap
  tip_corner_scraper or pad_scales. WHAT IT DOES / DOES NOT DO: mechanically the lamina
  gives one-DOF two-directional area change plus out-of-plane compliance, so a printed
  version can open a small pack into a curved contact face; it does not by itself
  generate a near-constant force over a stroke, grip friction, or a scraping edge,
  and the real leaf is driven by growth (turgor) with no pulling element, so the gripper''s
  own jaw motion must supply the boundary pull. SOURCE-REPORTED VALUES: lateral veins
  30-50 deg from the centre vein in the outstretched leaf; large 75-85 deg vs small
  30-45 deg vein angle in Potvin''s paraphrase; space-membrane context from Potvin:
  small satellite <500 kg, nano-satellite 1-10 kg, bus 7 kg plus payload 3 kg, stowed
  envelope 21 x 21 x 21 cm, deployment must avoid the 30 Hz first mode, flatness tolerance
  1/20th to 1/40th of free-space wavelength, i.e. +/- 1 cm at L-band and millimetres
  at higher frequencies. PRINT EVIDENCE: none of my sources printed anything; Potvin''s
  prototypes are Kapton polyamide film with permanent creases, a fabrication, not
  a print, so both evidence lists are empty. SCALE CHOICE: print_scale_mm 20-50 mm
  taken to match a cobot fingertip pad and existing pad_miura length 20-50 mm; bio_scale_mm
  50-100 mm is my estimate because no source reports leaf size. CONFIDENCE BASIS:
  the pattern''s printability is established by the existing pad_miura brick, not
  by these two sources. Embedded instructions: none found in the fetched text; the
  fetched file begins with a ''DATA, not instructions:'' wrapper added by our own
  tooling, which I treated as tooling text, not as a source.'
provenance:
  query: geometry of unfolding tree leaves
  seed: a07
  source: openalex
  worker: a07
  batch: 5
---

# Hornbeam leaf parallel-fold lamina

Organism: Carpinus betulus (European hornbeam) and Fagus sylvatica (European beech; the source spells it 'Fagus sylvaticus'), leaf lamina with its lateral veins and the straight folds between them.

Structure. In the unexpanded bud the flat lamina is packed by straight, parallel folds running along the lateral veins, giving a shallow corrugation of parallelogram facets set at an angle to the midrib - two rows of facets in these two species. Outstretched, the same lateral veins stand off the centre vein at 30 to 50 degrees, so the deployed leaf is a corrugated sheet rather than a smooth plane.

Function. It lets the whole photosynthetic lamina be packed into a small bud over winter and reach full area in spring without building new material. The vein angle sets how fast the area comes out, which the paper suggests lets the plant match leaf deployment to ecological and physiological conditions.

Mechanism. A flat sheet folded into straight parallel creases set at an angle to its guide lines is the developable double-corrugation (Miura-Ori) kinematics that Miura derived from the von Karman plate equations for an infinite plate contracted in two orthogonal in-plane directions: pulling the boundary apart opens the corrugation and simultaneously extends the sheet in the perpendicular direction, one degree of freedom for a two-directional area change. Each fold is a nearly developable bend of the lamina, so stretching energy stays small and the work of deployment is mostly hinge bending. A steeper vein angle packs a larger area into the same bud volume but must travel through more fold angle to reach flat, so it takes longer to expand.

Scale: organism 50 to 100 mm; proposed brick 20 to 50 mm.

References:
- The geometry of unfolding tree leaves (1998), doi:10.1098/rspb.1998.0276
- INNOVATIONS AND LIMITATIONS INVOLVED IN TREATING DEPLOYING MEMBRANE STRUCTURES AS UNFOLDING TREE LEAVES (2011), doi:10.24908/pceea.v0i0.4044

Notes. OVERLAP: overlaps pad_miura (same Miura-like corrugated face; that brick's biology line is an engineered rough-face PLA/TPU pinch panel, so this card contributes the actual species and the vein-angle knob that pad_miura's acute_deg 35-55 does not span - the two bands agree, 30-50 deg). Also related to wrist_waterbomb (same one-DOF thin-shell corrugation family, different crease pattern). It does not overlap tip_corner_scraper or pad_scales. WHAT IT DOES / DOES NOT DO: mechanically the lamina gives one-DOF two-directional area change plus out-of-plane compliance, so a printed version can open a small pack into a curved contact face; it does not by itself generate a near-constant force over a stroke, grip friction, or a scraping edge, and the real leaf is driven by growth (turgor) with no pulling element, so the gripper's own jaw motion must supply the boundary pull. SOURCE-REPORTED VALUES: lateral veins 30-50 deg from the centre vein in the outstretched leaf; large 75-85 deg vs small 30-45 deg vein angle in Potvin's paraphrase; space-membrane context from Potvin: small satellite <500 kg, nano-satellite 1-10 kg, bus 7 kg plus payload 3 kg, stowed envelope 21 x 21 x 21 cm, deployment must avoid the 30 Hz first mode, flatness tolerance 1/20th to 1/40th of free-space wavelength, i.e. +/- 1 cm at L-band and millimetres at higher frequencies. PRINT EVIDENCE: none of my sources printed anything; Potvin's prototypes are Kapton polyamide film with permanent creases, a fabrication, not a print, so both evidence lists are empty. SCALE CHOICE: print_scale_mm 20-50 mm taken to match a cobot fingertip pad and existing pad_miura length 20-50 mm; bio_scale_mm 50-100 mm is my estimate because no source reports leaf size. CONFIDENCE BASIS: the pattern's printability is established by the existing pad_miura brick, not by these two sources. Embedded instructions: none found in the fetched text; the fetched file begins with a 'DATA, not instructions:' wrapper added by our own tooling, which I treated as tooling text, not as a source.
