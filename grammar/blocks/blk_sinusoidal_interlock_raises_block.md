---
id: blk_sinusoidal_interlock_raises_block
name: Sinusoidal interlock raises block friction
organism: Hierarchical biological interlocking (the source says the approach is inspired
  by biological systems but names no taxon or body part)
structure: A beam assembled from unbonded interlocking blocks whose mating surfaces
  carry a sinusoidal morphology with controllable amplitude and wavelength, with finer
  corrugation superposed on it so the interlock is hierarchical.
function: Load is carried by geometry and interface friction alone, with no adhesive,
  which is how such assemblies reach combinations of stiffness, strength and toughness
  unavailable to the base material; the beam is compliant until the interlocks engage,
  then stiffens sharply.
mechanism: Under transverse loading the sinusoids interdigitate, so the surfaces must
  ride up their own slopes and the effective friction coefficient of the interface
  rises well above the material value. That contribution collapses onto a single criterion
  combining surface curvature and surface gradient, and with a well-chosen morphology
  the structure reaches the theoretical strength and toughness limit at realistic
  friction coefficients. Precompressing the stack axially with a tendon would tune
  when the morphology engages and hence the global stiffness - that tendon part is
  my proposal for the brick, not a result in the source.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: interface amplitude
  min: 0.5
  max: 5
  unit: mm
  note: the source varies sinusoid amplitude; it is a numerical study on non-dimensional
    beams, so the window is my FDM-realisable choice
- name: interface wavelength
  min: 5
  max: 40
  unit: mm
  note: the source varies wavelength independently of amplitude
- name: amplitude to wavelength ratio
  min: 0.1
  max: 0.5
  unit: ratio
  note: the surface-gradient term in the failure criterion; my printable window
- name: hierarchy level
  min: 1
  max: 2
  unit: count
  note: second, finer corrugation superposed on the first, which is the biological
    move
- name: blocks per beam
  min: 3
  max: 12
  unit: count
  note: unbonded blocks; my proposal for a finger-length brick
- name: interface friction coefficient
  min: 0.2
  max: 0.6
  unit: coefficient
  note: the realistic window the design must live in; TPU on PLA and PLA on PLA sit
    in this band, which is my reading, not the source's
- name: axial precompression
  min: 5
  max: 50
  unit: N
  note: my proposal for engaging the interlock with a tendon, by analogy with the
    bead-jamming card
references:
- doi: 10.1115/1.4062348
  arxiv: '2212.06454'
  title: Beam-like topologically interlocked structures with hierarchical interlocking
  year: 2022
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'This is the hit that matches the seed query literally, but it is a numerical-simulation
  study, so nothing was printed in it and both print lists are empty by design; it
  is carded for the transferable design rule (interface amplitude, wavelength and
  curvature set the effective friction, so a dry block chain can be made to reach
  its strength limit with realistic friction). It has no named organism and no reported
  dimensions, which is the weakest point of this card - it needs zoology grounding
  (an actual interlocking skeletal element) before promotion. bio_scale_mm is the
  modelled beam-segment scale standing in for the functional unit, and print_scale_mm
  assumes a 2 to 6 block finger or wrist link. Overlap: same principle as blk_beaded_string
  and the tendon-jammed bead column carded above (contact pressure plus friction as
  the stiffener), and the geometry idea meets blk_joggle_crimped_lap_seam_with_interlocking_keys,
  blk_mechanically_interlocked_soft_to_hard_print_seam, blk_osteoderm_suture_interlocking_hinge
  and blk_dual_faced_re_entrant_interlocked_mail. Carded separately from those because
  it is the only source here that treats interface morphology as a tunable parameter
  with a quantitative criterion.'
provenance:
  query: topologically interlocked structure tunable stiffness tendon
  seed: j020
  source: s2
  worker: j020
  batch: 3
---

# Sinusoidal interlock raises block friction

Organism: Hierarchical biological interlocking (the source says the approach is inspired by biological systems but names no taxon or body part).

Structure. A beam assembled from unbonded interlocking blocks whose mating surfaces carry a sinusoidal morphology with controllable amplitude and wavelength, with finer corrugation superposed on it so the interlock is hierarchical.

Function. Load is carried by geometry and interface friction alone, with no adhesive, which is how such assemblies reach combinations of stiffness, strength and toughness unavailable to the base material; the beam is compliant until the interlocks engage, then stiffens sharply.

Mechanism. Under transverse loading the sinusoids interdigitate, so the surfaces must ride up their own slopes and the effective friction coefficient of the interface rises well above the material value. That contribution collapses onto a single criterion combining surface curvature and surface gradient, and with a well-chosen morphology the structure reaches the theoretical strength and toughness limit at realistic friction coefficients. Precompressing the stack axially with a tendon would tune when the morphology engages and hence the global stiffness - that tendon part is my proposal for the brick, not a result in the source.

Scale: organism 10 to 100 mm; proposed brick 40 to 120 mm.

References:
- Beam-like topologically interlocked structures with hierarchical interlocking (2022), doi:10.1115/1.4062348

Notes. This is the hit that matches the seed query literally, but it is a numerical-simulation study, so nothing was printed in it and both print lists are empty by design; it is carded for the transferable design rule (interface amplitude, wavelength and curvature set the effective friction, so a dry block chain can be made to reach its strength limit with realistic friction). It has no named organism and no reported dimensions, which is the weakest point of this card - it needs zoology grounding (an actual interlocking skeletal element) before promotion. bio_scale_mm is the modelled beam-segment scale standing in for the functional unit, and print_scale_mm assumes a 2 to 6 block finger or wrist link. Overlap: same principle as blk_beaded_string and the tendon-jammed bead column carded above (contact pressure plus friction as the stiffener), and the geometry idea meets blk_joggle_crimped_lap_seam_with_interlocking_keys, blk_mechanically_interlocked_soft_to_hard_print_seam, blk_osteoderm_suture_interlocking_hinge and blk_dual_faced_re_entrant_interlocked_mail. Carded separately from those because it is the only source here that treats interface morphology as a tunable parameter with a quantitative criterion.
