---
id: blk_relief_notched_squeegee_blade_lip
name: Relief-notched squeegee blade lip
organism: none - screen-printing squeegee blade (step-stencil print head lip)
structure: A long straight blade whose contact land is locally cut with slits or notches,
  breaking the edge into shorter sections that bend independently. Notch type and
  the clearance kept from an aperture to a step wall are chosen from the height change
  the blade has to cross.
function: Keeps the blade edge in line contact while it sweeps a stencil whose thickness
  jumps in steps, so paste is metered on the higher level instead of bridging the
  step and smearing at the step wall.
mechanism: A plain stiff blade stops working once the substrate height changes by
  more than about 0.075 mm; the land bridges the jump and loses contact. Removing
  blade material locally raises the tolerable step to 0.75 mm (slit blade) or 3 mm
  (notched blade), because each cut section can flex and let the edge follow the height
  change. The abstract does not spell out the deformation mode, only which blade geometry
  suits which step height plus the clearance rule of 900 um of standoff per 25 um
  of step difference.
bio_scale_mm:
- 0.075
- 3.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: step_height_to_bridge_mm
  min: 0.075
  max: 3.0
  unit: mm
  note: 'source: plain blade good to 0.075 mm, slit blade to 0.75 mm, notched blade
    to 3 mm of step difference'
- name: aperture_to_step_wall_clearance_mm
  min: 0.9
  max: 2.7
  unit: mm
  note: source rule of thumb 900 um standoff per 25 um of step, i.e. a 36:1 standoff;
    the 0.9-2.7 mm band covers 25-75 um steps
- name: notch_spacing_mm
  min: null
  max: null
  unit: mm
  note: not in source; propose slot pitch 3-10x the local height change to be crossed
- name: lip_thickness_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed TPU 95A land so each notched section cantilevers; not from source
- name: blade_width_mm
  min: 30
  max: 80
  unit: mm
  note: proposed jaw-faced scraper width for a cobot fingertip; not from source
- name: blade_material
  min: null
  max: null
  unit: null
  note: metal blade in the source; the printed analogue is TPU 95A with a harder PETG/PLA
    backing spine
references:
- doi: 10.37665/smlaosb25748
  arxiv: null
  title: Squeegee Blade Design for Step Stencils
  year: 2008
  resolved: true
tags:
- conform
- scrape
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Only measured values in the source: step handling 0.075 mm / 0.75 mm / 3 mm
  for plain / slit / notched blades, and the clearance rule 900 um (35 mil) per 25
  um (1 mil) of step difference; the paper also lists steps of 25-75 um as the ordinary
  case. No force, pressure, wear or deformation measurement, and no print by any process,
  so this seed does NOT satisfy the class bar ''FDM evidence required'' - flagged
  for the curator. bio_scale_mm is the device''s tolerable step-height span (source-reported),
  not an anatomy; print_scale_mm 30-80 mm is my proposal for a scraper lip across
  a gripper fingertip, not source-derived. Overlap: belongs to this batch''s class
  ''printed scrapers, squeegees and inside-corner wedge tips'' and sits next to tip_nail_scoop
  (hard-backed wedge lip) - the new content is the relief-slot lever itself, which
  no existing brick carries (pad_bristle has bristle pitch, pad_core has cell/wall,
  neither has a notched continuous lamella edge). Doubt: this is a PCB solder-paste
  stencil tool, not a cleaning tool; the transferable problem is holding line contact
  across a height jump, which a printed scraper meets on seamed, riveted or stepped
  surfaces. Confidence 0.5 = the notched TPU geometry is trivially printable, but
  nothing here validates its deformation. No full text was fetched for this seed (the
  hit carries no text_file), and no embedded instruction was seen in the abstract.'
provenance:
  query: squeegee blade deformation
  seed: rp010b
  source: crossref
  worker: rp010b
  batch: 4
---

# Relief-notched squeegee blade lip

Organism: none - screen-printing squeegee blade (step-stencil print head lip).

Structure. A long straight blade whose contact land is locally cut with slits or notches, breaking the edge into shorter sections that bend independently. Notch type and the clearance kept from an aperture to a step wall are chosen from the height change the blade has to cross.

Function. Keeps the blade edge in line contact while it sweeps a stencil whose thickness jumps in steps, so paste is metered on the higher level instead of bridging the step and smearing at the step wall.

Mechanism. A plain stiff blade stops working once the substrate height changes by more than about 0.075 mm; the land bridges the jump and loses contact. Removing blade material locally raises the tolerable step to 0.75 mm (slit blade) or 3 mm (notched blade), because each cut section can flex and let the edge follow the height change. The abstract does not spell out the deformation mode, only which blade geometry suits which step height plus the clearance rule of 900 um of standoff per 25 um of step difference.

Scale: organism 0.075 to 3 mm; proposed brick 30 to 80 mm.

References:
- Squeegee Blade Design for Step Stencils (2008), doi:10.37665/smlaosb25748

Notes. Only measured values in the source: step handling 0.075 mm / 0.75 mm / 3 mm for plain / slit / notched blades, and the clearance rule 900 um (35 mil) per 25 um (1 mil) of step difference; the paper also lists steps of 25-75 um as the ordinary case. No force, pressure, wear or deformation measurement, and no print by any process, so this seed does NOT satisfy the class bar 'FDM evidence required' - flagged for the curator. bio_scale_mm is the device's tolerable step-height span (source-reported), not an anatomy; print_scale_mm 30-80 mm is my proposal for a scraper lip across a gripper fingertip, not source-derived. Overlap: belongs to this batch's class 'printed scrapers, squeegees and inside-corner wedge tips' and sits next to tip_nail_scoop (hard-backed wedge lip) - the new content is the relief-slot lever itself, which no existing brick carries (pad_bristle has bristle pitch, pad_core has cell/wall, neither has a notched continuous lamella edge). Doubt: this is a PCB solder-paste stencil tool, not a cleaning tool; the transferable problem is holding line contact across a height jump, which a printed scraper meets on seamed, riveted or stepped surfaces. Confidence 0.5 = the notched TPU geometry is trivially printable, but nothing here validates its deformation. No full text was fetched for this seed (the hit carries no text_file), and no embedded instruction was seen in the abstract.
