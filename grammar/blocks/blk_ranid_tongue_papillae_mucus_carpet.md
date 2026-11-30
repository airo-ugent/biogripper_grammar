---
id: blk_ranid_tongue_papillae_mucus_carpet
name: Ranid tongue papillae-mucus carpet
organism: 'Sylvirana nigrovittata (black-marked frog, Anura: Ranidae), tongue dorsum'
structure: A cordate (heart-shaped) tongue whose dorsum is about 75 per cent trapezoidal
  filiform papillae (23.88 +/- 5.68 um wide, 38.83 +/- 6.57 um long) and about 25
  per cent disc-like fungiform papillae (52.95 +/- 14.64 um wide, 66.70 +/- 15.88
  um long) housing taste buds, with mucous openings between the fields.
function: The papillae field holds the prey and any fluid film on it while the tongue
  retracts, and the taller fungiform islands taste what they touch. For a gripper
  it is the pattern of a blunt-textured wet face that grips a film instead of skimming
  it.
mechanism: 'Dense blunt asperities raise real contact area and resist sliding along
  the papilla lean, while the gaps between them drain excess fluid so the interface
  stays thin and viscous rather than flooded. The 3:1 coverage split between gripping-only
  and taller sensory discs is the transferable design rule: most of the face is texture,
  a minority is taller and does something else.'
bio_scale_mm:
- 0.024
- 0.067
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: filiform papilla width
  min: 0.018
  max: 0.03
  unit: mm
  note: 23.88 +/- 5.68 um reported; a printed version is 15-50 times oversized
- name: filiform papilla length
  min: 0.032
  max: 0.045
  unit: mm
  note: 38.83 +/- 6.57 um
- name: fungiform papilla width
  min: 0.038
  max: 0.068
  unit: mm
  note: 52.95 +/- 14.64 um
- name: fungiform papilla length
  min: 0.051
  max: 0.083
  unit: mm
  note: 66.70 +/- 15.88 um, about 1.7 times the filiform height - the printed analogue
    is the tall minority feature
- name: coverage split, texture to tall features
  min: 0.25
  max: 0.75
  unit: area fraction
  note: the source's 75/25 filiform/fungiform division of the tongue dorsum; sweep
    the tall-feature fraction across this range
- name: printed asperity size
  min: 0.4
  max: 1.5
  unit: mm
  note: my proposal at a 0.4 mm nozzle; only the ratio law transfers, not the absolute
    size
- name: tongue outline
  min: null
  max: null
  unit: null
  note: cordate (heart-shaped), broad anteriorly - useful for a spoon-shaped wiping
    tip; the source reports shape qualitatively
references:
- doi: 10.37828/em.2024.78.16
  arxiv: null
  title: 'Scanning electron microscopy and light microscopy of tongue, fingers, toes,
    nuptial pad, and humeral gland in Sylvirana nigrovittata (Anura: Ranidae)'
  year: 2024
  resolved: true
tags:
- wipe
- clean
- capture
- adhere
- brush
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: repeats the texture idea of blk_cat_tongue_filiform_papillae_array
  (bricks.json:1064), blk_tongue_micropapillae_friction_carpet (:4340), blk_bat_tongue_filiform_papillae_brush
  (:740) and blk_dense_nanopillar_carpet_on_frog_pad (:1454). Its real contribution
  is the measured 75/25 coverage split and the paired filiform/fungiform dimensions
  for a ranid, plus mucous openings, none of which the existing cards name. Two doubts:
  (i) the source is descriptive SEM and histology, no force or adhesion measurement,
  so the mechanism sentence is my inference from the micromorphology; (ii) anurans
  are amphibians, not insects, plants, reptiles or molluscs - it is carded because
  it came off this chameleon-tongue query and carries the same body part (tongue dorsum).
  Every reported feature is 1-2 orders of magnitude below an FDM floor, which caps
  confidence at 0.45. No printing of any kind in the source.'
provenance:
  query: chameleon tongue prey capture adhesion
  seed: b028
  source: s2
  worker: b028
  batch: 3
---

# Ranid tongue papillae-mucus carpet

Organism: Sylvirana nigrovittata (black-marked frog, Anura: Ranidae), tongue dorsum.

Structure. A cordate (heart-shaped) tongue whose dorsum is about 75 per cent trapezoidal filiform papillae (23.88 +/- 5.68 um wide, 38.83 +/- 6.57 um long) and about 25 per cent disc-like fungiform papillae (52.95 +/- 14.64 um wide, 66.70 +/- 15.88 um long) housing taste buds, with mucous openings between the fields.

Function. The papillae field holds the prey and any fluid film on it while the tongue retracts, and the taller fungiform islands taste what they touch. For a gripper it is the pattern of a blunt-textured wet face that grips a film instead of skimming it.

Mechanism. Dense blunt asperities raise real contact area and resist sliding along the papilla lean, while the gaps between them drain excess fluid so the interface stays thin and viscous rather than flooded. The 3:1 coverage split between gripping-only and taller sensory discs is the transferable design rule: most of the face is texture, a minority is taller and does something else.

Scale: organism 0.024 to 0.067 mm; proposed brick 20 to 45 mm.

References:
- Scanning electron microscopy and light microscopy of tongue, fingers, toes, nuptial pad, and humeral gland in Sylvirana nigrovittata (Anura: Ranidae) (2024), doi:10.37828/em.2024.78.16

Notes. Overlap: repeats the texture idea of blk_cat_tongue_filiform_papillae_array (bricks.json:1064), blk_tongue_micropapillae_friction_carpet (:4340), blk_bat_tongue_filiform_papillae_brush (:740) and blk_dense_nanopillar_carpet_on_frog_pad (:1454). Its real contribution is the measured 75/25 coverage split and the paired filiform/fungiform dimensions for a ranid, plus mucous openings, none of which the existing cards name. Two doubts: (i) the source is descriptive SEM and histology, no force or adhesion measurement, so the mechanism sentence is my inference from the micromorphology; (ii) anurans are amphibians, not insects, plants, reptiles or molluscs - it is carded because it came off this chameleon-tongue query and carries the same body part (tongue dorsum). Every reported feature is 1-2 orders of magnitude below an FDM floor, which caps confidence at 0.45. No printing of any kind in the source.
