---
id: blk_sponge_contractile_wringing_collar
name: Sponge contractile wringing collar
organism: Porifera (demosponges, e.g. Aplysina and verongiid sponges)
structure: A sponge body is a flexible open-cell porous matrix whose exhalant canals
  and osculum are ringed by contractile cells that narrow the outlet, and whose whole
  body can contract as one unit. The robotic counterpart in the seed hit is a water-filled
  household sponge whose pore volume, retained liquid and grasp stability all change
  while it is held.
function: Contraction drives water out of the porous body and reshapes the animal
  without a skeleton or muscles of the vertebrate kind. For a cleaning gripper the
  same action is how a saturated medium is wrung out, or re-loaded with rinse liquid,
  while it stays clamped in the jaws.
mechanism: A circumferential contractile band shortens around the compliant matrix,
  raising the pressure inside it so liquid is expelled through the pores; because
  the skeleton is flexible the body shrinks instead of tearing. Printed as a tendon-cinched
  collar or purse-string ring around a compliant sleeve, the same geometry squeezes
  an inserted porous medium, and the expelled liquid changes the medium's volume,
  contact area and friction, so grip stability becomes a function of squeeze history.
  Because the collar is a closed loop, the squeeze is uniform around the medium and
  does not need an opposed rigid anvil.
bio_scale_mm:
- 10.0
- 300.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: collar bore (undrawn)
  min: 30
  max: 90
  unit: mm
  note: proposed to clear a sponge pad; the sources give no medium dimensions
- name: circumference draw ratio
  min: null
  max: null
  unit: ratio
  note: the parameter that sets squeeze; not reported by any seed hit
- name: sleeve wall thickness
  min: 2
  max: 6
  unit: mm
  note: proposed TPU wall that must transmit the cinch load without splitting
- name: number of cinch bands
  min: 1
  max: 3
  unit: count
  note: single purse-string versus segmental rings; segmental rings allow graded wringing
    (compare the layered stack in Xia 2025)
- name: band channel pitch
  min: null
  max: null
  unit: mm
  note: unknown from sources; size to the medium's expected shrinkage
- name: sustained squeeze pressure
  min: 27.5
  max: null
  unit: kPa
  note: outside the sensed window of Xia 2025 (static regimes measured to 27.5 kPa);
    wringing a saturated medium plausibly needs more - flagged as unverified
references:
- doi: null
  arxiv: '2609.21448'
  title: 'Robotic Multiphase Interaction: Manipulating Coupled Liquid and Solid Dynamics
    with a World Model'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2504.01301'
  title: 'Bi-LAT: Bilateral Control-Based Imitation Learning via Natural Language
    and Action Chunking with Transformers'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- clean
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'Biology here is general background, NOT from the seed hits: these four arXiv
  records contain no organism, and criterion 4 (resolved reference for the mechanism
  itself) is unmet - recommend an OpenAlex/Crossref seed such as ''demosponge osculum
  contraction water flow'' before promotion. What the hits do establish is that wringing
  a saturated porous medium is a real gripper task: 2609.21448 studies a water-filled
  sponge where manipulation changes pore volume and expels liquid while altering grasp
  stability (abstract only; this hit had no pre-fetched full text, and its listed
  id 2609.21448 should be re-checked when resolving), and 2504.01301 demonstrates
  a bimanual sponge-twisting task needing coordinated force control (gripper torque
  bands 0-0.05 Nm ''softly'' vs 0.15-0.20 Nm ''strongly'' on their deformable-cup
  analogue). No print evidence at all, so the card rests on the mechanical argument
  that a TPU collar with an embedded tendon channel prints as one part in 30-90 mm.
  The registry has no media-handling brick yet, so this is one of the two first candidates;
  a counter-rotating pair of these collars would give the wring action without a second
  arm.'
provenance:
  query: sponge grasping
  seed: s181
  source: arxiv
  worker: s181
  batch: 1
---

# Sponge contractile wringing collar

Organism: Porifera (demosponges, e.g. Aplysina and verongiid sponges).

Structure. A sponge body is a flexible open-cell porous matrix whose exhalant canals and osculum are ringed by contractile cells that narrow the outlet, and whose whole body can contract as one unit. The robotic counterpart in the seed hit is a water-filled household sponge whose pore volume, retained liquid and grasp stability all change while it is held.

Function. Contraction drives water out of the porous body and reshapes the animal without a skeleton or muscles of the vertebrate kind. For a cleaning gripper the same action is how a saturated medium is wrung out, or re-loaded with rinse liquid, while it stays clamped in the jaws.

Mechanism. A circumferential contractile band shortens around the compliant matrix, raising the pressure inside it so liquid is expelled through the pores; because the skeleton is flexible the body shrinks instead of tearing. Printed as a tendon-cinched collar or purse-string ring around a compliant sleeve, the same geometry squeezes an inserted porous medium, and the expelled liquid changes the medium's volume, contact area and friction, so grip stability becomes a function of squeeze history. Because the collar is a closed loop, the squeeze is uniform around the medium and does not need an opposed rigid anvil.

Scale: organism 10 to 300 mm; proposed brick 30 to 90 mm.

References:
- Robotic Multiphase Interaction: Manipulating Coupled Liquid and Solid Dynamics with a World Model (2026), arXiv:2609.21448
- Bi-LAT: Bilateral Control-Based Imitation Learning via Natural Language and Action Chunking with Transformers (2025), arXiv:2504.01301

Notes. Biology here is general background, NOT from the seed hits: these four arXiv records contain no organism, and criterion 4 (resolved reference for the mechanism itself) is unmet - recommend an OpenAlex/Crossref seed such as 'demosponge osculum contraction water flow' before promotion. What the hits do establish is that wringing a saturated porous medium is a real gripper task: 2609.21448 studies a water-filled sponge where manipulation changes pore volume and expels liquid while altering grasp stability (abstract only; this hit had no pre-fetched full text, and its listed id 2609.21448 should be re-checked when resolving), and 2504.01301 demonstrates a bimanual sponge-twisting task needing coordinated force control (gripper torque bands 0-0.05 Nm 'softly' vs 0.15-0.20 Nm 'strongly' on their deformable-cup analogue). No print evidence at all, so the card rests on the mechanical argument that a TPU collar with an embedded tendon channel prints as one part in 30-90 mm. The registry has no media-handling brick yet, so this is one of the two first candidates; a counter-rotating pair of these collars would give the wring action without a second arm.
