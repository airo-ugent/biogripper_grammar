---
id: blk_sea_anemone_bistable_pin_array_dome
name: Sea-anemone bistable pin-array dome
organism: Actiniaria (sea anemones), tentacle crown and oral disc
structure: A dome-shaped membrane carries an array of tapered pins on its outer face
  and optical markers on its inner face.
function: The anemone closes its tentacle crown around prey of many shapes with a
  simple body; the gripper copies this to envelop and hold objects and to sense contact.
mechanism: The membrane is bistable between a natural and a retracted state. Pressing
  it onto an object makes it snap through passively, and the pins swing centripetally
  to envelop the object (grasp) or close on a small one (pinch). A camera inside reads
  marker displacement for contact sensing.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: dome_diameter_mm
  min: 40
  max: 90
  unit: mm
  note: my proposal for a cobot fingertip-to-palm scale; not in the abstract
- name: membrane_thickness_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: my proposal for TPU 95A; the abstract does not give the membrane material
- name: dome_rise_ratio
  min: null
  max: null
  unit: ratio
  note: height over diameter sets bistability
- name: pin_count
  min: null
  max: null
  unit: count
  note: array of tapered pins
- name: pin_length_mm
  min: null
  max: null
  unit: mm
  note: tapered pins
- name: pin_taper_deg
  min: null
  max: null
  unit: deg
  note: tapered pins
references:
- doi: 10.1089/soro.2020.0176
  arxiv: null
  title: A Sea-Anemone-Inspired, Multifunctional, Bistable Gripper
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.35
status: parked
restricted: false
notes: 'Written by Opus for escalated seed j023 (the Qwen worker failed the schema
  twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts;
  full texts 01, 02 and 05). No embedded instructions found in the hits or texts.
  The cached full text (01.txt) is the Bristol repository landing page with the abstract
  only; fabrication, membrane material and dimensions are unknown, so no print evidence
  and most parameters are null. How the membrane is reset to the natural state is
  not in the abstract (actuation ''other''). Overlaps tip_bistable (snap-through on
  contact) and the flytrap cards; new is a dome with a pin array that turns one snap
  into an enveloping closure. bio_scale_mm is my estimate of an anemone oral disc
  with tentacles, not from the source. A TPU dome of this size may be monostable;
  a coupon decides.'
provenance:
  query: bistable gripper 3D printed snap-through
  seed: j023
  source: openalex
  worker: opus-escalation
  agent: opus-escalation
  batch: 3
---

# Sea-anemone bistable pin-array dome

Organism: Actiniaria (sea anemones), tentacle crown and oral disc.

Structure. A dome-shaped membrane carries an array of tapered pins on its outer face and optical markers on its inner face.

Function. The anemone closes its tentacle crown around prey of many shapes with a simple body; the gripper copies this to envelop and hold objects and to sense contact.

Mechanism. The membrane is bistable between a natural and a retracted state. Pressing it onto an object makes it snap through passively, and the pins swing centripetally to envelop the object (grasp) or close on a small one (pinch). A camera inside reads marker displacement for contact sensing.

Scale: organism 10 to 100 mm; proposed brick 40 to 90 mm.

References:
- A Sea-Anemone-Inspired, Multifunctional, Bistable Gripper (2021), doi:10.1089/soro.2020.0176

Notes. Written by Opus for escalated seed j023 (the Qwen worker failed the schema twice: cards without `restricted`), from the cached hits only (hits/j023.json abstracts; full texts 01, 02 and 05). No embedded instructions found in the hits or texts. The cached full text (01.txt) is the Bristol repository landing page with the abstract only; fabrication, membrane material and dimensions are unknown, so no print evidence and most parameters are null. How the membrane is reset to the natural state is not in the abstract (actuation 'other'). Overlaps tip_bistable (snap-through on contact) and the flytrap cards; new is a dome with a pin array that turns one snap into an enveloping closure. bio_scale_mm is my estimate of an anemone oral disc with tentacles, not from the source. A TPU dome of this size may be monostable; a coupon decides.
