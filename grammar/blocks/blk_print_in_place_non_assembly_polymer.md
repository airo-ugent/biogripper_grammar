---
id: blk_print_in_place_non_assembly_polymer
name: Print-in-place non-assembly polymer hinge
organism: Homo sapiens (transradial prosthetic hand digit joints; no non-human organism
  named in the source)
structure: A joint or linkage printed already assembled, with no discrete bearings
  and few or no post-assembly steps; the thesis reviews mechanisms made in this non-assembly
  manner by 3D printing and formulates the design rules that make it work, then applies
  them to a low-cost prosthetic hand and a photograph-based socket.
function: For the user, a hand prosthesis that can be printed where there is no prosthetics
  workshop and needs very few simple assembly steps; for the brick library, a hinge
  that arrives off the bed already articulating.
mechanism: Print-in-place articulation relies on internal clearance and rotating features
  that break free of the printed envelope, so the joint is defined by fit rather than
  by assembled parts. Layer-by-layer anisotropy then dominates hinge life, which is
  why the thesis's Chapter 3 reviews fatigue test results of 3D printed polymers specifically
  to choose the printing material and the print settings that give the best fatigue
  performance, and Chapter 4 turns that into non-assembly design rules. The abstract
  gives no material, setting or cycle number, so this card carries the strategy and
  the fatigue question, not a measured hinge life.
bio_scale_mm:
- 20.0
- 100.0
print_scale_mm:
- 15.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Non-assembly (print-in-place) 3D-printed mechanisms and a 3D-printed transradial
  prosthetic hand and socket, printing process and material not stated in the abstract,
  Cuellar Lopez 2021
actuation:
- passive
parameters:
- name: print material (fatigue-screened)
  min: null
  max: null
  unit: null
  note: the thesis selects it from a fatigue survey of printed polymers; not named
    in the abstract
- name: print settings for fatigue life
  min: null
  max: null
  unit: null
  note: layer height, orientation and temperature were screened for best fatigue performance;
    values are in Chapter 3, not read here
- name: print-in-place joint clearance
  min: null
  max: null
  unit: mm
  note: no value published; the only quantified printed fit in this batch is 0.4 mm
    from Yang 2026's clearance sweep
- name: post-assembly steps
  min: 0
  max: null
  unit: count
  note: design goal stated as 'very few and simple'
- name: multi-material interface quality
  min: null
  max: null
  unit: null
  note: 'Vatanparast 2023: coefficient and melting-point mismatches at printed material
    interfaces give cracks, pores and residual stress that impair dimensional stability
    and fatigue resistance - a caution for hard-soft hinge combinations'
references:
- doi: 10.4233/uuid:7caf6926-a673-4e01-9f2b-673f58828b9b
  arxiv: null
  title: Accessible Hand Prostheses
  year: 2021
  resolved: true
- doi: 10.1111/ffe.14351
  arxiv: null
  title: 'Fatigue response of auxetic structures: A review'
  year: 2024
  resolved: true
- doi: 10.3390/app13137744
  arxiv: null
  title: 'New Trends in 4D Printing: A Critical Review'
  year: 2023
  resolved: true
- doi: 10.1002/rob.70162
  arxiv: null
  title: 'Innovative Soft Material-Assisted Robot Grasping Devices: From Design Concept
    to Fabrication and Application Scenarios'
  year: 2026
  resolved: true
- doi: 10.1177/08927057241248028
  arxiv: null
  title: 'Advances in smart materials soft actuators on mechanisms, fabrication, materials,
    and multifaceted applications: A review'
  year: 2024
  resolved: true
tags:
- conform
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the library''s hinge family (brick flexure; blk_hinge_type_choice_in_a_compliant_finger,
  blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge,
  blk_self_sensing_monolithic_flexure_finger, blk_compliant_tpu_jointless_latch_striker).
  It earns a place because it is the only hit whose stated purpose is choosing print
  material and settings by fatigue performance, i.e. the seed''s exact question, and
  because print-in-place articulation is a fabrication rule the other hinge cards
  assume. All abstract-only, so no FDM evidence is claimed (the thesis says only ''3D
  printing''), and confidence is low. The review references are supporting context
  read from abstracts: Parente 2024 says cyclic-loading behaviour of auxetic geometries
  is still an open question and load-bearing use unproven (so blk_re_entrant_auxetic_bending_shell
  and blk_auxetic_lattice_orientation_tuned_caging should not be assumed durable without
  a cycle test); Guo 2026 and Enyan 2024 confirm additive manufacturing plus mould
  casting and the tendon/fluidic/smart-material/variable-stiffness actuation menu,
  nothing hinge-specific. bio_scale_mm 20-100 mm is my estimate for a prosthetic digit
  and hand region; print_scale_mm 15-90 mm maps it onto segment- and wrist-size bricks.
  Suggest a full-text follow-up seed on this thesis''s Chapters 3 and 4.'
provenance:
  query: TPU living hinge fatigue fused filament fabrication
  seed: t015
  source: openalex
  worker: t015
  batch: 2
---

# Print-in-place non-assembly polymer hinge

Organism: Homo sapiens (transradial prosthetic hand digit joints; no non-human organism named in the source).

Structure. A joint or linkage printed already assembled, with no discrete bearings and few or no post-assembly steps; the thesis reviews mechanisms made in this non-assembly manner by 3D printing and formulates the design rules that make it work, then applies them to a low-cost prosthetic hand and a photograph-based socket.

Function. For the user, a hand prosthesis that can be printed where there is no prosthetics workshop and needs very few simple assembly steps; for the brick library, a hinge that arrives off the bed already articulating.

Mechanism. Print-in-place articulation relies on internal clearance and rotating features that break free of the printed envelope, so the joint is defined by fit rather than by assembled parts. Layer-by-layer anisotropy then dominates hinge life, which is why the thesis's Chapter 3 reviews fatigue test results of 3D printed polymers specifically to choose the printing material and the print settings that give the best fatigue performance, and Chapter 4 turns that into non-assembly design rules. The abstract gives no material, setting or cycle number, so this card carries the strategy and the fatigue question, not a measured hinge life.

Scale: organism 20 to 100 mm; proposed brick 15 to 90 mm.

Other print evidence (not FDM):
- Non-assembly (print-in-place) 3D-printed mechanisms and a 3D-printed transradial prosthetic hand and socket, printing process and material not stated in the abstract, Cuellar Lopez 2021

References:
- Accessible Hand Prostheses (2021), doi:10.4233/uuid:7caf6926-a673-4e01-9f2b-673f58828b9b
- Fatigue response of auxetic structures: A review (2024), doi:10.1111/ffe.14351
- New Trends in 4D Printing: A Critical Review (2023), doi:10.3390/app13137744
- Innovative Soft Material-Assisted Robot Grasping Devices: From Design Concept to Fabrication and Application Scenarios (2026), doi:10.1002/rob.70162
- Advances in smart materials soft actuators on mechanisms, fabrication, materials, and multifaceted applications: A review (2024), doi:10.1177/08927057241248028

Notes. Overlap: the library's hinge family (brick flexure; blk_hinge_type_choice_in_a_compliant_finger, blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge, blk_self_sensing_monolithic_flexure_finger, blk_compliant_tpu_jointless_latch_striker). It earns a place because it is the only hit whose stated purpose is choosing print material and settings by fatigue performance, i.e. the seed's exact question, and because print-in-place articulation is a fabrication rule the other hinge cards assume. All abstract-only, so no FDM evidence is claimed (the thesis says only '3D printing'), and confidence is low. The review references are supporting context read from abstracts: Parente 2024 says cyclic-loading behaviour of auxetic geometries is still an open question and load-bearing use unproven (so blk_re_entrant_auxetic_bending_shell and blk_auxetic_lattice_orientation_tuned_caging should not be assumed durable without a cycle test); Guo 2026 and Enyan 2024 confirm additive manufacturing plus mould casting and the tendon/fluidic/smart-material/variable-stiffness actuation menu, nothing hinge-specific. bio_scale_mm 20-100 mm is my estimate for a prosthetic digit and hand region; print_scale_mm 15-90 mm maps it onto segment- and wrist-size bricks. Suggest a full-text follow-up seed on this thesis's Chapters 3 and 4.
