---
id: blk_cephalopod_sucker_ring_teeth
name: Cephalopod sucker ring teeth
organism: Sepia lycidas (kisslip cuttlefish), sucker ring teeth inside the arm and
  hectocotylus suckers
structure: Each sucker is a soft rim around an infundibulum, and inside that rim sits
  a hard chitinous ring whose circumference carries many teeth standing proud of the
  contact opening. On arm suckers the teeth are short and blunt on the oral side and
  long and sharply curved on the aboral side; on hectocotylus suckers they are uniformly
  short and obtuse all the way round.
function: The teeth hook into prey so the arm can hold it and transfer it to the mouth,
  and they can injure what they grip. The hectocotylus instead grasps a batch of spermatophores
  and presses them against the female without scratching or puncturing them.
mechanism: The seal only positions the sucker; the load is then carried by dozens
  of small hooks that interlock with the object, so grip survives seal failure. Hooking
  ability is set by tooth length and by the curvature radius of the tip, small radius
  gripping hard and large radius acting as a blunt pad, which lets one organ geometry
  switch between damaging and non-damaging grasp. The teeth are built from suckerins,
  a beta-sheet-reinforced silk-like protein described as thermoplastic, so a hard
  ring and a soft rim can be the same material graded by structure.
bio_scale_mm:
- 1.45
- 2.3
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cup_diam_mm
  min: 8
  max: 25
  unit: mm
  note: printed sucker ring; biology 1.45 (hectocotylus) to 2.30 (arm) as reported
- name: tooth_height_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: blunt form vs hooked form; reported means 2.01 vs 4.90, ratio about 2.4
- name: teeth_per_ring
  min: 12
  max: 40
  unit: count
  note: many small hooks share the load instead of the seal
- name: tooth_tip_radius_mm
  min: 0.1
  max: 0.6
  unit: mm
  note: sharp vs obtuse; reported curvature radius 0.03 vs 0.06, ratio 2
- name: tooth_rake_deg
  min: 0
  max: 35
  unit: deg
  note: oral/aboral asymmetry, gives a directional grip
- name: rim_width_mm
  min: 1
  max: 4
  unit: mm
  note: soft sealing rim outside the toothed ring
- name: ring_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: stiff ring; PETG or 100 percent infill TPU insert
- name: pad_thickness_mm
  min: 2
  max: 8
  unit: mm
  note: compliant backing under the ring
references:
- doi: 10.15298/invertzool.21.1.02
  arxiv: null
  title: The shape of sucker ring teeth in the hectocotylized part of kisslip cuttlefish
    (Sepia lycidas)
  year: 2024
  resolved: true
- doi: 10.32657/10356/69647
  arxiv: null
  title: Biophysical characterization of squid's sucker ring teeth proteins
  year: 2017
  resolved: true
- doi: 10.1002/smll.202401859
  arxiv: null
  title: Harnessing Biomimicry for Controlled Adhesion on Material Surfaces
  year: 2024
  resolved: true
tags:
- grasp
- lock
- capture
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Measured values from Omura 2024 (FE-SEM, 4 males, mantle length 21.5 / 22.5
  / 23.4 / 28.1 cm): sucker tooth length oral 2.01 +/- 0.85 vs aboral 4.90 +/- 1.42
  (mean +/- SE with range bracketed in the text), tip curvature radius oral 0.06 +/-
  0.02 vs aboral 0.03 +/- 0.02, sucker diameter hectocotylus 1.45 +/- 0.29 vs arm
  2.30 +/- 0.36; p < 0.05 for the tooth comparisons and p < 0.01 for diameter. CAUTION:
  the extracted text gives no units for tooth length, curvature radius or diameter,
  and a 4.90 mm tooth on a 2.30 mm sucker is inconsistent, so the tooth numbers are
  probably not millimetres; I treated only the sucker diameters as mm (plausible for
  a 22 cm cuttlefish) and used the reported ratios (2.4x length, 2x tip radius) rather
  than their absolute scale. Print scale chosen as a 15-45 mm fingertip pad carrying
  an 8-25 mm toothed ring, i.e. the sucker scaled up 10-20x so tooth features clear
  the roughly 0.2 mm FDM floor; teeth 0.5-2 mm proud are printable on a 0.4 mm nozzle.
  No source printed this mechanism. The biological tooth material is a protein (suckerin,
  beta-sheet nanodomains in an amorphous Gly-rich network, sequence homology to silk;
  the NTU thesis lists a section on thermoplastic properties of SRT but its extract
  is front matter, so no values are taken from it), which I read as an argument for
  same-filament grading (100 percent infill or a PETG ring) rather than a two-material
  requirement. Overlap: closest existing brick is pad_microspine (hinged spines in
  a soft pad); this card adds a closed ring of radial teeth inside a sealing rim plus
  a paired blunt/sharp tooth setting with measured ratios from a mollusc. pad_bristle
  and pad_core share the post-in-soft-matrix idea. For this gripper the blunt ring
  is the non-damaging variant for wet or soft media and the sharp asymmetric ring
  is the scraping anchorage.'
provenance:
  query: octopus sucker teeth gripper
  seed: c020
  source: openalex
  worker: c020
  batch: 4
---

# Cephalopod sucker ring teeth

Organism: Sepia lycidas (kisslip cuttlefish), sucker ring teeth inside the arm and hectocotylus suckers.

Structure. Each sucker is a soft rim around an infundibulum, and inside that rim sits a hard chitinous ring whose circumference carries many teeth standing proud of the contact opening. On arm suckers the teeth are short and blunt on the oral side and long and sharply curved on the aboral side; on hectocotylus suckers they are uniformly short and obtuse all the way round.

Function. The teeth hook into prey so the arm can hold it and transfer it to the mouth, and they can injure what they grip. The hectocotylus instead grasps a batch of spermatophores and presses them against the female without scratching or puncturing them.

Mechanism. The seal only positions the sucker; the load is then carried by dozens of small hooks that interlock with the object, so grip survives seal failure. Hooking ability is set by tooth length and by the curvature radius of the tip, small radius gripping hard and large radius acting as a blunt pad, which lets one organ geometry switch between damaging and non-damaging grasp. The teeth are built from suckerins, a beta-sheet-reinforced silk-like protein described as thermoplastic, so a hard ring and a soft rim can be the same material graded by structure.

Scale: organism 1.45 to 2.3 mm; proposed brick 15 to 45 mm.

References:
- The shape of sucker ring teeth in the hectocotylized part of kisslip cuttlefish (Sepia lycidas) (2024), doi:10.15298/invertzool.21.1.02
- Biophysical characterization of squid's sucker ring teeth proteins (2017), doi:10.32657/10356/69647
- Harnessing Biomimicry for Controlled Adhesion on Material Surfaces (2024), doi:10.1002/smll.202401859

Notes. Measured values from Omura 2024 (FE-SEM, 4 males, mantle length 21.5 / 22.5 / 23.4 / 28.1 cm): sucker tooth length oral 2.01 +/- 0.85 vs aboral 4.90 +/- 1.42 (mean +/- SE with range bracketed in the text), tip curvature radius oral 0.06 +/- 0.02 vs aboral 0.03 +/- 0.02, sucker diameter hectocotylus 1.45 +/- 0.29 vs arm 2.30 +/- 0.36; p < 0.05 for the tooth comparisons and p < 0.01 for diameter. CAUTION: the extracted text gives no units for tooth length, curvature radius or diameter, and a 4.90 mm tooth on a 2.30 mm sucker is inconsistent, so the tooth numbers are probably not millimetres; I treated only the sucker diameters as mm (plausible for a 22 cm cuttlefish) and used the reported ratios (2.4x length, 2x tip radius) rather than their absolute scale. Print scale chosen as a 15-45 mm fingertip pad carrying an 8-25 mm toothed ring, i.e. the sucker scaled up 10-20x so tooth features clear the roughly 0.2 mm FDM floor; teeth 0.5-2 mm proud are printable on a 0.4 mm nozzle. No source printed this mechanism. The biological tooth material is a protein (suckerin, beta-sheet nanodomains in an amorphous Gly-rich network, sequence homology to silk; the NTU thesis lists a section on thermoplastic properties of SRT but its extract is front matter, so no values are taken from it), which I read as an argument for same-filament grading (100 percent infill or a PETG ring) rather than a two-material requirement. Overlap: closest existing brick is pad_microspine (hinged spines in a soft pad); this card adds a closed ring of radial teeth inside a sealing rim plus a paired blunt/sharp tooth setting with measured ratios from a mollusc. pad_bristle and pad_core share the post-in-soft-matrix idea. For this gripper the blunt ring is the non-damaging variant for wet or soft media and the sharp asymmetric ring is the scraping anchorage.
