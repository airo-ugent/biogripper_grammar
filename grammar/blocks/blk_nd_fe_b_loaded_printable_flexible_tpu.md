---
id: blk_nd_fe_b_loaded_printable_flexible_tpu
name: Nd-Fe-B loaded printable flexible TPU
organism: None reported (TPU/neodymium-iron-boron composite filament for material
  extrusion; the source names no organism). The library's magnetic biological anchors,
  such as the chiton magnetite-capped tooth, come from other seeds and are not behind
  this card.
structure: A compliant TPU matrix loaded with hard magnetic Nd-Fe-B powder at 20,
  40, 60 or 80 wt%, compounded on a twin-screw melt line and extruded into material-extrusion
  filament, then printed into ordinary soft parts.
function: Turns a flexible printed element into a magnetic one, so a pad or skin can
  be pressed onto, and peeled off, a ferrous surface without any vacuum supply, adding
  normal load and therefore friction where a wiping or scraping tool works on steel.
mechanism: 'Remanent flux comes from the aligned hard-magnetic particles locked in
  place by the polymer. Going from 20 to 80 wt% lifts saturation magnetisation from
  21.58 to 91.69 A m^2/kg and remanence from 12.24 to 52.33 A m^2/kg while coercivity
  stays nearly unchanged, so the filler only buys flux density, not resistance to
  demagnetisation. The cost is mechanical: FFF-printed specimens get stiffer and their
  maximum tensile stress falls as loading rises, and scanning electron microscopy
  plus X-ray computed tomography show rougher filament boundaries and more void-like
  defects, worst at 80 wt%, which is why 40 wt% was judged the balanced composition.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- Tensile specimens, TPU/Nd-Fe-B composite filament at 20, 40, 60 and 80 wt% particle
  loading, printed by FFF/material extrusion, Xu 2026
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: Nd-Fe-B particle loading
  min: 20
  max: 80
  unit: wt%
  note: 40 wt% reported as the best overall balance of magnetic and mechanical behaviour
- name: saturation magnetisation
  min: 21.58
  max: 91.69
  unit: A m^2/kg
  note: range across 20 to 80 wt% loading
- name: remanent magnetisation
  min: 12.24
  max: 52.33
  unit: A m^2/kg
  note: same loading range
- name: coercivity
  min: null
  max: null
  unit: kA/m
  note: reported as nearly unchanged with loading
- name: void-like defect fraction
  min: null
  max: null
  unit: '%'
  note: not quantified; SEM and CT saw more voids and rougher filament boundaries
    above 60 wt%
- name: magnetic skin thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed for a printed pad face over a rigid link; no part dimensions given
    in the source
references:
- doi: 10.2139/ssrn.6963569
  arxiv: null
  title: Processing-Structure-Property Relationships of TPU/Nd-Fe-B Composite Filaments
    with Different Particle Loadings for Material Extrusion
  year: 2026
  resolved: true
tags:
- adhere
- wipe
- clean
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: the library already has magnet bricks that bolt discrete magnets
  in (blk_magnet_clamped_interchangeable_bristle, blk_magnetic_interrupted_duty_finger_pose,
  blk_magnetic_dock_with_electrical_continuity, blk_magnet_detent_one_motor_motion_switch);
  this card''s distinct claim is that the magnetic material can itself be extruded
  and printed, so magnet and compliant skin come from one print, which speaks to the
  batch class ''adhesion and friction without vacuum''. Doubts: the abstract measures
  filament and printed-specimen magnetism but never states that a printed gripper
  part was magnetised afterwards, no holding force is reported, hard magnetic powder
  will abrade a standard nozzle, and the part is a 2026 SSRN preprint, not peer-reviewed.
  bio_scale_mm [0,0] = no organism and no size reported; print_scale_mm is my proposal
  for a pad face. Read at most 4 full texts was moot - this seed shipped no full texts.'
provenance:
  query: TPU brush filaments
  seed: rt008
  source: crossref
  worker: rt008
  batch: 3
---

# Nd-Fe-B loaded printable flexible TPU

Organism: None reported (TPU/neodymium-iron-boron composite filament for material extrusion; the source names no organism). The library's magnetic biological anchors, such as the chiton magnetite-capped tooth, come from other seeds and are not behind this card..

Structure. A compliant TPU matrix loaded with hard magnetic Nd-Fe-B powder at 20, 40, 60 or 80 wt%, compounded on a twin-screw melt line and extruded into material-extrusion filament, then printed into ordinary soft parts.

Function. Turns a flexible printed element into a magnetic one, so a pad or skin can be pressed onto, and peeled off, a ferrous surface without any vacuum supply, adding normal load and therefore friction where a wiping or scraping tool works on steel.

Mechanism. Remanent flux comes from the aligned hard-magnetic particles locked in place by the polymer. Going from 20 to 80 wt% lifts saturation magnetisation from 21.58 to 91.69 A m^2/kg and remanence from 12.24 to 52.33 A m^2/kg while coercivity stays nearly unchanged, so the filler only buys flux density, not resistance to demagnetisation. The cost is mechanical: FFF-printed specimens get stiffer and their maximum tensile stress falls as loading rises, and scanning electron microscopy plus X-ray computed tomography show rougher filament boundaries and more void-like defects, worst at 80 wt%, which is why 40 wt% was judged the balanced composition.

Scale: organism 0 to 0 mm; proposed brick 20 to 80 mm.

FDM evidence:
- Tensile specimens, TPU/Nd-Fe-B composite filament at 20, 40, 60 and 80 wt% particle loading, printed by FFF/material extrusion, Xu 2026

References:
- Processing-Structure-Property Relationships of TPU/Nd-Fe-B Composite Filaments with Different Particle Loadings for Material Extrusion (2026), doi:10.2139/ssrn.6963569

Notes. Overlap: the library already has magnet bricks that bolt discrete magnets in (blk_magnet_clamped_interchangeable_bristle, blk_magnetic_interrupted_duty_finger_pose, blk_magnetic_dock_with_electrical_continuity, blk_magnet_detent_one_motor_motion_switch); this card's distinct claim is that the magnetic material can itself be extruded and printed, so magnet and compliant skin come from one print, which speaks to the batch class 'adhesion and friction without vacuum'. Doubts: the abstract measures filament and printed-specimen magnetism but never states that a printed gripper part was magnetised afterwards, no holding force is reported, hard magnetic powder will abrade a standard nozzle, and the part is a 2026 SSRN preprint, not peer-reviewed. bio_scale_mm [0,0] = no organism and no size reported; print_scale_mm is my proposal for a pad face. Read at most 4 full texts was moot - this seed shipped no full texts.
