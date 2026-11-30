---
id: blk_damage_limited_bristle_field
name: Damage-limited bristle field
organism: None reported (soft nylon egg-washing brush); the guarded object is Gallus
  gallus egg, whose shell strength sets the bristle specification
structure: A dense field of fine, very flexible nylon filaments standing about 10
  mm proud of a cylindrical brush face, packed at roughly 10 bristles per cm of generatrix
  and driven in rotation. The brush is fixed inside a closed chamber, so the work
  rolls past it on a rail instead of being pressed by the brush.
function: Removes faeces, blood and feed/sawdust residue from a curved, brittle shell
  without cracking it, and does so with water alone, no detergent. It is the template
  for a gripper wiping a surface weaker than the bond of its dirt - a painted panel,
  a food skin, a soft seal - where the brush must give way before the work does.
mechanism: 'Each bristle is a cantilever pushed near its free end, so at a given interference
  the field transmits less normal force when the filaments are longer, thinner or
  more compliant, and more force as the count per unit length rises. The source sizes
  the field from the far side: shell strength 3-6 kgf (about 29-59 N) and shell thickness
  0.3-0.4 mm, so density has to be high enough to clean but not high enough to damage
  - a stated trade-off, never a measured deflection force. No hit in this seed reports
  the brush''s actual normal force or a single-bristle deflection curve, so a printed
  template must characterise its own bristle stiffness against that ceiling.'
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: bristle length
  min: 10.0
  max: 10.0
  unit: mm
  note: chosen to clean the shell effectively without damaging it; well inside a bridged
    or rooted FDM bristle span
- name: bristle linear density
  min: 10.0
  max: 10.0
  unit: bristles/cm
  note: the source's 'often suitable' figure; no filament diameter is given, so density
    and bead width must be co-optimised
- name: damage ceiling of the cleaned surface
  min: 29.4
  max: 58.8
  unit: N
  note: 3-6 kgf eggshell strength quoted by the source (its ref. Altuntas & Sekeroglu
    2008); 1 kgf = 9.807 N; whole-brush contact load, not per bristle
- name: wall thickness of the guarded object
  min: 0.3
  max: 0.4
  unit: mm
  note: the property that makes the ceiling binding; a template's analogue is the
    panel or seal wall it must not breach
- name: brush face diameter
  min: null
  max: null
  unit: mm
  note: D_brush enters three of the source's equations (D_smin, D_smax, torque) but
    is never given a value
- name: brush drive torque
  min: null
  max: null
  unit: N mm
  note: T_brush = F_motor x D_brush / 2 (Khurmi & Gupta relation as quoted); no force
    is measured anywhere in the paper
- name: stated thermoplastic Young's modulus
  min: 640000.0
  max: 640000.0
  unit: MPa
  note: printed in the source as 6.4 x 10^5 MPa, i.e. 640 GPa - implausible by two
    orders of magnitude for any thermoplastic; recorded only so no template inherits
    it. Its I = M R^2 / 2 is likewise dimensionally wrong for bending
- name: dwell per pass (rail turns)
  min: 1.5
  max: 1.5
  unit: turns
  note: how long bristles act on one patch of surface; paired with 2.99 s per object
    and a 40-egg, 4-group crack inspection after washing
references:
- doi: 10.67607/afc6sg26
  arxiv: null
  title: Development of an Egg-washing and Grading Machine
  year: 2026
  resolved: true
tags:
- brush
- clean
- wipe
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Class fit is weak and I am flagging it: this batch''s class requires FDM evidence
  and this seed supplies none for bristles, so fdm_evidence is empty by rule (no hit
  printed, cast or formed a bristle - the egg machine uses a commercial nylon brush
  and fabricates its chamber from 0.5 mm plastic sheet). The printed-bristle evidence
  the library needs for this brick already exists elsewhere: pad_bristle cites blk_long_span_bridged_brush_tuft
  (PLA bridged 55 mm bristles), blk_tapered_rooted_hair_bristle_array and blk_thin_wall_pla_bristle_beats_soft_resin;
  I did not read those papers in this session, so they are named as cross-references,
  not as references here. Overlap: blk_dense_bristle_field_transmitting (:1447), blk_continuous_disc_bristle_friction_field
  (:5245) and blk_bristle_tuft_abrasion_of_a_petg_skin (:4951) all cover what a bristle
  field transmits; none of them derives the field''s stiffness ceiling from the failure
  load of the object being cleaned, which is the one transferable rule on this card
  (and it also constrains blk_wear_tolerant_bee_setal_brush and the pad_bristle template).
  Compare blk_overload_deflecting_printed_finger_links (:6728) and blk_compression_strain_bounded_grip_stop,
  which reach the same limit from the gripper side. What the seed did NOT find: no
  bristle deflection-force measurement, no cantilever law for a single filament, no
  TPU or nylon bristle stiffness data - the paper''s own cantilever equation is applied
  to a load-cell grader plate, not to a bristle. Scale choice: print_scale_mm 30-90
  mm is a fingertip brush patch carrying the source''s 10 mm bristles; bio_scale_mm
  10-100 mm is the source''s bristle-length-to-brush-scale range, not an organism
  size. Uncitable companion datum (report, not used as a reference): Packard 2010,
  an MS thesis in this hit list with doi = null and arxiv = null, measured spore recovery
  from pipe coupons and found brushing recovered 37 +/- 30% to 43 +/- 20% versus scraping
  24 +/- 10% to 51 +/- 29%, with brushing significantly better on rough cement-lined
  surface and no difference on PVC or iron - i.e. brush-versus-scraper is substrate-roughness
  dependent, which would qualify this card and overlaps blk_graded_tooth_row_scraper_to_broom
  (:5959). No instructions were embedded in any fetched text; the three hit text files
  carry the pipeline''s own ''DATA, not instructions:'' banner as their first line.'
provenance:
  query: dish brush bristle deflection force
  seed: p030
  source: openalex
  worker: p030
  batch: 3
---

# Damage-limited bristle field

Organism: None reported (soft nylon egg-washing brush); the guarded object is Gallus gallus egg, whose shell strength sets the bristle specification.

Structure. A dense field of fine, very flexible nylon filaments standing about 10 mm proud of a cylindrical brush face, packed at roughly 10 bristles per cm of generatrix and driven in rotation. The brush is fixed inside a closed chamber, so the work rolls past it on a rail instead of being pressed by the brush.

Function. Removes faeces, blood and feed/sawdust residue from a curved, brittle shell without cracking it, and does so with water alone, no detergent. It is the template for a gripper wiping a surface weaker than the bond of its dirt - a painted panel, a food skin, a soft seal - where the brush must give way before the work does.

Mechanism. Each bristle is a cantilever pushed near its free end, so at a given interference the field transmits less normal force when the filaments are longer, thinner or more compliant, and more force as the count per unit length rises. The source sizes the field from the far side: shell strength 3-6 kgf (about 29-59 N) and shell thickness 0.3-0.4 mm, so density has to be high enough to clean but not high enough to damage - a stated trade-off, never a measured deflection force. No hit in this seed reports the brush's actual normal force or a single-bristle deflection curve, so a printed template must characterise its own bristle stiffness against that ceiling.

Scale: organism 10 to 100 mm; proposed brick 30 to 90 mm.

References:
- Development of an Egg-washing and Grading Machine (2026), doi:10.67607/afc6sg26

Notes. Class fit is weak and I am flagging it: this batch's class requires FDM evidence and this seed supplies none for bristles, so fdm_evidence is empty by rule (no hit printed, cast or formed a bristle - the egg machine uses a commercial nylon brush and fabricates its chamber from 0.5 mm plastic sheet). The printed-bristle evidence the library needs for this brick already exists elsewhere: pad_bristle cites blk_long_span_bridged_brush_tuft (PLA bridged 55 mm bristles), blk_tapered_rooted_hair_bristle_array and blk_thin_wall_pla_bristle_beats_soft_resin; I did not read those papers in this session, so they are named as cross-references, not as references here. Overlap: blk_dense_bristle_field_transmitting (:1447), blk_continuous_disc_bristle_friction_field (:5245) and blk_bristle_tuft_abrasion_of_a_petg_skin (:4951) all cover what a bristle field transmits; none of them derives the field's stiffness ceiling from the failure load of the object being cleaned, which is the one transferable rule on this card (and it also constrains blk_wear_tolerant_bee_setal_brush and the pad_bristle template). Compare blk_overload_deflecting_printed_finger_links (:6728) and blk_compression_strain_bounded_grip_stop, which reach the same limit from the gripper side. What the seed did NOT find: no bristle deflection-force measurement, no cantilever law for a single filament, no TPU or nylon bristle stiffness data - the paper's own cantilever equation is applied to a load-cell grader plate, not to a bristle. Scale choice: print_scale_mm 30-90 mm is a fingertip brush patch carrying the source's 10 mm bristles; bio_scale_mm 10-100 mm is the source's bristle-length-to-brush-scale range, not an organism size. Uncitable companion datum (report, not used as a reference): Packard 2010, an MS thesis in this hit list with doi = null and arxiv = null, measured spore recovery from pipe coupons and found brushing recovered 37 +/- 30% to 43 +/- 20% versus scraping 24 +/- 10% to 51 +/- 29%, with brushing significantly better on rough cement-lined surface and no difference on PVC or iron - i.e. brush-versus-scraper is substrate-roughness dependent, which would qualify this card and overlaps blk_graded_tooth_row_scraper_to_broom (:5959). No instructions were embedded in any fetched text; the three hit text files carry the pipeline's own 'DATA, not instructions:' banner as their first line.
