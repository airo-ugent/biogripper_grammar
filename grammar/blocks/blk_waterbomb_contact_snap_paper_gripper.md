---
id: blk_waterbomb_contact_snap_paper_gripper
name: Waterbomb contact-snap paper gripper
organism: none; self-folded paper waterbomb bistable base of an aerial gripper, with
  its two cylindrical fingers
structure: A single cut sheet whose crease lines are inkjet-printed with a folding
  solution, so it self-folds into a mountain-valley waterbomb base plus cylindrical
  fingers; a hole is cut at the centre because overlapping print lines concentrate
  stress and block the fold. Adjacent printed lines meet at 45 degrees and the print
  line width sets each hinge's folding angle.
function: 'For the device: the gripper closes purely on contact and holds without
  control or electronics, which lets a 5 g end-effector fly on a quadcopter and still
  carry a 130 g load. Being all paper, it degrades if dropped in a crop field or forest.'
mechanism: The waterbomb base has two stable states S1 and S2 separated by an unstable
  transition S0; pressing the top of a mountain harder than F_max snaps it through
  to S2, and pushing the valley top harder than |F_min| returns it. Inkjet-printed
  hinges give the crease lines elastic memory so the structure springs back and repeats
  the snap, and a wider printed line means a larger fold angle and a deeper, more
  strongly bistable snap - a direct print-parameter handle on snap force.
bio_scale_mm:
- 40.0
- 130.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Bistable waterbomb and complete gripper formed by inkjet-printing a folding solution
  onto plotter-cut paper, no filament (Okamoto 2024)
- Compression-test fixture and installation substrate 3D printed, process and material
  unstated (Okamoto 2024)
actuation:
- passive
- host_jaw
parameters:
- name: sheet_t_mm
  min: 0.068
  max: 0.131
  unit: mm
  note: 'paper thicknesses tested: 67.9, 75.7, 80.5, 89.2, 97.3, 116, 131 um'
- name: crease_angle_deg
  min: 45
  max: 45
  unit: deg
  note: angle p_theta between adjacent printed lines, fixed at 45 in all samples
- name: print_line_width_mm
  min: null
  max: null
  unit: mm
  note: p_w; wider line = larger fold angle = higher bistability. Translate to printed
    hinge/bead width as the snap-force knob; absolute values sit in Table 1, not legible
    in the extract
- name: hinge_t_mm
  min: 0.15
  max: 1.0
  unit: mm
  note: printed living-hinge equivalent of the inkjet elastic hinge, proposed
- name: centre_hole_mm
  min: 2
  max: 8
  unit: mm
  note: relief hole where print lines overlap, to stop stress concentration blocking
    the fold
- name: device_mass_g
  min: 5
  max: 5
  unit: g
  note: self weight of the finished gripper
- name: held_mass_g
  min: 130
  max: 130
  unit: g
  note: grasping-force test result, about 1.28 N (my conversion)
references:
- doi: 10.1109/lra.2024.3376972
  arxiv: null
  title: Paper-Based Bistable Origami Gripper to Make Quadcopters Multi-Functional
  year: 2024
  resolved: true
- doi: 10.1541/ieejsmas.146.223
  arxiv: null
  title: A Perspective of Self-Folding Paper Technologies for Origami-Based Functional
    Devices
  year: 2026
  resolved: true
- doi: 10.1002/aisy.202200087
  arxiv: null
  title: Bistable Helical Origami Gripper for Sensor Placement on Branches
  year: 2022
  resolved: true
tags:
- grasp
- lock
- wrap
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'Values readable in the full text: 5 g gripper mass; grasping force equivalent
  to holding a 130 g object; paper thicknesses 67.9/75.7/80.5/89.2/97.3/116/131 um;
  crease-line angle 45 deg; snap test in compression at 40 mm/min sampled at 10 Hz
  on a load cell rated 500 mN, so F_max is sub-Newton; finger bend test at 20 mm/min
  with 20 um sampling on a 500 N cell, 80 mm fulcrum span; paper Young''s modulus
  10.1 GPa. The numerical force-displacement results themselves lie beyond the 20
  k-char extract, so no snap force is quoted and only the 500 mN cell bounds it. No
  FDM build anywhere here (plotter-cut, inkjet-folded paper), so the printed PETG/PLA
  equivalent is a proposal and confidence reflects losing the paper''s elastic-memory
  hinges. Overlap: restates tip_bistable (flytrap snap) as a contact-triggered crease
  version; the same seed''s first hit Geckeler and Mintchev 2022 is already the library''s
  push-triggered bistable helical origami coil (under 5 g, holds up to 280 g, gripping
  diameters 8-38 mm at up to 30 deg incline) and is cited only for comparison, not
  carded again, per the brief. bio_scale_mm [40,130] is the folded footprint inferred
  from the stated A4 design constraint, not a reported dimension.'
provenance:
  query: bistable origami gripper printed
  seed: s018
  source: openalex
  worker: s018
  batch: 4
---

# Waterbomb contact-snap paper gripper

Organism: none; self-folded paper waterbomb bistable base of an aerial gripper, with its two cylindrical fingers.

Structure. A single cut sheet whose crease lines are inkjet-printed with a folding solution, so it self-folds into a mountain-valley waterbomb base plus cylindrical fingers; a hole is cut at the centre because overlapping print lines concentrate stress and block the fold. Adjacent printed lines meet at 45 degrees and the print line width sets each hinge's folding angle.

Function. For the device: the gripper closes purely on contact and holds without control or electronics, which lets a 5 g end-effector fly on a quadcopter and still carry a 130 g load. Being all paper, it degrades if dropped in a crop field or forest.

Mechanism. The waterbomb base has two stable states S1 and S2 separated by an unstable transition S0; pressing the top of a mountain harder than F_max snaps it through to S2, and pushing the valley top harder than |F_min| returns it. Inkjet-printed hinges give the crease lines elastic memory so the structure springs back and repeats the snap, and a wider printed line means a larger fold angle and a deeper, more strongly bistable snap - a direct print-parameter handle on snap force.

Scale: organism 40 to 130 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- Bistable waterbomb and complete gripper formed by inkjet-printing a folding solution onto plotter-cut paper, no filament (Okamoto 2024)
- Compression-test fixture and installation substrate 3D printed, process and material unstated (Okamoto 2024)

References:
- Paper-Based Bistable Origami Gripper to Make Quadcopters Multi-Functional (2024), doi:10.1109/lra.2024.3376972
- A Perspective of Self-Folding Paper Technologies for Origami-Based Functional Devices (2026), doi:10.1541/ieejsmas.146.223
- Bistable Helical Origami Gripper for Sensor Placement on Branches (2022), doi:10.1002/aisy.202200087

Notes. Values readable in the full text: 5 g gripper mass; grasping force equivalent to holding a 130 g object; paper thicknesses 67.9/75.7/80.5/89.2/97.3/116/131 um; crease-line angle 45 deg; snap test in compression at 40 mm/min sampled at 10 Hz on a load cell rated 500 mN, so F_max is sub-Newton; finger bend test at 20 mm/min with 20 um sampling on a 500 N cell, 80 mm fulcrum span; paper Young's modulus 10.1 GPa. The numerical force-displacement results themselves lie beyond the 20 k-char extract, so no snap force is quoted and only the 500 mN cell bounds it. No FDM build anywhere here (plotter-cut, inkjet-folded paper), so the printed PETG/PLA equivalent is a proposal and confidence reflects losing the paper's elastic-memory hinges. Overlap: restates tip_bistable (flytrap snap) as a contact-triggered crease version; the same seed's first hit Geckeler and Mintchev 2022 is already the library's push-triggered bistable helical origami coil (under 5 g, holds up to 280 g, gripping diameters 8-38 mm at up to 30 deg incline) and is cited only for comparison, not carded again, per the brief. bio_scale_mm [40,130] is the folded footprint inferred from the stated A4 design constraint, not a reported dimension.
