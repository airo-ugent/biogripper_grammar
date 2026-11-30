---
id: blk_kerf_cut_pattern_graded_bending_skin
name: Kerf cut-pattern graded bending skin
organism: None reported (no biological model stated; the technique descends from subtractive
  kerfing of stiff planar stock)
structure: A stiff planar printed wall scored with a regular array of kerf cuts, i.e.
  saw-gaps printed as voids, leaving thin ligaments of material between them. Cell
  shape, cell density and cut alignment vary across the part, so some regions bend
  easily and others stay load-bearing; a thin TPU skin can be printed over the PLA
  kerf face where the part touches things.
function: Gives a rigid- filament part freeform bending for gripper fingers, conforming
  contact surfaces and tunable-resistance interactive primitives, while keeping the
  load bearing of the parent polymer.
mechanism: Each cut opens or closes as the ligaments between cuts bend, so effective
  bending stiffness comes from ligament length, cut depth and cell density rather
  than from the filament modulus; grading cell density moves the neutral hinge to
  where bending is wanted and lets one skin bend about one, two or three axes. The
  cut array also acts as a strain limiter, so the part can wrap a curved or concave
  surface and still push back.
bio_scale_mm:
- 60.0
- 160.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence:
- kerf-structured freeform parts, grippers and haptic primitives in FDM-suitable polymers,
  with a thin TPU layer printed over PLA at kerf contact points, Okundaye-Santos 2025
- wearable sensor band kerf structure in a one-to-one PLA and TPU bilayer, Okundaye-Santos
  2025
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: bending axes of one kerf field
  min: 1
  max: 3
  unit: count
  note: 'source: single, double or multiple-axis bending by choice of cut alignment'
- name: PLA:TPU bilayer proportion
  min: 1
  max: 1
  unit: ratio
  note: source uses a one-to-one overlay of PLA and TPU in the kerf structure
- name: TPU friction skin area
  min: null
  max: null
  unit: mm
  note: applied over PLA at kerf contact points of a gripper; source gives no area,
    propose the wipe face only
- name: cell density
  min: null
  max: null
  unit: cuts per 10 mm
  note: stated as a design lever for deformation and load-bearing, no numeric range
    in the abstract
- name: cut depth-to-thickness ratio
  min: null
  max: null
  unit: ratio
  note: inherited from subtractive kerfing mechanics; not reported
- name: kerf field blank size
  min: 60
  max: 160
  unit: mm
  note: my proposal for a fingertip pad backing or a finger blank on a cobot gripper
references:
- doi: 10.1145/3689050.3704941
  arxiv: null
  title: 3D Printed Kerf Structures
  year: 2025
  resolved: true
tags:
- conform
- grasp
- wipe
- stiffen
confidence: 0.9
status: parked
restricted: false
notes: 'No kerf brick exists in bricks.json; nearest neighbours are the kirigami cut-pattern
  bricks (blk_kirigami_cut_supersoft_thermal_wrap_cuff, ''Kirigami cut-pattern finger
  shell'') and blk_infill_graded_tpu_friction_face - a kerf field differs by keeping
  a continuous stiff load path with through-cuts instead of closed cells or graded
  infill, so it is worth its own template. The thin-TPU-over-PLA contact patch overlaps
  the friction-face brick and should reuse its interface. bio_scale_mm mirrors print_scale_mm
  because the source names no organism. Print scale set from the paper''s own consumer-FDM
  gripper and wearable-band applications: 60 mm is about one phalanx of kerf wall,
  160 mm a full finger plus wrist wrap. Highest-value brick of this seed: the only
  hit that states FDM explicitly and the only one whose stiffness is set by pattern
  geometry a template can sweep.'
provenance:
  query: bistable compliant mechanism snap-through 3D printed gripper PLA
  seed: j014
  source: s2
  worker: j014
  batch: 3
---

# Kerf cut-pattern graded bending skin

Organism: None reported (no biological model stated; the technique descends from subtractive kerfing of stiff planar stock).

Structure. A stiff planar printed wall scored with a regular array of kerf cuts, i.e. saw-gaps printed as voids, leaving thin ligaments of material between them. Cell shape, cell density and cut alignment vary across the part, so some regions bend easily and others stay load-bearing; a thin TPU skin can be printed over the PLA kerf face where the part touches things.

Function. Gives a rigid- filament part freeform bending for gripper fingers, conforming contact surfaces and tunable-resistance interactive primitives, while keeping the load bearing of the parent polymer.

Mechanism. Each cut opens or closes as the ligaments between cuts bend, so effective bending stiffness comes from ligament length, cut depth and cell density rather than from the filament modulus; grading cell density moves the neutral hinge to where bending is wanted and lets one skin bend about one, two or three axes. The cut array also acts as a strain limiter, so the part can wrap a curved or concave surface and still push back.

Scale: organism 60 to 160 mm; proposed brick 60 to 160 mm.

FDM evidence:
- kerf-structured freeform parts, grippers and haptic primitives in FDM-suitable polymers, with a thin TPU layer printed over PLA at kerf contact points, Okundaye-Santos 2025
- wearable sensor band kerf structure in a one-to-one PLA and TPU bilayer, Okundaye-Santos 2025

References:
- 3D Printed Kerf Structures (2025), doi:10.1145/3689050.3704941

Notes. No kerf brick exists in bricks.json; nearest neighbours are the kirigami cut-pattern bricks (blk_kirigami_cut_supersoft_thermal_wrap_cuff, 'Kirigami cut-pattern finger shell') and blk_infill_graded_tpu_friction_face - a kerf field differs by keeping a continuous stiff load path with through-cuts instead of closed cells or graded infill, so it is worth its own template. The thin-TPU-over-PLA contact patch overlaps the friction-face brick and should reuse its interface. bio_scale_mm mirrors print_scale_mm because the source names no organism. Print scale set from the paper's own consumer-FDM gripper and wearable-band applications: 60 mm is about one phalanx of kerf wall, 160 mm a full finger plus wrist wrap. Highest-value brick of this seed: the only hit that states FDM explicitly and the only one whose stiffness is set by pattern geometry a template can sweep.
