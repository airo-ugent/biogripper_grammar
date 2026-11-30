---
id: blk_chameleon_tongue_swallowing_jamming_2
name: Chameleon tongue swallowing jamming sleeve
organism: Chamaeleonidae (chameleon), tongue (the enclosing swallow behind the capture
  pad)
structure: A double-walled soft sleeve - an intimal membrane inside an adventitial
  membrane - packed with a granular medium saturated with liquid water, i.e. the tongue's
  wrapping action abstracted into a bag-in-bag filled with particles.
function: After the tip has stuck to prey, the tongue folds around it and buries it
  completely, so the object cannot fall off on the way back; the same organ is then
  stiff enough to carry the load.
mechanism: In the soft state the two membranes fold and flow around the object, enclosing
  it with a distributed low extrusion force. Pumping liquid water out of the granular
  medium removes the lubricating phase and jams the particles, which raises the holding
  force and load-bearing capacity about twofold while the contact stays gentle on
  the object. Holding force and extrusion force are set by the same membrane geometry
  and fill fraction, so the wrap and the stiffening are one element, not two.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence:
- VSSG gripper manufactured with intimal and adventitial membranes plus a particle/liquid
  medium, process unstated, Li 2024
actuation:
- passive
- host_jaw
- vacuum
- hydraulic
parameters:
- name: membrane_layers
  min: 2
  max: 2
  unit: count
  note: intimal + adventitial membranes (Li 2024)
- name: sleeve_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed for a cobot fingertip sleeve; not reported
- name: membrane_wall_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed for a TPU print; not reported
- name: granule_diameter_mm
  min: 1
  max: 6
  unit: mm
  note: '''internal medium of particles'', size not reported; range chosen so granules
    bridge the printed wall thickness'
- name: liquid_saturation_fraction_pct
  min: 20
  max: 50
  unit: '%'
  note: particles plus liquid water (Li 2024); fraction not reported, proposed
- name: stiffening_gain_x
  min: 2
  max: 2
  unit: ratio
  note: rigid-state carrying capacity increased approximately twofold over the soft
    state (Li 2024)
- name: wrapped_object_size_mm
  min: 10
  max: 80
  unit: mm
  note: '''objects of different shapes'' swallowed, no sizes in the abstract; proposed'
- name: evacuation_pressure_kPa
  min: null
  max: null
  unit: kPa
  note: stiffening is done by pumping out liquid water; no vacuum value reported
references:
- doi: 10.1089/soro.2023.0241
  arxiv: null
  title: A Variable Stiffness Bioinspired Swallowing Gripper Based on Particle Jamming
  year: 2024
  resolved: true
tags:
- wrap
- conform
- stiffen
- grasp
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'Measured value reported: carrying capacity in the rigid state about 2x the
  soft state, and successful swallowing of differently shaped objects in the soft
  state (Li 2024); the abstract gives no force in newtons and no kPa, so none is invented.
  bio_scale_mm [10, 60] is a derived estimate - the source describes the tongue''s
  wrapping behaviour without dimensions. print_scale_mm [30, 120] is a sleeve that
  slips over a printed finger, chosen from the library''s finger/pad spans since the
  source gives none. Overlap: shares the bimodal soft-then-rigid idea with jamming_string
  (beaded-string jamming joint) and with wrist_buckle_ring (buckling honeycomb bimodal
  stiffness), but differs on two counts worth keeping: the stiffening is granular
  jamming driven by removing the liquid phase rather than evacuating air, and the
  element is an enclosing sleeve that buries the object instead of a joint or wrist.
  Also adjacent to pad_pocket as a pocket-for-a-soft-insert idea. No FDM claim anywhere
  in the abstract, so fdm_evidence stays empty; the print here would be the two membranes
  (TPU, print-in-place annular fold) plus a fill port, which is why confidence is
  high despite the missing printed evidence.'
provenance:
  query: chameleon tongue inspired gripper
  seed: c010
  source: s2
  worker: c010
  batch: 4
---

# Chameleon tongue swallowing jamming sleeve

Organism: Chamaeleonidae (chameleon), tongue (the enclosing swallow behind the capture pad).

Structure. A double-walled soft sleeve - an intimal membrane inside an adventitial membrane - packed with a granular medium saturated with liquid water, i.e. the tongue's wrapping action abstracted into a bag-in-bag filled with particles.

Function. After the tip has stuck to prey, the tongue folds around it and buries it completely, so the object cannot fall off on the way back; the same organ is then stiff enough to carry the load.

Mechanism. In the soft state the two membranes fold and flow around the object, enclosing it with a distributed low extrusion force. Pumping liquid water out of the granular medium removes the lubricating phase and jams the particles, which raises the holding force and load-bearing capacity about twofold while the contact stays gentle on the object. Holding force and extrusion force are set by the same membrane geometry and fill fraction, so the wrap and the stiffening are one element, not two.

Scale: organism 10 to 60 mm; proposed brick 30 to 120 mm.

Other print evidence (not FDM):
- VSSG gripper manufactured with intimal and adventitial membranes plus a particle/liquid medium, process unstated, Li 2024

References:
- A Variable Stiffness Bioinspired Swallowing Gripper Based on Particle Jamming (2024), doi:10.1089/soro.2023.0241

Notes. Measured value reported: carrying capacity in the rigid state about 2x the soft state, and successful swallowing of differently shaped objects in the soft state (Li 2024); the abstract gives no force in newtons and no kPa, so none is invented. bio_scale_mm [10, 60] is a derived estimate - the source describes the tongue's wrapping behaviour without dimensions. print_scale_mm [30, 120] is a sleeve that slips over a printed finger, chosen from the library's finger/pad spans since the source gives none. Overlap: shares the bimodal soft-then-rigid idea with jamming_string (beaded-string jamming joint) and with wrist_buckle_ring (buckling honeycomb bimodal stiffness), but differs on two counts worth keeping: the stiffening is granular jamming driven by removing the liquid phase rather than evacuating air, and the element is an enclosing sleeve that buries the object instead of a joint or wrist. Also adjacent to pad_pocket as a pocket-for-a-soft-insert idea. No FDM claim anywhere in the abstract, so fdm_evidence stays empty; the print here would be the two membranes (TPU, print-in-place annular fold) plus a fill port, which is why confidence is high despite the missing printed evidence.
