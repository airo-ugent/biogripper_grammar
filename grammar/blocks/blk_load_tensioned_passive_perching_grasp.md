---
id: blk_load_tensioned_passive_perching_grasp
name: Load-tensioned passive perching grasp
organism: Aves (perching birds)
structure: A single flexor cord route that runs from the limb, around the ankle-side
  corner and along the inner face of the toes, held close to the bone by a tight sheath
  so the cord cannot bow away at the joints.
function: Closes and holds the toes on the perch with essentially no toe-muscle effort,
  which is why a bird can stand on a branch while asleep. The foot reopens when the
  leg is unloaded and the extensor side pulls the cord back.
mechanism: 'The cord tension is produced by the load the limb carries rather than
  commanded: hanging weight pulls the tendon, the tendon curls the toes, and the normal
  force on the perch therefore rises with the load. The UAV realization is explicit
  that cable tension is related in turn to the weight of the vehicle, so grasp force
  and supported load are coupled by one routing. As a brick this is a self-tightening
  clamp: the harder the gripper is pulled away from the surface it holds, the tighter
  it grips, with no sensor and no power.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- other
parameters:
- name: tension_per_unit_load
  min: 0.3
  max: 2.0
  unit: N/N
  note: proposed; the model ties cable tension to vehicle weight but the abstract
    gives no ratio
- name: routing_bend_radius_mm
  min: 3
  max: 12
  unit: mm
  note: inner corner of the cord route; keep at least 3x cord diameter so friction
    loss does not swallow the pretension
- name: tendon_channel_diameter_mm
  min: 1.8
  max: 4.0
  unit: mm
  note: for a 1-2 mm cord or wire; printed channel, optional TPU liner
- name: pretension_N
  min: 2
  max: 20
  unit: N
  note: proposed for a cobot finger holding media under contact disturbance
- name: release_travel_mm
  min: 3
  max: 15
  unit: mm
  note: extension needed to unload the route and reopen; proposed
references:
- doi: 10.1115/imece2018-86615
  arxiv: null
  title: Computational Design of a Bird-Inspired Perching Landing Gear Mechanism
  year: 2018
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same organism and anatomy as blk_bird_tendon_lock; that card is the
  ratchet (tubercle-and-ridge non-return) while this one is the load-to-tension coupling
  that supplies the gripping force in the first place, so the pair reads as force
  source plus catch. If the curator prefers one brick, merge into the ratchet card
  and keep the routing parameters here. actuation ''other'' = the supported load itself
  tensions the cord (body-weight actuation in the bird, vehicle weight in the UAV).
  print_scale_mm is the printed finger plus its cord route, 20-120 mm, chosen to match
  the existing segment family rather than any reported size; bio_scale_mm is an estimate
  of a passerine tarsometatarsus plus toe run, not a source figure. No print evidence
  in the available abstract. Mechanical argument: the whole mechanism is a channel
  with a bend radius and a pretensioned cord, both routine in PETG; the risk is cord
  creep and channel wear, not geometry.'
provenance:
  query: bird foot perching grasp mechanism robot
  seed: s013
  source: crossref
  worker: s013
  batch: 1
---

# Load-tensioned passive perching grasp

Organism: Aves (perching birds).

Structure. A single flexor cord route that runs from the limb, around the ankle-side corner and along the inner face of the toes, held close to the bone by a tight sheath so the cord cannot bow away at the joints.

Function. Closes and holds the toes on the perch with essentially no toe-muscle effort, which is why a bird can stand on a branch while asleep. The foot reopens when the leg is unloaded and the extensor side pulls the cord back.

Mechanism. The cord tension is produced by the load the limb carries rather than commanded: hanging weight pulls the tendon, the tendon curls the toes, and the normal force on the perch therefore rises with the load. The UAV realization is explicit that cable tension is related in turn to the weight of the vehicle, so grasp force and supported load are coupled by one routing. As a brick this is a self-tightening clamp: the harder the gripper is pulled away from the surface it holds, the tighter it grips, with no sensor and no power.

Scale: organism 10 to 50 mm; proposed brick 20 to 120 mm.

References:
- Computational Design of a Bird-Inspired Perching Landing Gear Mechanism (2018), doi:10.1115/imece2018-86615

Notes. Overlap: same organism and anatomy as blk_bird_tendon_lock; that card is the ratchet (tubercle-and-ridge non-return) while this one is the load-to-tension coupling that supplies the gripping force in the first place, so the pair reads as force source plus catch. If the curator prefers one brick, merge into the ratchet card and keep the routing parameters here. actuation 'other' = the supported load itself tensions the cord (body-weight actuation in the bird, vehicle weight in the UAV). print_scale_mm is the printed finger plus its cord route, 20-120 mm, chosen to match the existing segment family rather than any reported size; bio_scale_mm is an estimate of a passerine tarsometatarsus plus toe run, not a source figure. No print evidence in the available abstract. Mechanical argument: the whole mechanism is a channel with a bend radius and a pretensioned cord, both routine in PETG; the risk is cord creep and channel wear, not geometry.
