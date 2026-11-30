---
id: blk_whiffletree_tendon_differential
name: Whiffletree tendon differential
organism: Homo sapiens (human four-finger flexor synergy, engineering abstraction)
structure: The four digital flexor tendons of the human hand leave the shared forearm
  muscle bellies as a coupled group and run side by side through the palm to the fingers.
  In the prosthetic versions this coupling is a small block holding a floating rocker
  lever, or in the later build two free-floating pulley sliders riding in their own
  guides, pulled by one input cord and handing the pull on to two short output cords
  that each serve a pair of fingers.
function: One muscle action closes all digits together while each still finds its
  own contact point, so the hand wraps irregular objects without the fingers fighting
  one another. In a robotic or prosthetic hand the same coupling lets one motor wrap
  four fingers around an arbitrary shape with no per-finger sensing or control.
mechanism: While every finger moves freely the differential splits the cord pull evenly
  across them. When one finger is stopped by an object its cord turns around the floating
  pulley so the spare travel goes to the finger sharing that cord, and when both fingers
  of a pair are stopped the lever rotates or the sliders translate so the other pair
  keeps closing. Force balance is set by the cord geometry rather than by control,
  so compliance to contact is built into the block; the female KIT hand replaced the
  rocker lever with two pulley sliders to cut the required input force, friction and
  size.
bio_scale_mm:
- 60.0
- 92.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: fingers driven per motor
  min: 2
  max: 4
  unit: count
  note: 'KIT: one motor drives four fingers through two paired tendons; Cheng 2019
    sends two motors to four fingers'
- name: floating pulley or slider count
  min: 1
  max: 4
  unit: count
  note: male KIT build 1 rocker lever plus 2 floating pulleys; female build 2 sliders
    of 2 pulleys each
- name: fixed guiding pulleys
  min: 1
  max: 2
  unit: count
  note: female build routes the motor tendon around one pulley of a slider, a fixed
    guide pulley, then to the other slider, anchoring the tail at the housing
- name: hand closing time
  min: 0.73
  max: 0.73
  unit: s
  note: KIT female prosthesis, 2 DC motors, 10 DoF, 377 g
- name: power grasp force
  min: 30
  max: 40.5
  unit: N
  note: 30 N cylindrical in Carrozza 2005; 40.5 N in KIT female
- name: block envelope width
  min: 30
  max: 70
  unit: mm
  note: must sit inside an anthropomorphic palm 77 to 87 mm wide
- name: cord wrap arc on floating pulley
  min: null
  max: null
  unit: deg
  note: not reported; sets how much spare travel transfers to the paired finger before
    the lever rotates
references:
- doi: 10.3389/fnbot.2022.815716
  arxiv: null
  title: 'Designing Prosthetic Hands With Embodied Intelligence: The KIT Prosthetic
    Hands'
  year: 2022
  resolved: true
- doi: 10.1109/robio49542.2019.8961650
  arxiv: null
  title: Design of a Highly Compliant Underactuated Prosthetic Hand
  year: 2019
  resolved: true
tags:
- grasp
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: nothing in bricks.json distributes one tendon across several fingers;
  the closest are route (tendon brick, no source card) and spool. This is the whiffletree
  and differential-tendon-routing item the class description in brief-01.md asks for,
  and a candidate source card for a new diff_block brick. Print scale: block sized
  to a 77 to 87 mm palm width rather than to the whole hand. Bio scale is the span
  of the four coupled metacarpal heads, taken from the anthropomorphic palm widths
  the sources report, not from an anatomy paper; the human framing is our abstraction
  because neither source names an anatomical structure. Doubt: no source states a
  print process or material for the lever and slider block, so criterion 1 rests on
  the mechanical argument (printed pulley bores in printed guides, cord over the bores).
  Cheng 2019 gives nothing beyond four fingers plus thumb, 2 motors, 3 joints and
  2 DoF per finger.'
provenance:
  query: adaptive prosthetic hand compliant fingers
  seed: s202
  source: openalex
  worker: s202
  batch: 1
---

# Whiffletree tendon differential

Organism: Homo sapiens (human four-finger flexor synergy, engineering abstraction).

Structure. The four digital flexor tendons of the human hand leave the shared forearm muscle bellies as a coupled group and run side by side through the palm to the fingers. In the prosthetic versions this coupling is a small block holding a floating rocker lever, or in the later build two free-floating pulley sliders riding in their own guides, pulled by one input cord and handing the pull on to two short output cords that each serve a pair of fingers.

Function. One muscle action closes all digits together while each still finds its own contact point, so the hand wraps irregular objects without the fingers fighting one another. In a robotic or prosthetic hand the same coupling lets one motor wrap four fingers around an arbitrary shape with no per-finger sensing or control.

Mechanism. While every finger moves freely the differential splits the cord pull evenly across them. When one finger is stopped by an object its cord turns around the floating pulley so the spare travel goes to the finger sharing that cord, and when both fingers of a pair are stopped the lever rotates or the sliders translate so the other pair keeps closing. Force balance is set by the cord geometry rather than by control, so compliance to contact is built into the block; the female KIT hand replaced the rocker lever with two pulley sliders to cut the required input force, friction and size.

Scale: organism 60 to 92 mm; proposed brick 30 to 60 mm.

References:
- Designing Prosthetic Hands With Embodied Intelligence: The KIT Prosthetic Hands (2022), doi:10.3389/fnbot.2022.815716
- Design of a Highly Compliant Underactuated Prosthetic Hand (2019), doi:10.1109/robio49542.2019.8961650

Notes. Overlap: nothing in bricks.json distributes one tendon across several fingers; the closest are route (tendon brick, no source card) and spool. This is the whiffletree and differential-tendon-routing item the class description in brief-01.md asks for, and a candidate source card for a new diff_block brick. Print scale: block sized to a 77 to 87 mm palm width rather than to the whole hand. Bio scale is the span of the four coupled metacarpal heads, taken from the anthropomorphic palm widths the sources report, not from an anatomy paper; the human framing is our abstraction because neither source names an anatomical structure. Doubt: no source states a print process or material for the lever and slider block, so criterion 1 rests on the mechanical argument (printed pulley bores in printed guides, cord over the bores). Cheng 2019 gives nothing beyond four fingers plus thumb, 2 motors, 3 joints and 2 DoF per finger.
