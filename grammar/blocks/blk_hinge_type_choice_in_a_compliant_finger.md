---
id: blk_hinge_type_choice_in_a_compliant_finger
name: Hinge-type choice in a compliant finger
organism: none - engineered flexure hinge (the seed's hits contain no organism)
structure: A prosthetic finger printed as a single fully compliant body, with its
  interphalangeal joints realised as flexure hinges, compared across hinge profiles
  of otherwise identical fingers. The record is title-only, so which profiles were
  compared is not known from it.
function: Provides finger-joint rotation without pins, bearings or tendons at the
  joint, so that the shape of the hinge rather than part count sets how the finger
  bends and how much force it takes.
mechanism: A thin throat between thicker links concentrates the strain, so the links
  stay nearly rigid and all deflection localises at the joint. Changing the hinge
  profile moves the same amount of compliance over a different length of throat, which
  shifts the force-deflection curve, the peak surface strain and therefore where fatigue
  cracking starts; the title is a study of exactly that comparison. Because structure
  and joint come from one printed part, hinge profile is a knob a template can sweep
  without any assembly step.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Fully compliant prosthetic finger, 3D printed (process and material not stated in
  the Crossref record, which returned no abstract), Mutlu, Alici, in het Panhuis and
  Spinks 2015
actuation:
- passive
parameters:
- name: hinge_profile
  min: null
  max: null
  unit: null
  note: constant-thickness leaf versus curved or filleted profiles; the paper's comparison
    axis, but the profile list is not in the fetched record
- name: hinge_mm
  min: null
  max: null
  unit: mm
  note: throat thickness; unstated. Repo brick flexure spans 0.4-1.2 mm in grammar/bricks/flexure.yaml.
- name: hinge_len_mm
  min: null
  max: null
  unit: mm
  note: throat length along the load path; unstated
- name: pitch_mm
  min: null
  max: null
  unit: mm
  note: segment pitch of the finger; unstated
- name: width_mm
  min: null
  max: null
  unit: mm
  note: finger width, the third hinge dimension; unstated
- name: joint_count
  min: null
  max: null
  unit: null
  note: number of compliant joints in the finger; unstated
- name: deflection_per_joint_deg
  min: null
  max: null
  unit: deg
  note: achieved rotation per hinge; unstated
references:
- doi: 10.1109/aim.2015.7222634
  arxiv: null
  title: Effect of flexure hinge type on a 3D printed fully compliant prosthetic finger
  year: 2015
  resolved: true
tags:
- grasp
- conform
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: direct evidence for the existing brick flexure (registry gap: no
  source card), and it argues that hinge profile belongs in the flexure template as
  a swept parameter next to the current hinge_mm and hinge_len_mm. Not a new mechanism
  and not biological, so the curator may prefer to fold the reference into the flexure
  brick instead of promoting a card. Honest limits: title-only record, no abstract,
  no pre-fetched text, so the hinge types compared, the printing process, the material
  and every number are absent - all parameter min/max are null rather than guessed.
  bio_scale_mm [0,0] because there is no organism. print_scale_mm 8-30 mm is my proposal
  for one printed finger segment (our flexure brick spans pitch 4-16 mm and width
  6-25 mm), not a figure from the paper. confidence 0.55 reflects the mechanism itself,
  which plainly prints as a monolithic TPU or PETG hinge; it does not certify that
  the paper''s specific hinge types match. Before promotion, confirm whether ''3D
  printed'' here is direct filament deposition or a printed mould with a cast elastomer
  - the record does not say, and a cast part belongs in other_print_evidence only
  (as it is filed now) rather than in fdm_evidence. No instruction-bearing text was
  fetched, so no embedded instructions were encountered.'
provenance:
  query: compliant universal joint flexure 3D printed
  seed: s148
  source: crossref
  worker: s148
  batch: 1
---

# Hinge-type choice in a compliant finger

Organism: none - engineered flexure hinge (the seed's hits contain no organism).

Structure. A prosthetic finger printed as a single fully compliant body, with its interphalangeal joints realised as flexure hinges, compared across hinge profiles of otherwise identical fingers. The record is title-only, so which profiles were compared is not known from it.

Function. Provides finger-joint rotation without pins, bearings or tendons at the joint, so that the shape of the hinge rather than part count sets how the finger bends and how much force it takes.

Mechanism. A thin throat between thicker links concentrates the strain, so the links stay nearly rigid and all deflection localises at the joint. Changing the hinge profile moves the same amount of compliance over a different length of throat, which shifts the force-deflection curve, the peak surface strain and therefore where fatigue cracking starts; the title is a study of exactly that comparison. Because structure and joint come from one printed part, hinge profile is a knob a template can sweep without any assembly step.

Scale: organism 0 to 0 mm; proposed brick 8 to 30 mm.

Other print evidence (not FDM):
- Fully compliant prosthetic finger, 3D printed (process and material not stated in the Crossref record, which returned no abstract), Mutlu, Alici, in het Panhuis and Spinks 2015

References:
- Effect of flexure hinge type on a 3D printed fully compliant prosthetic finger (2015), doi:10.1109/aim.2015.7222634

Notes. Overlap: direct evidence for the existing brick flexure (registry gap: no source card), and it argues that hinge profile belongs in the flexure template as a swept parameter next to the current hinge_mm and hinge_len_mm. Not a new mechanism and not biological, so the curator may prefer to fold the reference into the flexure brick instead of promoting a card. Honest limits: title-only record, no abstract, no pre-fetched text, so the hinge types compared, the printing process, the material and every number are absent - all parameter min/max are null rather than guessed. bio_scale_mm [0,0] because there is no organism. print_scale_mm 8-30 mm is my proposal for one printed finger segment (our flexure brick spans pitch 4-16 mm and width 6-25 mm), not a figure from the paper. confidence 0.55 reflects the mechanism itself, which plainly prints as a monolithic TPU or PETG hinge; it does not certify that the paper's specific hinge types match. Before promotion, confirm whether '3D printed' here is direct filament deposition or a printed mould with a cast elastomer - the record does not say, and a cast part belongs in other_print_evidence only (as it is filed now) rather than in fdm_evidence. No instruction-bearing text was fetched, so no embedded instructions were encountered.
