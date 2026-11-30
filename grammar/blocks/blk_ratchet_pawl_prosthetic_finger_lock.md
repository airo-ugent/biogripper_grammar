---
id: blk_ratchet_pawl_prosthetic_finger_lock
name: Ratchet pawl prosthetic finger lock
organism: None reported - engineered ratcheting lock in a body-powered underactuated
  prosthetic hand (the human hand is only the anthropomorphic template)
structure: A compliant, cable-driven underactuated finger with a ratcheting member
  at its joint that the flexion cable drives past as the finger closes, plus the finger's
  own elastic return pressing the catch back into the tooth path. The paper's abstract
  does not report the tooth form, the pawl or the release part, so those must be designed
  into the template.
function: It locks the finger automatically at the position it happens to reach, so
  the user does not have to keep the wrist bent in an awkward posture (or keep pulling
  the harness cable) to hold an object. The tested hand lifted a cup at various weights
  and grasped varied shapes, doing best on items under 500 g that were cylindrical
  or circular.
mechanism: While the finger flexes, the catch rides forward over the teeth; when the
  pull stops, the finger's elastic return drives it back against the next tooth flank,
  so the return motion is arrested and the grasp load is carried in compression through
  the catch instead of as tension in the user's cable. Holding force is therefore
  set by the residual elastic deflection of the compliant finger behind the lock,
  and the preshaping experiment showed elastic hysteresis, so the pose after locking
  depends on load history, not only on the lock position. The abstract does not state
  the release path; a brick must add one, for example a second cable that lifts the
  catch clear, and must also decide whether the teeth are discrete positions or a
  continuous detent.
bio_scale_mm:
- 70.0
- 90.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- body-powered underactuated prosthetic hand with the ratcheting finger lock, print
  process and material not stated in the abstract (Lee & Cipra 2020)
- 'Kwawu comparison hand: rigid finger links and palm printed in ABS-M30 on a Stratasys
  machine, process not labelled in the text, with 2 mm rubber flex hinges (Park 2025)'
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: finger_segment_length_mm
  min: 40
  max: 80
  unit: mm
  note: no dimension in the abstract; taken from a comparable printed body-powered
    hand scaled to an 83 mm hand breadth (Park 2025)
- name: teeth_per_flexion_sector
  min: 6
  max: 18
  unit: count
  note: proposed; discrete lock positions over the finger's flexion arc, not reported
    by the source
- name: tooth_pitch_angle
  min: 4
  max: 15
  unit: deg
  note: proposed from the tooth count over a roughly 90 deg flexion arc
- name: pawl_engagement_depth_mm
  min: 1.2
  max: 3.0
  unit: mm
  note: proposed; needs at least two perimeter walls in PETG/PLA to avoid tooth shear-off
- name: hinge_web_thickness_mm
  min: 2.0
  max: 4.0
  unit: mm
  note: source-reported 0.2 cm elastomer hinge in the comparable printed finger (Park
    2025); a printed PETG/TPU web is the substitute
- name: release_cable_force_N
  min: 5
  max: 30
  unit: N
  note: proposed; the comparable printed hand needed 30.0 N peak cable tension to
    close at all (Park 2025)
- name: held_load_g
  min: 100
  max: 500
  unit: g
  note: 'source-reported: grasp success was higher for objects lighter than 500 g
    and cylindrical or circular'
references:
- doi: 10.1115/1.4045834
  arxiv: null
  title: Design of a Novel Locking Ratcheting Mechanism for a Body-Powered Underactuated
    Hand
  year: 2020
  resolved: true
- doi: 10.1109/robosoft63089.2025.11020905
  arxiv: '2503.01585'
  title: Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal
    Devices
  year: 2025
  resolved: true
- doi: 10.3390/robotics14080107
  arxiv: null
  title: A Body-Powered Underactuated Prosthetic Finger Driven by MCP Joint Motion
  year: 2025
  resolved: true
tags:
- lock
- grasp
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: this is the engineered counterpart of the existing ratchet brick
  (blk_bird_tendon_lock / avian digital tendon lock). It adds what that card does
  not have: a positive tooth-and-catch realisation with a stated print scale, a cable-free
  hold, and a deliberate release. The bird lock tightens by wrapping the fascia around
  the tarsus; this one arrests rotation, so it holds against reversal without any
  wrapping. The scale numbers come from Park 2025, cited as a reference because the
  primary abstract gives no dimensions - flagged as inference, not source data. Likely
  collides with batch seeds s024 (ratchet robotic finger) and s032 (latching gripper);
  a merge is the curator''s call. Chungsangsatiporn 2025 is cited only as a same-class
  compliant cable-driven body-powered finger (abstract seen, no locking element, no
  print process named). No embedded instructions found in any fetched text.'
provenance:
  query: prosthetic hand locking mechanism body-powered
  seed: s028
  source: s2
  worker: s028
  batch: 1
---

# Ratchet pawl prosthetic finger lock

Organism: None reported - engineered ratcheting lock in a body-powered underactuated prosthetic hand (the human hand is only the anthropomorphic template).

Structure. A compliant, cable-driven underactuated finger with a ratcheting member at its joint that the flexion cable drives past as the finger closes, plus the finger's own elastic return pressing the catch back into the tooth path. The paper's abstract does not report the tooth form, the pawl or the release part, so those must be designed into the template.

Function. It locks the finger automatically at the position it happens to reach, so the user does not have to keep the wrist bent in an awkward posture (or keep pulling the harness cable) to hold an object. The tested hand lifted a cup at various weights and grasped varied shapes, doing best on items under 500 g that were cylindrical or circular.

Mechanism. While the finger flexes, the catch rides forward over the teeth; when the pull stops, the finger's elastic return drives it back against the next tooth flank, so the return motion is arrested and the grasp load is carried in compression through the catch instead of as tension in the user's cable. Holding force is therefore set by the residual elastic deflection of the compliant finger behind the lock, and the preshaping experiment showed elastic hysteresis, so the pose after locking depends on load history, not only on the lock position. The abstract does not state the release path; a brick must add one, for example a second cable that lifts the catch clear, and must also decide whether the teeth are discrete positions or a continuous detent.

Scale: organism 70 to 90 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- body-powered underactuated prosthetic hand with the ratcheting finger lock, print process and material not stated in the abstract (Lee & Cipra 2020)
- Kwawu comparison hand: rigid finger links and palm printed in ABS-M30 on a Stratasys machine, process not labelled in the text, with 2 mm rubber flex hinges (Park 2025)

References:
- Design of a Novel Locking Ratcheting Mechanism for a Body-Powered Underactuated Hand (2020), doi:10.1115/1.4045834
- Soft Everting Prosthetic Hand and Comparison with Existing Body-Powered Terminal Devices (2025), doi:10.1109/robosoft63089.2025.11020905
- A Body-Powered Underactuated Prosthetic Finger Driven by MCP Joint Motion (2025), doi:10.3390/robotics14080107

Notes. OVERLAP: this is the engineered counterpart of the existing ratchet brick (blk_bird_tendon_lock / avian digital tendon lock). It adds what that card does not have: a positive tooth-and-catch realisation with a stated print scale, a cable-free hold, and a deliberate release. The bird lock tightens by wrapping the fascia around the tarsus; this one arrests rotation, so it holds against reversal without any wrapping. The scale numbers come from Park 2025, cited as a reference because the primary abstract gives no dimensions - flagged as inference, not source data. Likely collides with batch seeds s024 (ratchet robotic finger) and s032 (latching gripper); a merge is the curator's call. Chungsangsatiporn 2025 is cited only as a same-class compliant cable-driven body-powered finger (abstract seen, no locking element, no print process named). No embedded instructions found in any fetched text.
