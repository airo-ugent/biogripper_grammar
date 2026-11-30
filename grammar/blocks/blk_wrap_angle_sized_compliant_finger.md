---
id: blk_wrap_angle_sized_compliant_finger
name: Wrap-angle sized compliant finger
organism: None surveyed (the source's handled objects are tomatoes and mandarins,
  45-75 mm; its wrapping principle is borrowed from bending limbs)
structure: A one-piece flexible finger whose hinge zones sit where the pin joints
  of a rigid slider-crank or four-bar template used to be. The template fixes the
  fingertip path, then the pins are replaced by thin printed walls and the body is
  printed with honeycomb infill.
function: Wrapping a soft limb around a round object spreads contact over a wide arc,
  which is how an irregular, fragile item is held without bruising. The printed finger
  does the same for 45-75 mm produce, holding within a set force window and without
  surface damage.
mechanism: The rigid linkage is solved first for the target diameter so the fingertip
  describes a constant-curvature arc that meets the object tangentially instead of
  digging into it, with eccentricity e = 0.9 dmin/2 setting the off-centre approach.
  Contact length then scales with wrap angle, lc = Theta dmax/2 + C, where C is the
  sum of a tip-clearance, a radius and a tolerance allowance. Loading the printed
  flexure zones with an actuator displacement reproduces that arc, and finite-element
  analysis on tensile data measured from printed coupons sizes the walls so contact
  force stays inside the 1-5.5 N window (target 2.75 N).
bio_scale_mm:
- 45.0
- 75.0
print_scale_mm:
- 90.0
- 140.0
fdm_evidence: []
other_print_evidence:
- Gripper prototype fingers and ISO 527-2 tensile coupons, Z-SemiFlex on a Zortrax
  M300 (0.4 mm nozzle, 0.2 mm layer height, 235 C extruder, 30% honeycomb infill),
  Lapusan 2025 - the paper names these extrusion parameters but never says FDM or
  filament, so it is not in fdm_evidence
actuation:
- servo
- pneumatic
- hydraulic
- tendon
parameters:
- name: object diameter d
  min: 45
  max: 75
  unit: mm
  note: case-study product range; sets gripper size
- name: wrap angle per finger, two-finger gripper
  min: 2.1
  max: 3.1
  unit: rad
  note: source's typical range for stability with only two fingers
- name: wrap angle per finger, three-finger gripper
  min: 1.05
  max: 1.57
  unit: rad
  note: source's typical range, approaching three-point contact
- name: contact length lc
  min: 39
  max: 116
  unit: mm
  note: computed from the source's lc = Theta dmax/2 + C with its own Theta ranges
    and dmax = 75 mm, C = 0; add the tip-clearance, radius and tolerance constants
    on top
- name: linkage eccentricity e
  min: 20.25
  max: 33.75
  unit: mm
  note: source formula e = 0.9 dmin/2, evaluated over d = 45-75 mm
- name: grasping force window
  min: 1
  max: 5.5
  unit: N
  note: tolerable by soft fruit; optimum 2.75 N
- name: print resolution (nozzle, layer)
  min: 0.2
  max: 0.4
  unit: mm
  note: 0.4 mm nozzle, 0.2 mm layer thickness
- name: infill fraction
  min: 30
  max: 30
  unit: '%'
  note: honeycomb pattern, chosen for strength plus near-isotropy under multiaxial
    loading
references:
- doi: 10.3390/act14100468
  arxiv: null
  title: Optimal Design of 3D-Printed Flexible Fingers for Robotic Soft Gripping of
    Agricultural Products
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_monolithic_compliant_jointed_soft_finger, blk_form_enclosing_finger_boundary_profile,
  blk_graded_multi_material_compliant_finger_link, blk_hinge_type_choice_in_a_compliant_finger
  and blk_auxetic_lattice_orientation_tuned_caging_finger; the new content is a printable
  sizing rule (wrap angle to contact length, eccentricity from the smallest product)
  plus measured print parameters for a semi-flexible filament-like material. bio_scale_mm
  is handled-object diameter, not an appendage - the source reports no organism, so
  I kept the honest label rather than inventing one; print_scale_mm 90-140 mm follows
  from lc 79-116 mm for a two-finger wrap at dmax 75 mm plus the design constants.
  Actuation list is broad because the source names only an actuator displacement input
  c (or angle beta for the four-bar) and classifies actuation-based soft grippers
  as pneumatic, hydraulic, mechanical or tendon-driven in general. Full text is truncated
  at 20k characters: the winner among the three finger topologies, the final optimized
  dimensions and the prototype''s actuator type are NOT in what I read, so the numbers
  above are the method''s inputs and formulas only. Reported results (AP 87.5% tomatoes,
  92.5% mandarins over 80 trials) come from that unseen prototype. The source''s own
  introduction mentions a tomato gripper combining a compliant fin-ray finger with
  a passive four-bar cutting linkage (An et al., reference 25) - a strong lead for
  the single-servo class, but I have no DOI for it and did not read it, so it is not
  cited here.'
provenance:
  query: four-bar linkage robotic finger 3D printed
  seed: k013
  source: openalex
  worker: k013
  batch: 2
---

# Wrap-angle sized compliant finger

Organism: None surveyed (the source's handled objects are tomatoes and mandarins, 45-75 mm; its wrapping principle is borrowed from bending limbs).

Structure. A one-piece flexible finger whose hinge zones sit where the pin joints of a rigid slider-crank or four-bar template used to be. The template fixes the fingertip path, then the pins are replaced by thin printed walls and the body is printed with honeycomb infill.

Function. Wrapping a soft limb around a round object spreads contact over a wide arc, which is how an irregular, fragile item is held without bruising. The printed finger does the same for 45-75 mm produce, holding within a set force window and without surface damage.

Mechanism. The rigid linkage is solved first for the target diameter so the fingertip describes a constant-curvature arc that meets the object tangentially instead of digging into it, with eccentricity e = 0.9 dmin/2 setting the off-centre approach. Contact length then scales with wrap angle, lc = Theta dmax/2 + C, where C is the sum of a tip-clearance, a radius and a tolerance allowance. Loading the printed flexure zones with an actuator displacement reproduces that arc, and finite-element analysis on tensile data measured from printed coupons sizes the walls so contact force stays inside the 1-5.5 N window (target 2.75 N).

Scale: organism 45 to 75 mm; proposed brick 90 to 140 mm.

Other print evidence (not FDM):
- Gripper prototype fingers and ISO 527-2 tensile coupons, Z-SemiFlex on a Zortrax M300 (0.4 mm nozzle, 0.2 mm layer height, 235 C extruder, 30% honeycomb infill), Lapusan 2025 - the paper names these extrusion parameters but never says FDM or filament, so it is not in fdm_evidence

References:
- Optimal Design of 3D-Printed Flexible Fingers for Robotic Soft Gripping of Agricultural Products (2025), doi:10.3390/act14100468

Notes. Overlaps blk_monolithic_compliant_jointed_soft_finger, blk_form_enclosing_finger_boundary_profile, blk_graded_multi_material_compliant_finger_link, blk_hinge_type_choice_in_a_compliant_finger and blk_auxetic_lattice_orientation_tuned_caging_finger; the new content is a printable sizing rule (wrap angle to contact length, eccentricity from the smallest product) plus measured print parameters for a semi-flexible filament-like material. bio_scale_mm is handled-object diameter, not an appendage - the source reports no organism, so I kept the honest label rather than inventing one; print_scale_mm 90-140 mm follows from lc 79-116 mm for a two-finger wrap at dmax 75 mm plus the design constants. Actuation list is broad because the source names only an actuator displacement input c (or angle beta for the four-bar) and classifies actuation-based soft grippers as pneumatic, hydraulic, mechanical or tendon-driven in general. Full text is truncated at 20k characters: the winner among the three finger topologies, the final optimized dimensions and the prototype's actuator type are NOT in what I read, so the numbers above are the method's inputs and formulas only. Reported results (AP 87.5% tomatoes, 92.5% mandarins over 80 trials) come from that unseen prototype. The source's own introduction mentions a tomato gripper combining a compliant fin-ray finger with a passive four-bar cutting linkage (An et al., reference 25) - a strong lead for the single-servo class, but I have no DOI for it and did not read it, so it is not cited here.
