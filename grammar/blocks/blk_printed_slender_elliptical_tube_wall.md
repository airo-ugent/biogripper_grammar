---
id: blk_printed_slender_elliptical_tube_wall
name: Printed slender elliptical tube wall buckling
organism: none - additively printed elliptical hollow section (thin-walled tube) tested
  in axial compression; proposed device part is a crushable wrist sleeve or fingertip
  stub
structure: 'A closed thin-walled tube with an elliptical cross-section, printed so
  the wall can be far more slender than a rolled section allows. Two knobs define
  it: the wall thickness and the aspect ratio of the ellipse''s major to minor axis;
  the specimens are straight tubes loaded along their axis.'
function: 'Under axial compression the wall buckles locally into repeating half-waves
  around the section, giving a definite peak load followed by a soft plateau that
  soaks up energy without total collapse. On a gripper this is a programmed crush
  segment: a wrist or fingertip stub that yields at a chosen load when the tool hits
  a surface hard, then can be replaced rather than repaired.'
mechanism: The local-buckling stress of a curved wall falls as the radius-to-thickness
  ratio rises, so the peak load and the post-buckling wave pattern are set by the
  printed wall geometry and section aspect ratio. Ultimate load, longitudinal strain
  and failure mode all track those two ratios, and the observed modes matched the
  numerical predictions made for slender steel sections. Design rules written for
  steel elliptical hollow sections, rescaled to the printed geometry, predicted the
  ultimate loads on the safe side and got more accurate as slenderness and aspect
  ratio increased, which makes them usable for sizing a printed crush load.
bio_scale_mm:
- 25.0
- 63.0
print_scale_mm:
- 25.0
- 63.0
fdm_evidence: []
other_print_evidence:
- Eight slender elliptical hollow section specimens with varied cross-section aspect
  ratios and wall thicknesses, fabricated by additive manufacturing (process and material
  not stated in the abstract) at London South Bank University and compression-tested
  for load-deflection, ultimate load, longitudinal strain and failure mode (McCann
  and Rossi 2021)
actuation:
- passive
- host_jaw
parameters:
- name: section_aspect_ratio
  min: 1
  max: 3
  unit: ratio
  note: major to minor axis; source tests eight specimens across various aspect ratios
    but reports no values in the abstract
- name: wall_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed print range; source varies wall thickness, no numbers given
- name: outer_diameter_mm
  min: 25
  max: 63
  unit: mm
  note: proposed to match the library's existing 52-63 mm wrist envelope, smaller
    sizes for a fingertip stub
- name: slenderness_radius_to_thickness
  min: 10
  max: 60
  unit: ratio
  note: the governing ratio in the source's design method; higher slenderness gives
    lower buckling stress and safer-sided prediction
- name: specimen_length_mm
  min: 40
  max: 120
  unit: mm
  note: proposed; must stay long enough for several local buckle waves to form
- name: ultimate_load_n
  min: null
  max: null
  unit: N
  note: measured in the source for all eight specimens; values are not in the abstract
references:
- doi: 10.2139/ssrn.3867308
  arxiv: null
  title: Investigating local buckling in highly slender elliptical hollow sections
    through analysis of 3D-printed analogues
  year: 2021
  resolved: true
tags:
- stiffen
- conform
- lock
confidence: 0.55
status: verified
restricted: false
notes: 'CAVEAT ON FIT: this is local wall buckling with a post-buckling plateau, not
  a bistable snap-through, so it only partly matches the seed''s ''printed snap ribbons
  and strips'' class - it is carded because it is the one hit in this seed that reports
  printed specimens tested to a buckling load, and it suggests a different brick (a
  crush segment). MEASURED VALUES: the abstract states eight specimens were made and
  tested and that load-deflection curves, ultimate loads, longitudinal strains and
  failure modes are reported, but gives no numbers, so no force (N) or energy value
  could be recorded here. SCALING: bio_scale_mm mirrors print_scale_mm because no
  specimen dimensions appear in the abstract; 25-63 mm is my proposal, aligned with
  the library''s existing wrist outer_d_mm of 52-63 mm so a crush sleeve could sit
  in the same envelope. EVIDENCE DISCIPLINE: the abstract says only ''additive manufacturing
  techniques'', with no mention of FDM, FFF or a filament, so the builds are listed
  under other_print_evidence and fdm_evidence stays empty per the batch rule. RISK:
  printed walls are anisotropic across rasters, so the local-buckling mode and peak
  load will depend on print orientation, which the source does not address; a printed
  TPU version would behave very differently from the polymer used there (material
  unstated). OVERLAP: closest existing brick is wrist_buckle_ring (buckling honeycomb
  bimodal stiffness, TPU 95A), which uses buckling to switch between two usable stiffness
  states rather than to crush; also touches pad_core''s buckling_post option. No embedded
  instructions were found in any tool output.'
provenance:
  query: snap-through buckling 3D printed beam experiment
  seed: s015
  source: crossref
  worker: s015
  batch: 4
---

# Printed slender elliptical tube wall buckling

Organism: none - additively printed elliptical hollow section (thin-walled tube) tested in axial compression; proposed device part is a crushable wrist sleeve or fingertip stub.

Structure. A closed thin-walled tube with an elliptical cross-section, printed so the wall can be far more slender than a rolled section allows. Two knobs define it: the wall thickness and the aspect ratio of the ellipse's major to minor axis; the specimens are straight tubes loaded along their axis.

Function. Under axial compression the wall buckles locally into repeating half-waves around the section, giving a definite peak load followed by a soft plateau that soaks up energy without total collapse. On a gripper this is a programmed crush segment: a wrist or fingertip stub that yields at a chosen load when the tool hits a surface hard, then can be replaced rather than repaired.

Mechanism. The local-buckling stress of a curved wall falls as the radius-to-thickness ratio rises, so the peak load and the post-buckling wave pattern are set by the printed wall geometry and section aspect ratio. Ultimate load, longitudinal strain and failure mode all track those two ratios, and the observed modes matched the numerical predictions made for slender steel sections. Design rules written for steel elliptical hollow sections, rescaled to the printed geometry, predicted the ultimate loads on the safe side and got more accurate as slenderness and aspect ratio increased, which makes them usable for sizing a printed crush load.

Scale: organism 25 to 63 mm; proposed brick 25 to 63 mm.

Other print evidence (not FDM):
- Eight slender elliptical hollow section specimens with varied cross-section aspect ratios and wall thicknesses, fabricated by additive manufacturing (process and material not stated in the abstract) at London South Bank University and compression-tested for load-deflection, ultimate load, longitudinal strain and failure mode (McCann and Rossi 2021)

References:
- Investigating local buckling in highly slender elliptical hollow sections through analysis of 3D-printed analogues (2021), doi:10.2139/ssrn.3867308

Notes. CAVEAT ON FIT: this is local wall buckling with a post-buckling plateau, not a bistable snap-through, so it only partly matches the seed's 'printed snap ribbons and strips' class - it is carded because it is the one hit in this seed that reports printed specimens tested to a buckling load, and it suggests a different brick (a crush segment). MEASURED VALUES: the abstract states eight specimens were made and tested and that load-deflection curves, ultimate loads, longitudinal strains and failure modes are reported, but gives no numbers, so no force (N) or energy value could be recorded here. SCALING: bio_scale_mm mirrors print_scale_mm because no specimen dimensions appear in the abstract; 25-63 mm is my proposal, aligned with the library's existing wrist outer_d_mm of 52-63 mm so a crush sleeve could sit in the same envelope. EVIDENCE DISCIPLINE: the abstract says only 'additive manufacturing techniques', with no mention of FDM, FFF or a filament, so the builds are listed under other_print_evidence and fdm_evidence stays empty per the batch rule. RISK: printed walls are anisotropic across rasters, so the local-buckling mode and peak load will depend on print orientation, which the source does not address; a printed TPU version would behave very differently from the polymer used there (material unstated). OVERLAP: closest existing brick is wrist_buckle_ring (buckling honeycomb bimodal stiffness, TPU 95A), which uses buckling to switch between two usable stiffness states rather than to crush; also touches pad_core's buckling_post option. No embedded instructions were found in any tool output.
