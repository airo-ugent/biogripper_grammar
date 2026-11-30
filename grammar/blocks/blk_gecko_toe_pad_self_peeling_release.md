---
id: blk_gecko_toe_pad_self_peeling_release
name: Gecko toe-pad self-peeling release
organism: Gekkonidae (geckos)
structure: The toe pad is a row of keratin lamellae carrying split setae, hinged along
  the digit so that extending the toe rolls the lamellae up from one trailing edge.
  The pad is soft at the contact and stiff where it anchors to the toe.
function: Lets the animal stick hard enough to carry its body weight and then release
  in a fraction of a second, by peeling the pad off a surface rather than pulling
  it straight away. Thin smooth targets such as glass, wafers and film need the lowest
  peel force of all.
mechanism: Adhesion is carried over a contact area and released by propagating a crack
  front along a peeling line, so detachment effort depends on peel angle and area
  rather than on pull-off strength. Building a fixed peel angle into the mechanism
  makes release fast, repeatable and settable, so one pad can hold objects of very
  different weight. A mechanical gripper that also curls the pad can therefore keep
  the speed and load capacity of a rigid jaw while sticking only where it presses.
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: preset_peel_angle
  min: 0
  max: 90
  unit: deg
  note: 'source: adhesion is modulated through a preset peeling angle theta_B; the
    abstract names the angle but not its numeric range'
- name: tunable_adhesion_pressure
  min: 0
  max: 82.77
  unit: kPa
  note: 'source: reported adhesion strength range of the gripper'
- name: adhesion_switching_time
  min: 0
  max: 0.5
  unit: s
  note: 'source: adhesion switched in less than 0.5 s'
- name: printed_proxy_lamella_pitch
  min: 1
  max: 5
  unit: mm
  note: proposed; FDM can print the lamellar hinge and peel ramp, not the setae, so
    a printed version trades true fibrillar adhesion for a directional peel geometry
references:
- doi: 10.34133/research.0687
  arxiv: null
  title: Gecko Toe Pad-Inspired Robotic Gripper with Rapidly and Precisely Tunable
    Adhesion
  year: 2025
  resolved: true
- doi: 10.1109/lra.2019.2893154
  arxiv: null
  title: Capacitive Sensing for a Gripper With Gecko-Inspired Adhesive Film
  year: 2019
  resolved: true
tags:
- adhere
- grasp
- capture
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Strays from this seed''s assigned class (media handling); it belongs to adhesion
  without vacuum and the ranker may want to move it. Overlaps pad_scales (snake ventral
  scales, anisotropic friction) - same direction-dependent contact idea, different
  taxon - and replaces pad_plain as a tip; it adds a quantitative control law (preset
  peel angle, 0-82.77 kPa) and the release half of the problem, which no existing
  brick covers. Confidence is deliberately low for FDM: the peel geometry and hinge
  print well in TPU but the setal array does not, so a printed brick reproduces the
  switching, not the reported adhesion magnitude. Neither source states a print process
  for its adhesive film (Hashizume 2019 reports 2.6x pullout on rough surfaces versus
  soft rubber with films fabricated directly on the sensor), so both evidence lists
  are empty. bio_scale_mm is my estimate of a gecko digital pad unit, not a source
  number.'
provenance:
  query: fingernail inspired gripper thin object
  seed: s187
  source: s2
  worker: s187
  batch: 1
---

# Gecko toe-pad self-peeling release

Organism: Gekkonidae (geckos).

Structure. The toe pad is a row of keratin lamellae carrying split setae, hinged along the digit so that extending the toe rolls the lamellae up from one trailing edge. The pad is soft at the contact and stiff where it anchors to the toe.

Function. Lets the animal stick hard enough to carry its body weight and then release in a fraction of a second, by peeling the pad off a surface rather than pulling it straight away. Thin smooth targets such as glass, wafers and film need the lowest peel force of all.

Mechanism. Adhesion is carried over a contact area and released by propagating a crack front along a peeling line, so detachment effort depends on peel angle and area rather than on pull-off strength. Building a fixed peel angle into the mechanism makes release fast, repeatable and settable, so one pad can hold objects of very different weight. A mechanical gripper that also curls the pad can therefore keep the speed and load capacity of a rigid jaw while sticking only where it presses.

Scale: organism 5 to 25 mm; proposed brick 15 to 45 mm.

References:
- Gecko Toe Pad-Inspired Robotic Gripper with Rapidly and Precisely Tunable Adhesion (2025), doi:10.34133/research.0687
- Capacitive Sensing for a Gripper With Gecko-Inspired Adhesive Film (2019), doi:10.1109/lra.2019.2893154

Notes. Strays from this seed's assigned class (media handling); it belongs to adhesion without vacuum and the ranker may want to move it. Overlaps pad_scales (snake ventral scales, anisotropic friction) - same direction-dependent contact idea, different taxon - and replaces pad_plain as a tip; it adds a quantitative control law (preset peel angle, 0-82.77 kPa) and the release half of the problem, which no existing brick covers. Confidence is deliberately low for FDM: the peel geometry and hinge print well in TPU but the setal array does not, so a printed brick reproduces the switching, not the reported adhesion magnitude. Neither source states a print process for its adhesive film (Hashizume 2019 reports 2.6x pullout on rough surfaces versus soft rubber with films fabricated directly on the sensor), so both evidence lists are empty. bio_scale_mm is my estimate of a gecko digital pad unit, not a source number.
