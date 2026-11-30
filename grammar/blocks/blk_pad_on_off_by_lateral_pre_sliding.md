---
id: blk_pad_on_off_by_lateral_pre_sliding
name: Pad on/off by lateral pre-sliding
organism: Gekkonidae (geckos); digital pad and its setal element, tested as a macroscopic
  model
structure: One tilted adhesive pad carried at the tip of a slender curved beam, which
  is the macroscopic analogue of a gecko pad element; at rest the beam buckles so
  that only the toe of the pad touches the substrate. The model part is silicone rubber,
  roughly ten millimetres across, and the pad is inclined to its stem rather than
  sitting flat.
function: 'Lets a gecko walk under small or negative normal load: dragging the surface
  one way makes the foot strongly adhesive, dragging it the other way releases it,
  with no separate release mechanism. In the model the same asymmetry gives a repeatable
  adhesion on/off switch and stable sliding contact without sudden detachment.'
mechanism: Sliding the substrate toward the toe side rotates the pad into full contact,
  and the following vertical pull-off then records a large tensile force. Sliding
  the other way, or not sliding at all, leaves a partial contact whose edge concentrates
  stress, so debonding produces almost no adhesion. The state is set by vertical preload
  rather than sliding speed - 4 mm preload gives toe-only contact, 6 mm gives strong
  adhesion, and even after 20 mm of excess sliding the pad rotates back into full
  contact during debonding and regains adhesion.
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Single tilted-pad-on-curved-beam model cast from silicone prepolymer (base:curing
  agent 9:1, cured 5 h) in a Plexiglas mould, Yamaguchi et al. 2020
actuation:
- passive
- host_jaw
- servo
parameters:
- name: vertical_preload_after_contact
  min: 4
  max: 8
  unit: mm
  note: the strong-adhesion / contact-recovery phase boundary sits inside this range;
    the model is mm-scale, so this range is directly usable as a template sweep
- name: lateral_pre_slide_distance
  min: 10
  max: 20
  unit: mm
  note: 10 mm gives the clean on/off contrast; 20 mm of excess sliding still recovers
    adhesion at debond
- name: lateral_slide_speed
  min: 0.01
  max: 1
  unit: mm/s
  note: affects the outcome only at the smallest preload; the phase boundary is speed-insensitive
- name: preload_rate
  min: 2
  max: 2
  unit: mm/s
  note: vertical compression rate, held 5 s before sliding
- name: debond_rate
  min: 2
  max: 2
  unit: mm/s
  note: vertical pull-off rate used to measure adhesion force
- name: pad_tilt_angle
  min: null
  max: null
  unit: deg
  note: shown in the schematic but not given numerically in the text; a template should
    sweep it and the closely related stem curvature
- name: stem_buckling_compliance
  min: null
  max: null
  unit: null
  note: buckling of the curved stem is what rotates the pad counter-clockwise and
    leaves only the toe in contact before sliding; set by stem thickness and modulus,
    not stated
- name: substrate_surface_energy
  min: null
  max: null
  unit: null
  note: plain glass gave only toe contact; the substrate had to be coated with the
    same silicone (3 wt% curing agent) to raise the adhesion energy to the model's
    target
references:
- doi: 10.1049/bsb2.12003
  arxiv: '2012.03495'
  title: On/off switching of adhesion in gecko-inspired adhesives
  year: 2020
  resolved: true
- doi: null
  arxiv: '2405.02639'
  title: Wall-Climbing Performance of Gecko-inspired Robot with Soft Feet and Digits
    enhanced by Gravity Compensation
  year: 2024
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.65
status: verified
restricted: false
notes: 'OVERLAP: blk_gecko_toe_pad_self_peeling_release and blk_tendon_loaded_adhesive_tiles_with_peel
  both claim directional engagement and peel release; this card adds the switch itself
  as a passive geometric property at millimetre scale (direction of pre-sliding plus
  preload magnitude, no release tendon needed), which the other two do not parameterise.
  The 2405.02639 reference is abstract-only and supports the same point from the robot
  side: attachment reliability collapses when body posture puts the pad at the wrong
  contact angle, and feedforward posture compensation took ceiling-attachment success
  from 3/10 to 10/10 trials. bio_scale_mm is the size of the macroscopic model and
  of its displacement protocol (4-8 mm preload, 10-20 mm slide): the source gives
  no dimensions for a real gecko pad, so treat it as model scale, not organism scale.
  print_scale_mm 10-60 mm is my proposal: a tilted TPU pad of about 10-20 mm, three
  to five of them across a 40-60 mm fingertip, which keeps the source''s preload-to-pad-size
  ratio. FDM evidence absent (cast silicone), but nothing in the mechanism needs a
  sub-millimetre feature, so the geometry is printable in TPU; the untested part is
  whether an FDM-printed face reaches the adhesion energy that the coated-glass experiment
  needed. Unit glyphs and figure legends were lost in the extracted text; speeds and
  displacements above are stated in mm in the source.'
provenance:
  query: gecko-inspired adhesive
  seed: g002
  source: arxiv
  worker: g002
  batch: 3
---

# Pad on/off by lateral pre-sliding

Organism: Gekkonidae (geckos); digital pad and its setal element, tested as a macroscopic model.

Structure. One tilted adhesive pad carried at the tip of a slender curved beam, which is the macroscopic analogue of a gecko pad element; at rest the beam buckles so that only the toe of the pad touches the substrate. The model part is silicone rubber, roughly ten millimetres across, and the pad is inclined to its stem rather than sitting flat.

Function. Lets a gecko walk under small or negative normal load: dragging the surface one way makes the foot strongly adhesive, dragging it the other way releases it, with no separate release mechanism. In the model the same asymmetry gives a repeatable adhesion on/off switch and stable sliding contact without sudden detachment.

Mechanism. Sliding the substrate toward the toe side rotates the pad into full contact, and the following vertical pull-off then records a large tensile force. Sliding the other way, or not sliding at all, leaves a partial contact whose edge concentrates stress, so debonding produces almost no adhesion. The state is set by vertical preload rather than sliding speed - 4 mm preload gives toe-only contact, 6 mm gives strong adhesion, and even after 20 mm of excess sliding the pad rotates back into full contact during debonding and regains adhesion.

Scale: organism 5 to 20 mm; proposed brick 10 to 60 mm.

Other print evidence (not FDM):
- Single tilted-pad-on-curved-beam model cast from silicone prepolymer (base:curing agent 9:1, cured 5 h) in a Plexiglas mould, Yamaguchi et al. 2020

References:
- On/off switching of adhesion in gecko-inspired adhesives (2020), doi:10.1049/bsb2.12003
- Wall-Climbing Performance of Gecko-inspired Robot with Soft Feet and Digits enhanced by Gravity Compensation (2024), arXiv:2405.02639

Notes. OVERLAP: blk_gecko_toe_pad_self_peeling_release and blk_tendon_loaded_adhesive_tiles_with_peel both claim directional engagement and peel release; this card adds the switch itself as a passive geometric property at millimetre scale (direction of pre-sliding plus preload magnitude, no release tendon needed), which the other two do not parameterise. The 2405.02639 reference is abstract-only and supports the same point from the robot side: attachment reliability collapses when body posture puts the pad at the wrong contact angle, and feedforward posture compensation took ceiling-attachment success from 3/10 to 10/10 trials. bio_scale_mm is the size of the macroscopic model and of its displacement protocol (4-8 mm preload, 10-20 mm slide): the source gives no dimensions for a real gecko pad, so treat it as model scale, not organism scale. print_scale_mm 10-60 mm is my proposal: a tilted TPU pad of about 10-20 mm, three to five of them across a 40-60 mm fingertip, which keeps the source's preload-to-pad-size ratio. FDM evidence absent (cast silicone), but nothing in the mechanism needs a sub-millimetre feature, so the geometry is printable in TPU; the untested part is whether an FDM-printed face reaches the adhesion energy that the coated-glass experiment needed. Unit glyphs and figure legends were lost in the extracted text; speeds and displacements above are stated in mm in the source.
