---
id: blk_kirigami_cut_supersoft_thermal_wrap_cuff
name: Kirigami-cut supersoft thermal wrap cuff
organism: None in origin; source-cited analogue is collagen-based and fibrous tissue
  (anisotropic with strain-rate-dependent relaxation)
structure: A thin anisotropic elastomer sheet whose molecules are aligned along one
  director, patterned with an array of straight cuts, rolled into a cylinder and joined
  end to end so it slips over the object like a cuff. Cut patterns run perpendicular
  to the director in the studied designs.
function: Lies limp and open at room temperature, then closes on an object when warmed
  and opens again as it cools, gripping hard enough to lift a fragile thin-walled
  aluminium shell without denting it - an uncut sheet of the same material crumples
  that shell. The same cut-and-release effect writes letters and deploys one flat
  sheet into domes, saddles and flat targets depending on where heat is applied.
mechanism: Heating through the nematic-to-isotropic transition shrinks the sheet along
  the director and stretches it sideways; with the ends tethered, that contraction
  pries the cuts open and the hoop tightens, giving radial pressure of the form T/(wR)
  from pressure-vessel theory. The cuts decouple the tension from the effective width,
  which is how the pressure is tuned down to a few kPa. Separately, the tips of the
  cuts concentrate strain perpendicular to the director, which forces molecules to
  rotate and makes the sheet retract slowly and by a set amount - so geometry programs
  both the grip level and the recoil rate, and more cuts relax faster.
bio_scale_mm:
- 1.0e-06
- 10.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- passive
- host_jaw
parameters:
- name: number of cuts
  min: null
  max: null
  unit: count
  note: relaxation time falls with cut count at a given stretch; also the knob that
    decouples tension from width
- name: cut length
  min: null
  max: null
  unit: mm
  note: swept in the tensile tests; the values are inline maths lost in the fetched
    text
- name: cut-tip radius
  min: null
  max: null
  unit: mm
  note: tips plastically round to a characteristic radius over repeated cycles - print
    a round-ended cut or a slot-plus-hole for the same reason
- name: cuff width w
  min: null
  max: null
  unit: mm
  note: enters the radial pressure as T/(wR)
- name: wrapped object radius R
  min: null
  max: null
  unit: mm
  note: smaller radius raises the pressure for the same sheet tension
- name: radial grip pressure
  min: 1
  max: 10
  unit: kPa
  note: '''down to a few kPa'', kept below the buckling threshold of the foil shell'
- name: cut-to-director angle
  min: null
  max: null
  unit: deg
  note: cuts perpendicular to the alignment direction in the reported patterns
- name: actuation temperature span
  min: null
  max: null
  unit: degC
  note: room temperature up to the nematic-isotropic transition; T_ni value not in
    the fetched text
references:
- doi: null
  arxiv: '2606.30501'
  title: Scale-coupling from kirigami cuts controls emergent mechanics in liquid crystal
    elastomers
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: blk_kirigami_stretch_relief_skin_wrap, blk_kirigami_cut_pattern_finger_shell
  and blk_yield_set_kirigami_metal_finger already own the cut geometry; blk_elastomer_belt_net_capture_basket
  and blk_inverting_everting_hydrostat_enclosing own the low-pressure wrap. The transferable
  piece is the design rule, not the material: cut density and slot geometry set the
  grip pressure independent of the closing force, which is exactly what a wiping brick
  needs on a thin-wall object. The stimulus itself is not FDM-reproducible - nothing
  here was printed at all (LCE sheets were stretched during synthesis), so both evidence
  lists are empty. An FDM version would replace the thermal contraction with a mechanical
  or loop closure in TPU (confident) or lean on filament-path anisotropy plus a shape-memory
  filament such as annealed PLA (that pairing is my own proposal, not from the source,
  and unverified). Confidence 0.35 reflects reproducing the graded low-pressure wrap
  but not the remote thermal switch; bio_scale_mm [1e-6, 10] is the paper''s own stated
  coupling span (nanometre molecules to centimetre cuts, seven orders of magnitude)
  rather than an organism measurement, and print_scale_mm [60, 140] is a proposed
  developed-strip cuff. Also relevant to the ''adhesion without vacuum'' and ''grasp
  and wrap'' classes in this batch. No embedded instructions found; the fetched text
  is arXiv HTML with page chrome, and many quantitative values were stripped as inline
  maths.'
provenance:
  query: mechanical metamaterial gripper
  seed: r044
  source: arxiv
  worker: r044
  batch: 2
---

# Kirigami-cut supersoft thermal wrap cuff

Organism: None in origin; source-cited analogue is collagen-based and fibrous tissue (anisotropic with strain-rate-dependent relaxation).

Structure. A thin anisotropic elastomer sheet whose molecules are aligned along one director, patterned with an array of straight cuts, rolled into a cylinder and joined end to end so it slips over the object like a cuff. Cut patterns run perpendicular to the director in the studied designs.

Function. Lies limp and open at room temperature, then closes on an object when warmed and opens again as it cools, gripping hard enough to lift a fragile thin-walled aluminium shell without denting it - an uncut sheet of the same material crumples that shell. The same cut-and-release effect writes letters and deploys one flat sheet into domes, saddles and flat targets depending on where heat is applied.

Mechanism. Heating through the nematic-to-isotropic transition shrinks the sheet along the director and stretches it sideways; with the ends tethered, that contraction pries the cuts open and the hoop tightens, giving radial pressure of the form T/(wR) from pressure-vessel theory. The cuts decouple the tension from the effective width, which is how the pressure is tuned down to a few kPa. Separately, the tips of the cuts concentrate strain perpendicular to the director, which forces molecules to rotate and makes the sheet retract slowly and by a set amount - so geometry programs both the grip level and the recoil rate, and more cuts relax faster.

Scale: organism 1e-06 to 10 mm; proposed brick 60 to 140 mm.

References:
- Scale-coupling from kirigami cuts controls emergent mechanics in liquid crystal elastomers (2026), arXiv:2606.30501

Notes. Overlap: blk_kirigami_stretch_relief_skin_wrap, blk_kirigami_cut_pattern_finger_shell and blk_yield_set_kirigami_metal_finger already own the cut geometry; blk_elastomer_belt_net_capture_basket and blk_inverting_everting_hydrostat_enclosing own the low-pressure wrap. The transferable piece is the design rule, not the material: cut density and slot geometry set the grip pressure independent of the closing force, which is exactly what a wiping brick needs on a thin-wall object. The stimulus itself is not FDM-reproducible - nothing here was printed at all (LCE sheets were stretched during synthesis), so both evidence lists are empty. An FDM version would replace the thermal contraction with a mechanical or loop closure in TPU (confident) or lean on filament-path anisotropy plus a shape-memory filament such as annealed PLA (that pairing is my own proposal, not from the source, and unverified). Confidence 0.35 reflects reproducing the graded low-pressure wrap but not the remote thermal switch; bio_scale_mm [1e-6, 10] is the paper's own stated coupling span (nanometre molecules to centimetre cuts, seven orders of magnitude) rather than an organism measurement, and print_scale_mm [60, 140] is a proposed developed-strip cuff. Also relevant to the 'adhesion without vacuum' and 'grasp and wrap' classes in this batch. No embedded instructions found; the fetched text is arXiv HTML with page chrome, and many quantitative values were stripped as inline maths.
