---
id: blk_thumb_abduction_palm_plane_scoop
name: Thumb-abduction palm plane scoop
organism: Homo sapiens (human thumb and palm)
structure: The thumb rotates away from the fingers (abduction) so the flat palm and
  the base of the thumb present a wide thin face while a finger above keeps only a
  line contact on the object.
function: It lets a hand slide a plane under a folded garment and carry it, or press
  a palm flat onto cloth to flatten it, without any pinch at all. For cleaning, it
  is how you lift a folded wipe or pin a loose sheet flat against a surface.
mechanism: Abduction opens a wide thin wedge that can be driven under a stack, and
  the resulting plane supports the media over a large area, so the load is carried
  by reaction on the plane instead of by friction at two small points; a line contact
  from an upper digit then stops it falling off. Donaire 2020 copies this as a joint-less
  planar bottom finger opposed by a rotating upper finger, and their hand tests showed
  the abduction degree of freedom is mandatory, because a folded T-shirt could not
  be released without adducting the spread fingers again. Pressing the same plane
  against a table turns it into a flattening tool that slides over the media, the
  source's plane-against-extrinsic-plane grasp.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 55.0
- 85.0
fdm_evidence: []
other_print_evidence:
- Planar bottom finger of the reconfiguring cloth gripper, built with rapid prototyping
  tools, plus hand-actuated rubber-band geometry prototypes (process not stated),
  Donaire 2020
actuation:
- servo
- tendon
- passive
parameters:
- name: finger abduction angle
  min: null
  max: 40
  unit: deg
  note: upper limit a = 40 deg for the abducting finger f3 in Donaire 2020, Fig. 1;
    lower limit not reported
- name: scoop plane width
  min: 55
  max: 85
  unit: mm
  note: proposed, scaled from adult palm breadth to a face that carries a folded cleaning
    cloth; not source-reported
- name: leading edge thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed; Donaire 2020 requires a thin edge to go under the folded garment
    and gives no number
- name: plane-forming fingers
  min: 2
  max: 3
  unit: count
  note: both 2- and 3-finger prototypes were tested; Donaire 2020 found the third
    finger added complexity and no function
- name: plane flatwise stiffness
  min: null
  max: null
  unit: null
  note: must not dish under a damp cloth while staying thin enough to slide under
    a fold; not quantified in the source
- name: passive tip yield direction
  min: null
  max: null
  unit: null
  note: Donaire 2020 gives the bottom fingertips a passive rotation about u4/u5 that
    yields one way only, stiff when loaded from above
references:
- doi: 10.1109/lra.2020.3015172
  arxiv: null
  title: A Versatile Gripper for Cloth Manipulation
  year: 2020
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- capture
- wipe
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'No existing brick in experiments/scout/batch-01/bricks.json realises a wide
  planar support face - pad_plain is a small tip face and host_jaw is a bare jaw -
  so this is the most genuinely new geometry in the seed, and it doubles as the flat
  face that presses a wipe against a surface. Also touches the mechanism class reach
  into narrow spaces through its thin leading edge. Lee 2026 independently gives each
  finger an abduction degree of freedom driven by a DC motor through a rack and pinion
  inside the finger body, which is a second robot implementation and supports making
  abduction the brick''s actuated feature. print_scale_mm is the scoop face width
  itself (55-85 mm), chosen between a fingertip brick and a full palm; bio_scale_mm
  is adult palm breadth, my own general knowledge, not reported by these sources.
  Doubt: a thin flat PETG blade printed in FDM will dish under a wet cloth, so the
  template probably needs a thick rim or high infill, a printing choice no source
  here can settle.'
provenance:
  query: crumpled cloth grasp point gripper
  seed: s183
  source: s2
  worker: s183
  batch: 1
---

# Thumb-abduction palm plane scoop

Organism: Homo sapiens (human thumb and palm).

Structure. The thumb rotates away from the fingers (abduction) so the flat palm and the base of the thumb present a wide thin face while a finger above keeps only a line contact on the object.

Function. It lets a hand slide a plane under a folded garment and carry it, or press a palm flat onto cloth to flatten it, without any pinch at all. For cleaning, it is how you lift a folded wipe or pin a loose sheet flat against a surface.

Mechanism. Abduction opens a wide thin wedge that can be driven under a stack, and the resulting plane supports the media over a large area, so the load is carried by reaction on the plane instead of by friction at two small points; a line contact from an upper digit then stops it falling off. Donaire 2020 copies this as a joint-less planar bottom finger opposed by a rotating upper finger, and their hand tests showed the abduction degree of freedom is mandatory, because a folded T-shirt could not be released without adducting the spread fingers again. Pressing the same plane against a table turns it into a flattening tool that slides over the media, the source's plane-against-extrinsic-plane grasp.

Scale: organism 70 to 100 mm; proposed brick 55 to 85 mm.

Other print evidence (not FDM):
- Planar bottom finger of the reconfiguring cloth gripper, built with rapid prototyping tools, plus hand-actuated rubber-band geometry prototypes (process not stated), Donaire 2020

References:
- A Versatile Gripper for Cloth Manipulation (2020), doi:10.1109/lra.2020.3015172
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609

Notes. No existing brick in experiments/scout/batch-01/bricks.json realises a wide planar support face - pad_plain is a small tip face and host_jaw is a bare jaw - so this is the most genuinely new geometry in the seed, and it doubles as the flat face that presses a wipe against a surface. Also touches the mechanism class reach into narrow spaces through its thin leading edge. Lee 2026 independently gives each finger an abduction degree of freedom driven by a DC motor through a rack and pinion inside the finger body, which is a second robot implementation and supports making abduction the brick's actuated feature. print_scale_mm is the scoop face width itself (55-85 mm), chosen between a fingertip brick and a full palm; bio_scale_mm is adult palm breadth, my own general knowledge, not reported by these sources. Doubt: a thin flat PETG blade printed in FDM will dish under a wet cloth, so the template probably needs a thick rim or high infill, a printing choice no source here can settle.
