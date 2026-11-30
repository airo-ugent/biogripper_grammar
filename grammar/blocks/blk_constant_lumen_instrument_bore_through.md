---
id: blk_constant_lumen_instrument_bore_through
name: Constant-lumen instrument bore through taper
organism: Loxodonta africana (African elephant) proboscis
structure: 'The trunk is an elongated nose: the nasal airway runs its whole length
  and opens at the nostrils on the tip while the organ around it tapers and bends
  freely. Hansen''s robot copies that with an extra, tendon-unused hole of fixed radius
  in every disc of a tapered stack, bored through the arm for an endoscopic tool and
  camera.'
function: In the animal, breathing, smelling and probing all reach the very tip at
  any trunk posture, so the most sensitive tissue can be put into gaps far narrower
  than the shoulder that carries it. In the robot the same bore delivers an instrument,
  camera, brush shaft or media line to a place the outside of the arm could never
  present.
mechanism: 'The lumen diameter is deliberately decoupled from the taper: disc radii,
  thicknesses and pitch follow the logarithmic ratio but the tool hole keeps a constant
  radius, so the wall around the bore thins toward the tip instead of the bore closing
  down. Stacking the discs keeps the holes near-coaxial, guiding a semi-stiff tool
  through an arm that is simultaneously curving into a spiral. Anything passed through
  it is therefore unaffected by the bend state of the continuum, which is the property
  a cleaning-instrument carrier needs.'
bio_scale_mm:
- 130.0
- 1700.0
print_scale_mm:
- 30.0
- 150.0
fdm_evidence:
- tapered TPU backbone whose printed discs each carry a constant-radius tool/camera
  bore with an endoscope routed through it, TPU backbone (disc material not stated),
  Hansen et al. 2026 (arXiv 2603.19124)
other_print_evidence: []
actuation:
- tendon
- other
parameters:
- name: bore radius
  min: null
  max: null
  unit: mm
  note: described as a hole of fixed radius sized for an endoscope and camera; numeric
    value not reported
- name: bore-to-disc offset
  min: null
  max: null
  unit: mm
  note: 'my proposed parameter: as discs shrink, the wall between bore and rim goes
    to zero, which sets the useful taper limit'
- name: tendon hole count
  min: 3
  max: 3
  unit: count
  note: three equidistant routing holes per disc plus the one reserved fixed-radius
    bore
- name: backbone length
  min: 100
  max: 345
  unit: mm
  note: source 345 mm; lower bound is my brick proposal
- name: disc count
  min: null
  max: null
  unit: count
  note: generator input; pitch shrinks with the taper so disc count rises for a given
    length
- name: taper angle
  min: null
  max: null
  unit: deg
  note: swept in simulation; optimum back-mapped from a curvature profile, value not
    legible in extracted text
references:
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- reach
- clean
- capture
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'New to the library: the closest existing brick is blk_sponge_tool_sheath_on_tapered_probe
  (tool carried on the outside of a tapered probe) and blk_crevice_wedging_tapered_probe_tip;
  this one is about an internal constant channel that survives the taper. ''other''
  in actuation = the carried instrument is advanced and driven independently (endoscope/manual
  feed, or a media or fluid line), which the source demonstrates only as teleoperated
  tool routing. Biological half of the card is my own analogy: the source gives only
  the robot bore, and ELEANOR (not cited in this card because it reports no lumen
  geometry) states breathing and smelling among trunk functions, from which the airway-through-taper
  reading follows. Wall thinning is unverified - I could not find a stated bore diameter.'
provenance:
  query: tapered continuum robot
  seed: c003
  source: arxiv
  worker: c003
  batch: 2
---

# Constant-lumen instrument bore through taper

Organism: Loxodonta africana (African elephant) proboscis.

Structure. The trunk is an elongated nose: the nasal airway runs its whole length and opens at the nostrils on the tip while the organ around it tapers and bends freely. Hansen's robot copies that with an extra, tendon-unused hole of fixed radius in every disc of a tapered stack, bored through the arm for an endoscopic tool and camera.

Function. In the animal, breathing, smelling and probing all reach the very tip at any trunk posture, so the most sensitive tissue can be put into gaps far narrower than the shoulder that carries it. In the robot the same bore delivers an instrument, camera, brush shaft or media line to a place the outside of the arm could never present.

Mechanism. The lumen diameter is deliberately decoupled from the taper: disc radii, thicknesses and pitch follow the logarithmic ratio but the tool hole keeps a constant radius, so the wall around the bore thins toward the tip instead of the bore closing down. Stacking the discs keeps the holes near-coaxial, guiding a semi-stiff tool through an arm that is simultaneously curving into a spiral. Anything passed through it is therefore unaffected by the bend state of the continuum, which is the property a cleaning-instrument carrier needs.

Scale: organism 130 to 1700 mm; proposed brick 30 to 150 mm.

FDM evidence:
- tapered TPU backbone whose printed discs each carry a constant-radius tool/camera bore with an endoscope routed through it, TPU backbone (disc material not stated), Hansen et al. 2026 (arXiv 2603.19124)

References:
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124

Notes. New to the library: the closest existing brick is blk_sponge_tool_sheath_on_tapered_probe (tool carried on the outside of a tapered probe) and blk_crevice_wedging_tapered_probe_tip; this one is about an internal constant channel that survives the taper. 'other' in actuation = the carried instrument is advanced and driven independently (endoscope/manual feed, or a media or fluid line), which the source demonstrates only as teleoperated tool routing. Biological half of the card is my own analogy: the source gives only the robot bore, and ELEANOR (not cited in this card because it reports no lumen geometry) states breathing and smelling among trunk functions, from which the airway-through-taper reading follows. Wall thinning is unverified - I could not find a stated bore diameter.
