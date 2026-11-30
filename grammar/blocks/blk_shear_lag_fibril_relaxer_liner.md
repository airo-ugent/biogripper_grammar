---
id: blk_shear_lag_fibril_relaxer_liner
name: Shear-lag fibril relaxer liner
organism: Holothuria atra (black sea cucumber) dermis, in a shear-lag finite-element
  re-analysis
structure: Long stiff collagen fibrils (modelled 100 um long, aspect ratio about 1000)
  staggered end to end and bonded only through a thin interfibrillar matrix that can
  carry shear but no tension.
function: The tissue sinks stress while strain is held, which is how an echinoderm
  holds a new shape without springing back and without burning muscle on it; the same
  relaxability is what makes the material re-shapeable and injectable in the biomedical
  versions of this idea.
mechanism: At constant tissue strain the stress decays as two exponentials, and re-analysis
  of synchrotron fibril-strain data fits them to a fast matrix process (time constants
  11.7-20.4 s) plus a much slow one (171.7-229.4 s), read as crosslink splitting followed
  by macro-chain scission. Below 10% of the load-bearing macro-chains remain undamaged
  in the softened state, which is why a softened dermis is so compliant. The fibrils
  themselves barely change except in the stiffened solution, where the fitted fibril
  modulus rises about twofold (26.2-34.6 MPa) and relaxes on the slow tissue time.
bio_scale_mm:
- 1.8
- 12.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
- host_jaw
parameters:
- name: rod aspect ratio
  min: 50.0
  max: 1000.0
  unit: count
  note: model used fibril aspect ratio 1000; print span 50-1000 by trimming rod length
    at fixed section
- name: rod length
  min: 5.0
  max: 20.0
  unit: mm
  note: modelled fibril length 100 um, scaled up
- name: shear web thickness
  min: 0.4
  max: 1.6
  unit: mm
  note: the only load path between rods, so the main tuning knob
- name: rod-to-web modulus ratio
  min: 10.0
  max: 100.0
  unit: count
  note: fitted fibril modulus 26-35 MPa against a matrix many orders softer in the
    same table
- name: fast relaxation time
  min: 10.0
  max: 20.0
  unit: s
  note: model time constant tM1 11.7-20.4 s across the three bathing solutions
- name: slow relaxation time
  min: 170.0
  max: 230.0
  unit: s
  note: model time constant tM2 171.7-229.4 s
- name: hold strain while relaxing
  min: 5.0
  max: 50.0
  unit: '%'
  note: model applied 50% tissue strain; dermal failure strains are 20-60%
- name: stiffness change achievable
  min: 2.0
  max: 8.0
  unit: x
  note: 4-6x reported for potassium-enriched seawater, 2-3x for mechanical stimulation,
    up to 8x measured in dermal strips
references:
- doi: 10.3390/md21120610
  arxiv: null
  title: Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic?
  year: 2023
  resolved: true
- doi: 10.1371/journal.pone.0155673
  arxiv: null
  title: Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective
    Tissue of Sea Cucumbers
  year: 2016
  resolved: true
- doi: 10.1002/adfm.77289
  arxiv: null
  title: 'Mechanically Mutable Matrices: A Hierarchical Investigation of Decellularized
    Sea Cucumber Collagen as an Adaptable Scaffold Material'
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- grasp
- wipe
confidence: 0.65
status: verified
restricted: false
notes: 'Overlaps blk_sea_cucumber_dermis_stress_relaxation (the same paper already
  backs a library card) and blk_strain_stiffening_series_elastic_tendon in the opposite
  sense. The contribution is a printable geometry plus measurable targets: rigid rods
  joined only by a thin shear web reproduce stress decay at fixed strain, and the
  two Prony time constants and 2-8x stiffness swing give something to tune a TPU/PETG
  rod-and-web liner against, for a fingertip liner that is pulled onto a concave surface,
  then relaxes so the normal force settles instead of springing back. A decellularised-MCT
  result supports the same design rule: the mutability is in the matrix and fibril
  packing and survives removing every cell, so the brick needs no active element to
  hold a state. No FDM print reported by any source here; the tissue specimen was
  12 mm by 1.8 mm square, and print_scale_mm 45-80 mm is a fingertip liner sized to
  the gripper.'
provenance:
  query: sea cucumber dermis stiffness change mechanics
  seed: j025
  source: openalex
  worker: j025
  batch: 3
---

# Shear-lag fibril relaxer liner

Organism: Holothuria atra (black sea cucumber) dermis, in a shear-lag finite-element re-analysis.

Structure. Long stiff collagen fibrils (modelled 100 um long, aspect ratio about 1000) staggered end to end and bonded only through a thin interfibrillar matrix that can carry shear but no tension.

Function. The tissue sinks stress while strain is held, which is how an echinoderm holds a new shape without springing back and without burning muscle on it; the same relaxability is what makes the material re-shapeable and injectable in the biomedical versions of this idea.

Mechanism. At constant tissue strain the stress decays as two exponentials, and re-analysis of synchrotron fibril-strain data fits them to a fast matrix process (time constants 11.7-20.4 s) plus a much slow one (171.7-229.4 s), read as crosslink splitting followed by macro-chain scission. Below 10% of the load-bearing macro-chains remain undamaged in the softened state, which is why a softened dermis is so compliant. The fibrils themselves barely change except in the stiffened solution, where the fitted fibril modulus rises about twofold (26.2-34.6 MPa) and relaxes on the slow tissue time.

Scale: organism 1.8 to 12 mm; proposed brick 45 to 80 mm.

References:
- Is Stress Relaxation in Sea Cucumber Dermis Chemoelastic? (2023), doi:10.3390/md21120610
- Ultrastructural Changes Associated with Reversible Stiffening in Catch Connective Tissue of Sea Cucumbers (2016), doi:10.1371/journal.pone.0155673
- Mechanically Mutable Matrices: A Hierarchical Investigation of Decellularized Sea Cucumber Collagen as an Adaptable Scaffold Material (2026), doi:10.1002/adfm.77289

Notes. Overlaps blk_sea_cucumber_dermis_stress_relaxation (the same paper already backs a library card) and blk_strain_stiffening_series_elastic_tendon in the opposite sense. The contribution is a printable geometry plus measurable targets: rigid rods joined only by a thin shear web reproduce stress decay at fixed strain, and the two Prony time constants and 2-8x stiffness swing give something to tune a TPU/PETG rod-and-web liner against, for a fingertip liner that is pulled onto a concave surface, then relaxes so the normal force settles instead of springing back. A decellularised-MCT result supports the same design rule: the mutability is in the matrix and fibril packing and survives removing every cell, so the brick needs no active element to hold a state. No FDM print reported by any source here; the tissue specimen was 12 mm by 1.8 mm square, and print_scale_mm 45-80 mm is a fingertip liner sized to the gripper.
