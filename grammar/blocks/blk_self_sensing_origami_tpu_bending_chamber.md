---
id: blk_self_sensing_origami_tpu_bending_chamber
name: Self-sensing origami TPU bending chamber
organism: Vertebrata proprioceptor in series with muscle (my loose analogy to a Golgi
  tendon organ); the source is engineered
structure: One single-material printed TPU finger that carries an asymmetric origami
  bending chamber on one face and a conductive-TPU sensing path in the same wall,
  with no bonded second material.
function: It curls when its chamber is pressurised and simultaneously reports the
  force it is putting on the object, so a two-finger gripper can both bend and feel.
  That lets grip force be closed-loop controlled without inserting a separate sensor
  into a soft finger.
mechanism: Asymmetric crease geometry makes one side of the chamber extend and the
  other constrain, so inflation produces bending rather than pure elongation. Stretching
  the printed conductive TPU path changes its resistance, reported as a 26.9% change
  as the external load rose from 0 to 45 N. Keeping actuator and sensor in one printed
  material removes the assembly error and stress concentration that heterogeneous
  bonded sensors bring.
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence:
- monolithic force-proprioception soft actuator (asymmetric origami bending chamber
  plus conductive-TPU sensor) and a two-finger gripper, printed in one step by fused
  deposition modeling from conductive TPU, Huang et al. 2026
other_print_evidence: []
actuation:
- pneumatic
parameters:
- name: chamber bending angle
  min: 40.0
  max: 40.0
  unit: deg
  note: reported achieved bending angle
- name: block force output
  min: 12.5
  max: 12.5
  unit: N
  note: reported output force of the printed actuator
- name: sensed external force range
  min: 0.0
  max: 45.0
  unit: N
  note: span over which the printed trace was read
- name: resistance change at full load
  min: 26.9
  max: 26.9
  unit: percent
  note: sensing amplitude that sets how well force can be read back
- name: chamber wall thickness
  min: null
  max: null
  unit: mm
  note: not in the abstract although a parametric study of it is claimed; must come
    from the full text
- name: crease panel count and fold angle
  min: null
  max: null
  unit: count / deg
  note: asymmetry is the bending knob; values not reported in the abstract
- name: print orientation and infill
  min: null
  max: null
  unit: n/a
  note: the paper states FDM parameters were analysed and that they govern both resistance
    response and bending; numbers not in the abstract
- name: finger length
  min: 40.0
  max: 80.0
  unit: mm
  note: my proposed template range, not a source dimension
references:
- doi: null
  arxiv: '2609.24499'
  title: A Monolithic Force-Proprioception Soft Acutuator Enabled by Single-Material
    3D printing
  year: 2026
  resolved: true
tags:
- grasp
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_self_sensing_monolithic_flexure_finger, blk_monolithic_thickness_tiered_origami_fold,
  blk_sensorised_soft_fingertip_dome, and the Golgi tendon organ cards (blk_golgi_tendon_organ_series_elastic_force_joint,
  blk_golgi_tendon_organ_current_based_force_read); it also touches the waterbomb
  bricks blk_constant_force_tapered_waterbomb_panel and the wrist_waterbomb template,
  since both are origami thin-shell bending in one sheet. What it adds is the single-filament
  claim: one FDM material that is simultaneously structure, pneumatic chamber and
  strain gauge, which is exactly the constraint this gripper library prints under.
  Kept low confidence and flagged for a follow-up read: abstract only, no dimensions
  at all, and the mechanism depends on conductive TPU filament plus per-print resistance
  calibration, so FDM parameter control is load-bearing. Note for the orchestrator
  that the optical alternative in this seed (arXiv 2502.03914, TPU bump-and-uvula
  force casing) is already in the library as blk_bump_and_uvula_printed_force_pocket,
  so I wrote no card for it.'
provenance:
  query: TPU printed gripper
  seed: t001
  source: arxiv
  worker: t001
  batch: 2
---

# Self-sensing origami TPU bending chamber

Organism: Vertebrata proprioceptor in series with muscle (my loose analogy to a Golgi tendon organ); the source is engineered.

Structure. One single-material printed TPU finger that carries an asymmetric origami bending chamber on one face and a conductive-TPU sensing path in the same wall, with no bonded second material.

Function. It curls when its chamber is pressurised and simultaneously reports the force it is putting on the object, so a two-finger gripper can both bend and feel. That lets grip force be closed-loop controlled without inserting a separate sensor into a soft finger.

Mechanism. Asymmetric crease geometry makes one side of the chamber extend and the other constrain, so inflation produces bending rather than pure elongation. Stretching the printed conductive TPU path changes its resistance, reported as a 26.9% change as the external load rose from 0 to 45 N. Keeping actuator and sensor in one printed material removes the assembly error and stress concentration that heterogeneous bonded sensors bring.

Scale: organism 40 to 80 mm; proposed brick 40 to 80 mm.

FDM evidence:
- monolithic force-proprioception soft actuator (asymmetric origami bending chamber plus conductive-TPU sensor) and a two-finger gripper, printed in one step by fused deposition modeling from conductive TPU, Huang et al. 2026

References:
- A Monolithic Force-Proprioception Soft Acutuator Enabled by Single-Material 3D printing (2026), arXiv:2609.24499

Notes. Overlaps blk_self_sensing_monolithic_flexure_finger, blk_monolithic_thickness_tiered_origami_fold, blk_sensorised_soft_fingertip_dome, and the Golgi tendon organ cards (blk_golgi_tendon_organ_series_elastic_force_joint, blk_golgi_tendon_organ_current_based_force_read); it also touches the waterbomb bricks blk_constant_force_tapered_waterbomb_panel and the wrist_waterbomb template, since both are origami thin-shell bending in one sheet. What it adds is the single-filament claim: one FDM material that is simultaneously structure, pneumatic chamber and strain gauge, which is exactly the constraint this gripper library prints under. Kept low confidence and flagged for a follow-up read: abstract only, no dimensions at all, and the mechanism depends on conductive TPU filament plus per-print resistance calibration, so FDM parameter control is load-bearing. Note for the orchestrator that the optical alternative in this seed (arXiv 2502.03914, TPU bump-and-uvula force casing) is already in the library as blk_bump_and_uvula_printed_force_pocket, so I wrote no card for it.
