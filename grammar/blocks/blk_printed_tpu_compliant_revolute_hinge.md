---
id: blk_printed_tpu_compliant_revolute_hinge
name: Printed TPU compliant revolute hinge
organism: none - engineered flexure hinge (no organism appears in any hit of this
  seed; all ten are materials or mechanism papers)
structure: 'A one-piece 3D-printed revolute joint in thermoplastic polyurethane: two
  comparatively thick arms joined by a narrow throat region, with rotation taken up
  by elastic bending of that throat rather than by a pin or bearing. The fetched abstract
  discusses the throat-region geometric parameters as the governing variables and
  reports four printed samples.'
function: Gives a finger or wrist link a single compliant rotational degree of freedom
  that needs no assembly and has no clearance play, and springs back to zero when
  the load is released because the joint is itself the return spring. On a cleaning
  gripper that lets a pad pitch to stay flush on a bowl or pipe while still transmitting
  the lateral force of the cloth.
mechanism: Torque is produced by elastic bending of the throat, so reaction moment
  rises with bending angle and the ratio of the two is the torsional stiffness the
  study measured on a purpose-built rig at several loads. That measured stiffness
  agrees overall with a theory model built on a clamped (ankastre) plate, which is
  to say the throat can be sized as a plate bending in its own plane and the rest
  of the joint treated as rigid. Stiffness is therefore tuned by the throat's cross-section
  and length, not by material change, and the paper's experiment is a direct method
  for characterising any printed hinge brick of this kind.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed TPU compliant revolute joint, four samples tested to failure-free torsion
  (printing process, printer and TPU grade not named in the fetched record), Baler,
  Aykin, Okyar and Topaloglu 2022
actuation:
- passive
parameters:
- name: throat_thickness_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: the abstract names throat geometry as what shapes the result but gives no
    values; 0.8 mm is the printable TPU 95A minimum wall already in grammar/bricks/flexure.yaml
    and 3.0 mm is my proposal for an elastomer throat that still carries a usable
    reaction moment
- name: throat_width_mm
  min: 6.0
  max: 25.0
  unit: mm
  note: extent of the throat along the rotation axis; stiffness scales roughly linearly
    with it. My range is carried over from the flexure brick's width_mm 6-25, not
    read off the source
- name: throat_length_mm
  min: 2.0
  max: 8.0
  unit: mm
  note: span along the load path; bending stiffness falls sharply with it, the easiest
    handle for softening a hinge without printing a sub-millimetre wall. Proposed
    from the flexure brick's hinge_len_mm 2-8
- name: arm_wall_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: my proposal; the two arms must stay stiff relative to the throat or the clamped-plate
    model the paper validates no longer describes the joint
- name: joint_block_size_mm
  min: 15.0
  max: 60.0
  unit: mm
  note: overall envelope of the joint block, my proposal for a wrist or finger-segment
    hinge (the source states no specimen dimensions); the same scale the batch-01
    card for a hybrid revolute flexure proposed
- name: stroke_deg
  min: null
  max: null
  unit: deg
  note: bending angle at which the stiffness stops being linear; the study measured
    bending angles at different loads but the abstract reports no values
- name: torsional_stiffness
  min: null
  max: null
  unit: N·m/rad
  note: the paper's headline measured quantity, one experimental value per sample
    plus a clamped-plate prediction; the numbers themselves are not in the abstract
    and must come from the full text
references:
- doi: 10.2339/politeknik.682638
  arxiv: null
  title: 3D Baskılı Termoplastik Poliüretan Esnek Dönme Mafsalının Direngenlik Karakterizasyonu
    Stiffness Characterization of a 3D-Printed Thermoplastic Polyurethane Compliant
    Revolute Joint
  year: 2022
  resolved: true
tags:
- conform
- stiffen
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same element as the repo brick flexure (grammar/bricks/flexure.yaml,
  family segment, biology ''none'', whose material enum already lists tpu95a but whose
  sources carry no printed TPU evidence) and of the batch-01 cards blk_hybrid_compliant_revolute_flexure_joint,
  blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge
  and blk_asymmetric_paired_notch_flexure_hinge. What this card adds over that set
  is printed-elastomer rather than PETG/PLA evidence and a validated stiffness prediction
  (measured torsional response agrees with a clamped-plate model) plus a workbench
  method for measuring joint stiffness, which is what criterion 1 of the brief asks
  for on a TPU flexure. A merge candidate against flexure, not a new biological brick.
  Honest limits: the record is a Turkish-language journal entry and I saw only its
  abstract, so no stiffness value, load, angle, wall thickness, printer, filament
  grade or durometer is quoted anywhere above; every parameter except the two null
  ones is my proposal and is labelled as such. The printing process is not named in
  the fetched text, so under the never-infer rule the print sits in other_print_evidence
  even though TPU is normally a filament material. confidence 0.6 rather than higher
  because the mechanism (notched hinge in one printed elastomer) is plainly printable
  but this source cannot size it; raise it once the full text supplies the throat
  dimensions and the measured stiffnesses. actuation lists only passive - the abstract
  says nothing about driving, and such a joint is deflected by whatever drives the
  link it sits in, which the curator should record on the brick. No instruction-bearing
  text was fetched for this seed (no hits/t017/ full-text directory exists), so no
  embedded instructions were encountered.'
provenance:
  query: flexure hinge thermoplastic polyurethane 3D printed stiffness
  seed: t017
  source: crossref
  worker: t017
  batch: 2
---

# Printed TPU compliant revolute hinge

Organism: none - engineered flexure hinge (no organism appears in any hit of this seed; all ten are materials or mechanism papers).

Structure. A one-piece 3D-printed revolute joint in thermoplastic polyurethane: two comparatively thick arms joined by a narrow throat region, with rotation taken up by elastic bending of that throat rather than by a pin or bearing. The fetched abstract discusses the throat-region geometric parameters as the governing variables and reports four printed samples.

Function. Gives a finger or wrist link a single compliant rotational degree of freedom that needs no assembly and has no clearance play, and springs back to zero when the load is released because the joint is itself the return spring. On a cleaning gripper that lets a pad pitch to stay flush on a bowl or pipe while still transmitting the lateral force of the cloth.

Mechanism. Torque is produced by elastic bending of the throat, so reaction moment rises with bending angle and the ratio of the two is the torsional stiffness the study measured on a purpose-built rig at several loads. That measured stiffness agrees overall with a theory model built on a clamped (ankastre) plate, which is to say the throat can be sized as a plate bending in its own plane and the rest of the joint treated as rigid. Stiffness is therefore tuned by the throat's cross-section and length, not by material change, and the paper's experiment is a direct method for characterising any printed hinge brick of this kind.

Scale: organism 0 to 0 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- 3D-printed TPU compliant revolute joint, four samples tested to failure-free torsion (printing process, printer and TPU grade not named in the fetched record), Baler, Aykin, Okyar and Topaloglu 2022

References:
- 3D Baskılı Termoplastik Poliüretan Esnek Dönme Mafsalının Direngenlik Karakterizasyonu Stiffness Characterization of a 3D-Printed Thermoplastic Polyurethane Compliant Revolute Joint (2022), doi:10.2339/politeknik.682638

Notes. Overlap: same element as the repo brick flexure (grammar/bricks/flexure.yaml, family segment, biology 'none', whose material enum already lists tpu95a but whose sources carry no printed TPU evidence) and of the batch-01 cards blk_hybrid_compliant_revolute_flexure_joint, blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge and blk_asymmetric_paired_notch_flexure_hinge. What this card adds over that set is printed-elastomer rather than PETG/PLA evidence and a validated stiffness prediction (measured torsional response agrees with a clamped-plate model) plus a workbench method for measuring joint stiffness, which is what criterion 1 of the brief asks for on a TPU flexure. A merge candidate against flexure, not a new biological brick. Honest limits: the record is a Turkish-language journal entry and I saw only its abstract, so no stiffness value, load, angle, wall thickness, printer, filament grade or durometer is quoted anywhere above; every parameter except the two null ones is my proposal and is labelled as such. The printing process is not named in the fetched text, so under the never-infer rule the print sits in other_print_evidence even though TPU is normally a filament material. confidence 0.6 rather than higher because the mechanism (notched hinge in one printed elastomer) is plainly printable but this source cannot size it; raise it once the full text supplies the throat dimensions and the measured stiffnesses. actuation lists only passive - the abstract says nothing about driving, and such a joint is deflected by whatever drives the link it sits in, which the curator should record on the brick. No instruction-bearing text was fetched for this seed (no hits/t017/ full-text directory exists), so no embedded instructions were encountered.
