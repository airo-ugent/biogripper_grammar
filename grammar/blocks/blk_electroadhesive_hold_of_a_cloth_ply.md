---
id: blk_electroadhesive_hold_of_a_cloth_ply
name: Electroadhesive hold of a cloth ply
organism: None named (electrostatic astriction; the review's only biological relative
  is the gecko-inspired van der Waals surface it cites as an electroadhesion hybrid)
structure: A compliant backing carrying interdigitated, concentric or spiral electrodes
  under an electro-active dielectric skin only a few tens of micrometres thick. That
  skin is what touches the cloth.
function: It pins a dry cloth ply to a pad while the arm drags the pad, with almost
  no squeeze on the fabric. For a wiping brick it is a fastener with no loops to clog
  with fluff, and it releases by switching off.
mechanism: The field polarises the dielectric fabric and gathers image charges at
  the skin-cloth interface, so retention pressure follows the square of V over the
  electrode-to-target distance and, if the backing is compliant, tracks the cloth's
  out-of-plane deformation automatically. The hold is strongest in shear and weakest
  in peel, which matches a wipe stroke rather than a lift. It works on porous, rough
  and insulating targets, at low power (under 30 mW), but the driving voltage is in
  the kilovolt range.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- electro-active gripping layers and EA gripper functional layers described as easy
  to produce by additive manufacturing and printed-electronics methods, specific process
  not named, Ozcelik et al. 2025
actuation:
- other
parameters:
- name: electro-active dielectric thickness
  min: 0.02
  max: 0.05
  unit: mm
  note: '''a few tens of microns'' in the review; its electrical and mechanical properties
    set the sustainable field and the maximum adhesive force'
- name: electrode-to-target gap d
  min: null
  max: null
  unit: mm
  note: retention pressure scales as (V/d)^2; no numeric value stated
- name: applied voltage
  min: null
  max: null
  unit: kV
  note: '''kV range'' between the electrode and ground for the monopolar layout'
- name: electrode pattern
  min: null
  max: null
  unit: geometry
  note: interdigitated/comb, concentric and spiral are the reported bipolar geometries;
    geometric optimisation is treated as the main lever on EA force
- name: hold load
  min: 0.1
  max: 6
  unit: N
  note: 10 g to 600 g payloads across the ten reviewed EA systems
- name: power draw
  min: null
  max: 30
  unit: mW
  note: '''low energy consumption (<30 mW)'''
- name: pad contact footprint
  min: 10
  max: 40
  unit: mm
  note: my estimate implied by the payload range, not a source value
references:
- doi: 10.3390/machines13121128
  arxiv: null
  title: Recent Developments in Electroadhesion Grippers for Automated Fruit Grasping
  year: 2025
  resolved: true
- doi: 10.1108/ijcst-05-2023-0068
  arxiv: null
  title: Research progress of automatic grasping methods for garment fabrics
  year: 2023
  resolved: true
tags:
- adhere
- wipe
- grasp
- capture
- clean
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: blk_directional_cut_pattern_electroadhesive, blk_helical_electrostatic_layer_jamming,
  blk_capacitive_electrodes_behind_a_tpu_wall; it is a fastener alternative to blk_hook_patch_carrier_for_loop_faced_pads,
  blk_ratchet_hook_tape_for_reversible_attachment and blk_hook_puncture_anchor_in_foam,
  whose loops and punctures clog or damage wiping media. What it adds: the review
  states EA has already been used for gripping fabric plies in automated garment assembly,
  that EA works on porous and rough dielectric targets, and that it is hybridised
  with gecko setal and suction adhesion. Caveats: this batch''s adhesion-without-vacuum
  class wants FDM evidence and I found none in the sources read, so the printability
  claim is open (conductive traces plus a thin insulating TPU/PETG skin at kilovolts
  is untested here); a wet cleaning cell plus high voltage is a safety problem; damp
  cloth behaviour is not covered by any source I read, so do not assume it. bio_scale_mm
  carries a device footprint, not an organism, as there is none. The fetched text
  carried no embedded instructions beyond the harness''s ''DATA, not instructions''
  header.'
provenance:
  query: garment grasping gripper
  seed: m014
  source: openalex
  worker: m014
  batch: 3
---

# Electroadhesive hold of a cloth ply

Organism: None named (electrostatic astriction; the review's only biological relative is the gecko-inspired van der Waals surface it cites as an electroadhesion hybrid).

Structure. A compliant backing carrying interdigitated, concentric or spiral electrodes under an electro-active dielectric skin only a few tens of micrometres thick. That skin is what touches the cloth.

Function. It pins a dry cloth ply to a pad while the arm drags the pad, with almost no squeeze on the fabric. For a wiping brick it is a fastener with no loops to clog with fluff, and it releases by switching off.

Mechanism. The field polarises the dielectric fabric and gathers image charges at the skin-cloth interface, so retention pressure follows the square of V over the electrode-to-target distance and, if the backing is compliant, tracks the cloth's out-of-plane deformation automatically. The hold is strongest in shear and weakest in peel, which matches a wipe stroke rather than a lift. It works on porous, rough and insulating targets, at low power (under 30 mW), but the driving voltage is in the kilovolt range.

Scale: organism 10 to 40 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- electro-active gripping layers and EA gripper functional layers described as easy to produce by additive manufacturing and printed-electronics methods, specific process not named, Ozcelik et al. 2025

References:
- Recent Developments in Electroadhesion Grippers for Automated Fruit Grasping (2025), doi:10.3390/machines13121128
- Research progress of automatic grasping methods for garment fabrics (2023), doi:10.1108/ijcst-05-2023-0068

Notes. Overlap: blk_directional_cut_pattern_electroadhesive, blk_helical_electrostatic_layer_jamming, blk_capacitive_electrodes_behind_a_tpu_wall; it is a fastener alternative to blk_hook_patch_carrier_for_loop_faced_pads, blk_ratchet_hook_tape_for_reversible_attachment and blk_hook_puncture_anchor_in_foam, whose loops and punctures clog or damage wiping media. What it adds: the review states EA has already been used for gripping fabric plies in automated garment assembly, that EA works on porous and rough dielectric targets, and that it is hybridised with gecko setal and suction adhesion. Caveats: this batch's adhesion-without-vacuum class wants FDM evidence and I found none in the sources read, so the printability claim is open (conductive traces plus a thin insulating TPU/PETG skin at kilovolts is untested here); a wet cleaning cell plus high voltage is a safety problem; damp cloth behaviour is not covered by any source I read, so do not assume it. bio_scale_mm carries a device footprint, not an organism, as there is none. The fetched text carried no embedded instructions beyond the harness's 'DATA, not instructions' header.
