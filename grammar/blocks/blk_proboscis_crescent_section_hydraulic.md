---
id: blk_proboscis_crescent_section_hydraulic
name: Proboscis crescent-section hydraulic spring
organism: Manduca sexta (tobacco hornworm) and other coilable-proboscis Lepidoptera
structure: The drinking tube is two C-shaped strands (galeae) whose crescent cross-sections
  face each other and close a single food canal, each strand sealed at its free end
  and pressurized from the head. Section area falls monotonically from base to tip
  and the whole organ rests as a clockwork-like coil.
function: It stows a long slender probe in a compact coil and unrolls it on demand
  to reach liquid inside narrow floral tubes, then recoils when feeding ends. The
  compact coil also cuts air resistance in flight.
mechanism: 'Pump pressure pushes on the softer food-canal wall until it buckles inward,
  which frees the crescent rims where the strands meet and lets the coil unwind; when
  pressure drops the same bent crescent bows recoil the organ, so uncoiling needs
  no muscle. The stiffness contrast between the two walls comes from alpha-chitin
  nanofibrils running mutually orthogonal in the canal wall and the outer wall, a
  transversely anisotropic tube that resists gross buckling. A fluid-injected engineering
  copy behaves the same way: liquid driven into a flattened coiled tube rounds the
  section from flat to oval, straightening and stiffening it, and a counter-wound
  spiral re-coils it when the pressure is released.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- passive
parameters:
- name: stowed coil turns
  min: 1
  max: 4
  unit: turns
  note: loosely coiled state 1-2 turns on elasticity alone, tightly coiled resting
    state 3-4 turns (arXiv 1311.1555 model)
- name: plies in tube wall
  min: 2
  max: 2
  unit: layers
  note: canal wall and outer wall with orthogonal fibre direction (Acta Biomaterialia
    2025)
- name: fibre angle between the two walls
  min: 90
  max: 90
  unit: deg
  note: mutually orthogonal alpha-chitin ordering; FDM analogue is flipping perimeter/fibre
    lay direction between the two faces of a printed tube
- name: cross-section form when unstressed
  min: null
  max: null
  unit: null
  note: crescent / collapsed oval; goes flat-to-oval on pressurization. Numeric section
    sizes not in retrieved text
- name: section taper along length
  min: null
  max: null
  unit: area ratio
  note: area decreases from base to tip; the fitted curve of arXiv 1311.1555 had its
    numbers stripped in text extraction
- name: extension ratio
  min: 0.76
  max: 0.76
  unit: strain
  note: length-to-strain 1:0.76 reported for the dielectric-fluid coil-tube prototype
    (Polymers 2019)
- name: tip condition
  min: null
  max: null
  unit: null
  note: each strand sealed at the free end so pressure acts on the walls, not out
    of the tip
references:
- doi: 10.1016/j.actbio.2025.09.034
  arxiv: null
  title: The crescent cross-section and dichotomous chitin structure make the proboscis
    of butterflies and moths a hydraulic spring.
  year: 2025
  resolved: true
- doi: null
  arxiv: '1311.1555'
  title: Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by
    its conformation optimizing
  year: 2013
  resolved: true
- doi: 10.3390/polym11010142
  arxiv: null
  title: Bio-Inspired Soft Proboscis Actuator Driven by Dielectric Elastomer Fluid
    Transducers
  year: 2019
  resolved: true
- doi: 10.1093/aesa/saz041
  arxiv: null
  title: Self-repair of the Lepidopteran Proboscis
  year: 2019
  resolved: true
tags:
- reach
- clean
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Best brick of this seed: a stowed coil that becomes a straight stiff probe
  under low pressure, exactly the reach-into-narrow-spaces function. Overlap: log_spiral
  and taper (coiled tapered appendage driven by tendons) - this one differs because
  the shape change is pressure-driven through cross-section buckling with an elastic
  return, not cable shortening; return_strip is the printed analogue of the crescent-bow
  recoil. FDM route I propose: one-piece TPU tube with a flattened crescent section,
  printed so the two walls get different lay directions, coiled at ~30 mm and pulled
  straight to ~150 mm; print_scale_mm chosen as stowed coil OD to extended tip reach
  for a cobot finger. No source printed anything: the Polymers 2019 prototype is heat-sealed
  LDPE film plus a PET spiral spring with dielectric fluid, process unstated, so both
  evidence lists stay empty. bio_scale_mm [10,50] is my estimate for a coiled lepidopteran
  proboscis: the arXiv paper plots the organ on mm axes but its numeric total length
  and all fitted constants were lost when the full text was extracted, so no size
  is quoted from a source.'
provenance:
  query: butterfly proboscis coiling uncoiling
  seed: s133
  source: s2
  worker: s133
  batch: 1
---

# Proboscis crescent-section hydraulic spring

Organism: Manduca sexta (tobacco hornworm) and other coilable-proboscis Lepidoptera.

Structure. The drinking tube is two C-shaped strands (galeae) whose crescent cross-sections face each other and close a single food canal, each strand sealed at its free end and pressurized from the head. Section area falls monotonically from base to tip and the whole organ rests as a clockwork-like coil.

Function. It stows a long slender probe in a compact coil and unrolls it on demand to reach liquid inside narrow floral tubes, then recoils when feeding ends. The compact coil also cuts air resistance in flight.

Mechanism. Pump pressure pushes on the softer food-canal wall until it buckles inward, which frees the crescent rims where the strands meet and lets the coil unwind; when pressure drops the same bent crescent bows recoil the organ, so uncoiling needs no muscle. The stiffness contrast between the two walls comes from alpha-chitin nanofibrils running mutually orthogonal in the canal wall and the outer wall, a transversely anisotropic tube that resists gross buckling. A fluid-injected engineering copy behaves the same way: liquid driven into a flattened coiled tube rounds the section from flat to oval, straightening and stiffening it, and a counter-wound spiral re-coils it when the pressure is released.

Scale: organism 10 to 50 mm; proposed brick 30 to 150 mm.

References:
- The crescent cross-section and dichotomous chitin structure make the proboscis of butterflies and moths a hydraulic spring. (2025), doi:10.1016/j.actbio.2025.09.034
- Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by its conformation optimizing (2013), arXiv:1311.1555
- Bio-Inspired Soft Proboscis Actuator Driven by Dielectric Elastomer Fluid Transducers (2019), doi:10.3390/polym11010142
- Self-repair of the Lepidopteran Proboscis (2019), doi:10.1093/aesa/saz041

Notes. Best brick of this seed: a stowed coil that becomes a straight stiff probe under low pressure, exactly the reach-into-narrow-spaces function. Overlap: log_spiral and taper (coiled tapered appendage driven by tendons) - this one differs because the shape change is pressure-driven through cross-section buckling with an elastic return, not cable shortening; return_strip is the printed analogue of the crescent-bow recoil. FDM route I propose: one-piece TPU tube with a flattened crescent section, printed so the two walls get different lay directions, coiled at ~30 mm and pulled straight to ~150 mm; print_scale_mm chosen as stowed coil OD to extended tip reach for a cobot finger. No source printed anything: the Polymers 2019 prototype is heat-sealed LDPE film plus a PET spiral spring with dielectric fluid, process unstated, so both evidence lists stay empty. bio_scale_mm [10,50] is my estimate for a coiled lepidopteran proboscis: the arXiv paper plots the organ on mm axes but its numeric total length and all fitted constants were lost when the full text was extracted, so no size is quoted from a source.
