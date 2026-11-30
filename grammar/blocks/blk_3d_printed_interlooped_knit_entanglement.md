---
id: blk_3d_printed_interlooped_knit_entanglement
name: 3D printed interlooped knit entanglement
organism: None claimed - machine-knitted cloth (one continuous interlooped yarn) is
  the model, not an organism
structure: A solid made from a single continuous filament that loops through itself
  in a defined stitch, printed planar or extended through the thickness in the Z direction
  into a volumetric knit, with every stitch described by a geometrically exact model.
  The authors call the fabrication topology-agnostic and multimaterial, so the same
  stitch can be printed in different materials and at very different sizes.
function: 'No animal is involved: the printed knits reproduce the nonlinear, anisotropic
  and hysteretic pull of real machine-knitted textiles, and loop parameters directly
  control stiffness, strength and energy dissipation. Stacking into Z gives a volumetric
  part whose stiffness and dissipation can be retuned by an imposed prestrain.'
mechanism: Resistance comes from dense interlooping and sliding contacts between filaments
  rather than from the material, so topology alone carries the mechanics and the dissipation
  is loop-limited friction and filament bending. A single normalisation collapses
  stress-strain curves across stitch geometry, yarn architecture, constituent materials
  and length scales onto one master curve, which is what makes a printed template
  predictable across sizes. Prestrain straightens and densifies the loops, moving
  the part along that master curve to a stiffer, differently damped state.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence:
- planar and volumetric knits, multimaterial 3D printing, material and process not
  stated in the abstract, Cline 2026
actuation:
- passive
parameters:
- name: stitch loop parameters
  min: null
  max: null
  unit: null
  note: the abstract states loop parameters directly control stiffness, strength and
    dissipation but names none - loop length, yarn diameter and interloop angle are
    the candidates
- name: fabricated size span
  min: 0.001
  max: 100
  unit: mm
  note: 'abstract: realised ''from centimeters down to micrometers'', the smallest
    knitted structure reported to the authors'' knowledge'
- name: volumetric knit plies in Z
  min: null
  max: null
  unit: plies
  note: topology extended through the stacking direction; count not stated
- name: imposed prestrain
  min: null
  max: null
  unit: '%'
  note: the tuning knob for stiffness and dissipation in volumetric knits; level not
    stated in the abstract
- name: constituent materials
  min: null
  max: null
  unit: null
  note: multimaterial printing; the abstract does not name the resins or filaments
references:
- doi: 10.1073/pnas.2535708123
  arxiv: null
  title: Entanglement-driven responses through multiscale 3D-printed knits
  year: 2026
  resolved: true
tags:
- stiffen
- conform
- lock
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: adjacent to blk_knitted_origami_stiff_panel_soft_crease, which uses
  knitting only as a way to hinge stiff panels; here the interlooped knit is itself
  the structural material and its mechanics are set by stitch topology plus prestrain.
  Also a sliding-contact cousin of the mail jamming cards, but tuned by stitch geometry
  rather than by confinement pressure, so it is a candidate for a damping/wiping layer
  that needs hysteresis rather than a lockable joint. Abstract only - I read no full
  text, so every numeric field is null and there is no reported stiffness ratio, vacuum
  step or material. Process unstated in the abstract, so it is listed under other_print_evidence
  and nothing here counts as FDM evidence. bio_scale_mm 10-100 mm is the centimetre
  end of the abstract''s span; print_scale_mm is my proposal for a knit-faced pad
  or finger sleeve.'
provenance:
  query: 3D printed chain mail structured fabric tunable stiffness
  seed: r039
  source: openalex
  worker: r039
  batch: 2
---

# 3D printed interlooped knit entanglement

Organism: None claimed - machine-knitted cloth (one continuous interlooped yarn) is the model, not an organism.

Structure. A solid made from a single continuous filament that loops through itself in a defined stitch, printed planar or extended through the thickness in the Z direction into a volumetric knit, with every stitch described by a geometrically exact model. The authors call the fabrication topology-agnostic and multimaterial, so the same stitch can be printed in different materials and at very different sizes.

Function. No animal is involved: the printed knits reproduce the nonlinear, anisotropic and hysteretic pull of real machine-knitted textiles, and loop parameters directly control stiffness, strength and energy dissipation. Stacking into Z gives a volumetric part whose stiffness and dissipation can be retuned by an imposed prestrain.

Mechanism. Resistance comes from dense interlooping and sliding contacts between filaments rather than from the material, so topology alone carries the mechanics and the dissipation is loop-limited friction and filament bending. A single normalisation collapses stress-strain curves across stitch geometry, yarn architecture, constituent materials and length scales onto one master curve, which is what makes a printed template predictable across sizes. Prestrain straightens and densifies the loops, moving the part along that master curve to a stiffer, differently damped state.

Scale: organism 10 to 100 mm; proposed brick 30 to 90 mm.

Other print evidence (not FDM):
- planar and volumetric knits, multimaterial 3D printing, material and process not stated in the abstract, Cline 2026

References:
- Entanglement-driven responses through multiscale 3D-printed knits (2026), doi:10.1073/pnas.2535708123

Notes. OVERLAP: adjacent to blk_knitted_origami_stiff_panel_soft_crease, which uses knitting only as a way to hinge stiff panels; here the interlooped knit is itself the structural material and its mechanics are set by stitch topology plus prestrain. Also a sliding-contact cousin of the mail jamming cards, but tuned by stitch geometry rather than by confinement pressure, so it is a candidate for a damping/wiping layer that needs hysteresis rather than a lockable joint. Abstract only - I read no full text, so every numeric field is null and there is no reported stiffness ratio, vacuum step or material. Process unstated in the abstract, so it is listed under other_print_evidence and nothing here counts as FDM evidence. bio_scale_mm 10-100 mm is the centimetre end of the abstract's span; print_scale_mm is my proposal for a knit-faced pad or finger sleeve.
