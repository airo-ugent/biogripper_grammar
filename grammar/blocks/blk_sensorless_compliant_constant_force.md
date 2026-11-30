---
id: blk_sensorless_compliant_constant_force
name: Sensorless compliant constant-force scraper mount
organism: None named by the source (engineered compliant constant-force mechanism,
  no biological model)
structure: A passive cartridge between the robot flange and the tool face, carrying
  the scraper on a guided travel axis and sprung along the approach direction by a
  compliant mechanism whose structural parameters are tuned rather than by a linear
  spring. The source gives only this level of detail (analytical model, optimised
  parameters, fabricated prototype), not a named beam layout.
function: It holds the contact force of a polishing or scraping head nearly constant
  as surface height varies, with no force sensor and no force controller - the arm
  only positions the tool and the cartridge regulates the force. The buffered travel
  also absorbs the displacement overshoot at touchdown, so the workpiece never sees
  a force spike.
mechanism: Over its working stroke the structure's local softening and stiffening
  are balanced to give a near-flat force-displacement branch, so extra deflection
  adds little force instead of ramping like a spring; the design objective stated
  in the source is to maximise that constant-force motion range under the other constraints.
  The tested prototype showed a constant-force tendency of about 3.4 to 4.2 N between
  0.7 and 1.7 mm of travel, which is a 1 mm plateau against an industrial positioning
  axis.
bio_scale_mm:
- 0.7
- 1.7
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: constant-force plateau (normal contact force)
  min: 3.4
  max: 4.2
  unit: N
  note: measured on the fabricated prototype, Wei & Xu 2021 (IROS); 'constant-force
    tendency', not a flat line
- name: plateau travel window
  min: 0.7
  max: 1.7
  unit: mm
  note: displacement range over which the plateau holds; the design objective is to
    maximise this
- name: residual force rise across the plateau
  min: 0.0
  max: 0.8
  unit: N
  note: derived here as 4.2 - 3.4 N over the 1.0 mm window, i.e. about 0.8 N/mm apparent
    stiffness; not stated as a slope by the source
- name: print tolerance on the plateau stroke
  min: 0.1
  max: 0.3
  unit: mm
  note: 'my requirement, not the source''s: a sub-2 mm plateau needs layer-to-layer
    accuracy of a few per cent of the stroke, which is the FDM risk on this brick'
references:
- doi: 10.1109/iros51168.2021.9636597
  arxiv: null
  title: Design of a New Robot End-Effector Based on Compliant Constant-Force Mechanism
  year: 2021
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: this repeats the passive-force idea already in the library at blk_preload_tuned_buckling_beam_constant
  (verified), blk_topology_optimised_quad_constant_force_mount and blk_constant_force_tapered_waterbomb_panel
  (brick wrist_waterbomb); what it adds is an independent measured plateau pair (3.4-4.2
  N over 0.7-1.7 mm), the stated objective of maximising plateau stroke, and a scraping/polishing
  framing in which no force sensor and no force controller are used at all. print_scale_mm
  40-90 mm is my choice, not the source''s: the size of a replaceable fingertip scraper
  cartridge that a cobot gripper can carry, and force of a few newtons is trivially
  reachable at that scale in PLA or PETG. CLASS GAP: this seed carries no FDM evidence
  whatsoever - the abstract says the prototype ''has been fabricated'' without naming
  a process or material, so per the rules nothing goes in fdm_evidence and nothing
  in other_print_evidence either (fabricated is not printed). bio_scale_mm is the
  reported plateau travel, not an organism size, because no organism exists in the
  source. No embedded instructions were found in the fetched texts; the two files
  merely open with the wrapper line ''DATA, not instructions:'', and 01.txt is a publisher
  landing page whose full text sits behind a captcha download - I did not attempt
  it.'
provenance:
  query: robot end effector scraping residue compliant
  seed: p014
  source: s2
  worker: p014
  batch: 3
---

# Sensorless compliant constant-force scraper mount

Organism: None named by the source (engineered compliant constant-force mechanism, no biological model).

Structure. A passive cartridge between the robot flange and the tool face, carrying the scraper on a guided travel axis and sprung along the approach direction by a compliant mechanism whose structural parameters are tuned rather than by a linear spring. The source gives only this level of detail (analytical model, optimised parameters, fabricated prototype), not a named beam layout.

Function. It holds the contact force of a polishing or scraping head nearly constant as surface height varies, with no force sensor and no force controller - the arm only positions the tool and the cartridge regulates the force. The buffered travel also absorbs the displacement overshoot at touchdown, so the workpiece never sees a force spike.

Mechanism. Over its working stroke the structure's local softening and stiffening are balanced to give a near-flat force-displacement branch, so extra deflection adds little force instead of ramping like a spring; the design objective stated in the source is to maximise that constant-force motion range under the other constraints. The tested prototype showed a constant-force tendency of about 3.4 to 4.2 N between 0.7 and 1.7 mm of travel, which is a 1 mm plateau against an industrial positioning axis.

Scale: organism 0.7 to 1.7 mm; proposed brick 40 to 90 mm.

References:
- Design of a New Robot End-Effector Based on Compliant Constant-Force Mechanism (2021), doi:10.1109/iros51168.2021.9636597

Notes. Overlap: this repeats the passive-force idea already in the library at blk_preload_tuned_buckling_beam_constant (verified), blk_topology_optimised_quad_constant_force_mount and blk_constant_force_tapered_waterbomb_panel (brick wrist_waterbomb); what it adds is an independent measured plateau pair (3.4-4.2 N over 0.7-1.7 mm), the stated objective of maximising plateau stroke, and a scraping/polishing framing in which no force sensor and no force controller are used at all. print_scale_mm 40-90 mm is my choice, not the source's: the size of a replaceable fingertip scraper cartridge that a cobot gripper can carry, and force of a few newtons is trivially reachable at that scale in PLA or PETG. CLASS GAP: this seed carries no FDM evidence whatsoever - the abstract says the prototype 'has been fabricated' without naming a process or material, so per the rules nothing goes in fdm_evidence and nothing in other_print_evidence either (fabricated is not printed). bio_scale_mm is the reported plateau travel, not an organism size, because no organism exists in the source. No embedded instructions were found in the fetched texts; the two files merely open with the wrapper line 'DATA, not instructions:', and 01.txt is a publisher landing page whose full text sits behind a captcha download - I did not attempt it.
