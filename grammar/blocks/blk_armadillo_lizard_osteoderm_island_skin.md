---
id: blk_armadillo_lizard_osteoderm_island_skin
name: Armadillo lizard osteoderm island skin
organism: Ouroborus cataphractus (armadillo lizard)
structure: 'Bony osteoderms embedded in the dermal layer of the skin, forming a spiny,
  near-continuous armour over head, body and tail rather than a separate carapace.
  Osteoderm thickness is not uniform: it varies over the body and between populations,
  measured on 13 populations by micro- and nano-computed tomography.'
function: 'Deters predator attack, and on the evidence of this study is set as much
  by climate as by predation: populations in more arid environments are relatively
  more armoured, and the mineralized skin also acts as a barrier to evaporative water
  loss.'
mechanism: 'A field of stiff islands in a soft membrane: the skin between plates takes
  essentially all the bending while the plates take in-plane tension and compression,
  so the shell can be thick and still hinge. Local bending stiffness scales with the
  cube of plate thickness, so a body-wide thickness gradient programs soft flanks
  and joints and a rigid back with no separate mechanism and no actuator. Because
  the islands are unconnected, a crack cannot run through the shell, which is why
  the armour keeps flexing as it thickens.'
bio_scale_mm:
- 2.0
- 200.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: island_diameter_mm
  min: 2
  max: 8
  unit: mm
  note: footprint of one rigid plate in the skin
- name: island_pitch_mm
  min: 3
  max: 12
  unit: mm
  note: centre-to-centre spacing; pitch minus diameter is the hinge width
- name: island_height_mm
  min: 0.8
  max: 3
  unit: mm
  note: the biological lever (osteoderm thickness); cubic effect on local bending
    stiffness
- name: membrane_thickness_mm
  min: 0.6
  max: 2.5
  unit: mm
  note: thin skin between islands; also the continuous backing that holds them
- name: coverage_pct
  min: 45
  max: 90
  unit: '%'
  note: plan-view fraction of the surface taken by islands; high coverage with wide
    gaps gives an armour-like but bendable pad
- name: gradient_steps
  min: 2
  max: 6
  unit: count
  note: discrete thickness zones along the brick, standing in for the biological thickness
    gradient
- name: spine_height_mm
  min: 0
  max: 3
  unit: mm
  note: optional raised spine on each island (the lizard's are keeled); useful for
    a scrape edge, set to 0 for a wipe face
- name: shell_curv_radius_mm
  min: 8
  max: 40
  unit: mm
  note: curvature of the finger back the skin is printed to lie on
references:
- doi: 10.1111/oik.05401
  arxiv: null
  title: 'Proximate causes of variation in dermal armour: insights from armadillo
    lizards'
  year: 2018
  resolved: true
- doi: 10.1002/jmor.10475
  arxiv: null
  title: Osteoderm morphology and development in the nine-banded armadillo, Dasypus
    novemcinctus (Mammalia, Xenarthra, Cingulata)
  year: 2006
  resolved: true
- doi: 10.7717/peerj.4066/fig-12
  arxiv: null
  title: 'Figure 12: Osteoderm morphometrics.'
  year: null
  resolved: true
tags:
- stiffen
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Adds a second organism and a different design principle to the same class:
  passive spatial stiffness programming (thick islands, thin membrane) instead of
  an active switch. Use as a finger-back or wrist skin that keeps a wiping pad flush
  on a convex pipe or inside a bowl while resisting puncture by a held instrument.
  Overlaps pad_scales / blk_snake_scale only in the word ''scale'': that brick is
  about anisotropic friction, this about structural bending stiffness; overlaps blk_brittle_star_ossicle
  in being mineralized units in a compliant matrix. EVIDENCE QUALITY: the 10.1111/oik.05401
  abstract gives no thicknesses, counts or body sizes, so bio_scale_mm [2, 200] is
  an estimate (individual osteoderms of order 1-3 mm, armadillo lizard of order 150-220
  mm total length) and every parameter is a printed-brick proposal; the nano-CT values
  and the population means must be read out of the full text by the curator, and 10.7717/peerj.4066/fig-12
  is cited as the morphometrics pointer only (I saw its caption, not the article).
  The species'' balling-up defence, tail clamped in the jaws, is a genuine passive
  armour lock and would be the better card, but it is NOT in the abstract I was given,
  so it is left out of mechanism and function here and flagged as unverified; do not
  promote it without the full text. print_scale_mm [30, 90] chosen as a skin that
  covers the back of one 90 mm finger or wraps a wrist link, with islands 2-8 mm so
  they survive 0.4 mm-nozzle printing and stay compliant. Plain print argument: monolithic
  TPU 95A print, islands as thickened zones with raised top surfaces, gradient done
  by stepping island height between zones; islands of PETG over a TPU skin is the
  two-material variant.'
provenance:
  query: armadillo osteoderm flexible armour
  seed: s045
  source: crossref
  worker: s045
  batch: 1
---

# Armadillo lizard osteoderm island skin

Organism: Ouroborus cataphractus (armadillo lizard).

Structure. Bony osteoderms embedded in the dermal layer of the skin, forming a spiny, near-continuous armour over head, body and tail rather than a separate carapace. Osteoderm thickness is not uniform: it varies over the body and between populations, measured on 13 populations by micro- and nano-computed tomography.

Function. Deters predator attack, and on the evidence of this study is set as much by climate as by predation: populations in more arid environments are relatively more armoured, and the mineralized skin also acts as a barrier to evaporative water loss.

Mechanism. A field of stiff islands in a soft membrane: the skin between plates takes essentially all the bending while the plates take in-plane tension and compression, so the shell can be thick and still hinge. Local bending stiffness scales with the cube of plate thickness, so a body-wide thickness gradient programs soft flanks and joints and a rigid back with no separate mechanism and no actuator. Because the islands are unconnected, a crack cannot run through the shell, which is why the armour keeps flexing as it thickens.

Scale: organism 2 to 200 mm; proposed brick 30 to 90 mm.

References:
- Proximate causes of variation in dermal armour: insights from armadillo lizards (2018), doi:10.1111/oik.05401
- Osteoderm morphology and development in the nine-banded armadillo, Dasypus novemcinctus (Mammalia, Xenarthra, Cingulata) (2006), doi:10.1002/jmor.10475
- Figure 12: Osteoderm morphometrics. (None), doi:10.7717/peerj.4066/fig-12

Notes. Adds a second organism and a different design principle to the same class: passive spatial stiffness programming (thick islands, thin membrane) instead of an active switch. Use as a finger-back or wrist skin that keeps a wiping pad flush on a convex pipe or inside a bowl while resisting puncture by a held instrument. Overlaps pad_scales / blk_snake_scale only in the word 'scale': that brick is about anisotropic friction, this about structural bending stiffness; overlaps blk_brittle_star_ossicle in being mineralized units in a compliant matrix. EVIDENCE QUALITY: the 10.1111/oik.05401 abstract gives no thicknesses, counts or body sizes, so bio_scale_mm [2, 200] is an estimate (individual osteoderms of order 1-3 mm, armadillo lizard of order 150-220 mm total length) and every parameter is a printed-brick proposal; the nano-CT values and the population means must be read out of the full text by the curator, and 10.7717/peerj.4066/fig-12 is cited as the morphometrics pointer only (I saw its caption, not the article). The species' balling-up defence, tail clamped in the jaws, is a genuine passive armour lock and would be the better card, but it is NOT in the abstract I was given, so it is left out of mechanism and function here and flagged as unverified; do not promote it without the full text. print_scale_mm [30, 90] chosen as a skin that covers the back of one 90 mm finger or wraps a wrist link, with islands 2-8 mm so they survive 0.4 mm-nozzle printing and stay compliant. Plain print argument: monolithic TPU 95A print, islands as thickened zones with raised top surfaces, gradient done by stepping island height between zones; islands of PETG over a TPU skin is the two-material variant.
