---
id: blk_angle_programmed_tendril_grasp
name: Angle-programmed tendril grasp trajectory
organism: Climbing-plant tendrils (coiling grasp organ; the abstract names no species);
  gripper bodies also made from natural leaves
structure: 'A soft finger whose curvature and stiffness are programmed along its length
  so its tip follows a tendril-like spiral path: sweep in under the object, wrap up
  and around it, lift.'
function: One element handles objects across the whole difficulty range - fragile
  liquids, 4-um-thick sheets and 2-um-diameter fibres lying flat, and loads sixteen
  thousand times its own weight.
mechanism: The grasping angle is programmed into the path the tip takes, so contact
  stays almost pressure-free while the finished wrap carries the load by geometry.
  The design is scale- and material-independent, which is why the same trajectory
  works in leaves and in elastomer.
bio_scale_mm:
- 10.0
- 200.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: contact_pressure_kPa
  min: 0
  max: 0.05
  unit: kPa
  note: minimal contact pressure achieved when grasping fragile liquids (Hong 2023)
- name: load_to_self_weight
  min: 1
  max: 16000
  unit: ratio
  note: lifts objects 16,000 times its own weight
- name: thinnest_object_um
  min: 2
  max: 4
  unit: um
  note: 4-um-thick sheets and 2-um-diameter microfibers picked off a flat surface
- name: approach_angle_deg
  min: 0
  max: 90
  unit: deg
  note: the programmed variable; the abstract gives no numeric range
- name: wrap_radius_mm
  min: 5
  max: 60
  unit: mm
  note: not in abstract; bracketed from the tasks it names (grapes, zipper, cloth,
    page)
- name: finger_span_mm
  min: 60
  max: 150
  unit: mm
  note: not in abstract; chosen as a cobot fingertip brick at the top of the 5-150
    mm print window
references:
- doi: 10.1038/s41467-023-39741-6
  arxiv: null
  title: Angle-programmed tendril-like trajectories enable a multifunctional gripper
    with ultradelicacy, ultrastrength, and ultraprecision
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
- reach
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Abstract only - this hit had no text_file, so every value here (0.05 kPa contact
  pressure, 16,000x own weight, 4-um sheets, 2-um fibres) is as reported in the abstract
  and nothing else was verifiable. The tasks named - picking grapes, opening zippers,
  folding clothes, turning pages - are exactly the contact regimes this gripper needs
  (limp cloth, thin sheets, gaps), which is why the card carries clean/reach as well
  as grasp. No fabrication process reached me, so both evidence lists are empty; the
  biodegradable natural-leaf copies are moulded plant material, not a print. Overlap:
  tip_nail_scoop owns the scoop-under-a-thin-sheet leading edge; this brick is the
  sweep-then-wrap path rather than an edge, and log_spiral plus taper own the spiral
  planform but not a programmed trajectory. Doubt: the trajectory must be re-derived
  for a printed TPU finger with graded perimeters, and I would not template it before
  reading the full text.'
provenance:
  query: 3D printed tendril
  seed: c001
  source: openalex
  worker: c001
  batch: 4
---

# Angle-programmed tendril grasp trajectory

Organism: Climbing-plant tendrils (coiling grasp organ; the abstract names no species); gripper bodies also made from natural leaves.

Structure. A soft finger whose curvature and stiffness are programmed along its length so its tip follows a tendril-like spiral path: sweep in under the object, wrap up and around it, lift.

Function. One element handles objects across the whole difficulty range - fragile liquids, 4-um-thick sheets and 2-um-diameter fibres lying flat, and loads sixteen thousand times its own weight.

Mechanism. The grasping angle is programmed into the path the tip takes, so contact stays almost pressure-free while the finished wrap carries the load by geometry. The design is scale- and material-independent, which is why the same trajectory works in leaves and in elastomer.

Scale: organism 10 to 200 mm; proposed brick 60 to 150 mm.

References:
- Angle-programmed tendril-like trajectories enable a multifunctional gripper with ultradelicacy, ultrastrength, and ultraprecision (2023), doi:10.1038/s41467-023-39741-6

Notes. Abstract only - this hit had no text_file, so every value here (0.05 kPa contact pressure, 16,000x own weight, 4-um sheets, 2-um fibres) is as reported in the abstract and nothing else was verifiable. The tasks named - picking grapes, opening zippers, folding clothes, turning pages - are exactly the contact regimes this gripper needs (limp cloth, thin sheets, gaps), which is why the card carries clean/reach as well as grasp. No fabrication process reached me, so both evidence lists are empty; the biodegradable natural-leaf copies are moulded plant material, not a print. Overlap: tip_nail_scoop owns the scoop-under-a-thin-sheet leading edge; this brick is the sweep-then-wrap path rather than an edge, and log_spiral plus taper own the spiral planform but not a programmed trajectory. Doubt: the trajectory must be re-derived for a printed TPU finger with graded perimeters, and I would not template it before reading the full text.
