---
id: blk_claw_sharpness_fracture_scaling_trade
name: Claw sharpness-fracture scaling trade-off
organism: Gromphadorhina portentosa and Nauphoeta cinerea (cockroaches), Atta cephalotes
  (leaf-cutter ant), Carausius morosus (stick insect) - pretarsal claws
structure: A single stiff pretarsal claw tapering to a rounded tip; the functional
  geometry is the tip diameter, taken as twice the radius of curvature of a circle
  fitted to the tip in SEM images, and it was measured across the full body-mass range
  of each species.
function: A sharp tip lets a small animal find a usable asperity on almost any surface,
  while a blunt tip resists breakage and wear - and the animal can only have one of
  the two.
mechanism: 'Interlock requires the tip diameter to be smaller than the diameter of
  the asperity it engages, and on a fractal surface the number of usable asperities
  per unit length scales as 1 over tip diameter, so blunting the tip thins out the
  grip options. Sharpening raises the stress at the tip, and an animal that must not
  break its claws has to blunt them faster than geometry alone predicts - mass to
  the 1/3 for isometry against mass to the 1/2 to hold tip stress constant. Centrifuge
  tests confirm the cost: the bigger individuals of the positively allometric species
  slipped at lower loads and held less of their own weight on the same surfaces.'
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 5.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tip-diameter scaling exponent on body mass
  min: 0.333
  max: 0.5
  unit: exponent
  note: isometry (1/3) to constant tip stress (1/2); each species deviates differently,
    which the authors read as different functional pressures
- name: interlock ratio D_CT over asperity diameter
  min: 0.0
  max: 1.0
  unit: '-'
  note: grip only exists below 1; above it only sliding friction remains
- name: usable asperities per unit scan length
  min: null
  max: null
  unit: 1/mm
  note: scales as 1 over tip diameter on fractal surfaces
- name: 80-grit nominal asperity size
  min: 0.19
  max: 0.19
  unit: mm
  note: manufacturer nominal particle size, roughly the maximum profile height and
    about four times RMS roughness
- name: body mass range, A. cephalotes trials
  min: 0.000297
  max: 0.0827
  unit: g
  note: n = 199 centrifuge runs on five rough surfaces
- name: body mass range, G. portentosa trials
  min: 0.0472
  max: 14.3
  unit: g
  note: n = 103
- name: printable hook tip radius floor
  min: 0.2
  max: 0.4
  unit: mm
  note: 'MY PROCESS ESTIMATE, not a source value: a 0.4 mm FDM nozzle cannot hold
    a sharper hook, so every printed brick sits at the blunt end of this trade-off'
- name: scan distance to find a usable asperity
  min: null
  max: null
  unit: mm
  note: grows with appendage size; a bigger printed finger compensates with more hooks
    or a wider sweep
references:
- doi: 10.1242/jeb.188391
  arxiv: null
  title: 'Scaling of claw sharpness: mechanical constraints reduce attachment performance
    in larger insects'
  year: 2018
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps blk_shear_switched_stress_concentration_attachment (same Labonte
  and Federle stress model behind the 1/2 exponent), blk_setal_array_tuned_to_asperity_spacing
  (the same size-matching rule applied to setae instead of single claws) and blk_sharpness_limited_thin_sheet_cutting
  (Atta claws, sharpness floor but for cutting rather than attachment). What this
  adds is the sizing law for a hook brick family: tip radius must stay below the target
  asperity size while the hook cross-section grows with the load it must not break
  under, so scale a hook up by adding hooks and preload, not by thickening one tip.
  bio_scale_mm is an estimate - the fetched text reports body masses and the 190 um
  grit size but the absolute claw tip diameters and claw lengths lie beyond the fetched
  20,000 characters. No print evidence; the study is SEM morphometry plus centrifuge.'
provenance:
  query: fly pulvilli claw attachment rough surface
  seed: b008
  source: s2
  worker: b008
  batch: 3
---

# Claw sharpness-fracture scaling trade-off

Organism: Gromphadorhina portentosa and Nauphoeta cinerea (cockroaches), Atta cephalotes (leaf-cutter ant), Carausius morosus (stick insect) - pretarsal claws.

Structure. A single stiff pretarsal claw tapering to a rounded tip; the functional geometry is the tip diameter, taken as twice the radius of curvature of a circle fitted to the tip in SEM images, and it was measured across the full body-mass range of each species.

Function. A sharp tip lets a small animal find a usable asperity on almost any surface, while a blunt tip resists breakage and wear - and the animal can only have one of the two.

Mechanism. Interlock requires the tip diameter to be smaller than the diameter of the asperity it engages, and on a fractal surface the number of usable asperities per unit length scales as 1 over tip diameter, so blunting the tip thins out the grip options. Sharpening raises the stress at the tip, and an animal that must not break its claws has to blunt them faster than geometry alone predicts - mass to the 1/3 for isometry against mass to the 1/2 to hold tip stress constant. Centrifuge tests confirm the cost: the bigger individuals of the positively allometric species slipped at lower loads and held less of their own weight on the same surfaces.

Scale: organism 0.1 to 2 mm; proposed brick 5 to 25 mm.

References:
- Scaling of claw sharpness: mechanical constraints reduce attachment performance in larger insects (2018), doi:10.1242/jeb.188391

Notes. Overlaps blk_shear_switched_stress_concentration_attachment (same Labonte and Federle stress model behind the 1/2 exponent), blk_setal_array_tuned_to_asperity_spacing (the same size-matching rule applied to setae instead of single claws) and blk_sharpness_limited_thin_sheet_cutting (Atta claws, sharpness floor but for cutting rather than attachment). What this adds is the sizing law for a hook brick family: tip radius must stay below the target asperity size while the hook cross-section grows with the load it must not break under, so scale a hook up by adding hooks and preload, not by thickening one tip. bio_scale_mm is an estimate - the fetched text reports body masses and the 190 um grit size but the absolute claw tip diameters and claw lengths lie beyond the fetched 20,000 characters. No print evidence; the study is SEM morphometry plus centrifuge.
