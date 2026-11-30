---
id: blk_origami_endoskeleton_backed_conforming
name: Origami endoskeleton-backed conforming pad
organism: no organism (robotic pad; thermally conforming skin)
structure: A flat adhesive sheet (IonPad, 30 mm by 20 mm) bonded to a PVC plate on
  the cap of a fluid pouch motor 30 mm in diameter. Inside the sealed nylon-poly pouch
  sits a cylindrical origami endoskeleton moulded from a sheet shape-memory polymer
  whose fold lines are thin and whose panels are thick, with two 2.5 mm water holes
  and 4 mm tube ports in the base and a hollow end cap so fluid circulates inside
  and outside the skeleton.
function: Grips and releases thin flat plates of widely different thickness on uneven
  surfaces without suction marks or damage, by setting how hard the pad presses and
  how long it dwells.
mechanism: Above its 28 C glass transition the skeleton is rubbery, so the pad is
  soft and spreads over relief and thin workpieces with little force; below it the
  same skeleton is glassy and transmits a high contact force, which is what an intermolecular-force
  adhesive needs to reach 3-5 nm intimate contact. Contact force is tunable over a
  27-fold band and adhesion over 12-fold, and pumping fluid out collapses the origami
  skeleton so the pad peels the part off. The compliance is therefore a switchable
  backing stiffness, not a soft skin.
bio_scale_mm:
- 20.0
- 30.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- passive
parameters:
- name: pad_sheet_size
  min: 20
  max: 30
  unit: mm
  note: IonPad 30 mm vertical, 20 mm horizontal
- name: pouch_diameter
  min: 30
  max: 30
  unit: mm
  note: cylindrical nylon-poly pouch
- name: fluid_supply_hole_diameter
  min: 2.5
  max: 2.5
  unit: mm
  note: two per gripper base
- name: tube_port_diameter
  min: 4.0
  max: 4.0
  unit: mm
  note: two ports; urethane tube OD 4 mm, ID 2.5 mm
- name: skeleton_transition_temperature
  min: 28
  max: 28
  unit: C
  note: HUMOFIT polyolefin sheet Tg; stiffness falls by orders of magnitude across
    it (WLF behaviour)
- name: contact_force_tuning_range
  min: 27
  max: 27
  unit: fold
  note: maximum contact force adjustable over a 27-fold band
- name: adhesion_tuning_range
  min: 12
  max: 12
  unit: fold
  note: adhesion force tunable up to 12-fold
- name: fold_line_thickness
  min: 0.4
  max: 2.5
  unit: mm
  note: source specifies thin fold lines and thicker panels with no numbers; a printed
    template should span about 0.4-1.0 mm crease and 0.8-2.5 mm panel
references:
- doi: 10.3389/frobt.2026.1815258
  arxiv: null
  title: IonPad adhesive gripper with variable-stiffness endoskeleton
  year: 2026
  resolved: true
tags:
- conform
- adhere
- grasp
- stiffen
confidence: 0.4
status: verified
restricted: false
notes: 'Engineering card, no biological mechanism: filed because the seed''s biological
  hits are thin and this is the one source in the seed that measured conformal pressing
  onto uneven surfaces. The transferable brick is the crease-thickness gradient -
  a monolithically printed origami pad backing whose creases are thin and panels thick
  (a print-in-place Yoshimura or Kresling sleeve in PETG or PLA over a TPU skin),
  which is where the printable value lies; the actual stiffness switching needs a
  heated fluid loop and a phase-change sheet, so it fails the no-fluid/thermal criterion
  and is closer to the stiffness-switching class than to a pad skin. bio_scale_mm
  is given as the source''s 20 x 30 mm pad because there is no organism to scale.
  No print evidence: the fetched text never says any part of this gripper was 3D printed
  (only that pouch motors generally have a ''flat, printable construction'') and the
  HUMOFIT skeleton is moulded, so both evidence lists are empty. Related work in the
  same text cites a thermoplastic composite contact pad that is softened to maximise
  contact area then cooled to hold load (Coulson 2022) and a shape-memory polymer
  block that conforms to and embeds arbitrary shapes then locks on cooling (Linghu
  2020), but the fetched text gives no DOI for either, so they are not in references
  and should be chased on another seed.'
provenance:
  query: conformable gripper pad uneven surfaces
  seed: s060
  source: s2
  worker: s060
  batch: 1
---

# Origami endoskeleton-backed conforming pad

Organism: no organism (robotic pad; thermally conforming skin).

Structure. A flat adhesive sheet (IonPad, 30 mm by 20 mm) bonded to a PVC plate on the cap of a fluid pouch motor 30 mm in diameter. Inside the sealed nylon-poly pouch sits a cylindrical origami endoskeleton moulded from a sheet shape-memory polymer whose fold lines are thin and whose panels are thick, with two 2.5 mm water holes and 4 mm tube ports in the base and a hollow end cap so fluid circulates inside and outside the skeleton.

Function. Grips and releases thin flat plates of widely different thickness on uneven surfaces without suction marks or damage, by setting how hard the pad presses and how long it dwells.

Mechanism. Above its 28 C glass transition the skeleton is rubbery, so the pad is soft and spreads over relief and thin workpieces with little force; below it the same skeleton is glassy and transmits a high contact force, which is what an intermolecular-force adhesive needs to reach 3-5 nm intimate contact. Contact force is tunable over a 27-fold band and adhesion over 12-fold, and pumping fluid out collapses the origami skeleton so the pad peels the part off. The compliance is therefore a switchable backing stiffness, not a soft skin.

Scale: organism 20 to 30 mm; proposed brick 30 to 60 mm.

References:
- IonPad adhesive gripper with variable-stiffness endoskeleton (2026), doi:10.3389/frobt.2026.1815258

Notes. Engineering card, no biological mechanism: filed because the seed's biological hits are thin and this is the one source in the seed that measured conformal pressing onto uneven surfaces. The transferable brick is the crease-thickness gradient - a monolithically printed origami pad backing whose creases are thin and panels thick (a print-in-place Yoshimura or Kresling sleeve in PETG or PLA over a TPU skin), which is where the printable value lies; the actual stiffness switching needs a heated fluid loop and a phase-change sheet, so it fails the no-fluid/thermal criterion and is closer to the stiffness-switching class than to a pad skin. bio_scale_mm is given as the source's 20 x 30 mm pad because there is no organism to scale. No print evidence: the fetched text never says any part of this gripper was 3D printed (only that pouch motors generally have a 'flat, printable construction') and the HUMOFIT skeleton is moulded, so both evidence lists are empty. Related work in the same text cites a thermoplastic composite contact pad that is softened to maximise contact area then cooled to hold load (Coulson 2022) and a shape-memory polymer block that conforms to and embeds arbitrary shapes then locks on cooling (Linghu 2020), but the fetched text gives no DOI for either, so they are not in references and should be chased on another seed.
