---
id: blk_tangentially_loaded_multi_phalanx_spine
name: Tangentially loaded multi-phalanx spine finger
organism: Insecta (leg spines are the source's own model); the working surface is
  rock asperities rather than a tissue
structure: Tendon-driven fingers, each divided into four identical printed phalanges
  whose modules carry two to four metal spines, on a base that slides radially so
  the finger pulls tangentially as well as pressing.
function: Anchors a legged robot on boulder- and asteroid-scale rock so it can climb
  or haul itself, and absorbs the 1-10 cm shape scatter that fixed-structure spine
  grippers cannot.
mechanism: Equal capstan radii at every joint keep joint torque constant along the
  finger, which biases contact pressure toward the fingertip so few spines carry high
  local load and seat into asperities. The sliding finger base adds a tangential force,
  so each spine resists detachment by hooking the asperity slope instead of relying
  on friction alone. A 1 mm-pitch ball screw self-locks the tether so the grip holds
  with no current, while a desync spring in each tether lets one finger stop against
  the target while the others keep closing.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence:
- Spine-engaging hinged carrier with inserted rigid spine, TPU Shore 95A, Ervin 2025
  (FDM route for this same hooking element, not this paper's prototype)
- Spine carrier and leaf spring, PLA, Wigner 2025 (FDM route for this same hooking
  element, not this paper's prototype)
other_print_evidence:
- Finger and gripper parts printed in carbon-fibre-infused nylon with stainless-steel
  spines, process unstated, Candalot 2024
actuation:
- tendon
- servo
- passive
parameters:
- name: phalanges per finger
  min: 4
  max: 4
  unit: count
  note: identical length and shape, so finger length is modular
- name: spines per module
  min: 2
  max: 4
  unit: count
  note: dual gave the highest maximum detachment force, quad gave lower scatter
- name: spine inclination
  min: null
  max: null
  unit: deg
  note: two inclinations were compared and the steeper fared better overall; both
    numerals lost in text extraction
- name: joint capstan radius
  min: null
  max: null
  unit: mm
  note: identical at every joint, which is what biases pressure to the fingertip;
    value not legible
- name: ball screw pitch
  min: 1
  max: 1
  unit: mm
  note: self-locking reduction, prevents back-drive; driven by a 5 W brushless motor
- name: finger base tangential slide
  min: null
  max: null
  unit: mm
  note: radial freedom at the palm that converts pull into hook loading; travel not
    dimensioned
- name: test asperity size
  min: null
  max: null
  unit: mm
  note: '#40 grit sandpaper bonded on calibrated spheres; grit designation only, no
    mm value given'
- name: target shape tolerance
  min: 10
  max: 100
  unit: mm
  note: the 1-10 cm range of target variation that fixed-structure spine grippers
    fail to adapt to
references:
- doi: null
  arxiv: '2411.05482'
  title: Soft Gripping System for Space Exploration Legged Robots
  year: 2024
  resolved: true
- doi: 10.1126/scirobotics.adi9762
  arxiv: '2407.00973'
  title: Locomotion as Manipulation with ReachBot
  year: 2024
  resolved: true
- doi: null
  arxiv: '2209.10687'
  title: Motion Planning for a Climbing Robot with Stochastic Grasps
  year: 2022
  resolved: true
tags:
- adhere
- grasp
- lock
- wrap
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same paper as blk_four_phalanx_tendon_finger_with_spine (verified);
  the microspine concept is also the same as pad_microspine. Adds: the pressure distribution
  law (equal pulley radii push load to the fingertip, so fewer spines bite harder),
  the 2-vs-4 spine trade-off, the radial slide that turns a pull into hook loading,
  the self-locking ball screw for zero holding power, and the desync spring that keeps
  one actuator while letting fingers stop independently. Candalot''s own prototype
  is not stated as FDM, so it is in other_print_evidence and the fdm_evidence entries
  point at the two sibling printed versions of the same hooking element in this batch,
  each labelled with its author year. ReachBot and Newdick are abstract-only here
  (no text_file), used for context that microspine grasping on rock is stochastic
  and needs many independent spines. The source gives no biological dimension; 2-20
  mm is my estimate for a spine module field and 60-140 mm my proposal for a cobot
  finger with four phalanges. No embedded instructions; only arXiv boilerplate.'
provenance:
  query: microspine gripper
  seed: p003
  source: arxiv
  worker: p003
  batch: 3
---

# Tangentially loaded multi-phalanx spine finger

Organism: Insecta (leg spines are the source's own model); the working surface is rock asperities rather than a tissue.

Structure. Tendon-driven fingers, each divided into four identical printed phalanges whose modules carry two to four metal spines, on a base that slides radially so the finger pulls tangentially as well as pressing.

Function. Anchors a legged robot on boulder- and asteroid-scale rock so it can climb or haul itself, and absorbs the 1-10 cm shape scatter that fixed-structure spine grippers cannot.

Mechanism. Equal capstan radii at every joint keep joint torque constant along the finger, which biases contact pressure toward the fingertip so few spines carry high local load and seat into asperities. The sliding finger base adds a tangential force, so each spine resists detachment by hooking the asperity slope instead of relying on friction alone. A 1 mm-pitch ball screw self-locks the tether so the grip holds with no current, while a desync spring in each tether lets one finger stop against the target while the others keep closing.

Scale: organism 2 to 20 mm; proposed brick 60 to 140 mm.

FDM evidence:
- Spine-engaging hinged carrier with inserted rigid spine, TPU Shore 95A, Ervin 2025 (FDM route for this same hooking element, not this paper's prototype)
- Spine carrier and leaf spring, PLA, Wigner 2025 (FDM route for this same hooking element, not this paper's prototype)

Other print evidence (not FDM):
- Finger and gripper parts printed in carbon-fibre-infused nylon with stainless-steel spines, process unstated, Candalot 2024

References:
- Soft Gripping System for Space Exploration Legged Robots (2024), arXiv:2411.05482
- Locomotion as Manipulation with ReachBot (2024), doi:10.1126/scirobotics.adi9762
- Motion Planning for a Climbing Robot with Stochastic Grasps (2022), arXiv:2209.10687

Notes. Overlap: same paper as blk_four_phalanx_tendon_finger_with_spine (verified); the microspine concept is also the same as pad_microspine. Adds: the pressure distribution law (equal pulley radii push load to the fingertip, so fewer spines bite harder), the 2-vs-4 spine trade-off, the radial slide that turns a pull into hook loading, the self-locking ball screw for zero holding power, and the desync spring that keeps one actuator while letting fingers stop independently. Candalot's own prototype is not stated as FDM, so it is in other_print_evidence and the fdm_evidence entries point at the two sibling printed versions of the same hooking element in this batch, each labelled with its author year. ReachBot and Newdick are abstract-only here (no text_file), used for context that microspine grasping on rock is stochastic and needs many independent spines. The source gives no biological dimension; 2-20 mm is my estimate for a spine module field and 60-140 mm my proposal for a cobot finger with four phalanges. No embedded instructions; only arXiv boilerplate.
