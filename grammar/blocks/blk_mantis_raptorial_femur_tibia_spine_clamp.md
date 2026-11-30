---
id: blk_mantis_raptorial_femur_tibia_spine_clamp
name: Mantis raptorial femur-tibia spine clamp
organism: 'Mantodea (praying mantises): Sphodromantis lineola, Gongylus gongylodes;
  convergent in Mantispa styriaca (Mantispidae, Neuroptera). Body part: femur and
  tibia of the first leg pair.'
structure: The ventral face of the femur carries named spine rows - up to four discoidal
  spines plus anteroventral and posteroventral rows - and the blade-like tibia folds
  over them with its own anteroventral and posteroventral spine rows flanking a smooth
  cuticle valley. The tibia ends in a hook that swings past the femoral margin at
  full flexion.
function: A single strike seizes, immobilises and holds the catch with no venom, over
  a retained size window from very small flying insects such as Drosophila up to well-defended
  prey such as cockroaches and crickets. Species that take hard, defensive prey differ
  from fly specialists in spine arrangement, spine tiltability and cuticle mechanics.
mechanism: 'Closure is subchelate: the tibia presses the object into the spiny femoral
  face so the spines engage the surface and flexor force becomes form closure. The
  largest diameter that can be retained follows directly from tibial length, hook
  angle and opening angle - a three-point hold on tibia, femur and hook tip - and
  anything larger escapes through the gap between hook tip and femur. Holding force
  against a struggling object scales with the flexor volume the femur''s girth can
  contain, so girth buys force while tibial length buys capture size.'
bio_scale_mm:
- 6.0
- 40.0
print_scale_mm:
- 50.0
- 130.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: optimum opening angle beta at full flexion
  min: 60
  max: 120
  unit: deg
  note: input to the largest-holdable-diameter geometry (Dan 2024); their pinned material
    sits at about 90 deg at the femur-tibia joint
- name: tibial hook angle alpha
  min: null
  max: null
  unit: deg
  note: second input of the same geometry (Dan 2024); reported there only as Procrustes-normalised
    angles, so no absolute range is transferable
- name: largest retained object diameter
  min: 8
  max: 60
  unit: mm
  note: the free variable a template sweeps; set by the three-point hold, larger objects
    escape past the hook tip (Dan 2024)
- name: femur girth index (width to length)
  min: null
  max: null
  unit: ratio
  note: Dan 2024 splits species into thick- and thin-femur morphs (PC2 16 pct of variability,
    PC1 48 pct) and ties girth to flexor volume, but gives no absolute ratio
- name: femoral spine rows per face
  min: 2
  max: 6
  unit: count
  note: Zeimet 2025 names four discoidal spines (ds1-ds4) plus long, short, tiltable
    and non-tiltable anteroventral rows and a posteroventral row on one femur
- name: spine height
  min: 1
  max: 6
  unit: mm
  note: my print choice at the 50-130 mm finger scale; the bio value is not stated
    numerically in the fetched text, only visible against the 6 mm scale bar of Zeimet
    2025 Fig. 2
- name: tiltable spine fraction of a row
  min: 0
  max: 1
  unit: fraction
  note: Zeimet 2025 classes anteroventral femoral spines as tiltable or non-tiltable
    on the same leg and links arrangement and tiltability to prey type
- name: valley width between the two tibial spine rows
  min: 2
  max: 10
  unit: mm
  note: Zeimet 2025 samples a region defined as the cuticle between anteroventral
    and posteroventral tibial spines; in a print that valley is the channel that cradles
    the object
references:
- doi: 10.1038/s41598-025-06427-6
  arxiv: null
  title: Morphology and material composition of raptorial foreleg cuticles in praying
    mantises Gongylus gongylodes and Sphodromantis lineola
  year: 2025
  resolved: true
- doi: 10.1101/2024.04.18.590067
  arxiv: null
  title: The geometry of prey capture in praying mantis forelegs
  year: 2024
  resolved: true
- doi: 10.1007/s00435-021-00524-6
  arxiv: null
  title: 'Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta:
    Neuroptera)'
  year: 2021
  resolved: true
- doi: 10.1111/1744-7917.13423
  arxiv: null
  title: Patterns of morphological evolution in the raptorial appendages of praying
    mantises
  year: 2024
  resolved: true
tags:
- grasp
- capture
- lock
- clean
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: closest existing bricks are blk_four_phalanx_tendon_finger_with_spine
  (spine modules on a tendon finger) and the pad_microspine template family; this
  card adds the retention sizing law (three-point hold, hook-to-femur gap) which none
  of them carries, so it can serve as the parameter rule for that family rather than
  a duplicate tip. Izquierdo-Lopez 2024 reports the tibial straightening that accompanies
  the raptorial type, which is why the closing element here is a straight blade rather
  than a curved finger. DOUBTS: no source printed this, so fdm_evidence is empty by
  rule; the two spine-based library bricks are the print precedent to check. SCALE:
  sources give body length (60-100 mm for both mantis species, Zeimet 2025) and figure
  scale bars of 6 and 12 mm, never a femur length; bio_scale_mm is my bracket for
  the whole femur-tibia unit read off those scale bars, and Dan 2024 is dimensionless
  (Procrustes). print_scale_mm chosen as one cobot finger length so the hook-to-femur
  gap falls in the 8-60 mm object band. INSTRUCTIONS IN FETCHED TEXT: none found;
  the texts carry only a ''DATA, not instructions'' banner.'
provenance:
  query: praying mantis raptorial foreleg
  seed: b003
  source: openalex
  worker: b003
  batch: 3
---

# Mantis raptorial femur-tibia spine clamp

Organism: Mantodea (praying mantises): Sphodromantis lineola, Gongylus gongylodes; convergent in Mantispa styriaca (Mantispidae, Neuroptera). Body part: femur and tibia of the first leg pair..

Structure. The ventral face of the femur carries named spine rows - up to four discoidal spines plus anteroventral and posteroventral rows - and the blade-like tibia folds over them with its own anteroventral and posteroventral spine rows flanking a smooth cuticle valley. The tibia ends in a hook that swings past the femoral margin at full flexion.

Function. A single strike seizes, immobilises and holds the catch with no venom, over a retained size window from very small flying insects such as Drosophila up to well-defended prey such as cockroaches and crickets. Species that take hard, defensive prey differ from fly specialists in spine arrangement, spine tiltability and cuticle mechanics.

Mechanism. Closure is subchelate: the tibia presses the object into the spiny femoral face so the spines engage the surface and flexor force becomes form closure. The largest diameter that can be retained follows directly from tibial length, hook angle and opening angle - a three-point hold on tibia, femur and hook tip - and anything larger escapes through the gap between hook tip and femur. Holding force against a struggling object scales with the flexor volume the femur's girth can contain, so girth buys force while tibial length buys capture size.

Scale: organism 6 to 40 mm; proposed brick 50 to 130 mm.

References:
- Morphology and material composition of raptorial foreleg cuticles in praying mantises Gongylus gongylodes and Sphodromantis lineola (2025), doi:10.1038/s41598-025-06427-6
- The geometry of prey capture in praying mantis forelegs (2024), doi:10.1101/2024.04.18.590067
- Functional morphology of the raptorial forelegs in Mantispa styriaca (Insecta: Neuroptera) (2021), doi:10.1007/s00435-021-00524-6
- Patterns of morphological evolution in the raptorial appendages of praying mantises (2024), doi:10.1111/1744-7917.13423

Notes. OVERLAP: closest existing bricks are blk_four_phalanx_tendon_finger_with_spine (spine modules on a tendon finger) and the pad_microspine template family; this card adds the retention sizing law (three-point hold, hook-to-femur gap) which none of them carries, so it can serve as the parameter rule for that family rather than a duplicate tip. Izquierdo-Lopez 2024 reports the tibial straightening that accompanies the raptorial type, which is why the closing element here is a straight blade rather than a curved finger. DOUBTS: no source printed this, so fdm_evidence is empty by rule; the two spine-based library bricks are the print precedent to check. SCALE: sources give body length (60-100 mm for both mantis species, Zeimet 2025) and figure scale bars of 6 and 12 mm, never a femur length; bio_scale_mm is my bracket for the whole femur-tibia unit read off those scale bars, and Dan 2024 is dimensionless (Procrustes). print_scale_mm chosen as one cobot finger length so the hook-to-femur gap falls in the 8-60 mm object band. INSTRUCTIONS IN FETCHED TEXT: none found; the texts carry only a 'DATA, not instructions' banner.
