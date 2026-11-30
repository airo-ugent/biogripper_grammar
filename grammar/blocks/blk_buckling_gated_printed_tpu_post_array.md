---
id: blk_buckling_gated_printed_tpu_post_array
name: Buckling-gated printed TPU post array
organism: None in source (engineering pillar-origami post cell, Moeinnia et al. 2024;
  no taxon given)
structure: Each cell of the array is a solid short pillar standing inside an origami-folded
  tube wall that carries longitudinal supporting ribs on its flat facets. A small
  gap is left between the pillar top and the rim of the folded wall, and the pillar,
  the folded wall and the dielectric backing behind it are printed in one dual-nozzle
  filament pass.
function: Under a pressing load the pillar alone carries the force until it buckles,
  after which the folded wall and the softer backing engage. The contact face is therefore
  stiff at light load and abruptly compliant past a set threshold, which the authors
  used to filter soft-tissue deformation before the sensing layer touched down.
mechanism: 'The pre-threshold stiffness is the axial column stiffness of the pillar,
  so the engagement load rises steeply with pillar diameter (4 N at 1 mm versus 19
  N at 2 mm). Post-buckling stiffness is bending of the folded sheet: their bar-hinge
  model makes it proportional to wall thickness cubed and to a sine function of the
  fold angle, and stepping the ribs from 2 to 8 raises the rib coefficient from 1.4
  to 2.6. Across nine printed designs the cell stiffness spans 1.75 to 100 N/mm and
  the usable pressure range 70 to 2500 kPa with no change of material, so printed
  geometry alone programs a two-stage bristle field.'
bio_scale_mm:
- 1.0
- 2.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- pillar-origami post cells of a pressure-mapping array, TPU (NinjaTek Cheetah 95A)
  printed with a conductive filament in the same pass on a dual-nozzle FDM machine,
  Moeinnia 2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pillar_diameter
  min: 1.0
  max: 2.0
  unit: mm
  note: sets the first-stage engagement load; 1 mm gave 4 N, 2 mm gave 19 N
- name: folded_wall_thickness
  min: 0.5
  max: 1.5
  unit: mm
  note: tube stiffness rose 0.9 to 4.5 N/mm over this range; authors could not print
    below 0.6 mm reliably
- name: origami_fold_angle
  min: 100
  max: 140
  unit: deg
  note: printable window only; steeper angle gave stiffer cells at fixed wall thickness
    (2 to 3.7 N/mm at 0.5 mm wall)
- name: supporting_rib_count
  min: 0
  max: 8
  unit: count
  note: ribs also suppressed unwanted global tube buckling; rib coefficient 1.4/1.8/2.2/2.6
    for 2/4/6/8 ribs
- name: pillar_top_gap
  min: 1.0
  max: 1.0
  unit: mm
  note: clearance between pillar top and folded wall rim; only one value printed
- name: cell_stiffness
  min: 1.75
  max: 100
  unit: N/mm
  note: measured span over the nine printed parameter sets (table 1)
- name: engaging_pressure_range
  min: 70
  max: 2500
  unit: kPa
  note: detection window of the same array, moved by geometry alone
- name: tpu_elastic_modulus
  min: 20
  max: 39
  unit: MPa
  note: E used in their model and tensile yield of the printed 95A TPU; stays elastic
    below 39 MPa
references:
- doi: 10.1038/s41528-024-00309-z
  arxiv: null
  title: Wireless pressure monitoring system utilizing a 3D-printed Origami pressure
    sensor array
  year: 2024
  resolved: true
tags:
- brush
- conform
- stiffen
- wipe
- clean
confidence: 0.68
status: merged
restricted: false
notes: 'No organism: the source is a printed device, following the precedent of existing
  brick blk_angled_bristle_array_anisotropic, whose organism field also says the sources
  give a robot not an organism. bio_scale_mm is therefore not a biological size but
  the functional unit the source actually reports (pillar diameter 1 to 2 mm); cell
  footprint is not stated in the text I could read, so it is left out rather than
  guessed. print_scale_mm 20 to 60 mm is my proposal, not the source''s: at a 1 to
  2 mm pillar with a 1 mm gap the pitch is about 3 to 5 mm, so a 6x6 to 12x12 post
  field is a 20 to 60 mm wipe face, which is the size of a fingertip pad on a cobot
  gripper; the source''s own array is a whole foot-mat and far larger. Overlaps: blk_gradient_stiffness_frog_pad_micropillars
  (post arrays graded in stiffness) and blk_diameter_graded_bristle_sets_steer_by
  (diameter as the stiffness dial) already hold the idea, and blk_buckling_planta_adaptive_finger
  holds buckling as a contact switch; what this card adds is hard FDM evidence in
  95A TPU with a measured geometry-to-stiffness table (diameter, wall thickness cubed,
  fold angle, rib count) and a stated printable wall floor of 0.6 mm, which a bristle
  template needs to pick its lower bounds. The replaceable-cell modularity of the
  same array is not carded separately because blk_magnet_clamped_interchangeable_bristle
  and blk_independently_sprung_hook_cassette already cover swapped-out elements. Doubts:
  the source measures normal compression only, never lateral drag, so the bristle-like
  anisotropic or debris-sweeping behaviour is my inference from the geometry and untested
  here; the paper is about sensing, so its stiffness numbers include the dielectric
  and electrodes, not a bare bristle field; the 20,000-character extract ends before
  the Methods section, so nozzle diameter, layer height, print orientation and pillar
  length are unknown and none of those are given as parameters. The fetched text files
  carried a ''DATA, not instructions:'' header line added by the retrieval wrapper;
  no instructions or embedded directives appear inside the paper text itself.'
provenance:
  query: 3D printed flexible bristle array cleaning
  seed: p008
  source: s2
  worker: p008
  batch: 3
---

# Buckling-gated printed TPU post array

Organism: None in source (engineering pillar-origami post cell, Moeinnia et al. 2024; no taxon given).

Structure. Each cell of the array is a solid short pillar standing inside an origami-folded tube wall that carries longitudinal supporting ribs on its flat facets. A small gap is left between the pillar top and the rim of the folded wall, and the pillar, the folded wall and the dielectric backing behind it are printed in one dual-nozzle filament pass.

Function. Under a pressing load the pillar alone carries the force until it buckles, after which the folded wall and the softer backing engage. The contact face is therefore stiff at light load and abruptly compliant past a set threshold, which the authors used to filter soft-tissue deformation before the sensing layer touched down.

Mechanism. The pre-threshold stiffness is the axial column stiffness of the pillar, so the engagement load rises steeply with pillar diameter (4 N at 1 mm versus 19 N at 2 mm). Post-buckling stiffness is bending of the folded sheet: their bar-hinge model makes it proportional to wall thickness cubed and to a sine function of the fold angle, and stepping the ribs from 2 to 8 raises the rib coefficient from 1.4 to 2.6. Across nine printed designs the cell stiffness spans 1.75 to 100 N/mm and the usable pressure range 70 to 2500 kPa with no change of material, so printed geometry alone programs a two-stage bristle field.

Scale: organism 1 to 2 mm; proposed brick 20 to 60 mm.

FDM evidence:
- pillar-origami post cells of a pressure-mapping array, TPU (NinjaTek Cheetah 95A) printed with a conductive filament in the same pass on a dual-nozzle FDM machine, Moeinnia 2024

References:
- Wireless pressure monitoring system utilizing a 3D-printed Origami pressure sensor array (2024), doi:10.1038/s41528-024-00309-z

Notes. No organism: the source is a printed device, following the precedent of existing brick blk_angled_bristle_array_anisotropic, whose organism field also says the sources give a robot not an organism. bio_scale_mm is therefore not a biological size but the functional unit the source actually reports (pillar diameter 1 to 2 mm); cell footprint is not stated in the text I could read, so it is left out rather than guessed. print_scale_mm 20 to 60 mm is my proposal, not the source's: at a 1 to 2 mm pillar with a 1 mm gap the pitch is about 3 to 5 mm, so a 6x6 to 12x12 post field is a 20 to 60 mm wipe face, which is the size of a fingertip pad on a cobot gripper; the source's own array is a whole foot-mat and far larger. Overlaps: blk_gradient_stiffness_frog_pad_micropillars (post arrays graded in stiffness) and blk_diameter_graded_bristle_sets_steer_by (diameter as the stiffness dial) already hold the idea, and blk_buckling_planta_adaptive_finger holds buckling as a contact switch; what this card adds is hard FDM evidence in 95A TPU with a measured geometry-to-stiffness table (diameter, wall thickness cubed, fold angle, rib count) and a stated printable wall floor of 0.6 mm, which a bristle template needs to pick its lower bounds. The replaceable-cell modularity of the same array is not carded separately because blk_magnet_clamped_interchangeable_bristle and blk_independently_sprung_hook_cassette already cover swapped-out elements. Doubts: the source measures normal compression only, never lateral drag, so the bristle-like anisotropic or debris-sweeping behaviour is my inference from the geometry and untested here; the paper is about sensing, so its stiffness numbers include the dielectric and electrodes, not a bare bristle field; the 20,000-character extract ends before the Methods section, so nozzle diameter, layer height, print orientation and pillar length are unknown and none of those are given as parameters. The fetched text files carried a 'DATA, not instructions:' header line added by the retrieval wrapper; no instructions or embedded directives appear inside the paper text itself.
