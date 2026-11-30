---
id: blk_antagonistic_dual_tendon_underactuated
name: Antagonistic dual-tendon underactuated finger
organism: Homo sapiens (human hand), via the Pisa/IIT SoftHand lineage
structure: Five slender 3D-printed fingers on an anthropomorphic hand, hinged in phalanges
  and opened by an elastic antagonistic element rather than by a separate actuator
  per joint, with a second opposing tendon routed along the back of the finger. Each
  fingertip houses a fully printed vision-based tactile sensor, so the sensing sits
  inside the finger and needs almost no extra assembly.
function: For the animal, the human hand reaches into an enclosure and wraps it with
  one motor synergy, yet can also send a single fingertip into a slot and hold that
  posture without commanding each joint. The robotic version reproduces that switch
  between an enclosing grasp and a fingertip grasp.
mechanism: Underactuation routes one closing tendon so that joint motion is redistributed
  by contact, which is what makes the finger wrap an unexpected shape. The antagonistic
  tendon actively drives the opening loop and, by anchoring or redirecting it, lets
  the distal or proximal interphalangeal joint be actuated while the other is held,
  converting an enclosing posture into a pointed fingertip posture with the same hardware.
  Elastic return keeps the hand open when the closing tendon relaxes, and contact
  location and slip are read from marker displacement in the printed fingertip sensor
  and used to coordinate the antagonistic pair.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Fully 3D-printed five-finger Tactile SoftHand-A with printed vision-based tactile
  sensors inside the fingers; filament/resin process not stated in the abstract I
  read, Li 2024
actuation:
- tendon
- passive
parameters:
- name: tendons per finger (antagonistic pair)
  min: 2
  max: 2
  unit: count
  note: dual-tendon design gives active opening as well as active closing, unlike
    the SoftHand it is derived from
- name: joint levels selectable for actuation
  min: 2
  max: 2
  unit: count
  note: DIP or PIP can be addressed specifically, which is what switches enclosing
    grasp to fingertip grasp
- name: fingers per hand
  min: 5
  max: 5
  unit: count
  note: anthropomorphic, highly underactuated, few actuators for many joints
- name: tendon routing underactuation coupling
  min: null
  max: null
  unit: null
  note: one actuator drives several joints through the routed tendon; contact redistributes
    motion to wrap the object
- name: fingertip tactile readout
  min: null
  max: null
  unit: null
  note: printed vision-based sensor; contact location and slip extracted analytically
    from a marker displacement density map
- name: load-bearing gain vs tendon-only SoftHand
  min: null
  max: null
  unit: null
  note: source claims improvements in reactivity, load-bearing and manipulability
    but the abstract gives no figure
references:
- doi: 10.1177/02783649251379516
  arxiv: '2406.12731'
  title: 'Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic
    robot hand with an antagonistic tendon mechanism'
  year: 2024
  resolved: true
tags:
- reach
- grasp
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'The only hit in this seed with a real biological anchor (human hand, underactuated
  synergies). Kept under reach-into-narrow-spaces because the payload is the selective
  DIP/PIP pointing mode — one finger extended into a slot while the rest of the hand
  stays clear — not the wrap itself. Overlaps three existing bricks and is meant as
  a printed reference for them: route (tendon routing bands), return_strip (antagonistic
  elastic return, here shown as an actively driven antagonist rather than a passive
  strip) and ratchet (tendon-based joint holding). fdm_evidence is empty on purpose:
  the abstract says 3D-printed and fully 3D-printed tactile sensor but never names
  filament or FFF, so the process is unknown and sits in other_print_evidence. bio_scale_mm
  is [0,0] because the abstract reports no dimensions for the human hand or the printed
  fingers; print_scale_mm [45,90] is my proposal for a cobot-scale finger long enough
  to carry two tendon channels plus a fingertip camera pocket. Designs are open-sourced
  per the abstract (github.com/HaoranLi-Data/Tactile_SoftHand_A) — not fetched, so
  geometry unverified.'
provenance:
  query: telescoping mechanism 3D printed robot arm
  seed: s140
  source: s2
  worker: s140
  batch: 1
---

# Antagonistic dual-tendon underactuated finger

Organism: Homo sapiens (human hand), via the Pisa/IIT SoftHand lineage.

Structure. Five slender 3D-printed fingers on an anthropomorphic hand, hinged in phalanges and opened by an elastic antagonistic element rather than by a separate actuator per joint, with a second opposing tendon routed along the back of the finger. Each fingertip houses a fully printed vision-based tactile sensor, so the sensing sits inside the finger and needs almost no extra assembly.

Function. For the animal, the human hand reaches into an enclosure and wraps it with one motor synergy, yet can also send a single fingertip into a slot and hold that posture without commanding each joint. The robotic version reproduces that switch between an enclosing grasp and a fingertip grasp.

Mechanism. Underactuation routes one closing tendon so that joint motion is redistributed by contact, which is what makes the finger wrap an unexpected shape. The antagonistic tendon actively drives the opening loop and, by anchoring or redirecting it, lets the distal or proximal interphalangeal joint be actuated while the other is held, converting an enclosing posture into a pointed fingertip posture with the same hardware. Elastic return keeps the hand open when the closing tendon relaxes, and contact location and slip are read from marker displacement in the printed fingertip sensor and used to coordinate the antagonistic pair.

Scale: organism 0 to 0 mm; proposed brick 45 to 90 mm.

Other print evidence (not FDM):
- Fully 3D-printed five-finger Tactile SoftHand-A with printed vision-based tactile sensors inside the fingers; filament/resin process not stated in the abstract I read, Li 2024

References:
- Tactile SoftHand-A: 3D-printed, tactile, highly underactuated, anthropomorphic robot hand with an antagonistic tendon mechanism (2024), doi:10.1177/02783649251379516

Notes. The only hit in this seed with a real biological anchor (human hand, underactuated synergies). Kept under reach-into-narrow-spaces because the payload is the selective DIP/PIP pointing mode — one finger extended into a slot while the rest of the hand stays clear — not the wrap itself. Overlaps three existing bricks and is meant as a printed reference for them: route (tendon routing bands), return_strip (antagonistic elastic return, here shown as an actively driven antagonist rather than a passive strip) and ratchet (tendon-based joint holding). fdm_evidence is empty on purpose: the abstract says 3D-printed and fully 3D-printed tactile sensor but never names filament or FFF, so the process is unknown and sits in other_print_evidence. bio_scale_mm is [0,0] because the abstract reports no dimensions for the human hand or the printed fingers; print_scale_mm [45,90] is my proposal for a cobot-scale finger long enough to carry two tendon channels plus a fingertip camera pocket. Designs are open-sourced per the abstract (github.com/HaoranLi-Data/Tactile_SoftHand_A) — not fetched, so geometry unverified.
