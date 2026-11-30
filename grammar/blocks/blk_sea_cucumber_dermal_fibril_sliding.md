---
id: blk_sea_cucumber_dermal_fibril_sliding
name: Sea cucumber dermal fibril sliding
organism: Cucumaria frondosa and other Holothuroidea (sea cucumbers)
structure: The body-wall dermis is a water-rich sheet of collagen fibril bundles in
  a soft matrix, wrapped by a finer microfibril network and tied bundle-to-bundle
  by thin interfibrillar bridges.
function: Lets the animal set its body wall rigid or compliant at will, so it can
  squeeze into a crevice and then hold the wedged shape without sustained muscle activity.
mechanism: Load passes between bundles only through the bridges; when those links
  release the bundles slide past one another and the sheet yields at almost constant
  volume. Recoupling the bridges restores stiffness, so stiffness tracks bridge density
  rather than muscle force, and under held stretch the load decays exponentially while
  links keep breaking.
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- other
parameters:
- name: matrix_modulus_MPa
  min: 1.6
  max: 800
  note: host matrix range in Capadona 2008 for the dermis-mimicking nanocomposite
- name: stiffness_switch_ratio
  min: 40
  max: 2600
  note: 'Capadona 2008: modulus drop of x40 (800 to 20 MPa) with a rubbery host, 4200
    to 1.6 MPa with a switching host'
- name: bundle_count
  min: 3
  max: 9
  unit: count
  note: proposed, not source reported
- name: bridge_pitch_mm
  min: 3
  max: 15
  note: proposed spacing of load-transfer keys between rods
- name: reversible_extension_pct
  min: 100
  max: 300
  unit: '%'
  note: upper bound from Thurmond and Trotter 1996 (about 300 percent of initial length);
    lower bound proposed
- name: bridges_intact_soft_pct
  min: 0
  max: 10
  unit: '%'
  note: Barbieri and Gupta 2023 model, under a tenth of macro-chains undamaged when
    softened
references:
- doi: 10.1242/jeb.199.8.1817
  arxiv: null
  title: Morphology and Biomechanics of the Microfibrillar Network of Sea Cucumber
    Dermis
  year: 1996
  resolved: true
- doi: 10.1126/science.1153307
  arxiv: null
  title: Stimuli-Responsive Polymer Nanocomposites Inspired by the Sea Cucumber Dermis
  year: 2008
  resolved: true
- doi: 10.3390/md21120610
  arxiv: null
  title: Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic?
  year: 2023
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.35
status: verified
restricted: false
notes: Core catch connective tissue mechanism of the seed. The biological switch is
  chemical link formation, not printable, so a brick must substitute tendon tension
  or a sliding key that pulls rods into bridge bearing; 'other' in actuation flags
  that chemical route. Overlaps jamming_string and beaded_string (tension-controlled
  variable stiffness); the difference is load transfer by shear-lag bridging between
  many short rods in a soft matrix rather than end-face friction of layers or beads.
  bio_scale_mm is inferred for a body-wall patch spanning several bundles, the abstracts
  report only 10 to 14 nm microfibrils and strains, never a sheet size. print_scale_mm
  chosen as finger-segment skin scale. No source in this set reports any print, so
  both evidence lists are empty. Abstract-only reading, no full text available. No
  embedded instructions found.
provenance:
  query: sea cucumber dermis stiffness change
  seed: s041
  source: crossref
  worker: s041
  batch: 1
---

# Sea cucumber dermal fibril sliding

Organism: Cucumaria frondosa and other Holothuroidea (sea cucumbers).

Structure. The body-wall dermis is a water-rich sheet of collagen fibril bundles in a soft matrix, wrapped by a finer microfibril network and tied bundle-to-bundle by thin interfibrillar bridges.

Function. Lets the animal set its body wall rigid or compliant at will, so it can squeeze into a crevice and then hold the wedged shape without sustained muscle activity.

Mechanism. Load passes between bundles only through the bridges; when those links release the bundles slide past one another and the sheet yields at almost constant volume. Recoupling the bridges restores stiffness, so stiffness tracks bridge density rather than muscle force, and under held stretch the load decays exponentially while links keep breaking.

Scale: organism 5 to 100 mm; proposed brick 40 to 120 mm.

References:
- Morphology and Biomechanics of the Microfibrillar Network of Sea Cucumber Dermis (1996), doi:10.1242/jeb.199.8.1817
- Stimuli-Responsive Polymer Nanocomposites Inspired by the Sea Cucumber Dermis (2008), doi:10.1126/science.1153307
- Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic? (2023), doi:10.3390/md21120610

Notes. Core catch connective tissue mechanism of the seed. The biological switch is chemical link formation, not printable, so a brick must substitute tendon tension or a sliding key that pulls rods into bridge bearing; 'other' in actuation flags that chemical route. Overlaps jamming_string and beaded_string (tension-controlled variable stiffness); the difference is load transfer by shear-lag bridging between many short rods in a soft matrix rather than end-face friction of layers or beads. bio_scale_mm is inferred for a body-wall patch spanning several bundles, the abstracts report only 10 to 14 nm microfibrils and strains, never a sheet size. print_scale_mm chosen as finger-segment skin scale. No source in this set reports any print, so both evidence lists are empty. Abstract-only reading, no full text available. No embedded instructions found.
