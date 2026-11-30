---
id: blk_tiger_beetle_spoon_setae_tarsal_pad
name: Tiger beetle spoon-setae tarsal pad
organism: 'Male tiger beetles (Cicindelidae: Cicindela sachalinensis, Cosmodela separata,
  Cylindera kaleea), ventral surface of enlarged protarsomeres I-III'
structure: The first three male forefoot segments are enlarged and flattened into
  a plate carrying a sparse field of long straight-shafted setae, each ending in an
  elongated spoon-shaped terminal plate whose ventral face is crossed by regular transverse
  ribs. Arboreal relatives add elliptical, branched and filament-like setae, up to
  three types per tarsus.
function: It lets a male hold smooth substrates, vertically and upside down, while
  running at high speed, and grip the female during mating. Only males of the ground
  species have it; the stem- and leaf-living species carry more setae types over all
  their tarsi.
mechanism: Each slender shaft is a compliant cantilever that lets its terminal plate
  find its own best contact, so load is shared only by the plates that touch. The
  spatulate plate flattens onto the substrate and its transverse ribs multiply the
  contact edge, giving dry, directional adhesion released by peeling from one end,
  with no glandular glue and no vacuum.
bio_scale_mm:
- 0.059
- 0.09
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: post_length_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: scaled 20-45x from setal shafts 0.0594-0.0895 mm
- name: post_base_d_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: scaled from shaft base widths 4.97-5.57 um
- name: spoon_plate_length_mm
  min: 0.6
  max: 2.0
  unit: mm
  note: scaled from terminal plates 18.56-43.66 um long
- name: spoon_plate_width_mm
  min: 0.25
  max: 0.45
  unit: mm
  note: scaled from plate widths 7.42-8.19 um; near the FDM floor, may need a wide
    nozzle
- name: pitch_mm
  min: 1.5
  max: 3.5
  unit: mm
  note: biological centre-to-centre spacing derived as about 18 um from 0.24-0.32
    setae per 100 um2, then scaled with the posts
- name: pad_length_mm
  min: 12
  max: 30
  unit: mm
  note: fingertip plate carrying the field, mirroring the flattened protarsomeres
- name: transverse_rib_count_per_plate
  min: 3
  max: 9
  unit: ribs
  note: ribs reported but not measured; print as fine ridges across the pad face
references:
- doi: 10.3390/insects15090650
  arxiv: null
  title: Leg Attachment Devices of Tiger Beetles (Coleoptera, Cicindelidae) and Their
    Relationship to Their Habitat Preferences
  year: 2024
  resolved: true
tags:
- adhere
- grasp
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'All measured values in the fetched text (mean +/- SD, n=3): setal shaft length
  89.50 +/- 2.80 um with base width 5.14 +/- 0.33 um (Ci. sachalinensis), 78.19 +/-
  6.71 um and 4.97 +/- 0.17 um (Co. separata), 59.42 +/- 3.69 um and 5.57 +/- 0.07
  um (Cy. kaleea); spoon-like terminal plate 33.43 +/- 2.77 um long by 8.19 +/- 0.29
  um wide, 43.66 +/- 1.00 um by 7.42 +/- 0.30 um, and 18.56 +/- 1.90 um by 7.65 +/-
  0.83 um in the same order; densities 0.32, 0.24 and 0.24 setae per 100 um2, counted
  in a 50 x 50 um (2500 um2) frame divided by 25. Five tarsomeres per tarsus; male
  tarsomeres I-III enlarged and plated, IV-V nearly bald (five pairs of short setae
  on IV, three on V); male meso- and metatarsi without adhesive setae; females without
  adhesive setae throughout. Tricondyla pulchripes (stems) three setae types on male
  protarsi, two on meso- and metatarsi; Neocollyris linearis (leaves) three types
  on all male tarsi, two on female; types named elongated spoon-like, elliptical,
  branched, filament-like, discoidal, spatulate, tapered. NO adhesion pressure, peel
  force or friction coefficient is measured in the fetched text, which stops before
  the arboreal morphometrics. bio_scale_mm is the setal shaft length in mm (0.059-0.09)
  because the source reports no pad extent in mm - flagged as spine-scale, not whole-pad-scale.
  Overlap: restates pad_bristle (bristle array) and pad_microspine (spines in a pad)
  at far lower density, and the transverse plate ribs duplicate pad_tread directional
  facings (shark riblet, tree-frog hexagon channel). Confidence 0.3: a 5-150 mm FDM
  print reproduces the shape but real contact area per scaled post collapses, so beetle-level
  adhesion is not expected; keep it as a sparse self-conforming post field with directional
  ribs for wiping smooth surfaces without vacuum.'
provenance:
  query: beetle mandible inspired gripper
  seed: c024
  source: openalex
  worker: c024
  batch: 4
---

# Tiger beetle spoon-setae tarsal pad

Organism: Male tiger beetles (Cicindelidae: Cicindela sachalinensis, Cosmodela separata, Cylindera kaleea), ventral surface of enlarged protarsomeres I-III.

Structure. The first three male forefoot segments are enlarged and flattened into a plate carrying a sparse field of long straight-shafted setae, each ending in an elongated spoon-shaped terminal plate whose ventral face is crossed by regular transverse ribs. Arboreal relatives add elliptical, branched and filament-like setae, up to three types per tarsus.

Function. It lets a male hold smooth substrates, vertically and upside down, while running at high speed, and grip the female during mating. Only males of the ground species have it; the stem- and leaf-living species carry more setae types over all their tarsi.

Mechanism. Each slender shaft is a compliant cantilever that lets its terminal plate find its own best contact, so load is shared only by the plates that touch. The spatulate plate flattens onto the substrate and its transverse ribs multiply the contact edge, giving dry, directional adhesion released by peeling from one end, with no glandular glue and no vacuum.

Scale: organism 0.059 to 0.09 mm; proposed brick 12 to 30 mm.

References:
- Leg Attachment Devices of Tiger Beetles (Coleoptera, Cicindelidae) and Their Relationship to Their Habitat Preferences (2024), doi:10.3390/insects15090650

Notes. All measured values in the fetched text (mean +/- SD, n=3): setal shaft length 89.50 +/- 2.80 um with base width 5.14 +/- 0.33 um (Ci. sachalinensis), 78.19 +/- 6.71 um and 4.97 +/- 0.17 um (Co. separata), 59.42 +/- 3.69 um and 5.57 +/- 0.07 um (Cy. kaleea); spoon-like terminal plate 33.43 +/- 2.77 um long by 8.19 +/- 0.29 um wide, 43.66 +/- 1.00 um by 7.42 +/- 0.30 um, and 18.56 +/- 1.90 um by 7.65 +/- 0.83 um in the same order; densities 0.32, 0.24 and 0.24 setae per 100 um2, counted in a 50 x 50 um (2500 um2) frame divided by 25. Five tarsomeres per tarsus; male tarsomeres I-III enlarged and plated, IV-V nearly bald (five pairs of short setae on IV, three on V); male meso- and metatarsi without adhesive setae; females without adhesive setae throughout. Tricondyla pulchripes (stems) three setae types on male protarsi, two on meso- and metatarsi; Neocollyris linearis (leaves) three types on all male tarsi, two on female; types named elongated spoon-like, elliptical, branched, filament-like, discoidal, spatulate, tapered. NO adhesion pressure, peel force or friction coefficient is measured in the fetched text, which stops before the arboreal morphometrics. bio_scale_mm is the setal shaft length in mm (0.059-0.09) because the source reports no pad extent in mm - flagged as spine-scale, not whole-pad-scale. Overlap: restates pad_bristle (bristle array) and pad_microspine (spines in a pad) at far lower density, and the transverse plate ribs duplicate pad_tread directional facings (shark riblet, tree-frog hexagon channel). Confidence 0.3: a 5-150 mm FDM print reproduces the shape but real contact area per scaled post collapses, so beetle-level adhesion is not expected; keep it as a sparse self-conforming post field with directional ribs for wiping smooth surfaces without vacuum.
