---
id: blk_palatal_rugae_shear_anvil
name: Palatal rugae shear anvil
organism: Mammalia hard palate; Sus scrofa domesticus and Homo sapiens, with Bovidae
  (dental-pad ruminants) as comparator
structure: The bony hard palate is covered by keratinised mucosa thrown into three
  to seven transverse ridges, the rugae, separated by shallow grooves, tallest near
  the incisors and fading back toward the soft palate; the tongue presses a soft bolus
  against them.
function: It gives the tongue a ridged anvil to press a compressible food mass against
  so it can be held, crushed and swept off the palate in one direction, and it keeps
  the interface from floating on saliva by draining fluid forward along the grooves.
mechanism: A compliant mass clamped between a moving surface and a rigid ridged anvil
  is locked by line contact on each ridge, which concentrates the clamping load into
  a few high-pressure lines and raises shear resistance without needing high overall
  clamp force. The ridges are transverse, so resistance peaks against the wiping stroke
  and drops along it, and the grooves give the squeezed fluid an escape path, preventing
  a lubrication film from letting the medium slide. For a brick this is the anvil
  face behind the sponge, not the face against the wall.
bio_scale_mm:
- 15.0
- 45.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: Ridge count on the anvil
  min: 3
  max: 7
  unit: count
  note: human and pig rugae row; my knowledge, not in the seed sources
- name: Ridge pitch
  min: 3
  max: 8
  unit: mm
  note: spacing of transverse rugae, palate scale
- name: Ridge height
  min: 0.5
  max: 2.0
  unit: mm
  note: must bite into a sponge skin without cutting it; chosen
- name: Ridge face rake
  min: 30
  max: 70
  unit: deg
  note: transverse ridges give anisotropic shear resistance
- name: Drainage groove depth
  min: 0.3
  max: 1.2
  unit: mm
  note: fluid escape so a wet cloth or sponge does not hydroplane on the holder
- name: Clamp force behind the medium
  min: 10
  max: 45
  unit: N
  note: upper end of the wiping forces measured by Tsuji et al. 2025
- name: Media stiffness levels to hold
  min: 3
  max: 3
  unit: count
  note: Tsuji et al. 2025 built sponges at 3 stiffness x 3 friction levels; the anvil
    must work across that spread
- name: Press-then-shear stroke length
  min: 20
  max: 100
  unit: mm
  note: Hristov et al. 2020 label the demonstrated dab as pressing then moving along
    the surface, short/long; no numeric lengths given
references:
- doi: 10.1109/lra.2024.3497713
  arxiv: '2505.06451'
  title: 'Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation
    learning with Force-Torque feedback and pre-trained object representations'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2006.09107'
  title: Learning from Demonstration with Weakly Supervised Disentanglement
  year: 2020
  resolved: true
- doi: null
  arxiv: '2608.00730'
  title: 'Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains
    and Surfaces with Segmented Pushing Trajectories'
  year: 2026
  resolved: true
tags:
- grasp
- wipe
- clean
- scrape
- conform
confidence: 0.75
status: verified
restricted: false
notes: 'PROVENANCE: the palate anatomy and its function are my own zoological/anatomical
  knowledge; none of the seed papers mentions an organism. What the papers supply
  is the load case: Lu et al. 2026 states that effective cleaning needs a controlled
  normal force plus enough tangential friction to shear material off the surface,
  Tsuji et al. 2025 gives the measured force range and the 3x3 media matrix, and Hristov
  et al. 2020 defines the press-then-shear (dabbing) cycle in demonstrated strokes.
  Highest confidence of the set because a ridged PETG or dense-TPU anvil plate inside
  a pad holder is a trivial FDM print; the risk is not printability but whether ridge
  line-contact actually grips a open-cell foam skin without tearing it, which needs
  a bench pull test. Overlaps: blk_primate_friction_ridge_moisture_pad and blk_fingertip_friction_ridge_grip_skin
  are ridges on the OUTSIDE contact surface gripping an object; blk_elongated_hexagonal_wet_drainage_pockets
  covers wet drainage. New here is the mating anvil inside the holder, with the wiping
  medium remaining the outer surface.'
provenance:
  query: sponge wiping robot
  seed: m005
  source: arxiv
  worker: m005
  batch: 3
---

# Palatal rugae shear anvil

Organism: Mammalia hard palate; Sus scrofa domesticus and Homo sapiens, with Bovidae (dental-pad ruminants) as comparator.

Structure. The bony hard palate is covered by keratinised mucosa thrown into three to seven transverse ridges, the rugae, separated by shallow grooves, tallest near the incisors and fading back toward the soft palate; the tongue presses a soft bolus against them.

Function. It gives the tongue a ridged anvil to press a compressible food mass against so it can be held, crushed and swept off the palate in one direction, and it keeps the interface from floating on saliva by draining fluid forward along the grooves.

Mechanism. A compliant mass clamped between a moving surface and a rigid ridged anvil is locked by line contact on each ridge, which concentrates the clamping load into a few high-pressure lines and raises shear resistance without needing high overall clamp force. The ridges are transverse, so resistance peaks against the wiping stroke and drops along it, and the grooves give the squeezed fluid an escape path, preventing a lubrication film from letting the medium slide. For a brick this is the anvil face behind the sponge, not the face against the wall.

Scale: organism 15 to 45 mm; proposed brick 30 to 60 mm.

References:
- Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation learning with Force-Torque feedback and pre-trained object representations (2025), doi:10.1109/lra.2024.3497713
- Learning from Demonstration with Weakly Supervised Disentanglement (2020), arXiv:2006.09107
- Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains and Surfaces with Segmented Pushing Trajectories (2026), arXiv:2608.00730

Notes. PROVENANCE: the palate anatomy and its function are my own zoological/anatomical knowledge; none of the seed papers mentions an organism. What the papers supply is the load case: Lu et al. 2026 states that effective cleaning needs a controlled normal force plus enough tangential friction to shear material off the surface, Tsuji et al. 2025 gives the measured force range and the 3x3 media matrix, and Hristov et al. 2020 defines the press-then-shear (dabbing) cycle in demonstrated strokes. Highest confidence of the set because a ridged PETG or dense-TPU anvil plate inside a pad holder is a trivial FDM print; the risk is not printability but whether ridge line-contact actually grips a open-cell foam skin without tearing it, which needs a bench pull test. Overlaps: blk_primate_friction_ridge_moisture_pad and blk_fingertip_friction_ridge_grip_skin are ridges on the OUTSIDE contact surface gripping an object; blk_elongated_hexagonal_wet_drainage_pockets covers wet drainage. New here is the mating anvil inside the holder, with the wiping medium remaining the outer surface.
