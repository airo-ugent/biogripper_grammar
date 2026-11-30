---
id: blk_sea_cucumber_dermis_stress_relaxation
name: Sea cucumber dermis stress relaxation
organism: Holothuroidea (sea cucumbers, finite element model of the dermal microstructure)
structure: 'The modelled dermis: collagen bundles joined by an interfibrillar matrix
  carrying two link populations, fast-splitting crosslinks between chains and much
  slower breaks in the macro-chains themselves.'
function: Under a held stretch the tissue load decays instead of springing back, which
  is how a softened wall takes a new shape while pushed through a gap and keeps it.
mechanism: Treating stiffness as decaying in time through first-order reaction kinetics
  of the interfibrillar matrix reproduces the measured exponential stress decay, fast
  link splitting carrying the early drop and slow chain scission the long tail. The
  softened state keeps under a tenth of undamaged macro-chains, so the sheet is nearly
  unbridged when soft.
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: intact_fraction_softened_pct
  min: 0
  max: 10
  unit: '%'
  note: Barbieri and Gupta 2023 model byproduct, undamaged macro-chains below 10 percent
    when softened
- name: load_shed_pct
  min: 50
  max: 90
  unit: '%'
  note: proposed share of peak load the pad gives up while seating; the abstract gives
    no values
- name: timescale_ratio
  min: 3
  max: 30
  unit: ratio
  note: proposed separation of fast and slow branches, the source says only that they
    are well separated
- name: slip_interface_pitch_mm
  min: 2
  max: 10
  note: proposed spacing of printed slip planes replacing the chemical link splitting
- name: slip_threshold_ratio
  min: 1.5
  max: 5.0
  unit: ratio
  note: proposed, the two interface populations must trigger at clearly different
    loads
references:
- doi: 10.3390/md21120610
  arxiv: null
  title: Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic?
  year: 2023
  resolved: true
- doi: 10.1242/jeb.199.8.1817
  arxiv: null
  title: Morphology and Biomechanics of the Microfibrillar Network of Sea Cucumber
    Dermis
  year: 1996
  resolved: true
tags:
- conform
- wipe
- stiffen
- grasp
confidence: 0.3
status: verified
restricted: false
notes: Task-relevant angle, a wiping pad that presses cloth into a concave bowl must
  stop springing back once conformed, that is shed load at held strain. Proposed brick
  is a layered pad with two populations of frictional slip interfaces, low-threshold
  splits plus high-threshold keys, giving a two-branch relaxation instead of pure
  elasticity. Caveats, the source is a hypothetical modelling study whose authors
  call it far from conclusive, the real mechanism is chemical kinetics, a print relaxes
  by TPU viscoelasticity on seconds-to-minutes timescales so the behaviour is a look-alike,
  and cycling may wear slip surfaces rather than reverse. Overlaps the conforming
  pads family and only loosely jamming_string. bio_scale_mm inferred for a held-strain
  specimen, no print evidence.
provenance:
  query: sea cucumber dermis stiffness change
  seed: s041
  source: crossref
  worker: s041
  batch: 1
---

# Sea cucumber dermis stress relaxation

Organism: Holothuroidea (sea cucumbers, finite element model of the dermal microstructure).

Structure. The modelled dermis: collagen bundles joined by an interfibrillar matrix carrying two link populations, fast-splitting crosslinks between chains and much slower breaks in the macro-chains themselves.

Function. Under a held stretch the tissue load decays instead of springing back, which is how a softened wall takes a new shape while pushed through a gap and keeps it.

Mechanism. Treating stiffness as decaying in time through first-order reaction kinetics of the interfibrillar matrix reproduces the measured exponential stress decay, fast link splitting carrying the early drop and slow chain scission the long tail. The softened state keeps under a tenth of undamaged macro-chains, so the sheet is nearly unbridged when soft.

Scale: organism 5 to 100 mm; proposed brick 40 to 90 mm.

References:
- Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic? (2023), doi:10.3390/md21120610
- Morphology and Biomechanics of the Microfibrillar Network of Sea Cucumber Dermis (1996), doi:10.1242/jeb.199.8.1817

Notes. Task-relevant angle, a wiping pad that presses cloth into a concave bowl must stop springing back once conformed, that is shed load at held strain. Proposed brick is a layered pad with two populations of frictional slip interfaces, low-threshold splits plus high-threshold keys, giving a two-branch relaxation instead of pure elasticity. Caveats, the source is a hypothetical modelling study whose authors call it far from conclusive, the real mechanism is chemical kinetics, a print relaxes by TPU viscoelasticity on seconds-to-minutes timescales so the behaviour is a look-alike, and cycling may wear slip surfaces rather than reverse. Overlaps the conforming pads family and only loosely jamming_string. bio_scale_mm inferred for a held-strain specimen, no print evidence.
