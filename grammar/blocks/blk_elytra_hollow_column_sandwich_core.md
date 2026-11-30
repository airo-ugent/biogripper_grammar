---
id: blk_elytra_hollow_column_sandwich_core
name: Elytra hollow-column sandwich core
organism: Cybister tripunctatus Olivier (predaceous diving beetle, Dytiscidae); elytral
  cross-section
structure: 'The elytron is a natural sandwich panel: two densely sclerotized cuticular
  faces separated by a core of hollow chitin-fibre bridge piers standing around longitudinal
  and transverse cavities. Guo''s SEM cross-sections show the same pier-and-cavity
  pattern in both the lateral and the longitudinal plane, over a total span of about
  0.25 mm.'
function: It keeps the wing case very light while still resisting compression and
  bending, so the beetle flies and still shields the folded hind wings against impact
  and crushing.
mechanism: Load transfers between the two faces through the columns acting as bridge
  piers, while the enclosed cavities remove material where stress is low. Replacing
  through-slots with discrete spherical holes raised both specific stiffness and specific
  strength in the ABS prints, and the cell walls collapse progressively under load,
  which absorbs energy.
bio_scale_mm:
- 0.08
- 0.25
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- Sandwich panels with spherical cavities and hollow columns perpendicular to the
  faces, ABS filament on an FDM 360mc printer, Guo 2012 (120 x 30 x 20 mm specimens,
  quasi-static compression and three-point bending)
other_print_evidence:
- Hollow-column sandwich unit in epoxy-resin-based carbon fibre with braided parallel
  + spatial-helical fibre layers, hand-built with glued column-to-plate joints (no
  printing stated), Guo 2015
- Second-order bionic honeycomb thin-walled elytra model, LS-DYNA finite-element crushing
  only, no physical build, Du & Hao 2018
actuation:
- passive
parameters:
- name: panel footprint
  min: 30
  max: 120
  unit: mm
  note: 'both printed/FEM specimens: 30 x 30 x 20 mm (Guo 2015) and 120 x 30 x 20
    mm (Guo 2012)'
- name: sandwich core height
  min: 20
  max: 20
  unit: mm
  note: source specimen height; bio span is only about 0.25 mm
- name: face-sheet thickness
  min: 0.012
  max: 1.5
  unit: mm
  note: bio epicuticle 12 um (single chitin layer 2 um); printed upper/bottom plate
    1.5 mm (Guo 2015)
- name: cavity / column bore diameter
  min: 0.08
  max: 3.5
  unit: mm
  note: bio cavity 80-95 um and bridge-pier inner diameter 30-40 um; printed hollow-column
    inner diameter 3.5 mm (Guo 2015)
- name: column wall thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: printed value, Guo 2015
- name: void area ratio (duty ratio)
  min: 22
  max: 35
  unit: '%'
  note: bio cavity area / elytra area about 22%; printed ABS average density 0.66-0.69
    g/cm3 against solid ABS 1.04 g/cm3 implies about 34-37% void
- name: specific compression strength
  min: 19.97
  max: 31.82
  unit: kN m/kg
  note: FDM ABS structures I-III; upper value is the optimized structure II (Guo 2012)
- name: specific bending strength
  min: 23.7
  max: 40.07
  unit: kN m/kg
  note: three-point bending, structures I and II, 80 mm span (Guo 2012)
references:
- doi: 10.1007/s11434-011-4956-3
  arxiv: null
  title: Structural design inspired by beetle elytra and its mechanical properties
  year: 2012
  resolved: true
- doi: 10.2991/icmsa-15.2015.80
  arxiv: null
  title: Design of the Lightweight Structure Inspired by Beetle Elytra and Its Mechanical
    and Thermal Properties
  year: 2015
  resolved: true
- doi: 10.3390/nano8090667
  arxiv: null
  title: Investigation on Microstructure of Beetle Elytra and Energy Absorption Properties
    of Bio-Inspired Honeycomb Thin-Walled Structure under Axial Dynamic Crushing
  year: 2018
  resolved: true
- doi: 10.1098/rsbl.2022.0559
  arxiv: null
  title: 'Beetle elytra: evolution, modifications and biological functions'
  year: 2023
  resolved: true
tags:
- stiffen
confidence: 0.8
status: rejected
restricted: false
notes: 'Deliberate duplicate of an existing brick: blk_elytra_hollow_column_sandwich_core
  (bricks.json:1748, same organism). It is re-issued because that entry carries no
  build evidence in bricks.json (which stores only id/name/organism/status) and this
  card adds the one confirmed FDM print in the seed - ABS on an FDM 360mc printer
  (Guo 2012) - plus specimen sizes, void fraction and specific strength/stiffness.
  bio_scale_mm is the core/cavity scale (0.08 mm cavity to 0.25 mm cross-section span),
  not elytron length: no source in this seed reports Cybister elytron length. Guo
  2015 is a carbon-fibre/epoxy build with glued joints, so it is listed under other_print_evidence,
  not fdm_evidence; its compression limit was 11.6 kN measured against 12.7 kN FEM,
  the gap attributed to the glue lines - a warning that a printed monolithic version
  should beat the glued analogue. A fingertip brick proposal: 40-80 mm shell panel,
  2-6 mm core, 1.5 mm faces, 3-6 mm cells in PETG or PLA.'
provenance:
  query: beetle elytra locking mechanism
  seed: b004
  source: openalex
  worker: b004
  batch: 3
---

# Elytra hollow-column sandwich core

Organism: Cybister tripunctatus Olivier (predaceous diving beetle, Dytiscidae); elytral cross-section.

Structure. The elytron is a natural sandwich panel: two densely sclerotized cuticular faces separated by a core of hollow chitin-fibre bridge piers standing around longitudinal and transverse cavities. Guo's SEM cross-sections show the same pier-and-cavity pattern in both the lateral and the longitudinal plane, over a total span of about 0.25 mm.

Function. It keeps the wing case very light while still resisting compression and bending, so the beetle flies and still shields the folded hind wings against impact and crushing.

Mechanism. Load transfers between the two faces through the columns acting as bridge piers, while the enclosed cavities remove material where stress is low. Replacing through-slots with discrete spherical holes raised both specific stiffness and specific strength in the ABS prints, and the cell walls collapse progressively under load, which absorbs energy.

Scale: organism 0.08 to 0.25 mm; proposed brick 30 to 120 mm.

FDM evidence:
- Sandwich panels with spherical cavities and hollow columns perpendicular to the faces, ABS filament on an FDM 360mc printer, Guo 2012 (120 x 30 x 20 mm specimens, quasi-static compression and three-point bending)

Other print evidence (not FDM):
- Hollow-column sandwich unit in epoxy-resin-based carbon fibre with braided parallel + spatial-helical fibre layers, hand-built with glued column-to-plate joints (no printing stated), Guo 2015
- Second-order bionic honeycomb thin-walled elytra model, LS-DYNA finite-element crushing only, no physical build, Du & Hao 2018

References:
- Structural design inspired by beetle elytra and its mechanical properties (2012), doi:10.1007/s11434-011-4956-3
- Design of the Lightweight Structure Inspired by Beetle Elytra and Its Mechanical and Thermal Properties (2015), doi:10.2991/icmsa-15.2015.80
- Investigation on Microstructure of Beetle Elytra and Energy Absorption Properties of Bio-Inspired Honeycomb Thin-Walled Structure under Axial Dynamic Crushing (2018), doi:10.3390/nano8090667
- Beetle elytra: evolution, modifications and biological functions (2023), doi:10.1098/rsbl.2022.0559

Notes. Deliberate duplicate of an existing brick: blk_elytra_hollow_column_sandwich_core (bricks.json:1748, same organism). It is re-issued because that entry carries no build evidence in bricks.json (which stores only id/name/organism/status) and this card adds the one confirmed FDM print in the seed - ABS on an FDM 360mc printer (Guo 2012) - plus specimen sizes, void fraction and specific strength/stiffness. bio_scale_mm is the core/cavity scale (0.08 mm cavity to 0.25 mm cross-section span), not elytron length: no source in this seed reports Cybister elytron length. Guo 2015 is a carbon-fibre/epoxy build with glued joints, so it is listed under other_print_evidence, not fdm_evidence; its compression limit was 11.6 kN measured against 12.7 kN FEM, the gap attributed to the glue lines - a warning that a printed monolithic version should beat the glued analogue. A fingertip brick proposal: 40-80 mm shell panel, 2-6 mm core, 1.5 mm faces, 3-6 mm cells in PETG or PLA.
