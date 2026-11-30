---
id: blk_stiffness_graded_ovipositor_shaft
name: Stiffness-graded ovipositor shaft
organism: Agaonidae fig wasps and braconid Diachasmimorpha longicaudata (Hymenoptera)
structure: One continuous cuticular tube whose sclerotisation varies along its length,
  with a comparatively soft shaft and a stiffer, thickened apex, while a spindle-shaped
  cavity and the rail geometry change over the last millimetre. Gross cross-section
  anatomy stays conserved across species from very small to very large, and only the
  proportions of wall to internal channel move.
function: 'The gradient lets the probe bend where control is needed and still puncture
  a hard skin without yielding at the business end, and it fixes in advance where
  the shaft will bow if the substrate pushes back. Substrate is written into the gradient:
  species boring wood keep a more compliant shaft than parasitoids of pupae.'
mechanism: Bending localises in the compliant zone while the stiff tip transmits the
  puncture load, so one axial input produces a repeatable curved path, which is also
  the second of the three steering hypotheses for insect probes, where differently
  sclerotised stiff and soft regions of neighbouring elements align. Flexural rigidity
  goes as modulus times second moment of area, so trading wall thickness against channel
  size tunes stiffness without changing the outside diameter or the rail fit. A tip-to-shaft
  modulus ratio near 1.5-2 at equal geometry is enough to bias where the bend happens.
bio_scale_mm:
- 0.9
- 6.3
print_scale_mm:
- 15.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: shaft Young modulus
  min: 0.73
  max: 0.92
  unit: GPa
  note: fig wasp ovipositor shafts, parasitoid and pollinator species (cited in Cerkvenik
    2019)
- name: tip Young modulus
  min: 1.42
  max: 1.42
  unit: GPa
  note: parasitoid fig wasp ovipositor tip, much stiffer than either shaft; the pollinator
    tip was not measured
- name: tip-to-shaft modulus ratio
  min: 1.54
  max: 1.95
  unit: ratio
  note: derived from the two reported moduli, at equal cross-section
- name: insect cuticle modulus range
  min: 0.1
  max: 75
  unit: GPa
  note: the whole span available to cuticle, which is what makes a material gradient
    possible in an animal (Cerkvenik 2019)
- name: substrate modulus probed
  min: 0.036
  max: 0.036
  unit: GPa
  note: 2 percent gel, E about 36 kPa, used for probing D. longicaudata
- name: wall-to-channel proportion
  min: null
  max: null
  unit: null
  note: reported as negative allometry of internal channel size with no absolute values
    (Cerkvenik 2026)
- name: printed graded zones
  min: 2
  max: 4
  unit: count
  note: 'proposal: graded infill density or a soft TPU body with a harder insert tip;
    no printed modulus is reported in this seed'
- name: printed gradient length
  min: 15
  max: 100
  unit: mm
  note: 'proposal: short version is a fingertip with a soft root and hard pad, long
    version a whole probe'
references:
- doi: 10.18174/462755
  arxiv: null
  title: 'Biomechanics of a parasitic wasp ovipositor : Probing for answers'
  year: 2019
  resolved: true
- doi: 10.1093/icb/icag129
  arxiv: null
  title: 'Slender but Strong: Substrate-Driven Adaptations in Parasitic Wasp Ovipositors'
  year: 2026
  resolved: true
- doi: 10.1111/joa.13216
  arxiv: null
  title: The ovipositor actuation mechanism of a parasitic wasp and its functional
    implications
  year: 2020
  resolved: true
- doi: 10.1186/s40850-018-0037-2
  arxiv: null
  title: Structure and function of the musculoskeletal ovipositor system of an ichneumonid
    wasp
  year: 2018
  resolved: true
tags:
- reach
- conform
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: same mechanism class as stiffness switching, but achieved passively
  by geometry and infill rather than by `jamming_string` beads or a vacuum; it is
  the no-moving-parts alternative to that brick, and it composes with the two probe
  cards. Scale choice: 15-100 mm, because a gradient only reads as a brick when the
  soft zone is at least a couple of perimeters thick and the whole part still fits
  a fingertip-to-probe envelope. Doubt and honest caveats: the 0.73-1.42 GPa values
  are from fig wasps (Agaonidae), not the wood wasp of this seed, and chapter 4 of
  the thesis measures the D. longicaudata gradient in numbers that fall outside the
  20 k character excerpt available here. The gradient itself is stated as a mechanism
  that facilitates bending and spatial probing control, so the concept is evidenced
  even where the value set is borrowed. Real print risk is TPU-to-PETG bonding in
  a dual-extrusion part; single-material graded infill is the safe first template.'
provenance:
  query: wood wasp ovipositor steering
  seed: s130
  source: openalex
  worker: s130
  batch: 1
---

# Stiffness-graded ovipositor shaft

Organism: Agaonidae fig wasps and braconid Diachasmimorpha longicaudata (Hymenoptera).

Structure. One continuous cuticular tube whose sclerotisation varies along its length, with a comparatively soft shaft and a stiffer, thickened apex, while a spindle-shaped cavity and the rail geometry change over the last millimetre. Gross cross-section anatomy stays conserved across species from very small to very large, and only the proportions of wall to internal channel move.

Function. The gradient lets the probe bend where control is needed and still puncture a hard skin without yielding at the business end, and it fixes in advance where the shaft will bow if the substrate pushes back. Substrate is written into the gradient: species boring wood keep a more compliant shaft than parasitoids of pupae.

Mechanism. Bending localises in the compliant zone while the stiff tip transmits the puncture load, so one axial input produces a repeatable curved path, which is also the second of the three steering hypotheses for insect probes, where differently sclerotised stiff and soft regions of neighbouring elements align. Flexural rigidity goes as modulus times second moment of area, so trading wall thickness against channel size tunes stiffness without changing the outside diameter or the rail fit. A tip-to-shaft modulus ratio near 1.5-2 at equal geometry is enough to bias where the bend happens.

Scale: organism 0.9 to 6.3 mm; proposed brick 15 to 100 mm.

References:
- Biomechanics of a parasitic wasp ovipositor : Probing for answers (2019), doi:10.18174/462755
- Slender but Strong: Substrate-Driven Adaptations in Parasitic Wasp Ovipositors (2026), doi:10.1093/icb/icag129
- The ovipositor actuation mechanism of a parasitic wasp and its functional implications (2020), doi:10.1111/joa.13216
- Structure and function of the musculoskeletal ovipositor system of an ichneumonid wasp (2018), doi:10.1186/s40850-018-0037-2

Notes. Overlap: same mechanism class as stiffness switching, but achieved passively by geometry and infill rather than by `jamming_string` beads or a vacuum; it is the no-moving-parts alternative to that brick, and it composes with the two probe cards. Scale choice: 15-100 mm, because a gradient only reads as a brick when the soft zone is at least a couple of perimeters thick and the whole part still fits a fingertip-to-probe envelope. Doubt and honest caveats: the 0.73-1.42 GPa values are from fig wasps (Agaonidae), not the wood wasp of this seed, and chapter 4 of the thesis measures the D. longicaudata gradient in numbers that fall outside the 20 k character excerpt available here. The gradient itself is stated as a mechanism that facilitates bending and spatial probing control, so the concept is evidenced even where the value set is borrowed. Real print risk is TPU-to-PETG bonding in a dual-extrusion part; single-material graded infill is the safe first template.
