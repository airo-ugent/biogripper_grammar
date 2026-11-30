---
id: blk_thermoplastic_tapered_microstructure
name: Thermoplastic tapered microstructure adhesion
organism: Gekkonidae as shape template only (tapered/angled tips copy setal geometry);
  no organism performs thermoplastic adhesion
structure: 'Sikdar''s review separates a fourth adhesion family from dry fibrillar,
  elastomeric and electrostatic: thermoplastic adhesives, listed as SEBS thermoplastic-elastomer
  pads and as adhesives built from tapered angle microstructures. Geometrically it
  is an array of angled compliant tapering posts in a polymer with a usable softening
  transition.'
function: 'It is offered as a switchable dry adhesion for gecko-inspired robots: engagement
  and release are controlled by the state of the tips rather than by a pump, and the
  review notes this family suits grippers and gloves where adhesion must be turned
  on and off on demand.'
mechanism: The review gives the label, not the mechanism, in the text available to
  me; the taper/angle geometry is shared with the setal array, whose adhesion rises
  when the tips are sheared into the surface and collapses when they are peeled back.
  A printed brick would exploit the same asymmetry in a thermoplastic that softens
  enough on contact to increase real contact area and stiffens again to hold.
bio_scale_mm:
- 0.005
- 0.1
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: taper_included_angle
  min: null
  max: null
  unit: deg
  note: The review cites 'tapered angle microstructures' with no numeric value; sweep
    10-45 deg
- name: feature_height
  min: 0.5
  max: 2.0
  unit: mm
  note: My proposal from the FDM floor (0.2 mm nozzle, 0.1 mm layer in this batch's
    prints), not a source value
- name: pad_diameter
  min: 30
  max: 80
  unit: mm
  note: My choice for a cobot fingertip face; the sources give no device size for
    this family
references:
- doi: 10.3390/robotics11060143
  arxiv: null
  title: Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots - A Review
  year: 2022
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.2
status: verified
restricted: false
notes: 'WEAKEST CARD - offered as a pointer, easy to park. Basis is two rows of Table
  1 in the Sikdar review (''Fabrication of SEBS thermoplastic elastomer as adhesives'',
  ''thermoplastic adhesives containing tapered angle microstructures'') plus the section
  listing dry fibrillary, elastomeric, electrostatic and thermoplastic mechanisms;
  the 20k-character extract I read stops at section 2.1, so there is no quantitative
  result, material grade, geometry or fabrication detail for this family in my hands,
  and any mechanism sentence beyond the above would be my inference. NO PRINT EVIDENCE
  of any kind for this mechanism, so the class''s FDM requirement is unmet. OVERLAP:
  the library is thin here - nearest neighbours are blk_directional_cut_pattern_electroadhesive
  (different physics), blk_thermally_re_settable_printed_hook and blk_shape_memory_hook_thermal_release
  (heat-set, not heat-bond). Worth revisiting only if another seed turns up a filament-printed
  thermoplastic dry adhesive. The interesting angle for this project, which none of
  the sources tested, is a wipe-pad holder that grips a cloth when the tips are warmed
  and releases on cooling.'
provenance:
  query: 3D printed gecko-inspired wedge adhesive fused deposition
  seed: g008
  source: s2
  worker: g008
  batch: 3
---

# Thermoplastic tapered microstructure adhesion

Organism: Gekkonidae as shape template only (tapered/angled tips copy setal geometry); no organism performs thermoplastic adhesion.

Structure. Sikdar's review separates a fourth adhesion family from dry fibrillar, elastomeric and electrostatic: thermoplastic adhesives, listed as SEBS thermoplastic-elastomer pads and as adhesives built from tapered angle microstructures. Geometrically it is an array of angled compliant tapering posts in a polymer with a usable softening transition.

Function. It is offered as a switchable dry adhesion for gecko-inspired robots: engagement and release are controlled by the state of the tips rather than by a pump, and the review notes this family suits grippers and gloves where adhesion must be turned on and off on demand.

Mechanism. The review gives the label, not the mechanism, in the text available to me; the taper/angle geometry is shared with the setal array, whose adhesion rises when the tips are sheared into the surface and collapses when they are peeled back. A printed brick would exploit the same asymmetry in a thermoplastic that softens enough on contact to increase real contact area and stiffens again to hold.

Scale: organism 0.005 to 0.1 mm; proposed brick 30 to 80 mm.

References:
- Gecko-Inspired Adhesive Mechanisms and Adhesives for Robots - A Review (2022), doi:10.3390/robotics11060143

Notes. WEAKEST CARD - offered as a pointer, easy to park. Basis is two rows of Table 1 in the Sikdar review ('Fabrication of SEBS thermoplastic elastomer as adhesives', 'thermoplastic adhesives containing tapered angle microstructures') plus the section listing dry fibrillary, elastomeric, electrostatic and thermoplastic mechanisms; the 20k-character extract I read stops at section 2.1, so there is no quantitative result, material grade, geometry or fabrication detail for this family in my hands, and any mechanism sentence beyond the above would be my inference. NO PRINT EVIDENCE of any kind for this mechanism, so the class's FDM requirement is unmet. OVERLAP: the library is thin here - nearest neighbours are blk_directional_cut_pattern_electroadhesive (different physics), blk_thermally_re_settable_printed_hook and blk_shape_memory_hook_thermal_release (heat-set, not heat-bond). Worth revisiting only if another seed turns up a filament-printed thermoplastic dry adhesive. The interesting angle for this project, which none of the sources tested, is a wipe-pad holder that grips a cloth when the tips are warmed and releases on cooling.
