---
id: blk_friction_jamming_by_twisted_tendons
name: Friction jamming by twisted tendons
organism: None reported in source (a twisted-string actuator abstracting an antagonistic
  vertebrate muscle pair)
structure: The driving tendon is a bundle of parallel strands whose two ends can be
  pulled and, separately, counter-rotated by the winch; it runs in a tight channel
  in the finger wall opposite an elastic element that pulls the other way.
function: 'One cable does two jobs: pulling it bends the finger, twisting it hardens
  the finger at almost unchanged posture, which is what a cleaning gripper needs when
  it has to push or scrape without losing its wrap.'
mechanism: 'Twisting makes the strands braid into each other and press radially outward
  against one another and against the channel, the fibre-jamming transition, while
  the induced shortening loads the antagonist so tension rises without motion. Peng
  2025 reports a 333 percent stiffness gain over the untwisted state, with bending
  and stiffness tests matching the finite-element model, and peak grasping force rising
  with it. Bluiminck 2023 is the same trick from the routing side: two tendons in
  balance let grasp force and joint stiffness be regulated independently.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: stiffness enhancement ratio
  min: 1
  max: 3.33
  unit: x
  note: 333% reported by Peng 2025 for the twisted state versus the loose state
- name: strands in the twisted bundle
  min: 2
  max: 12
  unit: strands
  note: proposed; source does not state a count
- name: strand diameter
  min: 0.2
  max: 1.0
  unit: mm
  note: proposed, in the range of the braided and monofilament tendons used elsewhere
    in this seed
- name: twist turns applied
  min: null
  max: null
  unit: turns
  note: not in the abstract; the sweep a template should cover
- name: channel bore clearance per strand
  min: 0.05
  max: 0.4
  unit: mm
  note: proposed; the jam needs interference, so this is the knob that sets the twist
    force
- name: antagonist return stiffness
  min: null
  max: null
  unit: N/mm
  note: the antagonist must resist the twist shortening; no value in these sources
references:
- doi: 10.1088/2631-8695/adda90
  arxiv: null
  title: Design and analysis of a variable stiffness tendon-driven soft gripper based
    on twisted tendons
  year: 2025
  resolved: true
- doi: 10.1109/case56687.2023.10260297
  arxiv: null
  title: An Underactuated Tendon-Driven Gripper with Variable Stiffness for Deformable
    Agri-Food Objects
  year: 2023
  resolved: true
tags:
- stiffen
- grasp
- lock
- wrap
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'Closest existing bricks: ''Twisted string tendon muscle'' (there twist is
  the muscle and produces stroke; here twist is purely the brake and stroke is held
  by the antagonist), ''Twist-to-wrap inextensible fabric sleeve'' and ''Twist-wrap
  around the finger'' (twist-locking a sleeve rather than the tendon bundle itself),
  and ''Balanced two-tendon stiffness control''. Printable as a printed TPU multifilament
  bundle or a bundle of printed strands inside a PETG channel, with a swivel at the
  distal anchor so the winch rotates the bundle without winding it up. No print process
  is stated in either source, so fdm_evidence is empty. No organism in the source:
  bio_scale_mm is the tendon-plus-antagonist assembly scale I propose, not a reported
  measurement.'
provenance:
  query: tendon-driven jamming gripper
  seed: j022
  source: openalex
  worker: j022
  batch: 3
---

# Friction jamming by twisted tendons

Organism: None reported in source (a twisted-string actuator abstracting an antagonistic vertebrate muscle pair).

Structure. The driving tendon is a bundle of parallel strands whose two ends can be pulled and, separately, counter-rotated by the winch; it runs in a tight channel in the finger wall opposite an elastic element that pulls the other way.

Function. One cable does two jobs: pulling it bends the finger, twisting it hardens the finger at almost unchanged posture, which is what a cleaning gripper needs when it has to push or scrape without losing its wrap.

Mechanism. Twisting makes the strands braid into each other and press radially outward against one another and against the channel, the fibre-jamming transition, while the induced shortening loads the antagonist so tension rises without motion. Peng 2025 reports a 333 percent stiffness gain over the untwisted state, with bending and stiffness tests matching the finite-element model, and peak grasping force rising with it. Bluiminck 2023 is the same trick from the routing side: two tendons in balance let grasp force and joint stiffness be regulated independently.

Scale: organism 10 to 50 mm; proposed brick 40 to 120 mm.

References:
- Design and analysis of a variable stiffness tendon-driven soft gripper based on twisted tendons (2025), doi:10.1088/2631-8695/adda90
- An Underactuated Tendon-Driven Gripper with Variable Stiffness for Deformable Agri-Food Objects (2023), doi:10.1109/case56687.2023.10260297

Notes. Closest existing bricks: 'Twisted string tendon muscle' (there twist is the muscle and produces stroke; here twist is purely the brake and stroke is held by the antagonist), 'Twist-to-wrap inextensible fabric sleeve' and 'Twist-wrap around the finger' (twist-locking a sleeve rather than the tendon bundle itself), and 'Balanced two-tendon stiffness control'. Printable as a printed TPU multifilament bundle or a bundle of printed strands inside a PETG channel, with a swivel at the distal anchor so the winch rotates the bundle without winding it up. No print process is stated in either source, so fdm_evidence is empty. No organism in the source: bio_scale_mm is the tendon-plus-antagonist assembly scale I propose, not a reported measurement.
