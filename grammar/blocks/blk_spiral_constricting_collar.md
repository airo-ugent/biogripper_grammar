---
id: blk_spiral_constricting_collar
name: Spiral constricting collar
organism: Serpentes trunk, elephant trunk and grapevine tendrils (spiral muscle systems,
  built as a coiled FREE by Singh et al. 2018)
structure: A fibre-reinforced tube laid as a helix around the object, so its wall
  bears on the object along one continuous spiral line instead of a closed ring.
function: Constrains or grips a post, cylinder or limb by radial pressure that appears
  when the helix is shortened along its own axis; the built version wraps a forearm
  as a soft orthosis that offloads the wrist.
mechanism: Contracting the helical element is converted into radial squeeze by the
  coil geometry, giving a mechanical connection with uniform force distribution around
  the object. Modelled as a string on a cylinder, the blocked force and therefore
  the constriction force are attenuated as peripheral contact forces couple in along
  the spiral, so a long wrap delivers less clamping at its far end than a short one.
  The authors state the attenuation explicitly as the design trade-off of the coiled
  layout.
bio_scale_mm:
- 25.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
parameters:
- name: coil_mean_radius_mm
  min: 20
  max: 45
  unit: mm
  note: proposed printed span (bottle neck to forearm); the abstract gives no coil
    dimensions
- name: coil_pitch_mm
  min: 5
  max: 25
  unit: mm
  note: proposed; pitch sets turn count for a given collar length
- name: turn_count
  min: 2
  max: 6
  unit: turns
  note: proposed; force decays along the turns, so use the fewest turns that cover
    the object
- name: post_radius_mm
  min: 15
  max: 45
  unit: mm
  note: diameter of the object the collar constricts; matched to the target set (tube,
    bottle, petri dish rim)
- name: band_width_mm
  min: 5
  max: 15
  unit: mm
  note: proposed
- name: attenuated_blocked_force
  min: null
  max: null
  unit: null
  note: the paper quantifies the reduction in blocked force experimentally and by
    model, but no numbers are in the abstract I had
references:
- doi: 10.1088/1748-3190/aab19c
  arxiv: null
  title: Design and analysis of coiled fiber reinforced soft pneumatic actuator
  year: 2018
  resolved: true
tags:
- wrap
- grasp
- conform
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'Recorded pneumatic because that is how the source drives it; the paper''s
  own model is a tensioned string, so a tendon pulling the helix shorter reproduces
  the same radial squeeze, which is the version this library could use (criterion
  2 bars pneumatics - curator decides). Overlaps card 1 (same constricting action)
  but is a different realisation: a pre-wound helix tightened axially around a post,
  with the coil axis along the object, rather than loops wound onto the object. It
  is also different from log_spiral, which grasps by curling in from its tip. Only
  abstract available: the paper does not say the actuator was 3D printed, and FREEs
  are commonly moulded, so both evidence lists are empty rather than guessed. Mechanical
  argument for a printed version: a TPU helical band, or a PETG spine with an elastomeric
  wrap, with a cord inside a lumen along the helix; pulling the cord shortens the
  helix and tightens it on the post. bio_scale_mm is the biological spiral coil (snake
  loop) the authors cite, inferred from snake and trunk sizes, not a quoted measurement;
  the engineered collar in the paper is forearm-sized.'
provenance:
  query: snake constriction coiling force
  seed: s014
  source: openalex
  worker: s014
  batch: 1
---

# Spiral constricting collar

Organism: Serpentes trunk, elephant trunk and grapevine tendrils (spiral muscle systems, built as a coiled FREE by Singh et al. 2018).

Structure. A fibre-reinforced tube laid as a helix around the object, so its wall bears on the object along one continuous spiral line instead of a closed ring.

Function. Constrains or grips a post, cylinder or limb by radial pressure that appears when the helix is shortened along its own axis; the built version wraps a forearm as a soft orthosis that offloads the wrist.

Mechanism. Contracting the helical element is converted into radial squeeze by the coil geometry, giving a mechanical connection with uniform force distribution around the object. Modelled as a string on a cylinder, the blocked force and therefore the constriction force are attenuated as peripheral contact forces couple in along the spiral, so a long wrap delivers less clamping at its far end than a short one. The authors state the attenuation explicitly as the design trade-off of the coiled layout.

Scale: organism 25 to 120 mm; proposed brick 40 to 120 mm.

References:
- Design and analysis of coiled fiber reinforced soft pneumatic actuator (2018), doi:10.1088/1748-3190/aab19c

Notes. Recorded pneumatic because that is how the source drives it; the paper's own model is a tensioned string, so a tendon pulling the helix shorter reproduces the same radial squeeze, which is the version this library could use (criterion 2 bars pneumatics - curator decides). Overlaps card 1 (same constricting action) but is a different realisation: a pre-wound helix tightened axially around a post, with the coil axis along the object, rather than loops wound onto the object. It is also different from log_spiral, which grasps by curling in from its tip. Only abstract available: the paper does not say the actuator was 3D printed, and FREEs are commonly moulded, so both evidence lists are empty rather than guessed. Mechanical argument for a printed version: a TPU helical band, or a PETG spine with an elastomeric wrap, with a cord inside a lumen along the helix; pulling the cord shortens the helix and tightens it on the post. bio_scale_mm is the biological spiral coil (snake loop) the authors cite, inferred from snake and trunk sizes, not a quoted measurement; the engineered collar in the paper is forearm-sized.
